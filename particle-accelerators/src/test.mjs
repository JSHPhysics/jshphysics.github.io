// Checks on the model. Run with: node test.mjs
import * as M from "./model.mjs";

function near(a, b, tolerance) {
  return Math.abs(a - b) <= tolerance;
}

const results = [];
function check(name, pass, detail) {
  results.push(pass);
  let mark = "ok  ";
  if (!pass) {
    mark = "FAIL";
  }
  console.log(mark, name, detail);
}

const lengths = M.designLengths();
console.log("tube lengths (m):", lengths.map((length) => length.toFixed(4)).join(", "));
console.log("design speeds (m/s):", [1, 2, 3, 4, 5, 6].map((k) => M.designSpeed(k).toExponential(3)).join(", "));

const design = M.simulate(M.DESIGN);
check("design run is in step", design.outcome === "in-step", design.outcome);
check("design run ends with 600 keV", near(design.finalKeV, 600, 0.01), design.finalKeV.toFixed(3));
for (const crossing of design.crossings) {
  const expected = (crossing.index - 1) * 50e-9;
  check("gap " + crossing.index + " is reached on the half period", near(crossing.t0, expected, 1e-13), (crossing.t0 * 1e9).toFixed(3) + " ns");
  check("gap " + crossing.index + " adds 100 keV", near(crossing.after - crossing.before, 100, 0.001), (crossing.after - crossing.before).toFixed(3));
}
const tubeTimes = design.segments.filter((segment) => segment.kind === "tube").map((segment) => (segment.t1 - segment.t0) * 1e9);
console.log("time inside each tube (ns):", tubeTimes.map((value) => value.toFixed(2)).join(", "));
console.log("time in each gap (ns):", design.crossings.map((c) => ((c.t1 - c.t0) * 1e9).toFixed(2)).join(", "));

// v after one gap from W = QV
check("speed after gap 1", near(M.designSpeed(1), Math.sqrt((2 * 1.602e-19 * 1e5) / 1.673e-27), 1), M.designSpeed(1).toFixed(0));

for (const [name, settings] of [
  ["alpha 200 kV 10 MHz", { particle: M.PARTICLES[2], peak: 200e3, frequency: 10e6 }],
  ["deuteron 200 kV 10 MHz", { particle: M.PARTICLES[1], peak: 200e3, frequency: 10e6 }],
  ["proton 100 kV 9 MHz", { particle: M.PARTICLES[0], peak: 100e3, frequency: 9e6 }],
  ["proton 100 kV 11 MHz", { particle: M.PARTICLES[0], peak: 100e3, frequency: 11e6 }],
  ["proton 60 kV 10 MHz", { particle: M.PARTICLES[0], peak: 60e3, frequency: 10e6 }],
  ["proton 150 kV 10 MHz", { particle: M.PARTICLES[0], peak: 150e3, frequency: 10e6 }],
  ["alpha 100 kV 10 MHz", { particle: M.PARTICLES[2], peak: 100e3, frequency: 10e6 }],
  ["alpha 100 kV 7.1 MHz", { particle: M.PARTICLES[2], peak: 100e3, frequency: 7.1e6 }],
  ["proton 200 kV 14.15 MHz", { particle: M.PARTICLES[0], peak: 200e3, frequency: 14.15e6 }],
  ["proton 50 kV 7.05 MHz", { particle: M.PARTICLES[0], peak: 50e3, frequency: 7.05e6 }],
]) {
  const run = M.simulate(settings);
  console.log(name.padEnd(26), run.outcome.padEnd(12), run.finalKeV.toFixed(1).padStart(8), "of", run.fullKeV, "keV |", run.crossings.map((c) => (c.after - c.before).toFixed(0)).join(" "), "| end", (run.endTime * 1e9).toFixed(1), "ns");
}

// Energy is conserved segment by segment: gain = Q E dx.
let conserved = true;
const odd = M.simulate({ particle: M.PARTICLES[0], peak: 100e3, frequency: 11.3e6 });
for (const segment of odd.segments) {
  const work = (segment.a * M.PARTICLES[0].mass * (segment.x1 - segment.x0)) / M.E_CHARGE / 1000;
  const gain = M.kineticKeV(M.PARTICLES[0], segment.v1) - M.kineticKeV(M.PARTICLES[0], segment.v0);
  if (!near(work, gain, 1e-6)) {
    conserved = false;
  }
}
check("work done equals the change in kinetic energy in every segment", conserved, "");

if (results.includes(false)) {
  process.exit(1);
}
console.log("all checks passed");
