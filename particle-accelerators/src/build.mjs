// Builds the drift-tube accelerator section of the "Particle accelerators" page.
//   node build.mjs
// It writes three files into ../dist:
//   drift-tube.css   the section's styles
//   drift-tube.js    the section itself: its markup (with the drawing), the model and the live code
//   test.html        a stand-in for the host page, for checking the section locally
//
// The host page (the cyclotron page) only needs a mount point and two tags:
//   <div id="drift-tube"></div>
//   <link rel="stylesheet" href="drift-tube.css"><script src="drift-tube.js" defer></script>

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import katex from "katex";
import * as k from "./vendor/kit/iso-kit.mjs";
import * as G from "./vendor/kit/lathe.mjs";
import * as M from "./model.mjs";
import * as C from "./content.mjs";
import { createScene } from "./scene.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT = join(HERE, "..", "dist");
mkdirSync(OUT, { recursive: true });

// ---------- checks on the model before drawing ----------

const design = M.simulate(M.DESIGN);
if (design.outcome !== "in-step" || Math.abs(design.finalKeV - 600) > 0.01) {
  console.log("model check failed", design.outcome, design.finalKeV);
  process.exit(1);
}

// ---------- maths ----------

// Inline maths: $...$ becomes MathML.
function typeset(text) {
  return text.replace(/\$([^$]+)\$/g, (match, tex) => {
    return '<span class="katex">' + katex.renderToString(tex, { output: "mathml", throwOnError: true }).replace(/^<span class="katex">|<\/span>$/g, "") + "</span>";
  });
}

// A list of paragraphs. One that starts with $$ is a displayed equation.
function paragraphs(list) {
  let html = "";
  for (const item of list) {
    if (item.startsWith("$$")) {
      const tex = item.slice(2, -2);
      const math = katex.renderToString(tex, { output: "mathml", displayMode: true, throwOnError: true });
      html += '<div class="maths">' + math + "</div>";
    } else {
      html += "<p>" + typeset(item) + "</p>";
    }
  }
  return html;
}

// ---------- the drawing ----------

const scene = createScene(k, G, M);
const built = scene.build();
const svg = k.figureSvg({ width: scene.WIDTH, height: scene.HEIGHT, label: C.FIGURE_LABEL, body: [built.markup] });

// ---------- the section ----------

const viewChips = C.VIEWS.map((view) => `<button type="button" class="chip" data-dt-view-chip="${view.id}" aria-pressed="false">${view.name}</button>`).join("");
const layerChips = C.LAYERS.map((layer) => `<button type="button" class="plain" data-dt-layer="${layer.id}" aria-pressed="true">${layer.name}</button>`).join("");
const pinChips = built.geometry.pins.map((pin) => `<button type="button" class="pin-chip" data-dt-pin-chip="${pin.family}" aria-pressed="false"><b>${pin.number}</b>${pin.name}</button>`).join("");
const legend = C.LEGEND.map((item) => {
  let key = item.key;
  if (key === "field") {
    key = "dt-field";
  }
  return `<li><i data-key="${key}"></i>${item.label}</li>`;
}).join("");
const particleChips = M.PARTICLES.map((particle) => {
  const pressed = particle.id === M.DESIGN.particle.id;
  return `<button type="button" class="chip" data-dt-particle="${particle.id}" aria-pressed="${pressed}">${particle.name}</button>`;
}).join("");


function row(label, maths, key) {
  let symbol = "";
  if (maths) {
    symbol = typeset("$" + maths + "$");
  }
  return `<tr><th>${label}${symbol}</th><td data-dt-value="${key}"></td></tr>`;
}

function fact(label, key) {
  return `<div class="dt-fact"><dt>${label}</dt><dd data-dt-value="${key}"></dd></div>`;
}

// The two readouts sit inside the card, in the corners the machine leaves empty.
const info = `
<section class="dt-info" data-dt-stage aria-live="polite">
  <h3 data-dt-stage-heading>${C.STAGE.heading}</h3>
  <p class="dt-stage-title" data-dt-stage-title></p>
  <p class="dt-stage-text" data-dt-stage-text></p>
  <table class="numbers" data-dt-stage-table>
    ${row(C.STAGE.rows.pd, "V", "pd")}
    ${row(C.STAGE.rows.field, "E = V/d", "field")}
    ${row(C.STAGE.rows.force, "F = EQ", "force")}
    ${row(C.STAGE.rows.acceleration, "a = F/m", "acceleration")}
  </table>
</section>`;

const facts = `
<dl class="dt-facts">
  ${fact(C.NUMBERS.time, "time")}
  ${fact(C.NUMBERS.speed, "speed")}
  ${fact(C.NUMBERS.energy, "energy")}
  ${fact(C.NUMBERS.gaps, "gaps")}
  ${fact(C.NUMBERS.tubeTime, "tubeTime")}
  ${fact(C.NUMBERS.half, "half")}
</dl>`;

// The colour key that sits inside the card.
const KEY = `<p class="acc-key"><span><i data-key="plus">+</i>${C.KEY.plus}</span><span><i data-key="minus">−</i>${C.KEY.minus}</span><span><i data-key="ion">+</i>${C.KEY.ion}</span></p>`;

const card = `
<figure class="iso-figure dt-figure"><div class="iso-plate"><div class="iso-plate-corners" aria-hidden="true"><span class="iso-plate-corner" data-corner="fig">Fig 3 · Drift-tube accelerator</span></div><div class="iso-stage" tabindex="0" role="group" aria-label="Drift-tube accelerator model. Space plays or pauses, the right arrow moves the ion to the next stage, Home restarts it.">${svg}</div>${KEY}${info}${facts}</div></figure>`;

// Everything that is pressed or dragged, in two rows under the card.
const bars = `
<div class="dt-bar" role="group" aria-label="Playback and view">
  <span class="dt-group">
    <button type="button" class="plain primary" data-dt-action="play" aria-pressed="false">${C.CONTROLS.play}</button>
    <button type="button" class="plain" data-dt-action="step">${C.CONTROLS.step}</button>
    <button type="button" class="plain" data-dt-action="restart">${C.CONTROLS.restart}</button>
  </span>
  <label class="dt-slider"><span>${C.CONTROLS.speed}</span><input type="range" min="0.1" max="3" step="0.1" value="1" data-dt-control="speed"><output data-dt-out="speed"></output></label>
  <span class="dt-group"><span class="row-label">Show</span>${viewChips}<button type="button" class="plain" data-dt-action="follow" aria-pressed="true">${C.CONTROLS.follow}</button></span>
</div>
<div class="dt-bar" role="group" aria-label="Settings">
  <span class="dt-group" role="group" aria-label="${C.CONTROLS.particle}">${particleChips}</span>
  <label class="dt-slider"><span>${C.CONTROLS.peak}</span><input type="range" min="50" max="200" step="10" value="100" data-dt-control="peak"><output data-dt-out="peak"></output></label>
  <label class="dt-slider"><span>${C.CONTROLS.frequency}</span><input type="range" min="6" max="14" step="0.1" value="10" data-dt-control="frequency"><output data-dt-out="frequency"></output></label>
  <span class="dt-group"><span class="row-label">Draw</span>${layerChips}</span>
</div>`;

const more = `
<div class="under dt-more">
  <p class="lede">${C.LEDE}</p>
  <div class="chips" role="group" aria-label="Parts">${pinChips}</div>
  <ul class="legend">${legend}</ul>
  <p class="note">${C.VIEW_NOTE}</p>
</div>`;

const head = `<header class="dt-head"><h2 class="dt-parthead">${C.PART_TWO}</h2><p class="eyebrow">${C.EYEBROW}</p></header>`;

const steps = C.HOW.steps.map((step, index) => `
  <div class="step">
    <span class="step-number">${index + 1}</span>
    <div>
      <h3>${step.title}</h3>
      ${paragraphs(step.text)}
    </div>
  </div>`).join("");

const questions = C.QUESTIONS.items.map((question, index) => `
  <div class="question">
    <p class="ask">${index + 1}. ${typeset(question.ask)}</p>
    <button type="button" class="plain" data-dt-answer="dt-answer-${index + 1}" aria-expanded="false">${C.QUESTIONS.show}</button>
    <div class="answer" id="dt-answer-${index + 1}" hidden>${paragraphs(question.answer)}</div>
  </div>`).join("");

const below = `
<div class="below">
  <section>
    <div class="chart-card">
      <span class="chart-fig">${C.CHART.fig} · ${C.CHART.title}</span>
      <svg viewBox="0 0 760 300" role="img" aria-label="Two graphs against time. The top graph is the supply's square wave. The bottom graph is the ion's kinetic energy, which rises in steps. Shaded bands mark the times the ion is in a gap." data-dt-chart></svg>
    </div>
    <ul class="legend dt-chart-caption"><li><i data-key="dt-speeding"></i>${C.CHART.speeding}</li><li><i data-key="dt-slowing"></i>${C.CHART.slowing}</li></ul>
    <p class="note dt-chart-caption">${C.CHART.caption} The top trace is the ${C.CHART.supplyAxis}.</p>
  </section>

  <section>
    <h2>${C.HOW.heading}</h2>
    ${steps}
  </section>

  <section>
    <h2>${C.TRY.heading}</h2>
    <ol>${C.TRY.items.map((item) => "<li>" + typeset(item) + "</li>").join("")}</ol>
  </section>

  <section>
    <h2>${C.QUESTIONS.heading}</h2>
    ${questions}
  </section>

  <section>
    <h2>${C.ABOUT.heading}</h2>
    <ul class="notes-list">${C.ABOUT.items.map((item) => "<li>" + typeset(item) + "</li>").join("")}</ul>
  </section>
</div>`;

const section = `${head}${card}${bars}${more}${below}`;

// ---------- the wording the live code needs ----------

const pinText = {};
for (const family of Object.keys(C.PIN_TEXT)) {
  pinText[family] = typeset(C.PIN_TEXT[family]);
}
const TEXT = {
  pinText: pinText,
  pinHeading: C.PIN_HEADING,
  pinNames: Object.fromEntries(built.geometry.pins.map((pin) => [pin.family, pin.name])),
  names: C.ELECTRODE_NAMES,
  stage: C.STAGE,
  outcome: C.OUTCOME,
  controls: C.CONTROLS,
  chart: C.CHART,
  show: C.QUESTIONS.show,
  hide: C.QUESTIONS.hide,
  forwards: "forwards",
  backwards: "backwards",
  notYet: "none yet",
};

// ---------- the script ----------

const modelSource = readFileSync(join(HERE, "model.mjs"), "utf8").replace(/^export /gm, "");
const liveSource = readFileSync(join(HERE, "live.js"), "utf8");

const script = `// The drift-tube accelerator section of the Particle accelerators page.
// Built by build.mjs from scene.mjs, model.mjs, content.mjs and live.js: edit those, not this file.
(function () {
const root = document.getElementById("drift-tube");
if (!root) {
  return;
}
root.classList.add("dt-root");
root.innerHTML = ${JSON.stringify(section)};

const M = (() => {
${modelSource}
return { E_CHARGE, PARTICLES, DESIGN, GAP, GAPS, TUBES, layout, supplySign, nextFlip, gapDirection, kineticKeV, simulate, stateAt };
})();
const GEOM = ${JSON.stringify(built.geometry)};
const TEXT = ${JSON.stringify(TEXT)};

// The two links at the top of the page scroll to each part.
for (const link of document.querySelectorAll("[data-dt-jump]")) {
  link.addEventListener("click", (event) => {
    const target = document.getElementById(link.getAttribute("data-dt-jump"));
    if (target) {
      event.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });
}

${liveSource}
})();
`;

const PAGE_STYLE = readFileSync(join(HERE, "page.css"), "utf8");
writeFileSync(join(OUT, "drift-tube.css"), PAGE_STYLE);
writeFileSync(join(OUT, "drift-tube.js"), script);

// ---------- the two pieces of markup that go into the host page ----------

const PAGE_HEAD = `<header class="dt-pagehead"><h1>${C.PAGE_TITLE}</h1><p>${C.PAGE_LEDE}</p><nav aria-label="Parts of this page"><a class="dt-jump" href="#cyclotron" data-dt-jump="cyclotron">${C.PART_ONE}</a><a class="dt-jump" href="#drift-tube" data-dt-jump="drift-tube">${C.PART_TWO}</a></nav></header>`;
const MOUNT = `<div id="drift-tube"></div>`;
const TAGS = `<link rel="stylesheet" href="drift-tube.css"><script src="drift-tube.js" defer></script>`;
writeFileSync(join(OUT, "host-edits.json"), JSON.stringify({ pageHead: PAGE_HEAD, mount: MOUNT, tags: TAGS, partOne: C.PART_ONE, title: C.PAGE_TITLE }, null, 2));

// ---------- a stand-in host page for local checks ----------

const hostStyle = readFileSync(join(HERE, "host-sim.css"), "utf8");
const stand = `<style>${hostStyle}</style>${PAGE_HEAD}<div class="layout" id="cyclotron"><div class="figure-side"><figure class="iso-figure"><div class="iso-plate" style="height:300px"><div class="iso-plate-corners"><span class="iso-plate-corner" data-corner="fig">Fig 1</span></div></div></figure></div><aside class="panel"><p class="eyebrow">stand-in</p><h2 class="dt-parthead">${C.PART_ONE}</h2><p class="lede">The cyclotron sits here on the real page.</p></aside></div>${MOUNT}`;
let html = k.pageHtml({ title: C.PAGE_TITLE, theme: process.argv.includes("--dark") ? "dark" : "light", body: stand, script: "", width: 1280 });
const fonts = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">';
html = html.replace("</head>", fonts + "</head>").replace("</main>", "</main>" + TAGS);
writeFileSync(join(OUT, "test.html"), html);

console.log("wrote dist: js", Math.round(script.length / 1024) + " KB, css", Math.round(PAGE_STYLE.length / 1024) + " KB");
