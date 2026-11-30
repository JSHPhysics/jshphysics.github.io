// Live layer of the drift-tube accelerator.
// The build script puts these names in scope before this file:
//   root   the section's outer element
//   M      the physics (model.mjs)
//   GEOM   where things are in the drawing (from scene.mjs)
//   TEXT   the wording (from content.mjs, with the maths already typeset)

const stage = root.querySelector(".iso-stage");
const svg = stage.querySelector("svg");
const beamLayer = svg.querySelector('[data-dt-live="beam"]');
const pinLayer = svg.querySelector('[data-dt-live="pins"]');
const still = matchMedia("(prefers-reduced-motion: reduce)");

// One second of animation covers this much time in the machine.
const RATE = 24e-9;
// The Speed slider multiplies it.
// Next stage moves the ion this many times faster than Play.
const SEEK_SPEED = 5;

// ---------- state ----------

const state = {
  particle: M.DESIGN.particle,
  peak: M.DESIGN.peak,
  frequency: M.DESIGN.frequency,
  time: 0,
  playing: false,
  seekTo: null, // a time the ion is hurrying to, after Next stage
  started: false,
  view: "inside",
  apart: 0, // 0 = together, 1 = pulled apart
  layers: { field: true, arrows: true, charge: true },
  speed: 1,
  follow: true, // the picture zooms in on the ion while it is on its way
  pin: "",
};

let run = M.simulate(state);
let stages = stagesOf(run);

// ---------- helpers ----------

function fix(value) {
  return (Math.round(value * 10) / 10).toString();
}

function clamp(value, low, high) {
  return Math.min(high, Math.max(low, value));
}

function smoothstep(value) {
  const t = clamp(value, 0, 1);
  return t * t * (3 - 2 * t);
}

// Screen position of a point on the beam line.
//   metres: distance along the beam; y and z: world units across and above it
function spot(metres, y, z) {
  const sx = GEOM.origin[0] + GEOM.perMetre[0] * metres + GEOM.alongY[0] * y + GEOM.alongZ[0] * z;
  const sy = GEOM.origin[1] + GEOM.perMetre[1] * metres + GEOM.alongY[1] * y + GEOM.alongZ[1] * z;
  return [sx, sy];
}

// The unit direction of the beam on screen.
const beamLength = Math.hypot(GEOM.perMetre[0], GEOM.perMetre[1]);
const BEAM = [GEOM.perMetre[0] / beamLength, GEOM.perMetre[1] / beamLength];

// An arrow from one screen point to another, as path data.
function arrowPath(from, to, head) {
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const length = Math.hypot(dx, dy);
  if (length < 0.5) {
    return "";
  }
  const ux = dx / length;
  const uy = dy / length;
  const size = Math.min(head, length * 0.6);
  const backX = to[0] - ux * size;
  const backY = to[1] - uy * size;
  const leftX = backX - uy * size * 0.55;
  const leftY = backY + ux * size * 0.55;
  const rightX = backX + uy * size * 0.55;
  const rightY = backY - ux * size * 0.55;
  let d = "M" + fix(from[0]) + " " + fix(from[1]) + "L" + fix(to[0]) + " " + fix(to[1]);
  d += "M" + fix(leftX) + " " + fix(leftY) + "L" + fix(to[0]) + " " + fix(to[1]) + "L" + fix(rightX) + " " + fix(rightY);
  return d;
}

// A number as "2.50 × 10⁶ unit", written with a superscript.
function scientific(value, unit) {
  if (value === 0) {
    return "0";
  }
  const power = Math.floor(Math.log10(Math.abs(value)));
  let mantissa = value / Math.pow(10, power);
  let shown = mantissa.toFixed(2);
  let exponent = power;
  if (shown === "10.00") {
    shown = "1.00";
    exponent = power + 1;
  }
  let text = shown + " × 10<sup>" + String(exponent).replace("-", "−") + "</sup>";
  if (unit) {
    text += " " + unit;
  }
  return text;
}

function fill(template, values) {
  let text = template;
  for (const key of Object.keys(values)) {
    text = text.replace("{" + key + "}", values[key]);
  }
  return text;
}

// ---------- the journey, as stages ----------

// A stage is one whole gap or one whole tube. A gap can be several segments
// when the supply reverses part of the way across it.
function stagesOf(journey) {
  const list = [];
  for (const segment of journey.segments) {
    const last = list[list.length - 1];
    if (last && last.kind === segment.kind && last.index === segment.index) {
      last.t1 = segment.t1;
    } else {
      list.push({ kind: segment.kind, index: segment.index, t0: segment.t0, t1: segment.t1 });
    }
  }
  return list;
}

function finished() {
  return state.time >= run.endTime - 1e-15;
}

// ---------- drawing the machine ----------

// The six gaps' field arrows. They are rebuilt only when a field reverses.
const fieldGroups = [];
let drawnDirections = "";
const map = M.layout();

function buildBeamLayer() {
  let markup = "";
  for (let k = 1; k <= M.GAPS; k++) {
    markup += '<path class="dt-field" data-dt-gap="' + k + '"/>';
  }
  markup += '<path class="dt-arrow dt-force" data-dt-arrow="force"/>';
  markup += '<path class="dt-arrow dt-velocity" data-dt-arrow="velocity"/>';
  markup += '<g class="dt-ion"><circle r="4.6"/><path d="M-2.4 0L2.4 0M0 -2.4L0 2.4"/></g>';
  beamLayer.innerHTML = markup;
  for (let k = 1; k <= M.GAPS; k++) {
    fieldGroups.push(beamLayer.querySelector('[data-dt-gap="' + k + '"]'));
  }
}

function drawFields() {
  let directions = "";
  for (let k = 1; k <= M.GAPS; k++) {
    directions += M.gapDirection(k, state.time, state.frequency);
  }
  const key = directions + state.layers.field;
  if (key === drawnDirections) {
    return;
  }
  drawnDirections = key;
  const reach = GEOM.bore * 0.62;
  for (let k = 1; k <= M.GAPS; k++) {
    const gap = map.gaps[k - 1];
    const direction = M.gapDirection(k, state.time, state.frequency);
    let d = "";
    if (state.layers.field) {
      // Four field lines around the beam line, from the positive tube to the negative one.
      for (const [y, z] of [[reach, 0], [-reach, 0], [0, reach], [0, -reach]]) {
        let from = spot(gap.x0 + 0.004, y, z);
        let to = spot(gap.x1 - 0.004, y, z);
        if (direction < 0) {
          const swap = from;
          from = to;
          to = swap;
        }
        d += arrowPath(from, to, 4.2);
      }
    }
    fieldGroups[k - 1].setAttribute("d", d);
  }
}

function drawIon(now) {
  const here = spot(now.x, 0, 0);
  const ion = beamLayer.querySelector(".dt-ion");
  ion.setAttribute("transform", "translate(" + fix(here[0]) + " " + fix(here[1]) + ")");

  const force = beamLayer.querySelector('[data-dt-arrow="force"]');
  const velocity = beamLayer.querySelector('[data-dt-arrow="velocity"]');
  let forcePath = "";
  let velocityPath = "";
  if (state.layers.arrows) {
    // The velocity arrow rides just above the ion and the force arrow just below,
    // so they can be told apart when they point the same way.
    const topSpeed = 1.6e7;
    const speedLength = 46 * Math.min(1, Math.abs(now.v) / topSpeed);
    if (speedLength > 1) {
      const from = spot(now.x, 0, 5.4);
      const way = Math.sign(now.v);
      velocityPath = arrowPath(from, [from[0] + BEAM[0] * speedLength * way, from[1] + BEAM[1] * speedLength * way], 5.5);
    }
    if (now.a !== 0 && state.started && !finished()) {
      const size = 30 * clamp((state.peak * state.particle.charge) / 100e3, 0.5, 2.2);
      const from = spot(now.x, 0, -5.4);
      const way = Math.sign(now.a);
      forcePath = arrowPath(from, [from[0] + BEAM[0] * size * way, from[1] + BEAM[1] * size * way], 5.5);
    }
  }
  force.setAttribute("d", forcePath);
  velocity.setAttribute("d", velocityPath);
}

// ---------- pulling the machine apart ----------

const moving = {};
for (const group of svg.querySelectorAll("[data-dt-move]")) {
  moving[group.getAttribute("data-dt-move")] = group;
}

function progressOf(id) {
  const delay = GEOM.moves[id].delay;
  return smoothstep((state.apart - delay) / (1 - 0.3));
}

function shiftOf(id) {
  if (!id || !GEOM.moves[id]) {
    return [0, 0];
  }
  const amount = progressOf(id);
  return [GEOM.moves[id].shift[0] * amount, GEOM.moves[id].shift[1] * amount];
}

function placeParts() {
  for (const id of Object.keys(moving)) {
    const shift = shiftOf(id);
    moving[id].setAttribute("transform", "translate(" + fix(shift[0]) + " " + fix(shift[1]) + ")");
  }
  // The ion and its arrows ride with the troughs.
  const ride = shiftOf("troughs");
  beamLayer.setAttribute("transform", "translate(" + fix(ride[0]) + " " + fix(ride[1]) + ")");

}

// ---------- the camera ----------
// The picture is the SVG's viewBox. It zooms out when the machine is pulled
// apart, and zooms in on the ion when "Zoom on the ion" is on.

const camera = { x: GEOM.width / 2, y: GEOM.height / 2, width: GEOM.width, settled: false };

function cameraGoal() {
  const apart = smoothstep(state.apart);
  // The whole machine, with more room at the top when it is pulled apart.
  const width = GEOM.width * (1 + 0.22 * apart);
  const height = (width * GEOM.height) / GEOM.width;
  const top = GEOM.height - height + 14 * apart;
  // Together, the machine sits a little low in the card, clear of the readout in the top corner.
  const lower = 0.085 * GEOM.height * (1 - apart);
  const goal = { x: GEOM.width / 2, y: top + height / 2 - lower, width: width };

  const onItsWay = state.started && !finished();
  if (state.follow && onItsWay && state.view !== "apart" && state.apart < 0.02) {
    const here = spot(M.stateAt(run, state.time).x, 0, 0);
    goal.width = GEOM.width / 2.3;
    // The ion sits a little left of centre, clear of the readout in the top corner.
    goal.x = here[0] + goal.width * 0.07;
    goal.y = here[1] - goal.width * 0.02;
  }
  return goal;
}

// Move the camera towards its goal. seconds = 0 jumps straight there.
function moveCamera(seconds) {
  const goal = cameraGoal();
  let share = 1;
  if (seconds > 0) {
    share = 1 - Math.exp(-seconds / 0.22);
  }
  camera.x += (goal.x - camera.x) * share;
  camera.y += (goal.y - camera.y) * share;
  camera.width += (goal.width - camera.width) * share;
  const off = Math.abs(goal.x - camera.x) + Math.abs(goal.y - camera.y) + Math.abs(goal.width - camera.width);
  camera.settled = off < 0.3;
  if (camera.settled) {
    camera.x = goal.x;
    camera.y = goal.y;
    camera.width = goal.width;
  }
  const height = (camera.width * GEOM.height) / GEOM.width;
  svg.setAttribute("viewBox", fix(camera.x - camera.width / 2) + " " + fix(camera.y - height / 2) + " " + fix(camera.width) + " " + fix(height));
}

// ---------- numbered pins ----------

// A round badge that reads + or -. The upright stroke of the plus is only
// shown while the badge's bar is positive (see page.css).
function badgeMarkup(x, y, bar) {
  let markup = '<g class="dt-badge" data-dt-bar="' + bar + '" transform="translate(' + fix(x) + " " + fix(y) + ')">';
  markup += '<circle r="4.6"/>';
  markup += '<path d="M-2.5 0L2.5 0"/>';
  markup += '<path class="dt-badge-upright" d="M0 -2.5L0 2.5"/>';
  markup += "</g>";
  return markup;
}

// One badge on the near wall of every electrode, and one on each bar.
function badgesMarkup() {
  let markup = "";
  const electrodes = [map.source, ...map.tubes, map.cup];
  const ride = shiftOf("troughs");
  for (const electrode of electrodes) {
    // Odd electrodes are wired to bar A, even ones to bar B.
    let bar = "B";
    if (electrode.index % 2 === 1) {
      bar = "A";
    }
    // Part of the way along, so the badge is clear of the numbered pins.
    let share = 0.3;
    if (electrode.index === 0) {
      share = 0.6;
    }
    const along = electrode.x0 + (electrode.x1 - electrode.x0) * share;
    const angle = (-28 * Math.PI) / 180;
    const here = spot(along, GEOM.tubeRadius * Math.cos(angle), GEOM.tubeRadius * Math.sin(angle));
    markup += badgeMarkup(here[0] + ride[0], here[1] + ride[1], bar);
  }
  markup += badgeMarkup(GEOM.barBadges.A[0], GEOM.barBadges.A[1], "A");
  markup += badgeMarkup(GEOM.barBadges.B[0], GEOM.barBadges.B[1], "B");
  return markup;
}

function drawPins() {
  let markup = badgesMarkup();
  for (const pin of GEOM.pins) {
    const shift = shiftOf(pin.rides);
    const x = pin.at[0] + shift[0];
    const y = pin.at[1] + shift[1] - 11;
    let className = "dt-pin";
    if (state.pin === pin.family) {
      className += " dt-pin-on";
    }
    markup += '<g class="' + className + '" data-dt-pin="' + pin.family + '" transform="translate(' + fix(x) + " " + fix(y) + ')"><circle r="7.5"/><text>' + pin.number + "</text></g>";
  }
  pinLayer.innerHTML = markup;
}

function choosePin(family) {
  if (state.pin === family) {
    state.pin = "";
  } else {
    state.pin = family;
  }
  for (const button of root.querySelectorAll("[data-dt-pin-chip]")) {
    button.setAttribute("aria-pressed", String(button.getAttribute("data-dt-pin-chip") === state.pin));
  }
  shownStage = "";
  drawPins();
  drawAll();
}

pinLayer.addEventListener("click", (event) => {
  const pin = event.target.closest("[data-dt-pin]");
  if (pin) {
    choosePin(pin.getAttribute("data-dt-pin"));
  }
});

for (const button of root.querySelectorAll("[data-dt-pin-chip]")) {
  button.addEventListener("click", () => choosePin(button.getAttribute("data-dt-pin-chip")));
}

// ---------- the panel ----------

const nodes = {
  stageBox: root.querySelector("[data-dt-stage]"),
  stageHeading: root.querySelector("[data-dt-stage-heading]"),
  stageTable: root.querySelector("[data-dt-stage-table]"),
  stageTitle: root.querySelector("[data-dt-stage-title]"),
  stageText: root.querySelector("[data-dt-stage-text]"),
  pd: root.querySelector('[data-dt-value="pd"]'),
  field: root.querySelector('[data-dt-value="field"]'),
  force: root.querySelector('[data-dt-value="force"]'),
  acceleration: root.querySelector('[data-dt-value="acceleration"]'),
  time: root.querySelector('[data-dt-value="time"]'),
  speed: root.querySelector('[data-dt-value="speed"]'),
  energy: root.querySelector('[data-dt-value="energy"]'),
  gaps: root.querySelector('[data-dt-value="gaps"]'),
  tubeTime: root.querySelector('[data-dt-value="tubeTime"]'),
  half: root.querySelector('[data-dt-value="half"]'),
  play: root.querySelector('[data-dt-action="play"]'),
  peakOut: root.querySelector('[data-dt-out="peak"]'),
  speedOut: root.querySelector('[data-dt-out="speed"]'),
  frequencyOut: root.querySelector('[data-dt-out="frequency"]'),
};

let shownStage = "";

function showStage(now) {
  const segment = now.segment;
  let key = segment.kind + segment.index + segment.direction;
  if (!state.started) {
    key = "ready";
  } else if (finished()) {
    key = "end" + run.outcome;
  }
  if (state.pin) {
    key = "pin" + state.pin;
  }
  if (key !== shownStage) {
    shownStage = key;
    let title = "";
    let text = "";
    let heading = TEXT.stage.heading;
    if (state.pin) {
      // A numbered part has been chosen: the box describes it until Play or Next stage.
      const pin = GEOM.pins.find((item) => item.family === state.pin);
      heading = fill(TEXT.pinHeading, { n: pin.number });
      title = TEXT.pinNames[state.pin];
      text = TEXT.pinText[state.pin];
    } else if (key === "ready") {
      title = TEXT.stage.readyTitle;
      text = TEXT.stage.readyText;
    } else if (finished() && run.outcome === "stopped") {
      title = fill(TEXT.stage.stoppedTitle, { k: segment.index });
      text = TEXT.stage.stoppedText;
    } else if (finished()) {
      title = TEXT.stage.doneTitle;
      text = outcomeText();
    } else if (segment.kind === "gap") {
      title = fill(TEXT.stage.gapTitle, { k: segment.index });
      const names = { behind: TEXT.names[segment.index - 1], ahead: TEXT.names[segment.index].toLowerCase() };
      if (segment.direction > 0) {
        text = fill(TEXT.stage.gapForward, names);
      } else {
        text = fill(TEXT.stage.gapBackward, names);
      }
    } else if (segment.kind === "tube") {
      title = fill(TEXT.stage.tubeTitle, { k: segment.index });
      text = TEXT.stage.tubeText;
    } else {
      title = TEXT.stage.cupTitle;
      text = TEXT.stage.cupText;
    }
    nodes.stageHeading.textContent = heading;
    nodes.stageTitle.textContent = title;
    nodes.stageText.innerHTML = text;
    if (state.pin) {
      nodes.stageTable.setAttribute("hidden", "");
    } else {
      nodes.stageTable.removeAttribute("hidden");
    }

    // The field and the force only exist in a gap.
    const inGap = state.started && !finished() && segment.kind === "gap";
    if (inGap) {
      const fieldStrength = state.peak / M.GAP;
      const force = fieldStrength * state.particle.charge * M.E_CHARGE;
      let way = TEXT.forwards;
      if (segment.direction < 0) {
        way = TEXT.backwards;
      }
      nodes.pd.innerHTML = Math.round(state.peak / 1000) + " kV";
      nodes.field.innerHTML = scientific(fieldStrength, "V m<sup>−1</sup>") + ", " + way;
      nodes.force.innerHTML = scientific(force, "N") + ", " + way;
      nodes.acceleration.innerHTML = scientific(force / state.particle.mass, "m s<sup>−2</sup>");
    } else {
      nodes.pd.textContent = TEXT.stage.none;
      nodes.field.textContent = TEXT.stage.none;
      nodes.force.textContent = TEXT.stage.none;
      nodes.acceleration.textContent = TEXT.stage.none;
    }
    let place = "tube";
    if (inGap) {
      place = "gap";
    }
    nodes.stageBox.setAttribute("data-dt-place", place);
  }
}

function showNumbers(now) {
  const keV = M.kineticKeV(state.particle, now.v);
  nodes.time.textContent = (state.time * 1e9).toFixed(1) + " ns";
  nodes.speed.innerHTML = scientific(Math.abs(now.v), "m s<sup>−1</sup>");
  nodes.energy.textContent = keV.toFixed(0) + " keV";

  let crossed = 0;
  for (const crossing of run.crossings) {
    if (state.time >= crossing.t1 - 1e-15) {
      crossed += 1;
    }
  }
  if (!state.started) {
    crossed = 0;
  }
  nodes.gaps.textContent = crossed + " of " + M.GAPS;

  // The time the ion spent in the last tube it has left.
  let tubeTime = "";
  for (const item of stages) {
    if (item.kind === "tube" && state.time >= item.t1 - 1e-15) {
      tubeTime = ((item.t1 - item.t0) * 1e9).toFixed(1) + " ns (tube " + item.index + ")";
    }
  }
  if (tubeTime === "") {
    tubeTime = TEXT.notYet;
  }
  nodes.tubeTime.textContent = tubeTime;
  nodes.half.textContent = (1e9 / (2 * state.frequency)).toFixed(1) + " ns";

}

// What happened to the ion, said once it has stopped.
function outcomeText() {
  let text = "";
  {
    const last = run.crossings[run.crossings.length - 1];
    if (run.outcome === "in-step") {
      const each = (state.particle.charge * state.peak) / 1000;
      text = fill(TEXT.outcome.inStep, { each: each.toFixed(0), final: run.finalKeV.toFixed(0) });
    } else if (run.outcome === "drifting") {
      const late = last.late * 1e9;
      let word = TEXT.outcome.late;
      if (late < 0) {
        word = TEXT.outcome.early;
      }
      text = fill(TEXT.outcome.drifting, { late: Math.abs(late).toFixed(1), word: word });
    } else if (run.outcome === "stopped") {
      text = fill(TEXT.outcome.stopped, { k: last.index });
    } else {
      const lost = [];
      for (const crossing of run.crossings) {
        const gain = crossing.after - crossing.before;
        const full = (state.particle.charge * state.peak) / 1000;
        if (gain < full * 0.999) {
          lost.push(crossing.index);
        }
      }
      let where = "gap " + lost[0];
      if (lost.length > 1) {
        where = "gaps " + lost.slice(0, -1).join(", ") + " and " + lost[lost.length - 1];
      }
      text = fill(TEXT.outcome.outOfStep, { where: where, final: run.finalKeV.toFixed(0), full: run.fullKeV.toFixed(0) });
    }
  }
  return text;
}

// ---------- the chart ----------

const chart = root.querySelector("[data-dt-chart]");
const CHART = { width: 760, height: 300, left: 56, right: 14, top: 14, supplyHeight: 64, gapBetween: 26, bottom: 34 };
let chartEnd = 1;

function chartX(time) {
  return CHART.left + ((CHART.width - CHART.left - CHART.right) * time) / chartEnd;
}

function drawChart() {
  chartEnd = run.endTime;
  const supplyTop = CHART.top;
  const supplyBottom = supplyTop + CHART.supplyHeight;
  const supplyMiddle = (supplyTop + supplyBottom) / 2;
  const energyTop = supplyBottom + CHART.gapBetween;
  const energyBottom = CHART.height - CHART.bottom;
  const right = CHART.width - CHART.right;

  let markup = "";

  // Bands: when the ion is in a gap, and which way the field pushed it.
  for (const segment of run.segments) {
    if (segment.kind !== "gap") {
      continue;
    }
    let way = "forward";
    if (segment.direction < 0) {
      way = "back";
    }
    const x0 = chartX(segment.t0);
    const x1 = Math.max(chartX(segment.t1), x0 + 1.2);
    markup += '<rect class="dt-ch-band" data-way="' + way + '" x="' + fix(x0) + '" y="' + supplyTop + '" width="' + fix(x1 - x0) + '" height="' + (energyBottom - supplyTop) + '"/>';
  }

  // Time axis with a tick every 50 ns (or 100 ns on a long run).
  let tick = 50e-9;
  if (chartEnd > 600e-9) {
    tick = 100e-9;
  }
  for (let time = 0; time <= chartEnd + 1e-12; time += tick) {
    const x = chartX(time);
    markup += '<path class="dt-ch-grid" d="M' + fix(x) + " " + energyTop + "L" + fix(x) + " " + energyBottom + '"/>';
    markup += '<text class="dt-ch-text" text-anchor="middle" x="' + fix(x) + '" y="' + (energyBottom + 14) + '">' + Math.round(time * 1e9) + "</text>";
  }
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + right + '" y="' + (CHART.height - 4) + '">' + TEXT.chart.timeAxis + "</text>";

  // The supply: a square wave about its zero line.
  const high = supplyTop + 8;
  const low = supplyBottom - 8;
  let wave = "";
  let time = 0;
  let sign = M.supplySign(0, state.frequency);
  let y = low;
  if (sign > 0) {
    y = high;
  }
  wave += "M" + fix(chartX(0)) + " " + y;
  while (time < chartEnd) {
    const flip = Math.min(M.nextFlip(time, state.frequency), chartEnd);
    wave += "L" + fix(chartX(flip)) + " " + y;
    if (flip < chartEnd) {
      sign = -sign;
      y = low;
      if (sign > 0) {
        y = high;
      }
      wave += "L" + fix(chartX(flip)) + " " + y;
    }
    time = flip;
  }
  markup += '<path class="dt-ch-grid" d="M' + CHART.left + " " + supplyMiddle + "L" + right + " " + supplyMiddle + '"/>';
  markup += '<path class="dt-ch-supply" d="' + wave + '"/>';
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + (CHART.left - 6) + '" y="' + (high + 4) + '">+V</text>';
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + (CHART.left - 6) + '" y="' + (supplyMiddle + 4) + '">0</text>';
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + (CHART.left - 6) + '" y="' + (low + 4) + '">−V</text>';

  // Kinetic energy against time.
  let most = run.fullKeV;
  for (const crossing of run.crossings) {
    most = Math.max(most, crossing.after);
  }
  function energyY(keV) {
    return energyBottom - ((energyBottom - energyTop - 6) * keV) / most;
  }
  let curve = "";
  for (const segment of run.segments) {
    const pieces = 8;
    for (let index = 0; index <= pieces; index++) {
      const elapsed = ((segment.t1 - segment.t0) * index) / pieces;
      const speed = segment.v0 + segment.a * elapsed;
      const point = fix(chartX(segment.t0 + elapsed)) + " " + fix(energyY(M.kineticKeV(state.particle, speed)));
      if (curve === "") {
        curve += "M" + point;
      } else {
        curve += "L" + point;
      }
    }
  }
  markup += '<path class="dt-ch-axis" d="M' + CHART.left + " " + energyTop + "L" + CHART.left + " " + energyBottom + "L" + right + " " + energyBottom + '"/>';
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + (CHART.left - 6) + '" y="' + (energyBottom + 4) + '">0</text>';
  markup += '<text class="dt-ch-text" text-anchor="end" x="' + (CHART.left - 6) + '" y="' + fix(energyY(most) + 4) + '">' + Math.round(most) + "</text>";
  markup += '<text class="dt-ch-text" x="' + (CHART.left + 6) + '" y="' + (energyTop + 10) + '">' + TEXT.chart.energyAxis + "</text>";
  markup += '<path class="dt-ch-energy" d="' + curve + '"/>';
  markup += '<path class="dt-ch-cursor" data-dt-cursor d=""/>';
  chart.innerHTML = markup;
}

function drawCursor() {
  const cursor = chart.querySelector("[data-dt-cursor]");
  const x = chartX(Math.min(state.time, chartEnd));
  cursor.setAttribute("d", "M" + fix(x) + " " + CHART.top + "L" + fix(x) + " " + (CHART.height - CHART.bottom));
}

// ---------- everything, once per frame ----------

function drawAll() {
  const now = M.stateAt(run, state.time);
  let sign = "minus";
  if (M.supplySign(state.time, state.frequency) > 0) {
    sign = "plus";
  }
  if (root.getAttribute("data-dt-sign") !== sign) {
    root.setAttribute("data-dt-sign", sign);
  }
  drawFields();
  drawIon(now);
  showStage(now);
  showNumbers(now);
  drawCursor();
}

// ---------- controls ----------

function setPlaying(value) {
  state.playing = value;
  if (value) {
    nodes.play.textContent = TEXT.controls.pause;
  } else {
    nodes.play.textContent = TEXT.controls.play;
  }
  nodes.play.setAttribute("aria-pressed", String(value));
  if (value) {
    wake();
  }
}

function restart() {
  state.time = 0;
  state.started = false;
  state.seekTo = null;
  shownStage = "";
  drawnDirections = "";
  drawAll();
  wake();
}

// New settings mean a new journey.
function rerun() {
  run = M.simulate(state);
  stages = stagesOf(run);
  setPlaying(false);
  drawChart();
  restart();
}

function clearPin() {
  if (state.pin) {
    choosePin(state.pin);
  }
}

function play() {
  clearPin();
  if (finished()) {
    restart();
  }
  state.started = true;
  state.seekTo = null;
  setPlaying(true);
}

// Move the ion to the middle of the next gap or tube, so the picture shows
// what is acting on it there.
function nextStage() {
  clearPin();
  if (finished()) {
    restart();
  }
  setPlaying(false);
  state.started = true;
  // Pressing twice quickly moves on from where the ion is heading.
  let from = state.time;
  if (state.seekTo !== null) {
    from = state.seekTo;
  }
  let target = run.endTime;
  for (const item of stages) {
    const middle = (item.t0 + item.t1) / 2;
    if (middle > from + 1e-13) {
      target = middle;
      break;
    }
  }
  state.seekTo = target;
  wake();
}

nodes.play.addEventListener("click", () => {
  if (state.playing) {
    setPlaying(false);
  } else {
    play();
  }
});
root.querySelector('[data-dt-action="step"]').addEventListener("click", nextStage);
root.querySelector('[data-dt-action="restart"]').addEventListener("click", () => {
  setPlaying(false);
  restart();
});

for (const button of root.querySelectorAll("[data-dt-particle]")) {
  button.addEventListener("click", () => {
    const id = button.getAttribute("data-dt-particle");
    state.particle = M.PARTICLES.find((particle) => particle.id === id);
    for (const other of root.querySelectorAll("[data-dt-particle]")) {
      other.setAttribute("aria-pressed", String(other === button));
    }
    rerun();
  });
}

const peakSlider = root.querySelector('[data-dt-control="peak"]');
const frequencySlider = root.querySelector('[data-dt-control="frequency"]');

const speedSlider = root.querySelector('[data-dt-control="speed"]');
speedSlider.addEventListener("input", () => {
  state.speed = Number(speedSlider.value);
  showSettings();
});

function showSettings() {
  nodes.speedOut.textContent = state.speed.toFixed(1) + "×";
  nodes.peakOut.textContent = Math.round(state.peak / 1000) + " kV";
  nodes.frequencyOut.textContent = (state.frequency / 1e6).toFixed(1) + " MHz";
}

peakSlider.addEventListener("input", () => {
  state.peak = Number(peakSlider.value) * 1000;
  showSettings();
  rerun();
});
frequencySlider.addEventListener("input", () => {
  state.frequency = Number(frequencySlider.value) * 1e6;
  showSettings();
  rerun();
});

function setView(view) {
  state.view = view;
  root.setAttribute("data-dt-view", view);
  for (const button of root.querySelectorAll("[data-dt-view-chip]")) {
    button.setAttribute("aria-pressed", String(button.getAttribute("data-dt-view-chip") === view));
  }
  wake();
}

for (const button of root.querySelectorAll("[data-dt-view-chip]")) {
  button.addEventListener("click", () => setView(button.getAttribute("data-dt-view-chip")));
}

for (const button of root.querySelectorAll("[data-dt-layer]")) {
  button.addEventListener("click", () => {
    const id = button.getAttribute("data-dt-layer");
    state.layers[id] = !state.layers[id];
    button.setAttribute("aria-pressed", String(state.layers[id]));
    let charge = "off";
    if (state.layers.charge) {
      charge = "on";
    }
    root.setAttribute("data-dt-charge", charge);
    drawAll();
  });
}

const followButton = root.querySelector('[data-dt-action="follow"]');
followButton.addEventListener("click", () => {
  state.follow = !state.follow;
  followButton.setAttribute("aria-pressed", String(state.follow));
  wake();
});

for (const button of root.querySelectorAll("[data-dt-answer]")) {
  button.addEventListener("click", () => {
    const answer = root.querySelector("#" + button.getAttribute("data-dt-answer"));
    const open = answer.hasAttribute("hidden");
    if (open) {
      answer.removeAttribute("hidden");
      button.textContent = TEXT.hide;
    } else {
      answer.setAttribute("hidden", "");
      button.textContent = TEXT.show;
    }
    button.setAttribute("aria-expanded", String(open));
  });
}

stage.addEventListener("keydown", (event) => {
  if (event.key === " ") {
    event.preventDefault();
    if (state.playing) {
      setPlaying(false);
    } else {
      play();
    }
  } else if (event.key === "ArrowRight") {
    event.preventDefault();
    nextStage();
  } else if (event.key === "Home") {
    event.preventDefault();
    setPlaying(false);
    restart();
  }
});

// ---------- the frame loop ----------
// It runs only while something is moving and the figure is on screen.

let frame = 0;
let lastFrame = 0;
let onScreen = true;

// 1 when the machine should be pulled apart, 0 when it should be together.
function apartGoal() {
  if (state.view === "apart") {
    return 1;
  }
  return 0;
}

function busy() {
  const apartTarget = apartGoal();
  return state.playing || state.seekTo !== null || Math.abs(state.apart - apartTarget) > 0.0005 || !camera.settled;
}

// Finish every move at once. Used when the figure is off screen or the
// reader has asked for less motion: the numbers must still be right.
function settleNow() {
  if (state.seekTo !== null) {
    state.time = state.seekTo;
    state.seekTo = null;
  }
  state.apart = apartGoal();
  placeParts();
  drawPins();
  moveCamera(0);
  drawAll();
}

function wake() {
  if (still.matches) {
    settleNow();
    if (!state.playing) {
      return;
    }
  }
  if (!onScreen) {
    settleNow();
    return;
  }
  if (frame === 0) {
    lastFrame = 0;
    frame = requestAnimationFrame(tick);
  }
}

function tick(now) {
  frame = 0;
  let dt = 0;
  if (lastFrame !== 0) {
    dt = Math.min(0.05, (now - lastFrame) / 1000);
  }
  lastFrame = now;

  if (state.playing) {
    state.time = Math.min(run.endTime, state.time + dt * RATE * state.speed);
    if (finished()) {
      setPlaying(false);
    }
  } else if (state.seekTo !== null) {
    state.time = Math.min(state.seekTo, state.time + dt * RATE * SEEK_SPEED);
    if (state.time >= state.seekTo - 1e-15) {
      state.time = state.seekTo;
      state.seekTo = null;
    }
  }

  const apartTarget = apartGoal();
  if (state.apart !== apartTarget) {
    const stepSize = dt / 1.1;
    if (state.apart < apartTarget) {
      state.apart = Math.min(apartTarget, state.apart + stepSize);
    } else {
      state.apart = Math.max(apartTarget, state.apart - stepSize);
    }
    placeParts();
    drawPins();
  }

  moveCamera(dt);
  drawAll();
  if (busy() && onScreen) {
    frame = requestAnimationFrame(tick);
  }
}

if ("IntersectionObserver" in window) {
  const watcher = new IntersectionObserver((entries) => {
    onScreen = entries[0].isIntersecting;
    if (onScreen && busy()) {
      wake();
    }
  });
  watcher.observe(stage);
}

// ---------- start ----------

buildBeamLayer();
root.setAttribute("data-dt-charge", "on");
showSettings();
drawChart();
setView("inside");
placeParts();
drawPins();
moveCamera(0);
drawAll();
