// The drift-tube accelerator's parts, drawn once at build time with the kit.
//
//   const scene = createScene(k, G, M);   k = the kit, G = its round-part module, M = the model
//   scene.build()                         the figure's markup, plus the numbers the page needs
//
// The beam travels along +x. Every drift tube is drawn as two half shells, a
// trough and a lid, so the page can lift the lids off and show the ion inside.

export function createScene(k, G, M) {
  // ---------- dimensions (world units) ----------

  const WIDTH = 900;
  const HEIGHT = 410;
  const UNIT = 200; // world units per metre

  const AXIS_Z = 52; // height of the beam line
  const R_OUT = 11; // drift tube, outside
  const R_IN = 8.4; // drift tube, bore
  const R_GLASS = 19;
  const R_PLATE = 23;

  const MAP = M.layout();
  const MIDDLE = (MAP.source.x0 + MAP.cup.x1) / 2;

  // World x of a distance along the beam line in metres.
  function worldX(metres) {
    return (metres - MIDDLE) * UNIT;
  }

  // The seven electrodes, in order along the beam.
  const ELECTRODES = [];
  ELECTRODES.push({ index: 0, kind: "source", x0: worldX(MAP.source.x0), x1: worldX(MAP.source.x1) });
  for (const tube of MAP.tubes) {
    ELECTRODES.push({ index: tube.index, kind: "tube", x0: worldX(tube.x0), x1: worldX(tube.x1) });
  }
  ELECTRODES.push({ index: 6, kind: "cup", x0: worldX(MAP.cup.x0), x1: worldX(MAP.cup.x1) });
  for (const electrode of ELECTRODES) {
    // Odd electrodes are wired to bar A at the back, even ones to bar B at the front.
    if (electrode.index % 2 === 1) {
      electrode.bar = "A";
    } else {
      electrode.bar = "B";
    }
    // Long electrodes stand on two posts.
    const length = electrode.x1 - electrode.x0;
    const centre = (electrode.x0 + electrode.x1) / 2;
    if (length > 60) {
      electrode.posts = [centre - length / 4, centre + length / 4];
    } else {
      electrode.posts = [centre];
    }
  }

  const X_START = ELECTRODES[0].x0;
  const X_END = ELECTRODES[6].x1;
  const X_GLASS_0 = X_START - 6;
  const X_GLASS_1 = X_END + 6;
  const PLATE_T = 5; // thickness of the end plates

  const SUPPLY = { x: X_GLASS_0 - PLATE_T - 82, y: 0, w: 50, d: 30, r: 2.5 };
  const SUPPLY_H = 34;

  const BASE = { x: SUPPLY.x - 12, y: -40, w: X_GLASS_1 + 26 - (SUPPLY.x - 12), d: 86, r: 8 };
  const BASE_H = 8;
  const FOOT_H = 4;

  const BAR_Y = { A: -24, B: 24 };
  const BAR_Z = 8;
  const BAR_H = 3;
  const BAR_W = 5;
  const ARM_H = 2.4;
  const POST_FOOT = BAR_Z + BAR_H + ARM_H;

  // ---------- how far each part travels when the machine is pulled apart ----------

  const MOVES = {
    glass: { offset: [0, 0, 84], delay: 0 },
    lids: { offset: [0, 0, 44], delay: 0.12 },
    troughs: { offset: [0, 0, 14], delay: 0.24 },
    nearPlate: { offset: [26, 0, 0], delay: 0.05 },
    farPlate: { offset: [-16, 0, 0], delay: 0.05 },
  };

  const HOME = { azimuth: 70, elevation: 30 };

  function projection() {
    const points = [
      ...k.boxCorners(BASE, -BASE_H - FOOT_H, 0),
      [X_START, 0, AXIS_Z + R_PLATE + 14],
      [X_END, 0, AXIS_Z + R_PLATE + 14],
      [SUPPLY.x, SUPPLY.y, SUPPLY_H + 4],
      [SUPPLY.x, SUPPLY.y + SUPPLY.d, SUPPLY_H + 4],
    ];
    return k.fitProjection(points, WIDTH, HEIGHT, { pad: 12, headroom: 10, azimuth: HOME.azimuth, elevation: HOME.elevation });
  }

  function build() {
    const P = projection();
    const AXIS = G.frameAlong([0, 0, AXIS_Z], [1, 0, 0]);
    const VIEW = G.viewOf(P);

    const at = (point) => k.iso(point, P);
    const S = (paths, style) => k.solidSvg(paths, style);
    const L = (d, style) => k.lineSvg(d, style);
    const D = (points, style) => k.dotsSvg(points, style);

    function fix(value) {
      return (Math.round(value * 10) / 10).toString();
    }

    // A path through world points; closed when asked.
    function trace(points, closed) {
      let d = "";
      for (let index = 0; index < points.length; index++) {
        const spot = at(points[index]);
        if (index === 0) {
          d += "M";
        } else {
          d += "L";
        }
        d += fix(spot[0]) + " " + fix(spot[1]);
      }
      if (closed) {
        d += "Z";
      }
      return d;
    }

    // A point on a ring around the beam line. Angle 0 is the side facing the
    // viewer (+y); the angle rises towards the top.
    function around(x, radius, angle) {
      return [x, radius * Math.cos(angle), AXIS_Z + radius * Math.sin(angle)];
    }

    function arc(x, radius, from, to, steps) {
      const points = [];
      for (let index = 0; index <= steps; index++) {
        const angle = from + ((to - from) * index) / steps;
        points.push(around(x, radius, angle));
      }
      return points;
    }

    function part(id, markup) {
      return `<g data-dt-move="${id}">${markup}</g>`;
    }

    // ---------- half shells ----------

    // Where a tube's outside surface turns away from the viewer: the lower
    // edge of what can be seen on the near side. The upper edge is half a turn on.
    const LIMB = Math.atan2(-VIEW[1], VIEW[2]);

    // One half of a tube from x0 to x1.
    //   upper: true for the lid, false for the trough
    //   closedNear / closedFar: the end at x1 / x0 is a solid wall, not an open bore
    //   inside: markup for something that sits in the bore
    // Returns { markup, tint }: tint is a path covering everything drawn.
    function halfShell(options) {
      const x0 = options.x0;
      const x1 = options.x1;
      const upper = options.upper;
      const WALL = 2.2;
      const STEPS = 14;

      const shades = [[], [], [], [], []];
      const tint = [];
      const tops = [];
      const edges = [];
      const insideEdges = [];
      const insideShades = [[], [], [], [], []];

      function quad(points) {
        return trace(points, true);
      }

      // The range of angles this half covers, and the parts of it that show.
      let from = Math.PI;
      let to = 2 * Math.PI;
      let outerFrom = LIMB + 2 * Math.PI;
      let outerTo = 2 * Math.PI;
      let innerFrom = Math.PI;
      let innerTo = LIMB + 2 * Math.PI;
      if (upper) {
        from = 0;
        to = Math.PI;
        outerFrom = 0;
        outerTo = LIMB + Math.PI;
        innerFrom = LIMB + Math.PI;
        innerTo = Math.PI;
      }

      // 1. The bore, seen through the open top or the open near end.
      for (let index = 0; index < STEPS; index++) {
        const a = innerFrom + ((innerTo - innerFrom) * index) / STEPS;
        const b = innerFrom + ((innerTo - innerFrom) * (index + 1)) / STEPS;
        const middle = (a + b) / 2;
        const normal = [0, -Math.cos(middle), -Math.sin(middle)];
        // The inside of a tube is in its own shadow, so it is drawn a tone darker.
        const tone = Math.max(0, G.toneOf(normal, P) - 1);
        const d = quad([around(x0, R_IN, a), around(x1, R_IN, a), around(x1, R_IN, b), around(x0, R_IN, b)]);
        insideShades[tone].push(d);
        tint.push(d);
      }
      if (options.closedFar) {
        // The back wall of a tube that is closed at its far end.
        const wall = arc(x0 + WALL, R_IN, from, to, STEPS * 2);
        insideShades[Math.max(0, G.toneOf([1, 0, 0], P) - 1)].push(trace(wall, true));
        insideEdges.push(trace(wall, false));
      } else {
        insideEdges.push(trace(arc(x0, R_IN, from, to, STEPS * 2), false));
      }

      // 2. The outside.
      for (let index = 0; index < STEPS; index++) {
        const a = outerFrom + ((outerTo - outerFrom) * index) / STEPS;
        const b = outerFrom + ((outerTo - outerFrom) * (index + 1)) / STEPS;
        const middle = (a + b) / 2;
        const normal = [0, Math.cos(middle), Math.sin(middle)];
        const d = quad([around(x0, R_OUT, a), around(x1, R_OUT, a), around(x1, R_OUT, b), around(x0, R_OUT, b)]);
        shades[G.toneOf(normal, P)].push(d);
        tint.push(d);
      }

      // 3. The near end: a half ring around the bore, or a solid half disc.
      const endTone = G.toneOf([1, 0, 0], P);
      const outerEnd = arc(x1, R_OUT, from, to, STEPS * 2);
      if (options.closedNear) {
        const d = trace(outerEnd, true);
        shades[endTone].push(d);
        tint.push(d);
      } else {
        const innerEnd = arc(x1, R_IN, to, from, STEPS * 2);
        const d = trace([...outerEnd, ...innerEnd], true);
        shades[endTone].push(d);
        tint.push(d);
        edges.push(trace(arc(x1, R_IN, from, to, STEPS * 2), false));
      }

      // 4. The cut faces of a trough, which look straight up.
      if (!upper) {
        const far = [[x0, -R_OUT, AXIS_Z], [x1, -R_OUT, AXIS_Z], [x1, -R_IN, AXIS_Z], [x0, -R_IN, AXIS_Z]];
        const near = [[x0, R_IN, AXIS_Z], [x1, R_IN, AXIS_Z], [x1, R_OUT, AXIS_Z], [x0, R_OUT, AXIS_Z]];
        tops.push(quad(far), quad(near));
        tint.push(quad(far), quad(near));
        edges.push(quad(far), quad(near));
        if (options.closedNear) {
          const wall = [[x1 - WALL, -R_IN, AXIS_Z], [x1, -R_IN, AXIS_Z], [x1, R_IN, AXIS_Z], [x1 - WALL, R_IN, AXIS_Z]];
          tops.push(quad(wall));
          edges.push(quad(wall));
        }
        if (options.closedFar) {
          const wall = [[x0, -R_IN, AXIS_Z], [x0 + WALL, -R_IN, AXIS_Z], [x0 + WALL, R_IN, AXIS_Z], [x0, R_IN, AXIS_Z]];
          tops.push(quad(wall));
          edges.push(quad(wall));
        }
      }

      // 5. The outline.
      edges.push(trace(outerEnd, false));
      edges.push(trace(arc(x0, R_OUT, outerFrom, outerTo, STEPS), false));
      if (upper) {
        // The far limb, the lid's lower near edge, and the ends of the half ring.
        edges.push(trace([around(x0, R_OUT, outerTo), around(x1, R_OUT, outerTo)], false));
        edges.push(trace([around(x0, R_OUT, 0), around(x1, R_OUT, 0)], false));
        if (options.closedNear) {
          edges.push(trace([around(x1, R_OUT, Math.PI), around(x1, R_OUT, 0)], false));
        } else {
          edges.push(trace([around(x1, R_IN, 0), around(x1, R_OUT, 0)], false));
          edges.push(trace([around(x1, R_OUT, Math.PI), around(x1, R_IN, Math.PI)], false));
        }
      } else {
        edges.push(trace([around(x0, R_OUT, outerFrom), around(x1, R_OUT, outerFrom)], false));
      }

      let markup = '<g class="iso-solid dt-shell" data-seamless="">';
      // The kit has five tones: four shades and the lightest, which it calls "top".
      function tonePath(list, tone) {
        if (list.length === 0) {
          return "";
        }
        if (tone === 4) {
          return `<path class="iso-top" d="${list.join("")}"/>`;
        }
        return `<path class="iso-shade" data-shade="${tone}" d="${list.join("")}"/>`;
      }
      insideShades.forEach((list, tone) => {
        markup += tonePath(list, tone);
      });
      markup += `<path class="iso-line" data-tone="mid" d="${insideEdges.join("")}"/>`;
      // Anything that sits inside the bore is painted here, so the near wall covers its lower part.
      if (options.inside) {
        markup += options.inside;
      }
      shades.forEach((list, tone) => {
        markup += tonePath(list, tone);
      });
      if (tops.length > 0) {
        markup += `<path class="iso-top" d="${tops.join("")}"/>`;
      }
      markup += `<path class="iso-line iso-edge" data-tone="hi" d="${edges.join("")}"/>`;
      markup += "</g>";
      return { markup: markup, tint: tint.join("") };
    }

    function tintPath(d, bar) {
      return `<path class="dt-tint" data-dt-bar="${bar}" d="${d}"/>`;
    }

    // ---------- the base ----------

    function base() {
      const out = [`<path class="iso-halo" d="${k.haloOf(BASE, -BASE_H - FOOT_H, BASE_H, P)}"/>`];
      const feet = [...k.corners(BASE, 18)].sort((a, b) => k.depthOf([a[0], a[1], 0], P) - k.depthOf([b[0], b[1], 0], P));
      for (const [x, y] of feet) {
        out.push(S(k.cylinder(x, y, 7, -BASE_H - FOOT_H, 1.4, P, 24), { tone: "lo" }));
        out.push(S(k.cylinder(x, y, 5.4, -BASE_H - FOOT_H + 1.4, FOOT_H - 1.4, P, 24), { tone: "mid" }));
      }
      out.push(S(k.slabOf(BASE, -BASE_H, BASE_H, P, 6, 1.2), { tone: "mid" }));
      out.push(L(k.planOutline(k.insetPlan(BASE, 4), 0, P), { tone: "lo" }));
      const screws = k.corners(BASE, 9);
      out.push(L(screws.map(([x, y]) => k.ring(x, y, 2, 0, P, 14)).join(""), { tone: "lo" }));
      out.push(D(screws.map(([x, y]) => at([x, y, 0])), { size: 0.5 }));

      // A ruler strip along the front edge, a tick every 5 cm.
      const strip = { x: X_START - 4, y: 33, w: X_END - X_START + 8, d: 6, r: 1 };
      out.push(S(k.slabOf(strip, 0, 0.6, P, 3), { tone: "lo", crease: "none" }));
      const ticks = k.topTicks(X_START, X_END, UNIT * 0.05, 4, strip.y + 0.6, 0.6, [1.8, 3.6], P);
      out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
      out.push(D([at([strip.x + 1.6, strip.y + 4.4, 0.6]), at([strip.x + strip.w - 1.6, strip.y + 4.4, 0.6])], { size: 0.4 }));

      // A label plate in front of the supply.
      const label = { x: SUPPLY.x + 4, y: 34, w: 34, d: 9, r: 1 };
      out.push(S(k.slabOf(label, 0, 0.5, P, 3), { tone: "lo", crease: "none" }));
      let rules = "";
      let ruleEnd = label.x + label.w - 4;
      for (const y of [label.y + 2.4, label.y + 4.6, label.y + 6.8]) {
        rules += k.lineOnTop([label.x + 4, y], [ruleEnd, y], 0.5, P);
        ruleEnd -= 7;
      }
      out.push(L(rules, { tone: "lo", free: true }));
      out.push(D([at([label.x + 1.6, label.y + 4.5, 0.5]), at([label.x + label.w - 1.6, label.y + 4.5, 0.5])], { size: 0.4 }));
      return out.join("");
    }

    // ---------- the supply ----------

    // Where the two cables leave the supply and where they reach the bars.
    const SIDE_X = SUPPLY.x + SUPPLY.w; // the face of the supply that looks along the beam
    const TERMINAL = { A: [SIDE_X, SUPPLY.y + 8, 10], B: [SIDE_X, SUPPLY.y + 22, 10] };
    const BAR_START = X_START - 2;

    function supply() {
      const out = [];
      const front = SUPPLY.y + SUPPLY.d;
      out.push(S(k.slabOf(SUPPLY, 0, SUPPLY_H, P, 4, 1), { tone: "mid" }));
      out.push(L(k.sideSeam(SUPPLY, SUPPLY_H - 5, P, 4), { tone: "faint" }));
      // Cooling slots, each a closed slot on the front face.
      let slots = "";
      for (const z of [22, 25, 28]) {
        slots += trace([[SUPPLY.x + 7, front, z], [SUPPLY.x + 43, front, z], [SUPPLY.x + 43, front, z + 1.4], [SUPPLY.x + 7, front, z + 1.4]], true);
      }
      out.push(L(slots, { tone: "lo" }));
      // Two output terminals on the end face, with a lamp for each on the front, and a tuning knob.
      for (const bar of ["A", "B"]) {
        const [x, y, z] = TERMINAL[bar];
        const boss = G.frameAlong([x, y, z], [1, 0, 0]);
        out.push(S(G.disc(0, 1.6, 3.4, boss, P), { tone: "mid" }));
        out.push(S(G.disc(1.6, 4, 1.7, boss, P), { tone: "hi" }));
      }
      out.push(`<path class="dt-lamp" data-dt-bar="A" d="${trace(lampRing(SUPPLY.x + 10, front, 14, 2), true)}"/>`);
      out.push(`<path class="dt-lamp" data-dt-bar="B" d="${trace(lampRing(SUPPLY.x + 18, front, 14, 2), true)}"/>`);
      const knob = G.frameAlong([SUPPLY.x + 36, front, 13], [0, 1, 0]);
      out.push(S(G.disc(0, 1.2, 5.2, knob, P), { tone: "mid" }));
      out.push(S(G.disc(1.2, 4.6, 4, knob, P), { tone: "hi" }));
      out.push(L(G.ribsOf(knob, 1.2, 4.6, 4, 26, P), { tone: "lo" }));
      // Lid screws.
      out.push(D(k.corners(SUPPLY, 3).map(([x, y]) => at([x, y, SUPPLY_H])), { size: 0.45 }));
      return out.join("");
    }

    function lampRing(x, y, z, radius) {
      const points = [];
      for (let index = 0; index < 20; index++) {
        const angle = (index / 20) * Math.PI * 2;
        points.push([x + radius * Math.cos(angle), y, z + radius * Math.sin(angle)]);
      }
      return points;
    }

    // The two cables, lying on the base. Each one is its own line with a dot at both ends.
    function cables() {
      const out = [];
      const routes = {
        A: [
          [TERMINAL.A[0] + 4, TERMINAL.A[1], TERMINAL.A[2]],
          [TERMINAL.A[0] + 9, TERMINAL.A[1], TERMINAL.A[2]],
          [TERMINAL.A[0] + 9, TERMINAL.A[1], 0.4],
          [TERMINAL.A[0] + 9, BAR_Y.A, 0.4],
          [BAR_START + 3, BAR_Y.A, 0.4],
          [BAR_START + 3, BAR_Y.A, BAR_Z + BAR_H],
        ],
        B: [
          [TERMINAL.B[0] + 4, TERMINAL.B[1], TERMINAL.B[2]],
          [TERMINAL.B[0] + 16, TERMINAL.B[1], TERMINAL.B[2]],
          [TERMINAL.B[0] + 16, TERMINAL.B[1], 0.4],
          [TERMINAL.B[0] + 16, BAR_Y.B, 0.4],
          [BAR_START + 3, BAR_Y.B, 0.4],
          [BAR_START + 3, BAR_Y.B, BAR_Z + BAR_H],
        ],
      };
      for (const bar of ["A", "B"]) {
        const points = routes[bar].map((point) => at(point));
        out.push(`<g class="dt-cable" data-dt-bar="${bar}">` + k.wireSvg(points[0], points[points.length - 1], { via: points.slice(1, -1), tone: "hi", size: 1.3 }) + "</g>");
      }
      return out.join("");
    }

    // ---------- bus bars, arms and posts ----------

    function bar(name) {
      const out = [];
      const y = BAR_Y[name];
      const plan = { x: BAR_START, y: y - BAR_W / 2, w: X_END - BAR_START + 4, d: BAR_W, r: 0.8 };
      // Ribbed stand-off insulators keep the bar off the base.
      const count = 5;
      for (let index = 0; index < count; index++) {
        const x = plan.x + 10 + ((plan.w - 20) * index) / (count - 1);
        out.push(S(k.cylinder(x, y, 3.6, 0, 1.2, P, 20), { tone: "lo" }));
        out.push(S(k.cylinder(x, y, 2.8, 1.2, BAR_Z - 1.2, P, 20), { tone: "mid", crease: "none" }));
        out.push(L(k.sideArc(x, y, 2.8, 3.4, P, 12) + k.sideArc(x, y, 2.8, 5.6, P, 12), { tone: "lo" }));
      }
      const paths = k.slabOf(plan, BAR_Z, BAR_H, P, 3, 0.4);
      out.push(S(paths, { tone: "hi", crease: "lo" }));
      out.push(tintPath(paths.fill, name));
      // The lug where the cable is bolted on.
      out.push(D([at([BAR_START + 3, y, BAR_Z + BAR_H])], { size: 0.7, tone: "hi" }));
      return out.join("");
    }

    // An arm from a bar to the middle of the base, where a post stands on it.
    function arm(electrode, x) {
      const out = [];
      let plan = { x: x - 3, y: BAR_Y.A - BAR_W / 2, w: 6, d: -BAR_Y.A + BAR_W / 2 + 3.4, r: 0.8 };
      if (electrode.bar === "B") {
        plan = { x: x - 3, y: -3.4, w: 6, d: BAR_Y.B + BAR_W / 2 + 3.4, r: 0.8 };
      }
      const paths = k.slabOf(plan, BAR_Z + BAR_H, ARM_H, P, 3, 0.3);
      out.push(S(paths, { tone: "hi", crease: "lo" }));
      out.push(tintPath(paths.fill, electrode.bar));
      // Two bolts clamp the arm to its bar.
      const y = BAR_Y[electrode.bar];
      out.push(D([at([x - 1.4, y, POST_FOOT]), at([x + 1.4, y, POST_FOOT])], { size: 0.45 }));
      return out.join("");
    }

    // A post from the arm up to the tube, with the seal where it passes through the glass.
    function post(electrode, x) {
      const out = [];
      const top = AXIS_Z - R_OUT;
      const sealZ = AXIS_Z - R_GLASS;
      const foot = k.cylinder(x, 0, 3.2, POST_FOOT, 1.6, P, 20, 0.3);
      out.push(S(foot, { tone: "hi" }));
      const stem = k.cylinder(x, 0, 1.9, POST_FOOT + 1.6, top - 3 - POST_FOOT - 1.6, P, 18);
      out.push(S(stem, { tone: "hi", crease: "none" }));
      out.push(tintPath(foot.fill + stem.fill, electrode.bar));
      // The glass-to-metal seal.
      out.push(S(k.cylinder(x, 0, 3.4, sealZ - 2.2, 3.4, P, 20, 0.3), { tone: "mid" }));
      out.push(L(k.sideArc(x, 0, 3.4, sealZ - 0.6, P, 14), { tone: "lo" }));
      // The saddle the trough sits in.
      const saddle = k.slabOf({ x: x - 4.5, y: -5.5, w: 9, d: 11, r: 1 }, top - 3, 3.6, P, 3, 0.3);
      out.push(S(saddle, { tone: "hi", crease: "lo" }));
      out.push(tintPath(saddle.fill, electrode.bar));
      return out.join("");
    }

    // ---------- the vacuum tube ----------

    function endPlate(x0, x1, near) {
      const out = [];
      // A pedestal holds the plate, and the glass with it, above the base.
      const pedestal = { x: x0 - 1.5, y: -12, w: x1 - x0 + 3, d: 24, r: 1.2 };
      out.push(S(k.slabOf(pedestal, 0, AXIS_Z - R_PLATE + 6, P, 3, 0.5), { tone: "mid" }));
      out.push(L(k.sideSeam(pedestal, 4, P, 3), { tone: "faint" }));
      out.push(S(G.disc(x0, x1, R_PLATE, AXIS, P), { tone: "mid" }));
      if (near) {
        // The face towards the viewer: a bolt circle and a blanked-off port.
        out.push(D(G.dotsOf(AXIS, x1, R_PLATE - 2.6, 12, P, { all: true }), { size: 0.5 }));
        out.push(L(G.circleOf(AXIS, x1, R_GLASS, P), { tone: "faint" }));
        out.push(S(G.disc(x1, x1 + 2.4, 6.5, AXIS, P), { tone: "mid" }));
        out.push(D(G.dotsOf(AXIS, x1 + 2.4, 4.6, 6, P, { all: true }), { size: 0.4 }));
      }
      return out.join("");
    }

    // The gas inlet of the ion source, on the outside of the far end plate.
    function inlet() {
      const out = [];
      const x = X_GLASS_0 - PLATE_T;
      out.push(S(G.disc(x - 9, x, 6, AXIS, P), { tone: "mid" }));
      out.push(L(G.ribsOf(AXIS, x - 9, x, 6, 22, P, { seams: true }), { tone: "lo" }));
      out.push(S(G.disc(x - 15, x - 9, 2.6, AXIS, P), { tone: "hi" }));
      return out.join("");
    }

    function glass() {
      const out = [];
      const body = G.outlineOf([[X_GLASS_0, 0], [X_GLASS_0, R_GLASS], [X_GLASS_1, R_GLASS], [X_GLASS_1, 0]], AXIS, P);
      out.push(`<path class="dt-glass" d="${body.fill}"/>`);
      out.push(`<path class="dt-glass-edge" d="${body.outline}"/>`);
      const shine = trace([around(X_GLASS_0 + 5, R_GLASS - 0.4, 1.15), around(X_GLASS_1 - 5, R_GLASS - 0.4, 1.15)], false);
      out.push(`<path class="dt-shine" d="${shine}"/>`);
      return out.join("");
    }

    // ---------- the figure ----------

    const body = [];
    body.push(base());
    body.push(cables());
    body.push(supply());
    body.push(bar("A"));
    for (const electrode of ELECTRODES) {
      if (electrode.bar === "A") {
        for (const x of electrode.posts) {
          body.push(arm(electrode, x));
        }
      }
    }
    for (const electrode of ELECTRODES) {
      if (electrode.bar === "B") {
        for (const x of electrode.posts) {
          body.push(arm(electrode, x));
        }
      }
    }
    body.push(bar("B"));
    body.push(part("farPlate", inlet() + endPlate(X_GLASS_0 - PLATE_T, X_GLASS_0, false)));
    for (const electrode of ELECTRODES) {
      for (const x of electrode.posts) {
        body.push(post(electrode, x));
      }
    }

    // Troughs, painted from the far end to the near end.
    const troughs = [];
    const lids = [];
    for (const electrode of ELECTRODES) {
      const options = { x0: electrode.x0, x1: electrode.x1, closedFar: electrode.kind === "source", closedNear: electrode.kind === "cup" };
      let extra = "";
      if (electrode.kind === "cup") {
        // The target: a plate across the cup.
        const targetX = worldX(MAP.target);
        const plate = arc(targetX, R_IN - 0.4, Math.PI, 2 * Math.PI, 20);
        extra += `<path class="dt-target" d="${trace(plate, true)}"/>`;
      }
      if (electrode.kind === "source") {
        // The source's filament block at the back of the electrode.
        const block = { x: electrode.x0 + 3, y: -3.2, w: 6, d: 6.4, r: 0.8 };
        extra += S(k.slabOf(block, AXIS_Z - 6.5, 5, P, 3, 0.3), { tone: "mid" });
        extra += D([at([electrode.x0 + 6, 0, AXIS_Z - 1.5])], { size: 0.6, tone: "hi" });
      }
      const trough = halfShell({ ...options, upper: false, inside: extra });
      troughs.push(`<g data-dt-electrode="${electrode.index}">` + trough.markup + tintPath(trough.tint, electrode.bar) + "</g>");
      const lid = halfShell({ ...options, upper: true });
      lids.push(`<g data-dt-electrode="${electrode.index}">` + lid.markup + tintPath(lid.tint, electrode.bar) + "</g>");
    }
    body.push(part("troughs", troughs.join("")));
    body.push('<g data-dt-live="beam" class="dt-live"></g>');
    body.push(part("lids", lids.join("")));
    body.push(part("glass", glass()));
    body.push(part("nearPlate", endPlate(X_GLASS_1, X_GLASS_1 + PLATE_T, true)));
    body.push('<g data-dt-live="pins" class="dt-pins"></g>');

    // ---------- what the page needs to draw the live layer ----------

    const origin = at([worldX(0), 0, AXIS_Z]);
    const alongX = at([worldX(1), 0, AXIS_Z]);
    const alongY = at([worldX(0), 1, AXIS_Z]);
    const alongZ = at([worldX(0), 0, AXIS_Z + 1]);

    const moves = {};
    for (const id of Object.keys(MOVES)) {
      const [dx, dy, dz] = MOVES[id].offset;
      const from = at([0, 0, 0]);
      const to = at([dx, dy, dz]);
      moves[id] = { shift: [to[0] - from[0], to[1] - from[1]], delay: MOVES[id].delay };
    }

    const tubeThree = ELECTRODES[3];
    const pins = [
      { number: 1, family: "source", name: "Ion source", rides: "lids", at: at([(ELECTRODES[0].x0 + ELECTRODES[0].x1) / 2, 0, AXIS_Z + R_OUT]) },
      { number: 2, family: "tubes", name: "Drift tubes", rides: "lids", at: at([(tubeThree.x0 + tubeThree.x1) / 2, 0, AXIS_Z + R_OUT]) },
      { number: 3, family: "gaps", name: "Gaps", rides: "troughs", at: at([ELECTRODES[4].x0 - (UNIT * M.GAP) / 2, 0, AXIS_Z + R_OUT + 3]) },
      { number: 4, family: "supply", name: "Alternating supply", rides: "", at: at([SUPPLY.x + SUPPLY.w / 2, SUPPLY.y + SUPPLY.d / 2, SUPPLY_H]) },
      { number: 5, family: "bars", name: "Connecting bars", rides: "", at: at([ELECTRODES[2].x0, BAR_Y.B, BAR_Z + BAR_H]) },
      { number: 6, family: "vacuum", name: "Vacuum tube", rides: "glass", at: at([ELECTRODES[5].x0 + 30, 0, AXIS_Z + R_GLASS]) },
      { number: 7, family: "target", name: "Target", rides: "lids", at: at([(ELECTRODES[6].x0 + ELECTRODES[6].x1) / 2, 0, AXIS_Z + R_OUT]) },
    ];

    return {
      markup: body.join(""),
      geometry: {
        width: WIDTH,
        height: HEIGHT,
        origin: origin,
        perMetre: [alongX[0] - origin[0], alongX[1] - origin[1]],
        alongY: [alongY[0] - origin[0], alongY[1] - origin[1]],
        alongZ: [alongZ[0] - origin[0], alongZ[1] - origin[1]],
        unit: UNIT,
        bore: R_IN,
        tubeRadius: R_OUT,
        moves: moves,
        pins: pins,
        // Where the + or - badge sits on each bar: on top, near the far end from the supply.
        barBadges: {
          A: at([X_END - 14, BAR_Y.A, BAR_Z + BAR_H]),
          B: at([X_END - 14, BAR_Y.B, BAR_Z + BAR_H]),
        },
      },
    };
  }

  return { build: build, WIDTH: WIDTH, HEIGHT: HEIGHT };
}
