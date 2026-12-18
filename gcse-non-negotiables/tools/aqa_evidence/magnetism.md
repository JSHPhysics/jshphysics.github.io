# aqa-magnetism: adjustments applied

File written: `gcse-non-negotiables/tools/aqa_adj_magnetism.py` (page id `aqa-magnetism`, 23 sections adjusted).
Check run: `python3 tools/build_aqa.py` reports nothing for `aqa-magnetism`. Every pair was then applied in Python to the source section and the changed strings re-read (HTML balanced, `$` balanced, no literal backslashes).

Paper short names: **B** = Set-B Magnetism and Electromagnetism (H) MS; **C-Ind** = Set-C Induced Potential, Transformers and the National Grid (H) MS; **C-Mot** = Set-C The Motor Effect (H) MS; **C-Perm** = Set-C Permanent and Induced Magnetism (H) MS; **Spec** = AQA 8463 specification.

## Applied

| Section | What changed (old → new) | AQA evidence |
|---|---|---|
| permanent-induced | After "also called a temporary magnet" added: an AQA mark scheme said "temporary magnet" alone was insufficient. "hard / soft magnetic material" labels removed from the table and from the mg-n2-q1 model (now "easy to magnetise and demagnetise"). Omitted `mg-n2-q5` (hard/soft question). | C-Perm Q1(c): "'temporary magnet' alone is insufficient". Spec 4.7.1.1 has no hard/soft materials. C-Ind Q3(a): "it is easily magnetised (and demagnetised)". |
| compass-earth | Omitted `mg-n4-q2` (which pole is near geographic north), `mg-n4-q5` (dip / bar magnet inside the Earth), the matching flashcard; checklist line → "Explain why a compass points north"; short "For AQA" note. | Spec 4.7.1.2: "The compass needle points in the direction of the Earth's magnetic field" and the core "must be magnetic". No paper part asks pole naming. |
| keywords-magnetism | Blurb: removed "the commutator is Physics only as well" (4.7.2.3 is HT only, not physics only). "T (= N/A m)" → "T" in the row, a flashcard and the mg-kw-q6 explanation. Induced-magnet "Not this" column gains "a temporary magnet" on its own. | Spec "4.7.2.3 Electric motors (HT only)". B Q11(c): "Tesla — accept T — do not accept t". C-Perm Q1(c) as above. |
| magnet-force-chains | Blurb "(the Higher-only link, 12.11)" → "(a Higher-tier link)". | Edexcel spec number removed. |
| field-diagrams-mag | N-facing-N table row deleted; worked example "Two N poles" dropped (`omit_parts: [1]`); `mg-t3-q2` and the like-poles flashcard omitted; "five patterns" → "four" (part title, checklist, new blurb); checklist "field between two like poles" → "field of a straight wire and of a solenoid". Added one paragraph on AQA's marking of the wire and solenoid drawings. | Spec 4.7.1.2 / 4.7.2.1 list bar magnet, wire, solenoid only; no neutral point. B Q9(a): "at least three circles drawn / clockwise arrows on circles". B Q6(a): "field lines going in, (through) and out of the solenoid … arrow(s) in correct direction". |
| earth-magnet | Omitted `mg-t4-q1`, `mg-t4-q2`, `mg-t4-q3` and two direction flashcards; "For AQA" note. Section also listed under "Sections to drop". | Spec 4.7.1.2 (evidence only). |
| solenoid | Edexcel spec quotation "(12.9) … add together … cancel" → AQA's "strong and uniform" and "similar shape to that of a bar magnet". Added: write more **turns**; an AQA scheme did not allow "increase the number of coils". | Spec 4.7.2.1: "The magnetic field inside a solenoid is strong and uniform." B Q3(f): "add more turns to the solenoid — do not allow increase the number of coils". |
| motor-effect | "(12.11)" removed. "For AQA" note: AQA's explain questions gave no mark for naming Fleming's left-hand rule (one ignored it); the rule is still how the direction is found. Chain untouched. | B Q9(c): "ignore Fleming's Left Hand Rule". B Q2(b) four marks contain no rule mark. |
| flhr | Edexcel quotation "(12.12)" → AQA's wording. | Spec 4.7.2.2: "Fleming's left-hand rule represents the relative orientation of the force, the current in the conductor and the magnetic field." |
| motor-force-nn | N/A m removed (equation strip, text, flashcard); `mg-n9-q5` (unit N/A m) omitted. Added AQA marking: the unit conversion is a mark of its own, then substitution, rearrangement, answer; later marks still given when the conversion is missed. | C-Mot Q1(b): "16 mA = 0.016 A [1]; 0.013 = B × 0.016 × 6.5 [1]; (rearrangement) [1]; B = 0.125 (T) allow 0.13 (T) [1]"; "allow correct substitution using incorrectly / not converted current". |
| motor-force-hard | Title → "F = BIl the hard way: rearranging and the length in the field". Deleted table rows for a coil of N turns ($F = BIlN$) and the Edexcel "unfamiliar equation"; omitted `mg-t6-q4`, `mg-t6-q5`, `mg-t6-q6` and two flashcards; checklist line → "Convert mA to A and cm to m before substituting"; new blurb; added the AQA four-mark breakdown. | Spec 4.7.2.2 gives $F = BIl$ only. C-Mot Q1(b) as above. |
| dc-motor | "The two forces make a turning effect about the axle" → the forces have **moments** that act in the same direction, so the coil rotates (text, and the bracket in the dc model answer; chain steps unchanged). Added AQA's two commutator marks. | B Q9(c): "the forces cause moments that act in the same (clockwise / anticlockwise) direction"; "(each half-revolution) the two halves of the (rotating) commutator swap from one (carbon) brush to the other"; "the commutator reverses the current (in the coil) or keeping the forces in the same direction". |
| inducing-pd | Added "This is electromagnetic induction; AQA calls it the generator effect." closed → complete circuit (8 places incl. the equation strip). Large-scale generation sentence deleted, `ei-n1-q6` and the power-station flashcard omitted, checklist line → "Name the effect: the generator effect". | C-Ind Q1(a): "generator (effect) — allow electromagnetic induction"; Q1(b): "as it was part of complete circuit". B Q4(c): "there is a complete circuit, so a current is induced". Spec 4.7.3.1 has no large-scale generation. |
| induced-size-direction | "(13.2)" and "13.2:" removed; closed → complete (2). | Edexcel numbers; AQA "complete circuit". |
| speaker-microphone | Text after the loudspeaker chain now carries on to air molecules, pressure variations, compressions and rarefactions. Microphone: coil "moves" → diaphragm makes the coil **vibrate** (explanation and worked step). Edexcel June 2023 Level 3 sentence replaced by what AQA's microphone schemes required. closed → complete (2). Option "Electromagnetic induction" → "The generator effect (electromagnetic induction)" (index unchanged); ei-n4-q4 model "(electromagnetic induction)" → "(the generator effect)". FLHR "For AQA" note. Loudspeaker chain untouched. | B Q12(c) Level 3: "linking variations in current to the pressure variations of a sound wave"; indicative content "the air molecules bunch together forming compressions and spread apart forming rarefactions". B Q5(e): "diaphragm moves is insufficient"; "do not accept moves the coil / wire up and down". B Q2(b): no rule mark. |
| transformer | Added AQA's three marks (changing field around the primary coil / in the core / alternating pd induced across the secondary). Worked step 0, blurb and flashcard now say "changing magnetic field around the primary coil". "(13.6)" removed. | C-Ind Q5(c): "(the alternating current causes) a changing magnetic field around the primary (coil)"; "creates magnetic field that changes direction in the core"; "this induces an alternating potential difference across the secondary (coil)". |
| transformer-power | Edexcel spec quotation → AQA's sentence. | Spec 4.7.3.4: "If transformers were 100% efficient, the electrical power output would equal the electrical power input." |
| transmission-loss | "That is 13.11P:" removed. | Edexcel number. |
| keywords-induction | Blurb rewritten for AQA tiers (all Higher and Physics only; the National Grid also sits in Electricity). Term → "Electromagnetic induction (the generator effect)". "the circuit is closed" → complete (2). `question_tags` ei-kw-q1 to q4 → H, P. | Spec "4.7.3 … (physics only) (HT only)". C-Ind Q1(a). |
| induction-chain-exam | closed → complete (5, incl. the equation strip and one option; correct index unchanged). Omitted `ei-t1-q4` (electric-car energy stores). | C-Ind Q1(b); question outside 4.7.3. |
| dynamo-harder | Part title → "The field that opposes the movement". New opening paragraph: AQA's three marks are all for the field chain (no induced current → no magnetic field around the coil → nothing opposes the movement); the energy explanation is true but those schemes gave it no mark. The Edexcel report paragraph is now introduced as an Edexcel paper. ", 13.2" removed. Motor start-up / regenerative braking paragraph deleted. Worked steps 0–2, the correct option of ei-t2-q1 (index unchanged, now answer-only), two explanations, checklist line, blurb and three flashcard answers rewritten to the field chain. | B Q4(e): "(after disconnection) there is no induced current / so no magnetic field (produced around / by the coil) / to oppose the movement of the coil". C-Ind Q4(c): same, "allow no force opposes the movement of the coil". |
| mic-vs-speaker | New opening paragraph and blurb on AQA's six-mark loudspeaker question and its top level. Speaker column of the comparison table (a paraphrase, not the numbered chain) carries on to air molecules and pressure variations. closed → complete (3); "(electromagnetic induction)" → "(the generator effect)" in the model. Closing levels line now separates the Edexcel comparison from AQA's loudspeaker question. Checklist "Know what Level 3 needs for each device" → "Link the variations in current to the pressure variations of the sound wave". | B Q12(c): "Level 3 (5–6 marks): A detailed explanation linking variations in current to the pressure variations of a sound wave, with a logical sequence"; "the size of the current affects the size of the force". |
| transformer-six | Operation step and model row: "changing magnetic field around the primary coil and in the (iron) core". `question_tags` ei-t5-q4 → H, P. | C-Ind Q5(c). |

## Not applied

- **Chains** (motor-effect, dc-motor, loudspeaker, induction): steps not reworded, per the coordinator. For the author: "closed circuit" → "complete circuit" was applied **inside** the induction chain on this page (inducing-pd, induction-chain-exam), so the AQA page now differs by that one word from `induction/src/build.mjs` and the Edexcel page.
- **Fleming's-rule step** stays in every chain; only the note says AQA gave it no mark.
- **Calculation type `tx-power`** (embedded by `transformer-power`) shows on Foundation; on AQA all of 4.7.3 is HT and physics only. Cannot be changed from this file. `motor-force` (embedded by `motor-force-nn`) is Higher on both, no change needed.
- **dynamo-harder**: the "Energy" row of the table and `ei-t2-q4` are kept (true physics; the new paragraph says AQA did not credit it). The Edexcel June 2023 report paragraph is kept, labelled Edexcel.
- **mic-vs-speaker**: the six-mark practice question is still the Edexcel comparison with its six-row model. A loudspeaker-only six-marker on AQA's levels would be a new question (D/H, waits for the author).
- **transformer-six**: levels description is the Edexcel question's; AQA set the transformer as 3 marks. Kept; author's call.
- **magnet-test** and the repulsion test in **poles**: no AQA paper asked it; kept (low cost).
- **Right-hand grip rule** and "uniform field" keyword rows: not named in 8463; kept (useful for finding the direction).
- **compass-earth / earth-magnet**: remaining text that names the pole near geographic north is kept in the explanations; only the questions, flashcards and checklist line went.
- **electromagnet-practical** and **induction-practical**: 4.7 has no required practical. Kept; author's call. Neither source topic says "Core practical", so the page-wide rule does not mislabel them as required practicals.
- **Slip rings**: AQA's wording ("provides a continuous / moveable contact … or stops the wires from twisting together", B Q4(d)) not added to alternator-dynamo; the section's own wording does not contradict it.
- **"soft-iron core"** kept; AQA accepts "iron" (C-Ind Q3(a): "do not allow steel").
- **keywords-induction `ei-kw-q5`** left untagged (National Grid, both tiers on AQA through 4.2.4.3).
- **Edexcel scheme and report statements** elsewhere (June 2023, 2024, 2025 citations) left as they are where AQA does not contradict them. They are not labelled Edexcel, except in dynamo-harder and mic-vs-speaker where I added new text beside them.
- All **D** (missing AQA content: e.g. relay / electric bell devices, graphs of induced pd, transformer efficiency questions, ultrasound-style cross-topic parts) and **H** items: not added, they need the author's approval.

## Symbols

- Turns: the page uses $N_p$, $N_s$; AQA's equation sheet prints $n_p$, $n_s$ (its schemes use N). Not changed.
- Power: the page writes $V_p I_p = V_s I_s$; AQA's sheet prints $V_s I_s = V_p I_p$. Not changed.
- "pd" throughout; AQA prints "potential difference" in full and accepts p.d. Not changed.
- The removed "= N/A m" is the only symbol-level deletion.

## Found wrong on the Edexcel page itself

Nothing that is a physics error. One thing to consider: dc-motor said the two forces "make a turning effect about the axle"; the forces-and-moments wording ("moments in the same direction") is the stricter physics and could go on the Edexcel page too.

## Sections to drop

- **earth-magnet**: after the omissions it holds two questions and repeats compass-earth's evidence for the magnetic core. AQA 4.7.1.2 needs only that evidence. Recommend dropping it from `aqa-magnetism`.
- (For a decision, not a recommendation) **electromagnet-practical**, **induction-practical**: no AQA required practical in 4.7.

## Uncertainties

- Two PMT files label questions differently from their content (B Q9(c) and C-Mot Q2(a) are the same motor question); quotes above are from the scheme text itself.
- "AQA's mark schemes" is plural in the dynamo, F = BIl and motor notes; each rests on two papers except the F = BIl conversion mark (one F = BIl question, C-Mot Q1(b); B's conversion marks are on other equations).
- The Edexcel citations left in place still read "The June 2023 report…" without naming the board.

## Summary

One file written, `tools/aqa_adj_magnetism.py`, adjusting 23 of the page's 34 sections. 78 replacement pairs (about 100 substitutions once repeats such as closed → complete are counted); 13 questions omitted; 7 flashcards omitted; 1 worked example dropped (`omit_parts`); 5 question tag changes (ei-kw-q1 to q4 and ei-t5-q4 → H, P); 4 "For AQA" notes; 6 new blurbs; 1 new section title. No id, stored answer, tolerance or correct index changed; two correct options were reworded in place. `build_aqa.py` passes for the page. Main changes: the dynamo "easier to turn" answer is now AQA's field chain; transformer answers start with the changing field around the primary coil; "complete circuit" and "generator effect" throughout 4.7.3; F = BIl marking shows the conversion mark; content outside 8463 (like poles and neutral point, hard/soft materials, N/A m, $F = BIlN$, the unfamiliar-equation questions, large-scale generation, Earth field directions) and Edexcel spec numbers removed. For the author: the one-word change inside the induction chain; `tx-power` still showing on Foundation; whether to drop `earth-magnet` and the two practical sections; unlabelled Edexcel citations remaining.

## After the independent check

The file now adjusts 25 sections with 115 replacement pairs. `python3 tools/build_aqa.py` reports nothing for `aqa-magnetism`. Every string changed in this round was re-read after applying the pairs.

### Errors

1. **earth-magnet**: checker right. The coordinator dropped the section from the page, so its entry is deleted from the file.
2. **compass-earth**: checker right (4.7.1.2 has only the compass direction and the magnetic-core evidence). Fixed: the second equation strip now reads "points north everywhere → the Earth has a magnetic field" (a strip cannot be removed from this file, so it was replaced); the sentence naming the pole near geographic north is cut from the explanation; worked step 2 ends at "the Earth has a magnetic field" and step 3 is now the bar-magnet shape and the magnetic core; new blurb ending "evidence that the Earth's core is magnetic"; note reworded to "AQA's specification asks…".
3. **speaker-microphone note**: checker right (the only "ignore Fleming's Left Hand Rule" is in the motor question). "; one of them ignored it" removed from the loudspeaker note. The motor-effect note keeps it.
4. **"the the"**: covered by the coordinator's page-wide rule. Nothing added.

### Doubts

1. **dc-motor**: fixed per ruling 4. Now "turning effects (moments)" in the text, and "the turning effects, or moments, of the two forces" in the model answer.
2. **mic-vs-speaker**: fixed. Worked step 3 and model row 3 now carry on to air molecules and pressure variations (compressions and rarefactions). "The microphone is the one to practise." → "On that Edexcel question the microphone was the weaker half."
3. **speaker-microphone**: fixed. Blurb, `ei-n4-q2` explanation and `ei-n4-q3` explanation now say the diaphragm and coil vibrate.
4. **dynamo-harder**: worked-example title "The 2023 question" → "Harder to turn with a lamp". The two long opening paragraphs are left: the checker found them accurate, and cutting them would lose the three AQA marks or the levels descriptor.
5. **inducing-pd**: fixed. "closed coil" → "a coil in a complete circuit" in `ei-n1-q5` and the flashcard question. The blurb's "from a bicycle dynamo to a power station" is left (true, harmless). "closed iron core" in transformer-six and "closed circles" in field-diagrams-mag are a different sense and stay.
6. **keywords-induction**: blurb corrected to "On the AQA course this section is Higher tier and Physics only. The National Grid is also in the Electricity topic, for both tiers." The four `question_tags` removed (the section tag already covers them).
7. **transmission-loss**: fixed per ruling 7. `"tags": []` (4.2.4.3 and $P = I^2R$ are both tiers, both sciences). No question needs a transformer equation, so no question tags. Two transformer-equation asides removed from the explanation (the "(N6, N8)" sentence and "or, if the paper gives it, $V_p I_p = V_s I_s$ (June 2018 2H Q9(c))"). Left for the coordinator: the entry's spec in `build_aqa.py` still reads "4.7.3.4, 4.2.4.3" (should be 4.2.4.3 alone), and the embedded type `loss` is badged Higher only; neither can be set from this file.
8. **flhr**: fixed. Full stop in place of the colon before the AQA quotation.
9. **motor-force-nn**: fixed with the checker's sentence ("…at right angles to the field, feels a force of 1 N. It is a large unit…").
10. **motor-force-nn / motor-force-hard**: "4-mark" qualifier kept. The duplicate checklist line is now "Find the current from $V = IR$ first when it is not given".
11. **magnet-force-chains**: bracket deleted.
12. **Naming the board**: "Edexcel's" added where an Edexcel citation shares a string with a new AQA sentence: field-diagrams-mag (June 2023 Q5(a)), motor-force-nn (June 2023 report, June 2024 scheme), motor-force-hard (June 2024 scheme), transformer (June 2025 scheme, 2019 scheme), dc-motor (June 2025 scheme). dynamo-harder and mic-vs-speaker were already labelled.

### Edexcel section numbers

16 pointers replaced with links in the source's own style (`<a href='#aqa-magnetism/section-id'>…</a>`); all targets are on the page and no both-tier section links to a Higher-only one.

| Section | Pointer | Now |
|---|---|---|
| poles | (N2) | (see permanent and induced magnets → `permanent-induced`) |
| solenoid | "the circular field of N5" | "of a current in a wire (see the straight wire → `wire-field`)" |
| solenoid | (N2) | → `permanent-induced` |
| motor-effect | "Fleming's left-hand rule, N8" | the rule's name is the link → `flhr` |
| motor-effect | (N9) | (see the size of the force → `motor-force-nn`) |
| induced-size-direction | (T2) | → `dynamo-harder` |
| transformer | (N6), (N8) | → `turns-ratio`, `transformer-power` |
| turns-ratio | "— N8" | → `transformer-power` |
| transmission-loss | (N6, N8) | sentence removed (section is now both tiers; the targets are Higher) |
| field-diagrams-mag | "See" column N3, N3, N5, N6 | → `field-lines` (twice), `wire-field`, `solenoid` |
| electromagnet-practical | (T2) | → `magnet-test` |
| transformer-six | (N5) | → `transformer` |

Already handled by page-wide rules in `build_aqa.py`, so not touched: "(Topic 12 T7)" in alternator-dynamo, "(Topic 11 T1)" in magnet-force-chains, "Topic 1 (T6 there)" in electromagnet-practical. The earth-magnet pointer went with the section. A scan of every string on the page after applying the pairs finds no other `N`/`T` number outside the spec fields.
