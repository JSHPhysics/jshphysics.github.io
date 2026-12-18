# aqa-electricity: adjustments applied

File written: `gcse-non-negotiables/tools/aqa_adj_electricity.py` (page id `aqa-electricity`).
Check run: `python3 tools/build_aqa.py` printed nine "wrote …" lines and no problem lines. Every find matched (85 pairs; 81 match one string, 4 match two: a table row and its flashcard, or the two 3-mark models in `electron-force-chains`). Every changed string was re-read after applying the pairs in Python: tags balance, `$` balance, no orphaned sentences.

Paper short names: **B-El** = Set-B Electronics (H); **C-CPR** = Set-C Current, Potential Difference and Resistance (H); **C-St** = Set-C Static Electricity (H). "Spec" = AQA 8463 specification.

## Applied

| Section | What changed (old → new) | AQA evidence |
|---|---|---|
| `circuit-symbols` | "(10.2)" removed from the caption. New note: AQA also asks for the fuse symbol (rectangle, wire straight through); AQA draws the LED and LDR in a circle; an LED without the circle was allowed. | C-CPR Q2(a) fuse symbol; C-CPR Q4(a) LED, "allow without circle"; B-El Q3 Fig 2 (LDR in a circle). |
| `charge-nn`, `ohm-nn`, `circuits-nn`, `sensing-circuits`, `series-parallel-practical`, `mains`, `power-nn`, `power-hard`, `heating-effect`, `pd-energy`, `national-grid`, `grid-chain`, `iv-practical`, `electric-fields` | Edexcel statement numbers deleted from the text: 10.10, 10.11, 10.12, 10.14, 10.15, 10.16, 10.17a, 10.21, 10.22, 10.23, 10.24, 10.25, 10.27, 10.30, 10.32, 10.39, 10.41, 10.42 (twice), 13.8, 13.9, 13.11P, 11.9P, 11.10P. | Not AQA numbering (spec 4.2). |
| `iv-characteristics` | Added: "An AQA mark scheme wanted current is not proportional to potential difference for the lamp's graph; it ignored 'the graph is not a straight line' and 'the graph is not linear'." `el-n7-q5` stem: "between a transformer and a battery" → "between an a.c. supply and a battery". | C-CPR Q3(d): "current is not proportional to p.d. … ignore the graph is not a straight line … ignore the graph is not linear". Transformers are 4.7.3 (HT, physics only). |
| `iv-practical` | New paragraph: AQA marks the six-mark method in levels; the top level needs a circuit that would work and a way to get negative values; the list also had range 0 to 6 V, interval 1 V, repeats with a mean, discarding anomalies. New note: required practical 4 also covers a diode. | C-CPR Q3(a): "Level 3 answer: needs to include a circuit which would work (if included) and a method to obtain negative values"; "range of p.d. of 0 to 6 V", "interval of p.d. of 1 V", "take repeat readings and calculate a mean", "discard anomalies". Spec RP4. |
| `iv-explain` | "proportional" → "directly proportional" (fixed resistor). Added AQA's three marks for the lamp and that "increases and then levels off" did not score. Ion model kept. | B-El Q3(b): "the current increases / (which) causes the temperature of the filament to increase / (so) the resistance increases; do not accept resistance increases and then levels off". B-El Q3(a) / spec: "directly proportional". |
| `planning-electricity` | Blurb: "Any six of the seven points for the six marks." → AQA marks in levels, the plan has to work as a whole. `el-t9-q1` model: "6 marks — one mark per row." → "6 marks, marked in levels" with the top-level requirement; "Any six of the seven points." → AQA's range, interval and anomalies points. New note: the thermistor investigation is not a required practical. | C-CPR Q3(a) as above. Spec 4.2.1.4 lists the thermistor only as a skills opportunity. |
| `series-parallel-practical` | New note: this is not required practical 3; RP 3 measures resistance (wire length; resistors in series and parallel). | Spec 4.2.1.3 RP 3; B-El Q7 (resistors in parallel, ohmmeter). |
| `mains` | Live wire: "carries the current to the appliance" → "carries the alternating potential difference from the supply" (table and flashcard). Live-to-earth paragraph and `el-n11-q7` model: person is at earth potential (0 V), large pd across them. Added: a live wire can be dangerous even when a switch is open. | B-El Q9(b): "one wire in the switch is live / the electrician is earthed or at earth potential / (so) there will be a (large) potential difference between the live wire and the electrician / earth". Spec 4.2.3.2. |
| `mains-safety` | Live–earth row: person "is at earth potential (0 V), so there is a large pd across them". | B-El Q9(b). |
| `keywords-electricity` | Ohmic conductor: "directly proportional … at constant temperature" (row and flashcard). Live wire row, flashcard and `el-kw-q8` model: AQA wording. | B-El Q3(a) "potential difference / temperature, in this order only"; spec 4.2.1.4, 4.2.3.2. |
| `power-nn` | Table row "current, pd and time": $E = IVt$ → "$P = IV$, then $E = Pt$ (in one line: $E = IVt$)". New paragraph: AQA's sheet gives $P = VI$ and $E = Pt$ but not $E = IVt$; use one after the other; AQA gave a mark for the power found first. Checklist: $E = IVt$ → $E = Pt$. No question numbers changed. | C-CPR Q3(c): "P = 0.21 × 6.0 (1) / P = 1.26 (W) (1) / t = 1800 (s) (1) / E = 1.26 × 1800 (1)". Spec equations. |
| `pd-energy` | "the same as 10.27's $E = IVt$" → "which is $E = Pt$ with $P = IV$". | Spec equations. |
| `national-grid` | Added AQA's three marks: very low currents; less thermal energy transferred to the surroundings; increases the efficiency of power transmission. | B-El Q2(a), those words. |
| `grid-chain` | Blurb and checklist: "Foundation version / Higher Physics version (13.11P)" removed; the equations are for everyone. "why use a.c." row deleted; flashcard "Why must the grid use a.c.?" omitted. Tags: `ei-t7-q3` and `ei-t7-q4` untagged; `ei-t7-q2` tagged H P. | Spec 4.2.4.1 ($P = VI$, $P = I^2R$, no tier mark); B-El Q2(a), Q4(c) are on both-course papers. Transformers: 4.7.3 HT, physics only. |
| `charging-friction` | Worked step and `se-n1-q1` model now say "electrons are negatively charged" and "more positive charges than negative charges". Added AQA's three marks, that "more protons than electrons" on its own was ignored, and that any mention of positive charge being transferred scored 0. | C-St Q2(a): "electrons transferred from the cloth (to the rod) / electrons are negatively charged / (so) there are more positive charges than negative charges on the cloth; ignore more protons than electrons unqualified; any mention of transfer of positive charge scores 0". |
| `keywords-static` | Negatively / positively charged: "(more / fewer electrons than protons)" → "more negative / positive charges than positive / negative charges" (rows and flashcards). Bonding row, `se-kw-q6`, bonding flashcard removed. Uniform field row and flashcard removed. Checklist lines trimmed. | C-St Q2(a) as above. Spec 4.2.5 has no bonding and no uniform field. |
| `static-phenomena` | Blurb: "Three things the spec names" → "Three things to explain". | Spec 4.2.5.1 names none of them. |
| `electric-fields` | Title → "Electric fields: the definition and the diagram". Blurb, checklist and caption now ask for the isolated charged sphere only. Parallel-plates column and the plate-marking paragraph deleted. `se-n7-q3` and the plates flashcard omitted. `se-n7-q5` stem no longer mentions plates. | Spec 4.2.5.2: "draw the electric field pattern for an isolated charged sphere". |
| `field-diagrams` | Plates row deleted; "between the plates…" and the two-charge sentences cut to "next to the charge"; checklist line replaced; worked example (part 1, plates) omitted; `se-t6-q3`, `se-t6-q5` omitted; `se-t6-q4` "a uniform field" → "an electric field"; plates clause cut from one flashcard, the 2025 plates flashcard omitted. | Spec 4.2.5.2. |
| `fields-explain` | Lightning-conductor row, `se-t7-q5` and its flashcard removed. "so in a fields question 'repel' earns nothing extra" removed. "(the air is ionised)" added to the spark row and `se-t7-q2` model. | B-El Q2(b): "electric field strength is very high / causing the air to become ionised". B-El Q6(a) allows "repulsion between the hairs". |
| `electron-force-chains` | Chain kept as the taught answer. Blurb: "'they repel' on its own is not an explanation — the examiners want…" → the chain stated plainly. "(one mark a link)" removed from the table header. "The force link": no longer says "they repel" leaves something out; added that an AQA scheme gave marks for same charge and like charges repel, and that the wrong sign did not score. "Losses": the "it repels with no force or direction" item removed. Charging row gains AQA's two phrases. `se-t1-q1` / `se-t1-q3` "one mark per row" → "The chain, one link per row". `se-t1-q2` stem "gains all the marks" → "gives the whole chain" (correct index unchanged). `se-t1-q5` and the flashcard "Why is 'they repel so it moves away' not enough?" omitted. | C-St Q2(b): "(because) the (held) rod is negatively charged; allow both rods have the same (negative) charge / (and rods with) like charges repel". C-St Q1(a): "do not accept student being positively charged". C-St Q2(a) for the charging phrases. |
| `sparks` | Step 3: "(the air is ionised)". Step 4: added AQA's three marks for a spark from a negatively charged rod to an earthed conductor, and that calling the earthed conductor positively charged did not score. `se-t3-q1` model: direction added. | C-St Q2(d): "the (large) potential difference between the two objects; do not accept earthed conductor is positively charged / (causes negative) electrons / charges to move (through the air) / (from the rod) to the conductor". B-El Q2(b). |

## Not applied

- **A, kicker badges "4.2.2 · RP 3" (`series-parallel-practical`) and "4.2.1 · RP 3, RP 4" (`planning-electricity`).** The kicker is the `spec` argument in `tools/build_aqa.py`; an adjustments file cannot change it. Both sections now carry a note, but the badges still say RP 3. Suggested: "4.2.2" and "4.2.1.4 · RP 4".
- **A, $E = IVt$ in the `power-nn` equations strip, the flashcard "$E = IVt$, or $E = Pt$", the hint and walkthrough of `el-n10-q4`, and the embedded calculation type `ept`.** Left: the equation is correct, the strip and type text are plain-text notation, and changing walkthroughs risks the numbers. The section title "the four equations" is also unchanged.
- **A, `circuit-symbols` "Thirteen symbols" and the symbol chart.** The chart is an SVG with no fuse; a note covers it. A fuse in the chart needs the Edexcel diagram module.
- **A/C, `electric-fields` figure.** The SVG still shows the plates pattern beside the radial one; the caption now says AQA asks only for the first.
- **B, `induction-explain` "the tube's surface has an induced positive (opposite) charge".** It quotes an Edexcel scheme about induction, not a spark; left under rule 2.
- **B, hair standing on end on a charged dome (C-St Q1(a)); `se-t1-q4`.** New question content; the "scores 0" point went into `charging-friction` instead.
- **B, a.c. and d.c. defined by movement of charge; "charge flow"; "potential difference" in full.** Wholesale wording; see Symbols.
- **B, `iv-practical` worked answer "switch off between readings".** Left: good practice, and the AQA list is now given beside it.
- **C, kept by the author's call:** `induction-explain` and the induction parts of other static sections; how a fuse works, fuse ratings, circuit breakers, double insulation; the electron–ion collision model (`heating-effect`, `electron-model`, `iv-explain`).
- **C, kept as harmless:** grid voltages and `ei-n7-q5`; the diode's "about 0.7 V"; the atom table and conventional current in `charge-current`; the "50 A h" row in `power-hard`; lightning as an example of sparking (only the lightning conductor went).
- **E, `el-n7-q5`.** Reworded to "an a.c. supply" so it no longer needs a transformer; not tagged.
- **F, prefixes (mW, ms, μC, kV), standard form, significant figures, "Use the Physics Equations Sheet".** New questions or an equation-sheet section (D/H).
- **D and H.** All wait for the author: RP 3 content, the diode in RP 4, symbol-drawing questions, inverse proportion from data, short circuits, $I$ from $P = I^2R$, sensor circuits with numbers.

## Symbols

- The page writes $P = I \times V$; AQA's sheet writes $P = VI$. Same for $E = P \times t$ / $E = Pt$.
- AQA names $Q$ "charge flow"; the page says "charge".
- The page writes "pd"; AQA papers write "potential difference" or "p.d.".
- AQA draws the LED and LDR in circles; the page's chart does not (noted on the page).

## Found wrong on the Edexcel page itself

- Nothing wrong in the physics. One thing to look at: `keywords-static` gives "more electrons than protons" as the mark-scheme form for negatively charged. AQA ignores the proton wording on its own; whether Edexcel credits it was not checked.

## Sections to drop

None.

## Summary

One file written, nothing else in the repository edited by hand (`data/aqa-electricity.json` was rewritten by the prescribed build run).

- **Replacements:** 85 find-and-put pairs over 27 sections. About 25 only delete an Edexcel statement number; 12 add AQA wording, most of them a sentence saying what an AQA mark scheme did.
- **Omissions:** 6 questions (`se-n7-q3`, `se-kw-q6`, `se-t1-q5`, `se-t6-q3`, `se-t6-q5`, `se-t7-q5`), 1 worked example (`field-diagrams` part 1), 7 flashcards.
- **Tag changes:** 3 (`ei-t7-q3`, `ei-t7-q4` untagged; `ei-t7-q2` H P).
- **Notes:** 4 new. **Title:** 1.
- No id, stored answer, tolerance or correct index changed.

Unsure, for the coordinator:
1. The "RP 3" kickers need a change in `build_aqa.py`.
2. `ei-t7-q2` is tagged H P but the row and flashcard that taught it are removed from this page; it relies on the Magnetism page.
3. The two-charge field sentences in `field-diagrams` were cut as beyond 4.2.5.2; that goes slightly past decision (5).
4. The `iv-practical` note about the diode is one line of new information.
5. Not run: `check_topic.js` or any browser test (the brief allowed only the build).

## After the independent check

Build re-run: no problem lines. The file now holds 117 pairs over 30 sections; every find matches; tags and `$` balance in all 64 changed strings.

**Errors**
1. `iv-characteristics` AQA sentence: fixed. Checked against C-CPR Q3(d); the checker is right. It now gives the question (a student predicts four times the power when the pd doubles) and says the scheme accepted "the resistance of the filament lamp increases" or "current is not proportional to potential difference", ignoring the two "straight line / linear" answers.
2. Cross-references: fixed, with all the others on the page (list below).
3. `mains` "Live to earth": fixed. The two new sentences now follow "…are kept apart."
4. `sparks` `se-t3-q1`: fixed. "for example from a negatively charged object to an earthed conductor".

**Doubts**
1. Negative values and 0 to 6 V: fixed. `iv-practical` and `el-t9-q1` now say an AQA question showed a lamp's results from −6 V to +6 V in 1 V steps and asked for the method.
2. Equation-sheet sentence: left, by the coordinator's ruling.
3. `power-nn` checklist: fixed ("… and $E = P \times t$ one after the other"). The title, strip, flashcard and `el-n10-q4` walkthrough still show $E = IVt$; left so no working is touched.
4. `circuit-symbols` note: left as written; LED and LDR in circles are the two confirmed in the papers, and the plain diode is not claimed. Blurb and checklist now include the fuse. The chart (an SVG) still has no fuse.
5. Live-wire row and flashcard: fixed ("The brown wire, at about 230 V, that carries the alternating potential difference from the supply").
6. `electron-force-chains` title: fixed → "Two chains to write: electrons, and force → acceleration".
7. Per-mark claims: `mains-safety` header "(one mark a link)" and `fields-explain` `se-t7-q2` "one mark per row" removed. Left: the plain "N marks — one mark per row" line on thirteen other practice models (3 and 4 mark questions in sections such as `mains`, `sensing-circuits`, `static-phenomena`). It is the site's standard model layout, none is a levels question, and the AQA schemes read mark short explanations a point at a time. Also left: "one mark each" where the sentence reports a named Edexcel scheme.
8. `field-diagrams` first row: the 2025 scheme is now named as Edexcel's. The bare "2019" and "Nov 2020" tags are left (rule 2).
9. `electric-fields`: option "the field is uniform" → "the field is the same everywhere" (index unchanged); the one-cell table is now a paragraph. The figure still draws the plates.
10. `ei-t7-q2`: now omitted, not tagged.
11. `fields-explain` `se-t7-q1`: "the Edexcel mark scheme".

**Naming the board.** "Edexcel" added to scheme or report statements that share a string with an AQA sentence: `iv-characteristics`, `iv-practical` (2), `iv-explain`, `power-nn` (2), `national-grid`, `charging-friction` (2), `electric-fields` (2), `electron-force-chains`.

**Edexcel section numbers (14 pointers, each its own pair).** Links use `<a href='#aqa-electricity/ID'>title</a>`.
- `iv-characteristics` "(T3 explains…)" → link to `iv-explain`
- `ldr-thermistor` "is in T5." → `sensing-circuits`
- `pd-energy` "(N6)" → `circuits-nn`; "(N10)" → `power-nn`
- `heating-effect` "(T3)" → `iv-explain`
- `iv-explain` "N9" → `heating-effect`
- `circuits-hard` "N6" → `circuits-nn`
- `mains-safety` "(T6)" → `power-hard`
- `charge-forces` "(N7)" → `electric-fields`; "N3" → `static-phenomena`; "(T1)" → `electron-force-chains`
- `static-phenomena` "(T3)" → `sparks`
- `electric-fields` "(T7)" → `fields-explain`
- `electron-force-chains` "T2" → `induction-explain`
- `planning-electricity` blurb "(T6 there)" removed (a blurb is plain text).

Three sections are new to the file for this only: `ldr-thermistor`, `circuits-hard`, `charge-forces`.

**Summary.** All 4 errors fixed; 9 of 11 doubts fixed, 1 left by ruling, 1 left as already accurate. 14 section pointers replaced, 12 board names added. Totals now: 117 pairs, 7 questions omitted, 1 part, 7 flashcards, 2 tag changes, 2 titles, 4 notes. Still open: the "RP 3" kickers in `build_aqa.py`; the links were not clicked in a browser.
