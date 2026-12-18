# `aqa-particle-model`: AQA adjustments applied

File written: `gcse-non-negotiables/tools/aqa_adj_particle.py` (page id `aqa-particle-model`). 55 replace pairs, 3 questions omitted, 2 flashcards omitted, 2 titles, 1 blurb, 1 note. No tag changes.

`python3 tools/build_aqa.py` reports nothing for this page's sections ("wrote aqa-particle-model.json: 18 sections"). Every find occurs exactly once in its source section. Each changed string was re-read after applying the pairs in Python: no broken tags, no unbalanced `$`.

Short names for the evidence: **B** = Set-B Particle Model of Matter (H); **C-CoS** = Set-C Changes of State and The Particle Model; **C-IE** = Set-C Internal Energy and Energy Transfers; **C-P** = Set-C Particle Model and Pressure; **spec** = `aqa/body.txt`.

## What changed

| Section | What changed (old → new) | AQA evidence |
|---|---|---|
| `three-states` | Gas row of the table and the gas flashcard: added "with a range of speeds". | B Q4(a): "The particles move in random directions." "The particles move with a range of speeds." |
| `density-nn` | Blurb: "…unless the question says otherwise — and for sensible rounding." → ends at "otherwise." | No significant-figures mark in any of the 12 calculations. B Q8(a): "m = 27 600 (kg); allow an answer of 28 000 (kg) or 2.8 × 10⁴ (kg)"; B Q3(c): "p = 67.5 (kPa); allow 68 (kPa)". |
| `density-practical` | Blurb: "When the question gives you a measuring cylinder, describe that method: in 2023 a displacement can scored nothing." → "An object too big for the cylinder goes in a displacement can, and the water that overflows is measured." | spec RP 5: "by a displacement technique for irregularly shaped objects". B Q2(a): "The student determined the volume of each fruit using a displacement can and a measuring cylinder." Scheme: "balance / scales". |
| `density-practical` | Explanation: the sentence that a "displacement (Eureka) can … scored nothing" removed; in its place two sentences describing the displacement-can method as AQA's. The Edexcel sentence about mass, spillage and the meniscus being ignored is kept, without "repeat and average". | As above; and B Q7(a) for repeats (below). |
| `density-practical` | Table: "a ruler (or vernier callipers)" → "a ruler (or a micrometer or vernier callipers, which have a higher resolution)". | spec RP 5: "a ruler, micrometer or Vernier callipers". B Q5(a): "metre rule has a lower resolution … so is less accurate (than the micrometer screw gauge)". |
| `density-practical` `pm-n3-q1` | Model answer: the closing sentence "The mark scheme ignored \"repeat and average\"." removed. | B Q7(a): "any two from: calculate a mean; reduces the effect of random errors (reduces human error is insufficient); identify / remove anomalies". B Q2(d): "repeat readings (of volume) need taking (of each fruit) to show that the readings are close together". |
| `density-practical` `pm-n3-q5` | Explanation: "In 2019 and 2023 the mark schemes for the density method ignored 'repeat the readings' on its own; …" → keeps the reason for the right option and adds that AQA's schemes credit repeats (mean, random errors, anomalies). Options and correct index unchanged. | B Q7(a), as above. |
| `density-practical` flashcard | "The eureka-can trap?" / "…a displacement can scored nothing there." → "Volume of an irregular solid too big for a measuring cylinder?" / the displacement-can method. | B Q2(a); spec RP 5. |
| `thermal-equations` | "the same in °C or K" removed from the blurb, the table and one flashcard ("in °C"). | spec 4.3.2.2: "temperature change, ∆θ, in degrees Celsius, °C". No kelvin in 8463. |
| `shc-slh-defined` | "The difference (14.7):" → "The difference:". | Edexcel specification number. AQA: 4.3.2.3 "distinguish between specific heat capacity and specific latent heat". |
| `gas-pressure` | "(14.12)", "(14.13)" removed. | Edexcel specification numbers (AQA 4.3.3.1). |
| `gas-pressure` | Heating chain in the explanation, checklist, worked step 2, `pm-n9-q4` model and one flashcard: "faster → more often and harder → greater total force" → "higher mean kinetic energy (faster) → more collisions with the walls each second → greater force in each collision → greater force on the same area → pressure increases". | B Q4(c): "particles would have a higher (mean) kinetic energy — allow … higher (mean) speed" / "(so) increased number of collisions with the walls of the balloon per second" / "greater forces exerted in collisions" / "greater force exerted on same area". C-P Q2(c) the same four marks. |
| `gas-pressure` | Added one sentence: AQA's mark schemes do not accept "the particles vibrate more" for a gas. | B Q4(c): "do not accept particles vibrate more". B Q6(a): "do not accept particles vibrating". |
| `gas-pressure` `pm-n9-q5` | A wrong option, "The mean size of the momentum of the particles" → "The mean kinetic energy of the particles". Correct option and index unchanged. | spec: "4.5.7 Momentum (HT only)"; the section is both tiers. |
| `compressing-gas` | "(14.16P, 14.17P)", "(14.18P)", "(14.19P)" removed; `pm-n11-q4` explanation "14.17P: a net force…" → "The pressure of a gas produces a net force at right angles to any surface." | Edexcel numbers. spec 4.3.3.2: "The pressure produces a net force at right angles to the wall of the gas container (or any surface)." |
| `compressing-gas` | Volume chain (explanation, `pm-n11-q3` model, flashcard): "particles are closer together" put first; "larger total force on a smaller area" added. | C-P Q1(a): "(air) particles are closer together" (1); "(so) frequency of collision between air particles and syringe walls increased — do not credit MP2 if linked to an increase in kinetic energy" (1); "larger (total) force on a smaller (surface) area — allow larger force per unit area" (1). |
| `keywords-particle` | Checklist: "Define gas pressure, absolute zero, the kelvin scale and a thermal insulator" → "Define gas pressure and a thermal insulator". | No kelvin or absolute zero in spec 4.3. |
| `density-hard` | Upthrust route removed: the paragraph "The upthrust route…", the group `pm-t2-q3` (a, b, c) omitted, the flashcard "Volume from an upthrust?" omitted, the words "or from an upthrust" in the checklist and blurb. | spec 4.5.5.1.2 "(HT only)", in 4.5.5 "(physics only)": upthrust is described from the pressure difference only; no "weight of fluid displaced". No question in the files uses it. |
| `density-hard` | Blurb: "And the rounding mark is real." removed. | As `density-nn`. |
| `density-plan` | Title: "…the 6-mark method, and the eureka-can trap" → "Planning the density practical: the method, and mass against volume". | B Q2(a); spec RP 5. |
| `density-plan` | Blurb and explanation: "a displacement can scored nothing" removed; the displacement-can method stated as AQA's. `pm-t3-q2` omitted (its stored answer is "scores nothing"). | B Q2(a); spec RP 5. |
| `density-plan` | Worked step 6, `pm-t3-q1` row 7, `pm-t3-q5` model: "repeat and average is ignored" removed; row 7 and step 6 now give the reasons AQA credits. | B Q7(a), B Q2(d). |
| `water-practical` | Title → "The specific heat capacity required practical: the method with an electric heater". Blurb rewritten for required practical 1 (no "two halves"). Note added: the practical is for "one or more materials"; this section uses water. | spec 4.1.1.3: "Required practical activity 1: investigation to determine the specific heat capacity of one or more materials." |
| `water-practical` | Melting-ice half removed: its paragraph, the group `pm-t6-q2` (a, b), the flashcard "Melting-ice half of the practical shows?"; the checklist line became "Say how to reduce the energy transferred to the surroundings, and what that energy does to the value of $c$". | Same; melting ice is in 4.3.2.3 only as "Perform an experiment to measure the latent heat of fusion of water", not in RP 1. |
| `water-practical` | "$E = I V t$" → "$P = V I$, then $E = P t$" in the equation strip, step 4 of the table, worked step 4, `pm-t6-q1` row 2 and one flashcard. The sentence reporting the Edexcel 2024 scheme is left as written. | spec: "P = V I", "E = P t", "E = Q V"; no $E = IVt$. |
| `water-practical` | Table row 7 and `pm-t6-q1` row 6: "repeat the readings is ignored" removed; row 7 now says to repeat and calculate a mean. | B Q7(a). |
| `explaining-pressure` | Temperature row of the table and `pm-t7-q1` model in AQA's words; volume row and `pm-t7-q2` model gain "closer together" and "larger total force on a smaller area". | B Q4(c); C-P Q1(a), Q2(c). |
| `work-on-gas` | Step 1 and the flashcard gain "so its internal energy increases"; the quoted Edexcel statement "14.20P" replaced by what AQA 4.3.3.3 says. | spec 4.3.3.3: "Doing work on a gas increases the internal energy of the gas and can cause an increase in the temperature of the gas." B Q7(e): "work is done on the air (in the tyre)" / "so the temperature (of the air) increases". |

## Not applied

- **A: the 6-mark framing** (`density-plan` "6-mark method", `pm-t3-q1` "one mark per row below, any 6 of the 7", `water-practical` "The 2024 levels"). No 6-mark question and no RP 1 question is in the files, so there is no AQA wording to put in its place. Left as Edexcel statements.
- **A: "write the rearranged equation first, then substitute"** (`density-hard`). Not wrong for AQA; a correct answer scores full marks. AQA's substitution-then-rearrangement order and its three-mark split belong in new text (draft list A1).
- **A/F: Edexcel sentences about rounding** (`density-nn` "Rounding: the June 2025 report…", `density-hard` trap table, `pm-t2-q4`, one flashcard). They report what an Edexcel report said and AQA does not contradict the advice. Only the two claims that marks depend on rounding were removed.
- **B: "thermal store … its internal energy"** in `shc-slh-defined`. Both terms are there; reordering is the author's call with M1.
- **B: zeroing the balance** as an accuracy point. AQA's "ignore zero the balance" is for a question about correcting a zero error after the readings; the page's advice is for before them. Needs new content (zero error), not a rewording.
- **B: "average" for "mean"** in sentences not otherwise changed (`gas-pressure` worked step 1). AQA allows both.
- **C: `keywords-particle` table rows for absolute zero and the kelvin scale.** A table row could be deleted by `replace`, but the existing "For AQA" note tells students to leave those rows and a note cannot be removed from an adjustments file. Rows and note left as they are; only the checklist was fixed. If the author prefers, delete the two rows and the note together in `build_aqa.py`.
- **C: "thermal insulator"** row, checklist word and flashcard in `keywords-particle`. It is AQA content (4.1.2.1), only on another page. Low cost to keep.
- **C: "deposition"** in `changes-of-state`. One word; not in 4.3.1.2's list. Low cost to keep.
- **C: momentum in the explanation of `gas-pressure`** ("the particle's momentum is changed"). AQA's own scheme allows "greater rate of change of momentum". Kept; only the option in `pm-n9-q5` was changed.
- **C: the balloon whose volume changes** (`explaining-pressure` worked example, `pm-t7-q4`). Beyond "held at constant volume" but no AQA evidence against it.
- **E: no tag changes were needed** once `pm-t2-q3` was omitted. The calculation type `boyle` should carry P if it does not inherit it from its section; that could not be seen or set from here.
- **F: the two-step "constant = pV" layout.** New teaching, not a rewording.
- **D and H**: nothing added, as instructed.

## Sections to drop

None. `water-practical` stands as an electric-heater method for water once the melting-ice half is out.

## Symbols

- $\Delta Q = m c \Delta\theta$ and $Q = m L$ on the page; AQA's sheet has $\Delta E = m c \Delta\theta$ and $E = m L$.
- $P_1 V_1 = P_2 V_2$ with a capital $P$ on the page; AQA writes $p V = \text{constant}$ with a lower-case $p$ (capital $P$ is power on AQA's sheet, and the page uses $P$ for power in `heating-cooling-graphs` and `water-practical`).
- $KE = \tfrac{1}{2} m v^2$ in `gas-pressure`; AQA writes $E_k$.

## Found wrong on the Edexcel page itself

None found. Two things to know: `title` is not in APPLY.md's list of keys but `build_aqa.py` accepts it (`ADJ_VALUES`), and it was used for `density-plan` and `water-practical`. Running `build_aqa.py`, as instructed, rewrote `data/aqa-particle-model.json`.

## Summary

55 replacements across 12 sections; 3 questions omitted (`pm-t2-q3`, `pm-t3-q2`, `pm-t6-q2`, the first and last being groups); 2 flashcards omitted and 1 rewritten; 2 titles, 1 blurb and 1 note set; no tag changes. No id, stored answer, tolerance or correct index changed.

Unsure about:

- The displacement-can method is described in two sentences of my own wording (fill to the spout, collect the overflow in a measuring cylinder). The AQA files name the apparatus but do not describe the method.
- The `water-practical` note says the same measurements work for any material. That follows from the specification's "one or more materials"; no AQA question on required practical 1 was available to check the wording against.
- The rewritten displacement-can flashcard is close to a new card.
- The kelvin rows in `keywords-particle` are still there, with their note.

## After the independent check

The file now has 62 replace pairs. `build_aqa.py` names none of this page's sections; every find occurs once; each string changed this time was re-read.

- **Error 1** (`density-practical`, `density-plan`: "AQA's practical uses a displacement can"): the checker is right. The specification says only "a displacement technique", and the can appears in one question stem with no method in its scheme. Fixed: both places now read "An object too big for the measuring cylinder goes in a <b>displacement can</b>: …", with no attribution to AQA.
- **Error 2** (`gas-pressure`: "AQA's mark schemes do not accept 'the particles vibrate more' for a gas"): right; one gas question says so (Set-B Q4(c)), the other is about water. Fixed: "Write that the particles of a gas move faster. In one AQA question about a gas that was heated, the mark scheme did not accept 'the particles vibrate more'."
- **Error 3** (`pm-n3-q5` explanation, `density-plan` worked step 6: "AQA's mark schemes credit repeats because…"): right; the three reasons are from one question on a pressure–volume experiment. Fixed in both: "Repeat the readings and calculate a mean. In an AQA question that asked why repeat readings give more accurate data, the mark scheme gave three reasons: …".
- **D1** (`water-practical` blurb "The marks are for…"): fixed, now "What an answer needs is the temperature change, the energy supplied, and how $c$ comes out of them."
- **D2** (unnamed Edexcel citations beside AQA sentences): fixed in the three strings. `density-practical`: "Edexcel's June 2023 report (Q3(d), …" and "Edexcel's June 2024 mark scheme (Q3(d)) had students…". `density-plan`: "Edexcel's June 2023 report: …". `water-practical`: "Edexcel's June 2024 mark scheme (Q9(d), 6 marks): …".
- **D3** (`density-plan` blurb "wants the measuring-cylinder method"): fixed, now "A method question on density wants named apparatus, the readings and the subtraction."
- **D4** (`pm-t6-q2` and the melting-ice card dropped, not moved): left. An adjustments file can omit a question but cannot move one to another section. `heating-cooling-graphs` still has the ice graph. For the author: keep `pm-t6-q2` by moving it in the Edexcel module, or accept the loss on AQA.
- **D5** ("6 marks — one mark per row"): fixed in `pm-t6-q1`, whose first line contradicted its last; it now reads "6 marks — the points an answer needs." Left in `pm-t3-q1` ("any 6 of the 7" is the author's seven-step recipe and nothing in that answer contradicts it; no AQA six-mark question is in the files).
- **D6** (`density-hard` table, bare "2024 Q3(a):" references): left. Not introduced by the adjustments, and FIX.md says not to hunt for Edexcel statements in text not otherwise changed. The string holds no AQA sentence.
- **D7** (the displacement-can method as new teaching): left as it is, now without the AQA attribution. The coordinator's decision was that the can is AQA's method and the "scored nothing" claims are reversed; two sentences and the turned-round flashcard are the least that does that. The author may prefer to drop the flashcard (`omit_facts: ["eureka-can trap"]`).
- **D8** ($P$ for power and for pressure): left; a wholesale symbol matter, listed under "Symbols".
- **D9 and the coordinator's extra** (`keywords-particle`): fixed. The Absolute zero and Kelvin scale rows are deleted with one replace pair and the section's note is set to "" (the built entry now has no note). The note said nothing else.
- **D10** (tags; the `boyle` type): nothing to change in this file.
- **Titles** (FIX.md step 4): no part title needed changing. `water-practical`'s part "The 2024 levels" still fits its text, which now names Edexcel.
- **Section numbers**: does not apply to this page.
