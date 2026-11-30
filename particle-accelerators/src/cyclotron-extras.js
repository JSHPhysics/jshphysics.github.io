// The cyclotron's + and - badges, its colour key and its side view.
// This file reads the cyclotron script's state through window.cyclotronPage,
// which that script sets up just before it starts.
function startCyclotronExtras() {
const page = window.cyclotronPage;
if (!page) {
  return;
}
const M = page.M;
const P = page.P;
const MEDIAN = page.MEDIAN;
const LID_TOP = page.LID_TOP;
const iso = page.iso;
const stage = page.stage;
const svg = page.svg;
const lift = page.lift;
const settings = page.settings;
const arrowPath = page.arrowPath;
const fixed = page.fixed;
const clamp = page.clamp;

// ---------- plus and minus on the dees, and the side view ----------
// Added with the drift-tube accelerator. Two things:
//   1. a + or - badge on each dee, in the same red or blue as its tint
//   2. a "Side view": the machine seen edge-on, looking along the gap, so the
//      two poles of the magnet and the field between them can be seen.

const SVG_SPACE = "http://www.w3.org/2000/svg";
let sideOn = false;

// --- 1. badges on the dees ---

const signBadges = {};
for (const side of ["left", "right"]) {
  const badge = document.createElementNS(SVG_SPACE, "g");
  badge.setAttribute("class", "cy-sign");
  badge.innerHTML = '<circle r="6.5"/><path d="M-3.4 0L3.4 0"/><path class="cy-sign-upright" d="M0 -3.4L0 3.4"/>';
  svg.appendChild(badge);
  signBadges[side] = badge;
}

// Put a badge on a dee and set its sign. z is the height it sits at.
function placeBadge(badge, x, y, z, sign, opacity) {
  const here = iso([x, y, z], P);
  badge.setAttribute("transform", "translate(" + fixed(here[0]) + " " + fixed(here[1]) + ")");
  badge.dataset.sign = sign;
  badge.setAttribute("opacity", opacity.toFixed(2));
}

// --- the colour key inside the card ---

const plate = stage.parentElement;
const colourKey = document.createElement("p");
colourKey.className = "acc-key";
colourKey.innerHTML = '<span><i data-key="plus">+</i>red is positive</span><span><i data-key="minus">−</i>blue is negative</span><span><i data-key="ion">+</i>the ion</span>';
plate.appendChild(colourKey);

// --- 2. the side view ---

// The drawing is 760 by 600, like the main one. Everything is placed from
// the size of the dees, so it follows the model.
const SIDE = {
  centreX: 380,
  beamY: 300, // the level the ions travel at
  scale: 250 / M.DEE_INNER, // screen units for each drawing unit
  half: 17, // half the height of a dee
  wall: 3, // thickness of the dee's metal
};
SIDE.deeOuter = SIDE.centreX + (M.DEE_INNER + 4) * SIDE.scale - SIDE.centreX; // half-width of the pair of dees
SIDE.gapHalf = (M.GAP / 2) * SIDE.scale;
SIDE.poleHalf = SIDE.deeOuter + 6;
SIDE.poleFace = 48; // distance from the beam level to each pole face
SIDE.poleDepth = 92;

function sideMarkup() {
  const cx = SIDE.centreX;
  const y0 = SIDE.beamY;
  const out = [];

  // The yoke: an iron frame that carries the field round from one pole to the other.
  const yokeOuter = SIDE.poleHalf + 74;
  const yokeTop = y0 - SIDE.poleFace - SIDE.poleDepth - 34;
  const yokeBottom = y0 + SIDE.poleFace + SIDE.poleDepth + 34;
  out.push('<path class="cs-iron" fill-rule="evenodd" d="M' + (cx - yokeOuter) + " " + yokeTop + "H" + (cx + yokeOuter) + "V" + yokeBottom + "H" + (cx - yokeOuter) + "Z" +
    "M" + (cx - yokeOuter + 34) + " " + (yokeTop + 34) + "V" + (yokeBottom - 34) + "H" + (cx + yokeOuter - 34) + "V" + (yokeTop + 34) + 'Z"/>');

  // The two poles, and the coils wound round them.
  const northTop = y0 - SIDE.poleFace - SIDE.poleDepth;
  const southTop = y0 + SIDE.poleFace;
  out.push('<rect class="cs-iron" x="' + (cx - SIDE.poleHalf) + '" y="' + northTop + '" width="' + SIDE.poleHalf * 2 + '" height="' + SIDE.poleDepth + '"/>');
  out.push('<rect class="cs-iron" x="' + (cx - SIDE.poleHalf) + '" y="' + southTop + '" width="' + SIDE.poleHalf * 2 + '" height="' + SIDE.poleDepth + '"/>');
  for (const coilY of [northTop + 12, southTop + SIDE.poleDepth - 12 - 46]) {
    for (const coilX of [cx - SIDE.poleHalf - 30, cx + SIDE.poleHalf + 4]) {
      out.push('<rect class="cs-coil" x="' + coilX + '" y="' + coilY + '" width="26" height="46" rx="3"/>');
      // The turns of wire.
      let turns = "";
      for (let line = 1; line <= 4; line += 1) {
        const y = coilY + (46 * line) / 5;
        turns += "M" + (coilX + 3) + " " + y.toFixed(1) + "H" + (coilX + 23);
      }
      out.push('<path class="cs-thin" d="' + turns + '"/>');
    }
  }

  // The vacuum chamber round the dees.
  out.push('<rect class="cs-chamber" x="' + (cx - SIDE.poleHalf + 2) + '" y="' + (y0 - SIDE.half - 9) + '" width="' + (SIDE.poleHalf * 2 - 4) + '" height="' + (SIDE.half * 2 + 18) + '" rx="4"/>');

  // The magnetic field: straight down from the north pole to the south pole.
  let field = "";
  const lines = 9;
  for (let index = 0; index < lines; index += 1) {
    const x = cx - SIDE.poleHalf + 22 + ((SIDE.poleHalf * 2 - 44) * index) / (lines - 1);
    field += arrowPath([x, y0 - SIDE.poleFace + 2], [x, y0 + SIDE.poleFace - 2]);
  }
  out.push('<path class="cs-field" d="' + field + '"/>');

  // The two dees: hollow boxes, open where they face each other across the gap.
  for (const side of ["left", "right"]) {
    let outerX = cx - SIDE.deeOuter;
    let mouthX = cx - SIDE.gapHalf;
    if (side === "right") {
      outerX = cx + SIDE.deeOuter;
      mouthX = cx + SIDE.gapHalf;
    }
    const top = y0 - SIDE.half;
    const bottom = y0 + SIDE.half;
    out.push('<path class="cy-tint cs-tint" opacity="0.3" data-side-tint="' + side + '" d="M' + mouthX + " " + top + "H" + outerX + "V" + bottom + "H" + mouthX + 'Z"/>');
    // Lid, outer wall and floor, drawn as one thick line.
    out.push('<path class="cs-dee" d="M' + mouthX + " " + top + "H" + outerX + "V" + bottom + "H" + mouthX + '"/>');
    const badgeX = (outerX + mouthX) / 2;
    out.push('<g class="cy-sign" data-side-sign="' + side + '" transform="translate(' + badgeX.toFixed(1) + " " + (top - 1) + ')"><circle r="8"/><path d="M-4.2 0L4.2 0"/><path class="cy-sign-upright" d="M0 -4.2L0 4.2"/></g>');
  }

  // Live parts: the field in the gap, the force on the ion, and the ion.
  out.push('<path class="cy-gap-field" data-side-part="gap-field"/>');
  out.push('<path class="cy-arrow cy-force" data-side-part="force"/>');
  out.push('<g class="cy-ion" data-side-part="ion"><circle r="6"/><path d="M-3 0L3 0M0 -3L0 3"/></g>');

  // Words.
  out.push('<text class="cs-pole" x="' + cx + '" y="' + (y0 - SIDE.poleFace - 22) + '">N</text>');
  out.push('<text class="cs-pole" x="' + cx + '" y="' + (y0 + SIDE.poleFace + 46) + '">S</text>');
  out.push('<text class="cs-label" x="' + cx + '" y="' + (northTop + 22) + '">north pole of the electromagnet</text>');
  out.push('<text class="cs-label" x="' + cx + '" y="' + (southTop + SIDE.poleDepth - 14) + '">south pole of the electromagnet</text>');
  out.push('<text class="cs-label" x="' + cx + '" y="' + (yokeBottom + 24) + '">Side view, looking along the gap. The magnetic field points down, from N to S, through both dees.</text>');
  out.push('<text class="cs-label" x="' + cx + '" y="' + (yokeBottom + 42) + '">The ion\'s circle is edge-on from here, so it is seen moving from side to side.</text>');
  out.push('<text class="cs-label cs-left" x="' + (cx - SIDE.deeOuter + 9) + '" y="' + (y0 + SIDE.half - 7) + '">left dee</text>');
  out.push('<text class="cs-label cs-right" x="' + (cx + SIDE.deeOuter - 9) + '" y="' + (y0 + SIDE.half - 7) + '">right dee</text>');
  return out.join("");
}

const sideSvg = document.createElementNS(SVG_SPACE, "svg");
sideSvg.setAttribute("class", "iso-svg cy-side");
sideSvg.setAttribute("viewBox", "0 0 760 600");
sideSvg.setAttribute("role", "img");
sideSvg.setAttribute("aria-label", "The cyclotron seen from the side. The north pole of the magnet is above the dees and the south pole is below. Field lines run straight down from north to south through the two hollow dees, which lie side by side with the gap between them.");
sideSvg.innerHTML = sideMarkup();
stage.appendChild(sideSvg);

const sideParts = {
  gapField: sideSvg.querySelector('[data-side-part="gap-field"]'),
  force: sideSvg.querySelector('[data-side-part="force"]'),
  ion: sideSvg.querySelector('[data-side-part="ion"]'),
  tintLeft: sideSvg.querySelector('[data-side-tint="left"]'),
  tintRight: sideSvg.querySelector('[data-side-tint="right"]'),
  signLeft: sideSvg.querySelector('[data-side-sign="left"]'),
  signRight: sideSvg.querySelector('[data-side-sign="right"]'),
};

// The button that turns the side view on, next to the other views.
const sideButton = document.createElement("button");
sideButton.type = "button";
sideButton.className = "chip";
sideButton.textContent = "Side view";
sideButton.setAttribute("aria-pressed", "false");
const firstViewButton = document.querySelector("[data-view]");
firstViewButton.parentElement.appendChild(sideButton);

function setSide(next) {
  sideOn = next;
  if (sideOn) {
    stage.dataset.side = "on";
  } else {
    delete stage.dataset.side;
  }
  sideButton.setAttribute("aria-pressed", String(sideOn));
  for (const button of document.querySelectorAll("[data-view]")) {
    let pressed = button.dataset.view === page.state().view;
    if (sideOn) {
      pressed = false;
    }
    button.setAttribute("aria-pressed", String(pressed));
  }
  page.redraw();
}

sideButton.addEventListener("click", () => {
  setSide(!sideOn);
});

// Choosing one of the other views leaves the side view.
for (const button of document.querySelectorAll("[data-view]")) {
  button.addEventListener("click", () => {
    setSide(false);
  });
}

// Called by the cyclotron script once a frame. now is where the ion is (or null).
function drawExtras(now) {
  const current = page.state();
  const run = current.run;
  const legIndex = current.legIndex;
  const legTime = current.legTime;
  const finished = current.finished;
  const showArrows = current.showArrows;
  // Which dee is positive, and how strongly, exactly as drawPolarity works it out.
  let share = 1;
  const leg = run.legs[Math.min(legIndex, run.legs.length - 1)];
  if (leg) {
    share = M.leftDeeVoltageShare(leg, legTime, settings.tunePercent / 100);
  }
  let leftSign = "minus";
  let rightSign = "plus";
  if (share >= 0) {
    leftSign = "plus";
    rightSign = "minus";
  }
  const strength = Math.abs(share);

  // Badges on the main drawing. They sit on the lids when the lids are on,
  // and fade away when the magnet's top pole covers the dees.
  const height = MEDIAN + (LID_TOP - MEDIAN) * (1 - lift.lids);
  const badgeOpacity = clamp(lift.top * 1.5, 0, 1);
  const reach = M.DEE_INNER * 0.6;
  placeBadge(signBadges.left, -reach, M.DEE_INNER * 0.42, height, leftSign, badgeOpacity);
  placeBadge(signBadges.right, reach, M.DEE_INNER * 0.42, height, rightSign, badgeOpacity);

  if (!sideOn) {
    return;
  }

  // The side view.
  const tintOpacity = (0.08 + 0.42 * strength).toFixed(2);
  sideParts.tintLeft.dataset.sign = leftSign;
  sideParts.tintRight.dataset.sign = rightSign;
  sideParts.tintLeft.setAttribute("opacity", tintOpacity);
  sideParts.tintRight.setAttribute("opacity", tintOpacity);
  sideParts.signLeft.dataset.sign = leftSign;
  sideParts.signRight.dataset.sign = rightSign;

  // Electric field in the gap: from the positive dee to the negative one.
  let direction = 1;
  if (share < 0) {
    direction = -1;
  }
  let fieldD = "";
  if (showArrows) {
    const reachX = Math.max(SIDE.gapHalf - 1.5, 5);
    for (const offset of [-9, 9]) {
      const y = SIDE.beamY + offset;
      fieldD += arrowPath([SIDE.centreX - direction * reachX, y], [SIDE.centreX + direction * reachX, y]);
    }
  }
  sideParts.gapField.setAttribute("d", fieldD);
  sideParts.gapField.setAttribute("opacity", (0.15 + 0.85 * strength).toFixed(2));

  // The ion, and the electric force on it while it is in the gap.
  let forceD = "";
  if (now) {
    const ionX = SIDE.centreX + now.x * SIDE.scale;
    sideParts.ion.setAttribute("transform", "translate(" + fixed(ionX) + " " + SIDE.beamY + ")");
    sideParts.ion.setAttribute("opacity", "1");
    if (showArrows && !finished && now.where === "gap") {
      const length = 44 * strength * clamp(settings.kilovolts / 40, 0.4, 2);
      forceD = arrowPath([ionX, SIDE.beamY], [ionX + direction * length, SIDE.beamY]);
    }
  } else {
    sideParts.ion.setAttribute("opacity", "0");
  }
  sideParts.force.setAttribute("d", forceD);
}

page.onDraw(drawExtras);
}

// The cyclotron script runs after this file is read, so wait for the page to finish loading.
if (window.cyclotronPage) {
  startCyclotronExtras();
} else {
  window.addEventListener("load", startCyclotronExtras);
}
