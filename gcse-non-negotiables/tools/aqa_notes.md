# The AQA course: notes

## Rules for this course

- The AQA pages are AQA GCSE Physics **8463** (the specification the author supplied, "AQA-8463-SP-2016"). Combined Science: Trilogy students use the same pages and skip everything badged **P**.
- **An AQA page borrows; it does not copy.** Each shared section on an AQA page is an entry in `tools/build_aqa.py` naming the Edexcel topic file and section it comes from. The app makes the copy when the page loads (`resolveBorrowed()` in `app.js`; "Courses and borrowed sections" in `SCHEMA.md`). To change the physics or a question, edit the Edexcel module as `REVISING.md` says and rebuild that topic: the AQA page follows. To change what AQA shows (order, spec reference, H / P tags, what is left out), edit `build_aqa.py`, then `python3 tools/build_aqa.py && python3 tools/build_manifest.py`.
- **Ids are shared.** A borrowed question has the same id on both courses, so a student's progress carries over and a `# ref` quoted from an AQA page names the Edexcel question. AQA-only sections use ids beginning `aq-` and must be unique across the whole site.
- **Tiers and Physics-only come from the AQA specification**, not from Edexcel's. Where they differ the entry sets `tags` (see the table below).
- **New AQA content needs approval first**, like any new section. The list at the end of this file was approved in full on 2026-12-18 and is written.
- **AQA-only sections live in `tools/aqa_new_<page>.py`**, one file a page: `PAGE`, `SECTIONS` (written with `revlib`, each with its `subtopic` and, optionally, `after`: the section it follows), `FACTS`, and optionally `TYPES` and `REMOVE` (borrowed sections it replaces). `build_aqa.py` puts them among the borrowed sections. They use AQA's symbols ($s$, $e$, $E_k$, $E_p$, $E_e$, $p$) and $g = 9.8$ N/kg. To revise one, edit the module and rebuild; the evidence for each is in `tools/aqa_evidence/new_<page>.md`.
- **Whose mark scheme.** A sentence that says what a mark scheme or report said and does not name the board is Edexcel's (each AQA page says so in "How to use this topic"). A sentence about AQA's marking names AQA, says in full what the scheme did, and gives no year or question number, because the AQA papers were read from Physics & Maths Tutor's topic packs, which do not say which series a question is from. Where an Edexcel statement shares a paragraph with an AQA one it is named as Edexcel's.
- **AQA adjustments live in `tools/aqa_adj_<page>.py`**, one file a page (two for Forces). Each holds `ADJ = {page: {section: {...}}}` with `replace` pairs (exact Edexcel text → AQA text), `omit`, `omit_parts`, `omit_facts`, `question_tags`, `tags`, `note`, `blurb`, `title`. `build_aqa.py` merges them into its entries and **fails if a replacement's text is no longer in the Edexcel section**, so an edit to an Edexcel module that touches an adjusted sentence shows up at the next build: bring the pair up to date. The evidence for every adjustment is in `tools/aqa_evidence/<page>.md`.
- **g.** The practice questions use 10 N/kg (the stored answers are Edexcel's). AQA prints the value in the question, usually 9.8 N/kg; the Energy and Forces pages say so in "How to use this topic", and no AQA text tells students to know 10.
- Edexcel is the default course. The switch is on the home page; the choice is kept in `localStorage["gcse-nn-course"]`.

## What was built (2026-12-18)

Nine AQA pages, as first built (all borrowed; the sections written for AQA since are under "The AQA-only sections"):

| Page | AQA | Sections | Sub-topic picker |
|---|---|---|---|
| `aqa-skills` | maths and working scientifically | 16 | none |
| `aqa-energy` | 4.1 | 24 | 4.1.1 · 4.1.2 · 4.1.3 |
| `aqa-electricity` | 4.2 | 33 | 4.2.1 to 4.2.5 |
| `aqa-particle-model` | 4.3 | 18 | 4.3.1 · 4.3.2 · 4.3.3 |
| `aqa-atomic-structure` | 4.4 | 18 | 4.4.1 to 4.4.4 |
| `aqa-forces` | 4.5 | 69 | 4.5.1 to 4.5.7 |
| `aqa-waves` | 4.6 | 33 | 4.6.1 · 4.6.2 · 4.6.3 |
| `aqa-magnetism` | 4.7 | 33 | 4.7.1 · 4.7.2 · 4.7.3 |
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

This table and the two after it record the first build, from the specification alone. The paper review that followed left out more, re-tagged more and dropped three more sections (`winch`, `upthrust-hard`, `earth-magnet`); the full list is in `tools/aqa_evidence/`.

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

## The AQA papers, and what they changed (2026-12-18)

At the author's request the Higher-tier AQA questions and mark schemes from 2018 onwards were downloaded from Physics & Maths Tutor's AQA topic pages and read against every AQA page except Skills: 35 question papers with their mark schemes (70 files; "Set B" 2018–2021, one file a topic, and "Set C" 2022–2024, one file a sub-topic; nothing before 2018 and no Foundation papers). The papers are AQA's copyright and are **not in this repository**. The files do not name the series, so evidence is cited as "Set-B Q3(a)" or "Set-C Red Shift Q2(a)".

How it was done, page by page: (1) a reviewer read every paper and scheme for the topic against the page and the specification and reported what was wrong for AQA, what AQA words differently, what is not on 8463, what is missing, and where tags disagree; (2) the same reviewer wrote the page's adjustment file; (3) a second reviewer, who had not seen the first one's reasoning, checked every changed sentence against the papers and the specification (the SOP's blind check); (4) the first reviewer fixed what the check found. The record of each change, with the scheme words quoted, and of each check finding is in `tools/aqa_evidence/`.

| Page | Text changes | Questions left out | Evidence file | The main things |
|---|---|---|---|---|
| Energy | 40 | 4 | `energy.md` | g given in the question; nine resources (geothermal, water waves) and "comparing is not on the spec" removed; "not 100% efficient" is allowed by AQA; how-it-generates material out; thermal-conductivity definition out |
| Electricity | 119 | 7 | `electricity.md` | 6-mark methods are marked in levels; series-parallel is not required practical 3; charging and spark wording; plates and uniform fields, bonding, lightning conductors out; $P = VI$ then $E = Pt$ |
| Particle model | 62 | 3 | `particle.md` | the displacement can is a method, not a trap; repeats are credited; "particles are closer together" first in the compression chain; required practical 1 without the melting-ice half; kelvin and upthrust-by-density out |
| Atomic structure | 112 | 6 | `atomic.md` | smoke-alarm half-life reason; gamma rays and "nuclei, not atoms" in fission; alpha scattering as repulsion; precautions for dose and for contamination; positron, β⁺, PET, moderator, fusion conditions, film badges out |
| Forces | 208 | 22 | `forces_1.md`, `forces_2.md` | "deformation" and "limit of proportionality"; vector-diagram and free-body marking; collisions first for atmospheric pressure; "apply the force further from the pivot"; "rate of change of momentum decreases" in safety features; centripetal force, lever classes, gear ratios, Archimedes out; `winch` and `upthrust-hard` dropped |
| Waves | 121 | 5 | `waves.md` | magnification is on AQA's sheet; convex / concave / diminished; AQA's uses and hazards; lens power, infrasound, TIR out; ripple-speed instruments; the refraction method is levelled |
| Magnetism | 115 | 10 | `magnetism.md` | the dynamo answer is the field chain; transformer starts with the changing field around the primary coil; "complete circuit", "generator effect"; the conversion mark in $F = BIl$; neutral points, hard and soft materials, $F = BIlN$ out; `earth-magnet` dropped |
| Space physics | 79 | 6 | `space.md` | "size" is AQA's word; the orbit chain in AQA's order; star stability and stage verbs; "stretched" out; geostationary and polar orbits, comets, CMB, Steady State, $z = \Delta\lambda/\lambda$ out |

Tags were re-set from the AQA specification wherever the papers or the check showed a mismatch; where a section mixes tiers or sciences the section is left untagged and its questions carry the tags. The per-question list is in each evidence file.

The independent check confirmed about 230 statements about AQA's schemes and specification and found no physics error. Its 37 errors were of five kinds: a claim about "AQA's mark schemes" that rested on one question; an Edexcel scheme left unnamed beside an AQA sentence; a tag the specification does not support; a title, checklist line or pointer left behind by a removal; and section numbers (T3, N6) that mean a different section on the AQA page (37 of those, now links by name). All were fixed or, where the checker was wrong or the point is the author's to rule on, recorded as left.

Two Edexcel faults turned up and were fixed in the modules: `t2-n7-q2` and `t2-kw-q4` explained their answers by "the last option" / "the first option", which the shuffle makes wrong.

## The AQA-only sections (2026-12-18)

The author approved the whole list at the end of this file. 47 sections were written (393 questions counting group parts, 273 flashcards, one calculation type, `aq-magnification`), one writer per page working from AQA's Higher papers and mark schemes and the specification, then a separate blind check of each page by an agent given only the finished JSON, `SCHEMA.md`, the specification and the papers. The blind checks recomputed every numeric answer and confirmed every AQA marking claim against its scheme: no stored answer and no correct index was wrong; about 100 findings were fixed (tolerances that let a wrong whole number or a $g = 10$ answer through, questions that repeated a worked example, claims that said "AQA's mark schemes" from one question, tags, two circuit drawings, hints that gave the answer). Each `tools/aqa_evidence/new_<page>.md` has the scheme words behind each section and an "After the independent check" table.

| Page | Sections now | Written for AQA (code: id) |
|---|---|---|
| `aqa-skills` | 20 | A1 `aq-equation-sheet` · A2 `aq-how-aqa-marks` · A3 `aq-required-practicals` · A4 `aq-ws-marks` |
| `aqa-energy` | 29 | E2 `aq-energy-insulation-practical` (P) · E3 `aq-energy-resources-compare` · E4 `aq-energy-science-limits` · E6 `aq-energy-elastic-chains` · E7 `aq-energy-power-context` |
| `aqa-electricity` | 38 | L1 `aq-el-rp3` · L2 `aq-el-mains-situations` · L3 `aq-el-fuse-led-diode` · L4 `aq-el-sensor-calcs` · L5 `aq-el-sphere-field` (P) |
| `aqa-particle-model` | 22 | M1 `aq-internal-energy` · M2 `aq-density-measurements` · M3 `aq-heating-graphs-compare` · M4 `aq-more-gas` (H P) |
| `aqa-atomic-structure` | 25 | R1 `aq-atomic-decay-grid` · R2 `aq-atomic-net-decline` (H) · R3 `aq-atomic-dose` (P) · R4 `aq-atomic-half-life-hazard` (P) · R6 `aq-atomic-timeline` · R7 `aq-atomic-tangent` (H) and `aq-atomic-chain-reaction` (P) |
| `aqa-forces` | 76 | F1 `aq-forces-centre-of-mass` · F2 `aq-forces-inertia` (H) · F3 `aq-forces-braking` · F4 `aq-forces-vt-squares` (H) · F5 `aq-forces-rp7-stopwatch` · F6 `aq-forces-resting-on-bottom` (H P) · F7 `aq-forces-chained-calculations` (P) |
| `aqa-waves` | 40 | W1 `aq-magnification-nn` (P, with the type) · W2 `aq-transparent-translucent` (P) · W3 `aq-black-body` (P) · W4 `aq-rp9-errors` (P) · W5 `aq-rp10-quality` · W6 `aq-ps-gap-trace` (H P) · W7 `aq-clouds-night` (H P) |
| `aqa-magnetism` | 35 | G1 `aq-mag-devices` (P) · G2 `aq-mag-two-equations` (H) · G3 `aq-mag-speaker-six` (H P), which takes the place of the borrowed `mic-vs-speaker` |
| `aqa-space` | 13 | S1 `aq-space-big-bang` · S2 `aq-space-not-understood` · S4 `aq-space-elements` · S5 `aq-space-compare-stars` · S6 `aq-space-orbit-calc` (all P) |

**Where a section differs from the approved list**, for the author to rule on:

- **Tags taken from the specification or the paper, not the list.** G1 is P (4.7.2.1 says "Physics only"; the list had no tag). M4 is H P (the paper printed its question "HT only"; the list had P). W5 has no P (required practical 10 is in 4.6.2.2, not Physics only; the list had P). F7 is P as a whole (moments and pressure are both Physics only). The tangent for activity is H (the paper printed it "HT only", and the specification's only tangent statement is Higher), which also hides its question on the unit Bq from Foundation.
- **R7 became two sections**, so the chain reaction (4.4.4, Physics only) can hide for Combined Science while the tangent stays.
- **R1 stands beside the borrowed `decays`**, which still carries the rules, gamma, neutron emission and the calculation types.
- **R2**: no AQA question in the files uses "net decline"; it is read as what is left compared with the start (1 : 8 after three half-lives).
- **A1** says "the equation sheet you are given" and never that an equation is recalled, following the standing rule. The 2016 specification's appendix lists 23 equations as recalled and 12 as given; the author should confirm the full sheet applies to his students' series.
- **Parts that rest on the specification alone** (no paper in the files set them) make no marking claim: E4; the thickness half of E2; the wire-length half of L1 and the diode method in L3; W1's calculation and W2; S4 and the dark matter and dark energy lines of S2; occupation and location in R3; the dangers of large decelerations and the force estimate in F3; the relay and bell in G1.
- **The papers' figures were not in the text files**, so every drawing and graph is new, built from the question and scheme wording. AQA's plain diode symbol (drawn here in a circle, as AQA draws the LED) was not seen in any paper and should be checked against AQA's symbol chart.
- **Albedo** is used in two W7 questions and defined in each stem, as AQA's question did; it is not a specification term.
- **Symbols.** The new sections use AQA's; the borrowed sections beside them still use Edexcel's (question 2 of the list is still open, as are questions 3 to 5).
- **Limits of the app met on the way**: a worked example, explain part, checklist line or flashcard cannot carry a tag (Physics-only or Higher lines inside a both-tier section say so in words); a question cannot carry a drawing (figures sit in a part above the practice); a group tagged H leaves an empty stem on Foundation (Higher questions are single questions); a wide table inside a question stem does not scroll on a phone (stems use two-column tables or lists).
- **Reported by the writers and not written** (not on the approved list): on Electricity, choosing the best thermistor from a graph, why a lamp's power does not quadruple when the pd doubles, switches adding parallel branches; on Particle model, the pressure–volume experiment as a practical; on Atomic structure, why beta or gamma would not work in a smoke alarm, identifying alpha by range from a count-rate graph; on Waves, the levelled compare on hearing and age, extrapolating a best-fit line; on Energy, charging lanes in the road and the minimum kinetic energy for a loop. AQA mixed-topic pages are also still unwritten.
- No AQA examiners' report and no Foundation paper has been read.
- **Humanizer pass (2026-12-18, at the author's request).** The prose of all nine `aqa_new_*.py` modules went through the author's humanizer skill: 145 strings changed (run-ups, one-line closers, contrasts split over two sentences, decorative bold labels). Left as they were: contrasts that correct a real student mistake or that a scheme draws, bold on credited words and on the walkthrough labels, quoted scheme and specification words, the author's chains, en dashes in compound names (velocity–time, P–S) and ranges, and the "N marks — one mark per row" heading that `revlib.mark_scheme` writes on every page of the site. No id, stored answer, tolerance, option, correct index, tag or graph changed (checked by script against the pushed version). The first push to `main` went out before this pass; the humanized text followed in the next commit.

Checks: `build_aqa.py` and `build_manifest.py` clean; `check_topic.js` passes on all nine AQA pages on both tiers (plain-text maths, every stored answer through the UI, KaTeX, phone width, booklet); a scan of the new sections for dead links, paper-set names, "recall" and stray backslashes is clean.

## Checks (the adjustment round)

- `python3 tools/build_aqa.py` (every replacement finds its text) and `python3 tools/build_manifest.py` (all 25 topic files pass, including the borrowing checks).
- `node tools/check_topic.js <aqa page> --filter Foundation` passes on all nine AQA pages after the adjustments, and on Edexcel `motion-and-forces`: every stored numeric and choice answer marks correct on Higher and on Foundation, no KaTeX errors, nothing wider than a 390 px screen, the booklet offers its notes mode. `check_topic.js` skips borrowed sections in its plain-text-maths step, so the AQA text's maths was checked by the reviewers and by a scan of the resolved pages for unbalanced `$`.
- A scan of the resolved AQA pages: no link to a section the page does not have, no "Topic N", "core practical", Edexcel specification number, paper set name or stale section number.
- Earlier, for the switch itself: the Edexcel pages `waves`, `energy-and-work` and `mixed-paper-1` and one A-level page pass; by hand in a headless browser the switch on the home page, the sub-topic picker, search within the AQA course, a `# ref` on an AQA page, and a link to an Edexcel page opened while AQA was chosen.

## Not done

- (Since done: the AQA-only sections, next heading.)
- **No AQA examiners' report was read** (aqa.org.uk is not reachable from here, and Physics & Maths Tutor's packs are questions and schemes only), and no Foundation paper.
- **The Skills page was not reviewed against papers** (there is no AQA topic for it).
- **Symbols.** AQA writes $s$ for distance ($W = Fs$, $v^2 - u^2 = 2as$), $e$ for extension ($F = ke$, $E_e = \tfrac{1}{2}ke^2$), $E_k$, $E_p$, lower-case $p$ for pressure, and $\Delta E = mc\Delta\theta$. The borrowed sections keep Edexcel's $x$, KE, GPE and $P$; each page says so. $E = IVt$ stays in one equation strip, one flashcard and the `ept` calculation type, beside a sentence saying AQA's sheet gives $P = VI$ and $E = Pt$.
- **"Stores and pathways".** Kept as the author's framing. AQA's schemes mark plain energy names ("gravitational potential energy is transferred to kinetic energy"); one distractor that AQA would have credited was changed.
- **Things an adjustment cannot reach**: flashcards, worked examples and explanation parts cannot be tagged (a few Higher or Physics-only ones show to everyone); a calculation type's Foundation/Higher badge is Edexcel's (`tx-power` shows on Foundation though transformers are Higher on AQA); drawings are Edexcel's (the symbol chart has no fuse; the field figure still shows parallel plates, with a caption saying AQA asks only for the isolated sphere).
- **Kept although not on 8463, for the author to rule on**: Sankey diagrams and the eight stores; the planet order, asteroid belt and "cleared its orbit"; fuse ratings, circuit breakers, double insulation, charging by induction and the electron–ion collision model; the electromagnet and falling-magnet investigations (not AQA required practicals); a three-sentence paragraph on radiation dose in `dangers` (Waves) and one on comparing planets, moons and satellites in `orbits`, both from the specification.
- **"closed circuit" became "complete circuit"** inside the author's induction chain on the AQA page only (AQA underlines "complete circuit"). The chains are otherwise word for word.
- The mixed-topic pages have no AQA version.

## The approved list: sections AQA needs that Edexcel does not have

Approved in full by the author on 2026-12-18 ("Write the whole list") and written the same day; see "The AQA-only sections" above. The list is kept as approved. The first list was drafted from the specification; this one has been revised against the papers. "Asked" says what the Higher papers (2018–2024) set; "spec only" means the specification has it and no paper in the files asked it. N = non-negotiable, T = tricky bit.

**Skills**

- A1 (N) The AQA equation sheet: choosing the right equation, in AQA's symbols ($s$, $e$, $E_k$, $E_p$, $p$). Replaces the Edexcel equation-list section. Asked in every paper: "Use the Physics Equations Sheet."
- A2 (T) How AQA marks: calculation marks go conversion, substitution, rearrangement, answer (a missed conversion costs one mark only; the unit or standard form is its own mark when asked); "ignore", "do not accept" and dependent marks; two- and three-level questions for 4 and 6 marks. With AQA's command words (Compare, Describe, Explain, Give, Estimate).
- A3 (N) The ten required practicals: one table saying what each is and where its section is.
- A4 (T) Working-scientifically marks set inside topic questions: peer review ("detects false claims / mistakes / bias"; "proves a theory" ignored), why a prediction counts as accurate, why theories change, resolution, zero error, random error, uncertainty as half the range, precision. Asked in Space, Waves, Particle model, Forces.

**Energy 4.1**

- E2 (T, P) Required practical 2, as AQA sets it: time for a fixed temperature drop; material, then thickness or number of layers ("do not accept thickness of material" as the control was one scheme's line). Asked.
- E3 (N) Comparing energy resources: use (transport, electricity, heating), reliability, environmental impact, with geothermal and water waves. Asked five times across the two sets. This is the largest gap on the page.
- E4 (T) "Science can identify the problem but not always solve it" (political, social, ethical, economic). Spec only.
- E6 (T) Elastic energy handed on to height or speed: the two 6-mark chained calculations ($E_e \to E_p$, $E_e \to E_k$). Asked.
- E7 (T) Power in context: the wind-turbine factor of eight, why true stair-climbing power is greater than the calculated value, the cyclist going uphill. Asked.
- Dropped from the first list: E1 (building walls: `insulation` already has it) and E5 (increasing efficiency: `efficiency-hard` has it, now tagged Higher).

**Electricity 4.2**

- L1 (T) Required practical 3: resistance and the length of a wire; resistors in series and in parallel (one paper used an ohmmeter). Asked; nothing on the page is this practical.
- L2 (N) Mains: "the electrician is earthed", a live wire with the switch open, a short-circuiting switch. Asked.
- L3 (N) Fuse and LED symbols in AQA's form, and the diode in required practical 4. Asked. Needs a new symbol drawing.
- L4 (T) Sensor-circuit calculations from a graph; inverse proportion shown by a constant product from three pairs of readings; answers in mW, ms, μC, kV and standard form. Asked.
- L5 (N, P) The field of an isolated charged sphere, with a drawing that has no parallel plates. Asked.

**Particle model 4.3**

- M1 (N) Internal energy: total kinetic and potential energy of the particles; heating raises the temperature or changes the state. Asked as an explanation question.
- M2 (T) Required practical 5 through measurement quality: resolution, zero error, eye position, thin string, precision. Asked.
- M3 (T) Heating graphs: comparing gradients and the lengths of the flat parts; a latent-heat experiment with "value too high / too low"; estimating a burner's power from $E = mL$. Asked.
- M4 (T, P) More gas pumped in at constant volume and temperature. Asked.

**Atomic structure 4.4**

- R1 (N) An AQA decay-equations section: alpha and beta on a mass-number / atomic-number grid, no beta-plus anywhere. Asked.
- R2 (T, H) Net decline as a ratio after a number of half-lives. Spec; one question.
- R3 (N, P) Radiation dose: the mSv calculation, and how dose depends on job and place. Asked.
- R4 (T, P) Half-life and hazard. Spec; partly in `choosing-source`.
- R6 (N) The discovery timeline (electron, nucleus, proton, neutron) as AQA asks it. Asked.
- R7 (T) Activity from the tangent to a number–time graph, with Bq as its own mark; drawing a chain reaction. Asked.
- Dropped: R5 (peer review) moves into A4.

**Forces 4.5**

- F1 (N) Centre of mass, and measuring weight with a newtonmeter. Asked (definition).
- F2 (N, H) Inertia. Asked.
- F3 (T) Braking: "work is done due to friction" ("friction" alone was ignored), the brakes' temperature, why large decelerations are dangerous; (H) estimating the force. Asked.
- F4 (T, H) Distance from a velocity–time graph by counting squares. Asked; `vt-graphs` and `graphs-hard` do not do it.
- F5 (T) Required practical 7 as AQA sets it: tension in the string as the force, acceleration from distance and time, uncertainty as half the range, the effect of tilting the runway. Asked.
- F6 (T, H, P) An object resting on the bottom of a liquid: weight, upthrust and normal contact force, and why the resultant is zero; the same liquid level in connected tubes. Asked.
- F7 (T) The two 6-mark chained calculations: moment → force → spring constant → $E_e$; $p = F/A$ → $p = h\rho g$. Asked.

**Waves 4.6**

- W1 (N, P) A `magnification` calculation type (the lens section itself now uses AQA's words). Asked.
- W2 (N, P) Transparent, translucent and opaque. Spec only.
- W3 (N, P) The perfect black body. Asked twice.
- W4 (T, P) Required practical 9 through its errors: "random", a named cause, uncertainty as half the range, protractor resolution. Asked three times.
- W5 (T, P) Required practical 10: risk, precision and resolution; AQA's own data has shiny black above matt white. Asked.
- W6 (T, H, P) The P–S time gap and distance; reading an ultrasound trace. Asked.
- W7 (T, H, P) Clouds at night and the Earth's temperature. Asked.

**Magnetism 4.7**

- G1 (T) Reading a diagram of an electromagnetic device and explaining how it works (a solenoid door lock was set; relay, bell). Asked; the paper did not mark it Physics only.
- G2 (T, H) The two-equation chains: $F = BIl$ with $F = ma$ or with a moment; turns ratio then power. 5 to 6 marks. Asked.
- G3 (T, H, P) The loudspeaker 6-mark question in AQA's form (current variations linked to the pressure variations of the sound wave), in place of the Edexcel microphone comparison. Asked.

**Space physics 4.8**

- S1 (N) The Big Bang and the expanding universe: "hot and dense" ("very small" alone is ignored); speed directly proportional to distance; "the furthest galaxies are moving the fastest", so the universe is expanding from one point; two galaxies' spectra against the Sun's. Asked in both sets. This is the largest gap on the page.
- S2 (T) What is not understood: expanding at an ever greater rate; dark matter and dark energy (they appear only as allowed examples of why theories change). Asked once.
- S4 (T) Where the elements come from. Spec only.
- S5 (T) The 6-mark "Compare" of the two life cycles, and reading a temperature–luminosity diagram (4 marks). Asked.
- S6 (T) The orbit calculation from a graph: complete orbits in 24 hours (round down). Asked.
- Dropped: S3 (the Milky Way is one sentence; `star-cycles` covers the Sun's formation).

**Flashcards**: four to eight for each new section, filed under it.

**Mixed-topic pages**: the papers show AQA sets other topics inside a question (waves and induction inside space questions; springs inside moments). AQA versions would come after the sections above.

Questions for the author:

1. Approve, cut or add to the list above.
2. Symbols: keep Edexcel's $x$, KE, GPE and $P$ with the note on each page, or make AQA versions of the sections that use them?
3. The "kept although not on 8463" list under "Not done": keep or cut each.
4. `tx-power` on Foundation, and the things that cannot be tagged: accept, or should the app let a flashcard or a part carry a tag?
5. Is a Skills page in front of 4.1 to 4.8 wanted, or should those sections be dropped from AQA?
