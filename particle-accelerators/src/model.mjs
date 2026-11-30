// The physics of the drift-tube accelerator (linac).
// Everything is in SI units. Speeds are calculated without relativity.
//
// The machine is a line of electrodes:
//   electrode 0      the ion source
//   electrodes 1-5   the drift tubes
//   electrode 6      the collector cup, which holds the target
// Even electrodes are wired to one terminal of the supply and odd electrodes to
// the other, so there is a p.d. across every gap. Gap k is the space between
// electrode k-1 and electrode k.

export const E_CHARGE = 1.602e-19; // C

export const PARTICLES = [
  { id: "proton", name: "Proton", charge: 1, mass: 1.673e-27 },
  { id: "deuteron", name: "Deuteron", charge: 1, mass: 3.344e-27 },
  { id: "alpha", name: "Alpha particle", charge: 2, mass: 6.645e-27 },
];

// What the tubes were cut for.
export const DESIGN = {
  particle: PARTICLES[0],
  peak: 100e3, // V
  frequency: 10e6, // Hz
};

export const GAP = 0.04; // m, the width of every gap
export const GAPS = 6;
export const TUBES = 5;
export const SOURCE_LENGTH = 0.09; // m
export const CUP_LENGTH = 0.15; // m
export const TARGET_DEPTH = 0.1; // m, how far inside the cup the target sits

export function speedFor(particle, energyJoules) {
  return Math.sqrt((2 * energyJoules) / particle.mass);
}

// The speed of the design particle after k gaps.
export function designSpeed(k) {
  const energy = k * DESIGN.particle.charge * E_CHARGE * DESIGN.peak;
  return speedFor(DESIGN.particle, energy);
}

// The time the design particle takes to cross gap k (uniform acceleration).
export function designGapTime(k) {
  return (2 * GAP) / (designSpeed(k - 1) + designSpeed(k));
}

// The length of each drift tube, chosen so that the design particle reaches
// the start of every gap exactly half a period after the gap before.
export function designLengths() {
  const half = 1 / (2 * DESIGN.frequency);
  const lengths = [];
  for (let k = 1; k <= TUBES; k++) {
    const timeInside = half - designGapTime(k);
    lengths.push(designSpeed(k) * timeInside);
  }
  return lengths;
}

// Where everything is along the beam line. x = 0 is the start of gap 1.
export function layout() {
  const lengths = designLengths();
  const gaps = [];
  const tubes = [];
  let x = 0;
  for (let k = 1; k <= GAPS; k++) {
    gaps.push({ index: k, x0: x, x1: x + GAP });
    x += GAP;
    if (k <= TUBES) {
      tubes.push({ index: k, x0: x, x1: x + lengths[k - 1] });
      x += lengths[k - 1];
    }
  }
  return {
    source: { index: 0, x0: -SOURCE_LENGTH, x1: 0 },
    gaps: gaps,
    tubes: tubes,
    cup: { index: GAPS, x0: x, x1: x + CUP_LENGTH },
    target: x + TARGET_DEPTH,
  };
}

// The supply is a square wave. sign is +1 when the even electrodes (the
// source, tubes 2 and 4, the cup) are positive and the odd ones negative.
// It starts positive a quarter of a period before t = 0, so the ion leaves
// the source into a field that pushes it forwards.
export function supplySign(time, frequency) {
  const half = 1 / (2 * frequency);
  const count = Math.floor((time + half / 2) / half);
  if (count % 2 === 0) {
    return 1;
  }
  return -1;
}

// The time of the first reversal after `time`.
export function nextFlip(time, frequency) {
  const half = 1 / (2 * frequency);
  const count = Math.floor((time + half / 2) / half);
  let flip = (count + 1) * half - half / 2;
  if (flip <= time + 1e-18) {
    flip += half;
  }
  return flip;
}

// +1 if the field in gap k pushes a positive ion forwards at this time.
export function gapDirection(k, time, frequency) {
  const sign = supplySign(time, frequency);
  if (k % 2 === 1) {
    return sign;
  }
  return -sign;
}

export function kineticKeV(particle, speed) {
  return (0.5 * particle.mass * speed * speed) / E_CHARGE / 1000;
}

// Follow one ion from the source to the target.
//   settings: { particle, peak (V), frequency (Hz) }
// Returns { segments, crossings, outcome, finalKeV, endTime }.
//   segments: pieces of the journey, each with constant acceleration
//     { kind: "gap" | "tube" | "cup", index, t0, t1, x0, x1, v0, v1, a, direction }
//   crossings: one entry per gap reached { index, t0, t1, before, after } (keV)
//   outcome: "in-step", "drifting", "out-of-step" or "stopped"
export function simulate(settings) {
  const particle = settings.particle;
  const charge = particle.charge * E_CHARGE;
  const field = settings.peak / GAP;
  const push = (charge * field) / particle.mass; // size of the acceleration in a gap
  const map = layout();

  const segments = [];
  const crossings = [];
  let time = 0;
  let speed = 0;
  let stopped = false;

  for (let k = 1; k <= GAPS && !stopped; k++) {
    const gap = map.gaps[k - 1];
    let x = gap.x0;
    const before = kineticKeV(particle, speed);
    const startTime = time;

    // Cross the gap. The field may reverse part of the way across.
    while (x < gap.x1 - 1e-12) {
      const direction = gapDirection(k, time, settings.frequency);
      const a = push * direction;
      const flip = nextFlip(time, settings.frequency);
      const distance = gap.x1 - x;

      // Time to reach the far side, if the ion gets there.
      let timeToEnd = Infinity;
      const underRoot = speed * speed + 2 * a * distance;
      if (underRoot >= 0) {
        timeToEnd = (-speed + Math.sqrt(underRoot)) / a;
      }
      // Time until a slowing ion comes to rest.
      let timeToRest = Infinity;
      if (a < 0) {
        timeToRest = speed / -a;
      }
      const timeToFlip = flip - time;

      let step = Math.min(timeToEnd, timeToFlip);
      let rests = false;
      if (timeToRest <= step) {
        step = timeToRest;
        rests = true;
      }

      const x1 = x + speed * step + 0.5 * a * step * step;
      const v1 = speed + a * step;
      segments.push({ kind: "gap", index: k, t0: time, t1: time + step, x0: x, x1: x1, v0: speed, v1: v1, a: a, direction: direction });
      time += step;
      x = x1;
      speed = v1;

      if (rests) {
        // The field has brought the ion to rest and will push it back.
        stopped = true;
        speed = 0;
        break;
      }
      if (step === timeToEnd) {
        x = gap.x1;
      }
    }

    // How late the ion reached this gap, measured against the supply's own
    // half periods. The design particle is never late.
    const late = startTime - (k - 1) / (2 * settings.frequency);
    crossings.push({ index: k, t0: startTime, t1: time, before: before, after: kineticKeV(particle, speed), late: late });
    if (stopped) {
      break;
    }

    // Drift through the next electrode at a steady speed.
    if (k <= TUBES) {
      const tube = map.tubes[k - 1];
      const duration = (tube.x1 - tube.x0) / speed;
      segments.push({ kind: "tube", index: k, t0: time, t1: time + duration, x0: tube.x0, x1: tube.x1, v0: speed, v1: speed, a: 0, direction: 0 });
      time += duration;
    } else {
      const duration = (map.target - map.cup.x0) / speed;
      segments.push({ kind: "cup", index: k, t0: time, t1: time + duration, x0: map.cup.x0, x1: map.target, v0: speed, v1: speed, a: 0, direction: 0 });
      time += duration;
    }
  }

  const finalKeV = kineticKeV(particle, speed);
  const fullKeV = (GAPS * particle.charge * settings.peak) / 1000;
  // "in-step": full energy, and never more than a twentieth of a half period early or late.
  // "drifting": full energy, but arriving earlier or later at each gap.
  let worst = 0;
  for (const crossing of crossings) {
    worst = Math.max(worst, Math.abs(crossing.late) * 2 * settings.frequency);
  }
  let outcome = "out-of-step";
  if (stopped) {
    outcome = "stopped";
  } else if (Math.abs(finalKeV - fullKeV) < fullKeV * 0.001) {
    outcome = "drifting";
    if (worst < 0.05) {
      outcome = "in-step";
    }
  }
  return { segments: segments, crossings: crossings, outcome: outcome, finalKeV: finalKeV, fullKeV: fullKeV, endTime: time };
}

// Where the ion is at a given time: { segment, index, x, v, a }.
export function stateAt(run, time) {
  const segments = run.segments;
  let index = segments.length - 1;
  for (let i = 0; i < segments.length; i++) {
    if (time < segments[i].t1) {
      index = i;
      break;
    }
  }
  const segment = segments[index];
  const elapsed = Math.min(Math.max(time - segment.t0, 0), segment.t1 - segment.t0);
  const x = segment.x0 + segment.v0 * elapsed + 0.5 * segment.a * elapsed * elapsed;
  const v = segment.v0 + segment.a * elapsed;
  return { segment: segment, index: index, x: x, v: v, a: segment.a };
}
