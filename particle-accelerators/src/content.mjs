// Every word of the drift-tube accelerator section. Maths is written as TeX
// between dollar signs; the build typesets it.

export const PAGE_TITLE = "Particle accelerators";
export const PAGE_LEDE = "Two machines to run and take apart.";
export const PART_ONE = "Part 1 · The cyclotron";
export const PART_TWO = "Part 2 · The drift-tube accelerator";

export const EYEBROW = "A-level physics · electric fields in a linac";
export const TITLE = "The drift-tube accelerator";
export const LEDE =
  "A line of hollow metal tubes sits in a vacuum. An alternating supply is wired to them so that neighbouring tubes always have opposite charges. Follow one ion along the line and see where it is pushed and where it coasts.";

export const FIGURE_LABEL =
  "A drift-tube linear accelerator on a base. An ion source, five hollow metal drift tubes that get longer along the machine, and a collector stand in a line inside a glass vacuum tube. Alternate tubes are wired to two bars that run to an alternating supply. A positive ion travels along the line, speeding up in each gap between tubes and coasting inside each tube.";

export const VIEWS = [
  { id: "whole", name: "Whole machine" },
  { id: "inside", name: "Inside the tubes" },
  { id: "apart", name: "Pulled apart" },
];

export const LAYERS = [
  { id: "field", name: "Field" },
  { id: "arrows", name: "Force and velocity" },
  { id: "charge", name: "Charge" },
];

// The sentence shown for each numbered part.
export const PIN_TEXT = {
  source: "Releases positive ions at one end of the machine. It sits inside a short electrode of its own, so the first gap is between the source and tube 1.",
  tubes:
    "Hollow metal cylinders in a line. There is no electric field inside a hollow conductor, so no force acts on the ion in a tube and it drifts through at a steady speed. Each tube is longer than the one before. The ion is faster each time, and it has to spend the same time inside.",
  gaps: "The spaces between one tube and the next. The tubes on either side of a gap have opposite charges, so there is an electric field across it. The gaps are the only places where the ion gains energy. Each one adds $QV$.",
  supply: "Makes the p.d. between the two sets of tubes alternate at a constant frequency. It reverses while the ion is inside a tube, so the tube ahead is negative every time the ion comes out.",
  bars: "Two metal bars carry the supply to the tubes. Tubes 1, 3 and 5 stand on the back bar. The source, tubes 2 and 4 and the collector stand on the front bar. That wiring is why neighbouring tubes always have opposite charges.",
  vacuum: "The tubes are sealed inside glass with the air pumped out, so the ions do not lose energy in collisions with air molecules.",
  target: "A plate inside the last electrode, the collector. The ion hits it after crossing six gaps, with kinetic energy $6QV$.",
};

export const KEY = { plus: "red is positive", minus: "blue is negative", ion: "the ion" };

export const PIN_HEADING = "Part {n} of the machine";

export const VIEW_NOTE =
  "Every tube in the model is split along its length. Inside the tubes lifts the top halves and the glass away so you can see the ion while it drifts. Whole machine puts them back: the ion is then hidden whenever it is in a tube, which is how the machine really looks.";

export const LEGEND = [
  { key: "plus", label: "positive tube" },
  { key: "minus", label: "negative tube" },
  { key: "field", label: "electric field in a gap, from + to −" },
  { key: "force", label: "electric force on the ion" },
  { key: "velocity", label: "velocity of the ion" },
];

// Names used in the stage box.
export const ELECTRODE_NAMES = ["The source", "Tube 1", "Tube 2", "Tube 3", "Tube 4", "Tube 5", "The collector"];

export const STAGE = {
  heading: "Where the ion is now",
  readyTitle: "At the source",
  readyText: "The ion is at rest at the mouth of the source. The source is positive and tube 1 is negative, so the field in gap 1 points along the machine. Press Play or Next stage. Tap a numbered part to read what it does.",
  gapTitle: "In gap {k}",
  gapForward: "{behind} is positive and {ahead} is negative, so the electric field in this gap points forwards. The force on the positive ion is in the direction it is moving. It speeds up, and the field does work on it.",
  gapBackward: "{behind} is negative and {ahead} is positive, so the electric field in this gap points backwards. The force on the positive ion is against its motion. It slows down and loses kinetic energy.",
  tubeTitle: "Inside tube {k}",
  tubeText: "There is no electric field inside a hollow conductor, so no electric force acts here. The ion drifts at a steady speed. While it is inside, the supply reverses, ready for the next gap.",
  cupTitle: "Inside the collector",
  cupText: "The collector is hollow too, so there is no field and no force. The ion drifts at a steady speed until it hits the target.",
  doneTitle: "At the target",
  doneText: "The ion has hit the target. Its kinetic energy is the total of the work done on it in the six gaps.",
  stoppedTitle: "Stopped in gap {k}",
  stoppedText: "The field in this gap pointed backwards for long enough to bring the ion to rest. It will be pushed back the way it came, so it never reaches the target.",
  rows: {
    pd: "p.d. across this gap",
    field: "Field strength",
    force: "Force on the ion",
    acceleration: "Acceleration",
  },
  none: "0",
};

export const CONTROLS = {
  particle: "Particle",
  peak: "Supply p.d.",
  frequency: "Frequency",
  play: "Play",
  pause: "Pause",
  step: "Next stage",
  restart: "Restart",
  follow: "Zoom on the ion",
  speed: "Speed",
};

export const NUMBERS = {
  time: "Time since the start",
  speed: "Speed",
  energy: "Kinetic energy",
  gaps: "Gaps crossed",
  tubeTime: "Time in last tube",
  half: "Half a period",
};

export const OUTCOME = {
  inStep: "In step. The ion reached each gap as the tube ahead turned negative. It gained {each} keV in every gap and reached the target with {final} keV.",
  drifting:
    "Full energy, but not in step. The ion gained energy in all six gaps, but it reached gap 6 {late} ns {word} than the supply was ready for. With a few more tubes it would meet a field pointing backwards.",
  outOfStep: "Out of step. In {where} the field pointed backwards for some or all of the crossing, so the ion lost energy there. It reached the target with {final} keV, not {full} keV.",
  stopped: "Lost. The ion fell so far out of step that the field in gap {k} stopped it.",
  early: "earlier",
  late: "later",
};

export const CHART = {
  fig: "Fig 4",
  title: "The supply and the ion",
  supplyAxis: "p.d. of front bar relative to back bar",
  energyAxis: "kinetic energy / keV",
  timeAxis: "time / ns",
  speeding: "ion in a gap, speeding up",
  slowing: "ion in a gap, slowing down",
  caption: "The square wave is the supply. Each shaded band is the time the ion spends in a gap. In step, every band starts half a period after the one before and sits in the middle of a flat part of the wave.",
};

export const HOW = {
  heading: "How the drift-tube accelerator works",
  steps: [
    {
      title: "The field in a gap",
      text: [
        "The two tubes on either side of a gap are at different potentials. With a p.d. $V$ across a gap of width $d$, the field between them is close to uniform.",
        "$$E = \\frac{V}{d}$$",
        "In the model, $V = 100\\ \\text{kV}$ and $d = 4.0\\ \\text{cm}$, so $E = 2.5 \\times 10^{6}\\ \\text{V m}^{-1}$.",
      ],
    },
    {
      title: "The force and the work done",
      text: [
        "The field exerts a force on the ion's charge $Q$. For a positive ion the force is in the direction of the field.",
        "$$F = EQ \\qquad W = Fd = QV$$",
        "So each gap adds $QV$ to the ion's kinetic energy, whatever the width of the gap. After $n$ gaps, starting from rest:",
        "$$\\tfrac{1}{2}mv^2 = nQV \\qquad v = \\sqrt{\\frac{2nQV}{m}}$$",
      ],
    },
    {
      title: "Inside a tube",
      text: [
        "There is no electric field inside a hollow conductor. Inside a tube the ion feels no force and keeps the speed it had when it went in.",
        "While the ion is hidden from the field, the supply reverses. The tube ahead was positive when the ion went in. It is negative when the ion comes out, so the next gap speeds the ion up as well.",
      ],
    },
    {
      title: "Why the tubes get longer",
      text: [
        "The supply has a fixed frequency $f$, so it reverses every half period, $T/2 = 1/2f$. The ion must take that long to get from one gap to the next. If the gaps are narrow, tube $n$ needs a length",
        "$$L_n = v_n \\times \\frac{T}{2} = \\frac{v_n}{2f}$$",
        "The ion is faster after every gap, so each tube has to be longer than the last. Because $v_n \\propto \\sqrt{n}$, the lengths go up as $\\sqrt{1} : \\sqrt{2} : \\sqrt{3} \\ldots$ and the increases get smaller along the machine.",
      ],
    },
  ],
};

export const TRY = {
  heading: "Things to try",
  items: [
    "Press Restart, then Next stage again and again. The picture zooms in on the ion. In each gap, read off the direction of the field and of the force. In each tube, read off the force.",
    "Switch off Zoom on the ion, choose Inside the tubes and press Play. Watch the colours of the tubes. Where is the ion each time the colours swap?",
    "Lower the frequency to 9.0 MHz. The ion gains energy in the first five gaps and loses it in the sixth. Use the graph to explain why.",
    "Go back to 10.0 MHz and raise the p.d. to 150 kV. The ion gains more energy in each gap, but it reaches the target with less energy than it did at 100 kV. Explain.",
    "Change the proton for an alpha particle at 100 kV and 10.0 MHz. It falls out of step straight away. Use $v = \\sqrt{2nQV/m}$ to predict a p.d. that brings it back into step, then check.",
    "With a proton at 50 kV, predict the frequency that puts it in step. The speeds have to match the tube lengths, and $v \\propto \\sqrt{V}$.",
  ],
};

export const QUESTIONS = {
  heading: "Check your understanding",
  show: "Show answer",
  hide: "Hide answer",
  items: [
    {
      ask: "Explain why the ion's speed does not change while it is inside a drift tube.",
      answer: ["There is no electric field inside a hollow conductor, so there is no electric force on the ion. With no resultant force it carries on at a constant velocity."],
    },
    {
      ask: "Explain why each drift tube is longer than the one before it.",
      answer: [
        "The supply has a constant frequency, so the ion has to spend the same time, half a period, getting from each gap to the next. It is moving faster after every gap. To take the same time at a higher speed it has to travel further, so the tube must be longer.",
      ],
    },
    {
      ask: "The p.d. across a gap is 100 kV and the gap is 4.0 cm wide. Calculate the electric field strength in the gap, and the force on a proton there. Use $Q = 1.60 \\times 10^{-19}\\ \\text{C}$.",
      answer: [
        "$$E = \\frac{V}{d} = \\frac{1.0 \\times 10^{5}}{4.0 \\times 10^{-2}} = 2.5 \\times 10^{6}\\ \\text{V m}^{-1}$$",
        "$$F = EQ = 2.5 \\times 10^{6} \\times 1.60 \\times 10^{-19} = 4.0 \\times 10^{-13}\\ \\text{N}$$",
        "Play the model and compare with the values it shows in a gap.",
      ],
    },
    {
      ask: "A proton starts from rest and crosses six gaps, each with a p.d. of 100 kV. Calculate its final speed. Use $m = 1.67 \\times 10^{-27}\\ \\text{kg}$.",
      answer: [
        "$$E_k = 6QV = 6 \\times 1.60 \\times 10^{-19} \\times 1.0 \\times 10^{5} = 9.6 \\times 10^{-14}\\ \\text{J}$$",
        "$$v = \\sqrt{\\frac{2E_k}{m}} = \\sqrt{\\frac{2 \\times 9.6 \\times 10^{-14}}{1.67 \\times 10^{-27}}} = 1.07 \\times 10^{7}\\ \\text{m s}^{-1}$$",
        "That is 600 keV, and about 3.6% of the speed of light.",
      ],
    },
    {
      ask: "The supply frequency is 10 MHz. A proton leaves gap 3 at $7.58 \\times 10^{6}\\ \\text{m s}^{-1}$. Estimate the length tube 3 should have. The model's tube 3 is 0.335 m long. Suggest why it is shorter than your estimate.",
      answer: [
        "$$L = \\frac{v}{2f} = \\frac{7.58 \\times 10^{6}}{2 \\times 1.0 \\times 10^{7}} = 0.379\\ \\text{m}$$",
        "The estimate assumes the ion spends the whole half period, 50 ns, inside the tube. In the model it takes 5.8 ns to cross gap 3, which leaves 44.2 ns for the tube, and $7.58 \\times 10^{6} \\times 44.2 \\times 10^{-9} = 0.335\\ \\text{m}$.",
      ],
    },
    {
      ask: "In a long linac that accelerates electrons, the tubes far down the machine are all nearly the same length. Suggest why.",
      answer: [
        "Electrons have a very small mass, so they are travelling at close to the speed of light after the first few gaps. Their kinetic energy keeps rising after that, but their speed hardly changes, so they cover almost the same distance in every half period.",
      ],
    },
    {
      ask: "Give one similarity and one difference between the way a linac and a cyclotron accelerate ions.",
      answer: [
        "Similarity: both use an alternating p.d. to make an electric field across a gap, and both shield the ion inside a hollow electrode while the p.d. reverses. The ion gains $QV$ at each crossing in both.",
        "Difference: a cyclotron uses a magnetic field to bend the ion round, so it crosses the same gap again and again. A linac has no magnetic field. The ion travels in a straight line and meets a new gap each time, so a linac that reaches a high energy has to be very long.",
      ],
    },
  ],
};

export const ABOUT = {
  heading: "About the model",
  items: [
    "The supply is drawn as a square wave so that the p.d. across a gap is either $+V$ or $-V$. A real supply is a sine wave, and the ions are timed to cross each gap near its peak.",
    "The model is to scale along its length. It is 2.06 m from the back of the source to the end of the collector, and the ruler along the front has a tick every 5 cm. The tubes are 0.139 m, 0.263 m, 0.335 m, 0.395 m and 0.447 m long.",
    "The gaps are 4.0 cm wide, which is wide enough for the crossing time to matter, so each tube is cut a little shorter than $v/2f$. The ion starts gap 1 from rest and takes 18 ns of the first 50 ns to cross it. That is why tube 1 is so short.",
    "The tubes were cut for protons at 100 kV and 10 MHz. Changing the particle, the p.d. or the frequency does not change the tubes.",
    "The model follows one ion on the centre line. A real linac accelerates bunches of ions, has many more tubes, and uses magnets to keep the beam narrow.",
    "Speeds are calculated without relativity. The fastest ion the controls allow is at about 5% of the speed of light.",
  ],
};
