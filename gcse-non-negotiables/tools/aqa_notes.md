# The AQA course: notes

## Rules for this course

- The AQA pages are AQA GCSE Physics **8463** (the specification the author supplied, "AQA-8463-SP-2016"). Combined Science: Trilogy students use the same pages and skip everything badged **P**.
- **An AQA page borrows; it does not copy.** Each section on an AQA page is an entry in `tools/build_aqa.py` naming the Edexcel topic file and section it comes from. The app makes the copy when the page loads (`resolveBorrowed()` in `app.js`; "Courses and borrowed sections" in `SCHEMA.md`). To change the physics or a question, edit the Edexcel module as `REVISING.md` says and rebuild that topic: the AQA page follows. To change what AQA shows (order, spec reference, H / P tags, what is left out), edit `build_aqa.py`, then `python3 tools/build_aqa.py && python3 tools/build_manifest.py`.
- **Ids are shared.** A borrowed question has the same id on both courses, so a student's progress carries over and a `# ref` quoted from an AQA page names the Edexcel question. AQA-only sections, when they are written, use ids beginning `aq-` and must be unique across the whole site.
- **Tiers and Physics-only come from the AQA specification**, not from Edexcel's. Where they differ the entry sets `tags` (see the table below).
- **New AQA content needs approval first**, like any new section: the draft list is at the end of this file. Nothing on it has been written.
- **Mark-scheme wording on these pages is Edexcel's.** Every "the mark scheme gave…" sentence in a borrowed section cites an Edexcel 1PH0 paper. Each AQA page says so in "How to use this topic". No AQA mark scheme or examiners' report has been read for these pages (see "Not done").
- Edexcel is the default course. The switch is on the home page; the choice is kept in `localStorage["gcse-nn-course"]`.

## What was built (2026-12-18)

Nine AQA pages, all borrowed:

| Page | AQA | Sections | Sub-topic picker |
|---|---|---|---|
| `aqa-skills` | maths and working scientifically | 16 | none |
| `aqa-energy` | 4.1 | 24 | 4.1.1 · 4.1.2 · 4.1.3 |
| `aqa-electricity` | 4.2 | 33 | 4.2.1 to 4.2.5 |
| `aqa-particle-model` | 4.3 | 18 | 4.3.1 · 4.3.2 · 4.3.3 |
| `aqa-atomic-structure` | 4.4 | 18 | 4.4.1 to 4.4.4 |
| `aqa-forces` | 4.5 | 71 | 4.5.1 to 4.5.7 |
| `aqa-waves` | 4.6 | 33 | 4.6.1 · 4.6.2 · 4.6.3 |
| `aqa-magnetism` | 4.7 | 34 | 4.7.1 · 4.7.2 · 4.7.3 |
| `aqa-space` | 4.8 | 8 | 4.8.1 · 4.8.2 |

Within a page the non-negotiables come first and the tricky bits second, each in AQA spec order. Each section's kicker is its AQA reference (and the required practical, "RP 5", where it is one).

Where the Edexcel material went:

| Edexcel page | AQA page(s) |
|---|---|
| Topic 1 Key concepts | Skills (not the equation list or the command words: see "Left out") |
| Topic 2 Motion and forces | Forces 4.5.6 and 4.5.7; weight to 4.5.1.3 |
| Topics 3 and 8 Energy | Energy 4.1; work done to Forces 4.5.2 |
| Topic 4 Waves | Waves 4.6.1 |
| Topic 5 Light and EM | Waves 4.6.1.3, 4.6.2 and 4.6.3 |
| Topic 6 Radioactivity | Atomic structure 4.4 |
| Topic 7 Astronomy | Space physics 4.8; weight on other bodies to Forces 4.5.1.3 |
| Topic 9 Forces and their effects | Forces 4.5.1 and 4.5.4; lubrication to Energy 4.1.2.1 |
| Topic 10 Electricity | Electricity 4.2.1 to 4.2.4 |
| Topic 11 Static | Electricity 4.2.5 |
| Topic 12 Magnetism | Magnetism 4.7.1 and 4.7.2 |
| Topic 13 Induction | Magnetism 4.7.3; the National Grid to Electricity 4.2.4.3 |
| Topic 14 Particle model | Particle model 4.3; thermal insulation to Energy 4.1.2.1 |
| Topic 15 Forces and matter | Forces 4.5.3 and 4.5.5; energy in a spring also on Energy 4.1.1.2 |

One section is on two pages because the specification has it twice: the energy stored in a spring (4.1.1.2 and 4.5.3). Specific heat capacity is in the specification twice as well (4.1.1.3 and 4.3.2.2) but is on the Particle model page only, because the Edexcel section teaches it together with latent heat.

### Left out of the AQA course (Edexcel-only content)

| Edexcel section | Why |
|---|---|
| `key-concepts/equation-sheet` | It is Edexcel's equation list, with Edexcel's symbols. AQA needs its own (draft list, A1). |
| `key-concepts/command-words` | Written from Edexcel papers ("Edexcel says Discuss, not Evaluate"). AQA needs its own (A2). |
| `light-and-em/tir`, `tir-hard` | Total internal reflection and the critical angle are not in 8463. |
| `light-and-em/lenses` | Built round the power of a lens, which AQA does not have. Lens ray diagrams (`lens-diagrams`) are kept. AQA needs its own lens basics with magnification (W1). |
| `light-and-em/planning-light` | Half of it is the critical-angle practical. |
| `particle-model/kelvin-nn`, `kelvin-traps` | No kelvin scale or absolute zero in 8463. |
| `radioactivity/pet-scanners` | Not in 8463. |
| `astronomy/big-bang`, `cmb-decides` | Built on Steady State against Big Bang with the CMB deciding. 8463 has the Big Bang with red-shift as its evidence (S1). |
| `astronomy/solar-system-models` | Geocentric and heliocentric models are not in 8463. |
| `astronomy/observing`, `space-telescopes` | Not in 8463. |
| `astronomy/redshift-argument` | Its argument is "red-shift alone does not decide between the two theories". |
| `static-electricity/earthing`, `static-uses`, `static-dangers`, `fuelling-question`, `sprayers-explain` | 8463 static is charging, forces, sparking and fields; no uses or dangers. |
| Both mixed-topic pages | They are built on the blends Edexcel's two papers set. AQA splits its papers differently (Paper 1 is 4.1 to 4.4, Paper 2 is 4.5 to 4.8). |

### Left out of a borrowed section

| Section | Questions and cards left out | Note shown on the AQA page |
|---|---|---|
| `keywords-particle` | `pm-kw-q3`; 2 cards | no absolute zero or kelvin scale |
| `atom` | `ra-n1-q5` | no positron |
| `radiation-types` | none | no beta-plus |
| `decays` | `ra-n6-q2`, `ra-n6-q4`; 1 card | alpha and beta-minus equations only |
| `uses-radioactivity` | none | no PET scanners |
| `keywords-radioactivity` | 1 card | no positron |
| `sound-ear` | `wv-n8-q4`; the infrasound worked example; 1 card | no infrasound |
| `keywords-waves` | `wv-kw-q3` | no infrasound |
| `keywords-light` | `le-kw-q5`, `q7`, `q8`; 3 cards | no critical angle, TIR or lens power |
| `orbits` | none | geostationary and polar orbits are not named by AQA |
| `redshift` | `as-n5-q5` (a calculated red-shift) | none |
| `keywords-astronomy` | `as-kw-q3`, `q4`; 2 cards | no CMB, Steady State or geostationary |

The notes are one line each, shown as a first part headed "For AQA". They are needed because a definition table cannot have a row removed by borrowing: the row stays, and the note says to leave it. **The author has not seen these lines**; they are in `build_aqa.py` (`note=`).

### Tags changed for AQA

| Section | Edexcel | AQA | From the specification |
|---|---|---|---|
| `free-body` | both tiers | H | 4.5.1.4: free body diagrams and resolving are HT only |
| `curved-graphs` | both tiers | H | 4.5.6.1.4: tangent to a distance–time graph is HT only |
| `depth-density`, `upthrust-floating`, `upthrust-hard`, `floating-words` | P | H P | 4.5.5.1.2 is HT only |
| `force-momentum` | H | H P | 4.5.7.3 is Physics only |
| `weight-elsewhere-nn`, `weight-hard` | P (they sit in Astronomy) | both | 4.5.1.3 is for everyone |
| `background`, `uses-radioactivity` | both | P | 4.4.3 is Physics only |
| `radiation-practical` | P | both | Required practical 10 is in Trilogy too |
| `circular-orbits`, `orbit-explain` | P | H P | 4.8.1.3: the circular-orbit explanations are HT only |
| `dc-motor` | H P | H | 4.7.2.3 is HT, not Physics only |
| every induction section, `speaker-microphone`, `transformer-power`, `keywords-induction` | mixed | H P | 4.7.2.4 and all of 4.7.3 are HT and Physics only |

Not changed, and for the author to rule on:

- The calculation type `standard-form` is Higher on the Edexcel site and stays Higher here. AQA expects standard form on both tiers (MS 1b).
- `wave-refraction` and `refraction-explain` are both tiers here. In 8463 the wave-front explanation of refraction is HT only (4.6.2.2); the sections mix it with both-tier material.
- `absorb-transmit` (H in Edexcel) matches 4.6.2.2 HT. `thermal-balance` (H P) matches 4.6.3.2.
- `braking-v-squared` stays P: 4.5.6.3.1 has a Physics-only estimate of stopping distance over a range of speeds. The $v^2$ idea itself (4.5.6.3.4) is for everyone.
- Single questions inside both-tier sections carry Edexcel's H tags. `questionTags` in `build_aqa.py` can re-tag any of them; none has been.

### Wording changed by rule

`build_aqa.py` gives every AQA page one `replace` list:

- links: `#key-concepts/planning-practical` and the like point at the AQA page that has the section;
- "core practical" becomes "required practical";
- "Topic 2", "Topic 14"… in cross-references become "the Forces topic", "the Particle model topic"…;
- ten sentences that name Edexcel are reworded entry by entry ("Edexcel writes distance as $x$" becomes "This page writes distance as $x$ (the AQA equation sheet writes $s$)").

After these, a scan of all nine resolved pages finds no "Edexcel", "Topic N" or "core practical".

## Checks

- `python3 tools/build_manifest.py`: all 25 topic files pass, including the borrowing checks.
- `node tools/check_topic.js <aqa page> --filter Foundation` passes on all nine pages: every stored numeric and choice answer marks correct on Higher and on Foundation (Forces alone is 330 numeric and 132 choice), no KaTeX errors, nothing wider than a 390 px screen, the booklet offers its notes mode.
- The same script passes on the Edexcel pages `waves`, `energy-and-work` and `mixed-paper-1` and on one A-level page after the app change.
- By hand in a headless browser: the switch on the home page, the sub-topic picker, search within the AQA course, a `# ref` on an AQA page, and a link to an Edexcel page opened while AQA was chosen (it switches course).

## Not done

- **No AQA mark scheme or examiners' report was read.** This environment cannot reach aqa.org.uk, and the author's question database is Edexcel only. So SOP steps 2 and 5 have not been done for AQA, and no AQA page claims anything about AQA marking.
- **Symbols.** AQA writes $s$ for distance in $W = Fs$ and $v^2 - u^2 = 2as$, $e$ for extension in $F = ke$ and $E_e = \tfrac{1}{2}ke^2$, and $E_k$, $E_p$. The borrowed sections use Edexcel's $x$, KE and GPE. Each AQA page says so in "How to use this topic". Changing them needs AQA versions of those sections or the author's ruling that the equation sheet makes it harmless.
- **"Stores and pathways".** The energy sections teach Edexcel's eight stores and four pathways. AQA's specification names stores and says energy is transferred by heating, by work done by forces and by work done when a current flows; it does not use the word "pathway".
- **No blind re-check by a separate agent**: no physics or answer was written or changed.
- The Edexcel pages' lede and "how to use" text were not touched.

## Draft for approval: sections AQA needs that Edexcel does not have

Nothing below is written. For each, the specification reference and what it would hold. N = non-negotiable, T = tricky bit.

**Skills**

- A1 (N) The AQA equation sheet: choosing the right equation, in AQA's symbols. Replaces the Edexcel equation-list section.
- A2 (T) AQA command words. Needs AQA papers to write honestly.
- A3 (N) The ten required practicals: one table saying what each is and where its section is.

**Energy 4.1**

- E1 (N) Thermal conductivity and how fast a building cools: wall thickness and conductivity (4.1.2.1). The two borrowed insulation sections mention conductivity but not the building.
- E2 (T, P) Required practical 2: thermal insulators, both halves (the material; the thickness or number of layers).
- E3 (N) Comparing energy resources: what each is used for (transport, electricity, heating), reliability, environmental impact (4.1.3). The Edexcel page deliberately stops at trends.
- E4 (T) "Science can identify the problem but not always solve it": the 4.1.3 evaluate question (political, social, ethical, economic).
- E5 (T, H) Ways to increase the efficiency of an intended transfer (4.1.2.2), if `efficiency-hard` does not already do it in AQA's terms.

**Electricity 4.2**

- L1 (T) Required practical 3: resistance and the length of a wire at constant temperature; resistors in series and in parallel.
- L2 (N) Check of `mains` against 4.2.3.2: why a live wire is dangerous with the switch open; the danger of any connection between live and earth. Add only what is missing.

**Particle model 4.3**

- M1 (N) Internal energy: the total kinetic and potential energy of the particles; heating raises the temperature or changes the state (4.3.2.1). Edexcel mentions it in passing.

**Atomic structure 4.4**

- R1 (N) An AQA version of the decay-equations section: alpha, beta, gamma and neutron emission, with no beta-plus anywhere.
- R2 (T, H) Net decline as a ratio after a number of half-lives (4.4.2.3).
- R3 (N, P) Radiation dose: sieverts and millisieverts, and how background dose depends on job and place (4.4.3.1; the same unit comes up in 4.6.2.3).
- R4 (T, P) Half-life and hazard: why a short or a long half-life changes the risk (4.4.3.2).
- R5 (T) Why findings on the effects of radiation are published and peer reviewed (4.4.2.4).

**Forces 4.5**

- F1 (N) Centre of mass, and measuring weight with a newtonmeter (4.5.1.3).
- F2 (N, H) Inertia (4.5.6.2.1).
- F3 (T) Braking: work done by friction, the brakes' temperature, why large decelerations are dangerous; (H) estimating the force in a typical stop (4.5.6.3.4).
- F4 (T, H) Distance from a velocity–time graph by counting squares (4.5.6.1.5), if `vt-graphs` and `graphs-hard` do not do it.

**Waves 4.6**

- W1 (N, P) Lenses for AQA: convex and concave, principal focus, focal length, the two lens symbols, real and virtual; magnification = image height ÷ object height, with a new calculation type `magnification`.
- W2 (N, P) Transparent, translucent and opaque, with specular and diffuse reflection (4.6.2.6). `reflection` has specular and diffuse; nothing has translucent.
- W3 (N, P) The perfect black body (4.6.3.1).
- W4 (T, P) Required practical 9 in AQA's form: reflection from different surfaces, refraction by different substances.

**Magnetism 4.7**

- G1 (T, P) Reading a diagram of an electromagnetic device (relay, electric bell) and explaining how it works (4.7.2.1).

**Space physics 4.8**

- S1 (N) The Big Bang and the expanding universe, AQA's way: red-shift is the evidence; the universe began very small, hot and dense. No Steady State, no CMB.
- S2 (T) What is not understood: supernova observations since 1998 (galaxies receding ever faster), dark matter, dark energy.
- S3 (N) The Milky Way, and how the Sun formed from a nebula (4.8.1.1), if `solar-system` and `star-cycles` leave a gap.
- S4 (T) Where the elements come from: fusion in stars up to iron, heavier elements in a supernova, which also scatters them (4.8.1.2).

**Flashcards**: four to eight for each new section, filed under it.

**Mixed-topic pages**: AQA versions would need AQA papers (see "Not done").

Questions for the author:

1. Approve, cut or add to the list above.
2. Should the sections that stay Edexcel-flavoured (symbols, "pathways", Edexcel mark-scheme sentences) get AQA versions, or is the note on each page enough?
3. Is a Skills page in front of 4.1 to 4.8 wanted, or should those sections be dropped from AQA?
4. The one-line "For AQA" notes: keep, reword or remove.
