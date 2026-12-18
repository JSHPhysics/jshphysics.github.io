# aqa-energy: adjustments applied

File written: `gcse-non-negotiables/tools/aqa_adj_energy.py` (page id `aqa-energy`). `python3 tools/build_aqa.py` runs with no problem lines. Every find was counted in the source JSON and every changed string read back (counts are in the table where a find hits more than once).

Paper short names: **B** = Set-B Energy (H); **ECS** = Set-C Energy Change in a System (H); **Spec** = AQA 8463 `aqa/body.txt`.

## Changes

| Section | What changed (old → new) | AQA evidence |
|---|---|---|
| `gpe` | Equation strip "g = 10 N/kg" → "g is given in the question". Symbol table "(10 N/kg on Earth)" → "(given in the question; AQA papers print 9.8 N/kg)". Flashcard "Value of g on Earth?" answer "10 N/kg (also written 10 m/s²)." → "Use the value the question gives. AQA papers print 9.8 N/kg; the practice questions on this page give 10 N/kg." No question, number or stored answer changed. | Spec 4.1.1.2 "In any calculation the value of the gravitational field strength (g) will be given". B Q3(b), Q5(b), Q9(a); ECS Q1(b), Q3(a), Q6(a) all print "gravitational field strength = 9.8 N/kg". |
| `dissipation` | "The spec wording: mechanical processes become wasteful when they cause a rise in temperature…" (Edexcel's) → "AQA's wording: in all system changes energy is dissipated, so that it is stored in less useful ways. This energy is often described as being "wasted"." | Spec 4.1.2.1, those words. |
| `dissipation` | In the sentence listing ignored phrases, "not 100% efficient" taken out, and one sentence added: "An AQA mark scheme gave one mark for naming air resistance, then allowed "the energy transfer is not 100% efficient" or "some energy is dissipated" for the second mark, and ignored "energy is wasted"." | ECS Q1(c): "air resistance (opposes the motion of the pod upwards)" [1]; "(so) not all of the elastic potential energy will be transferred to gravitational potential energy — allow the energy transfer is not 100% efficient — allow some energy is transferred to the surroundings — allow some energy is dissipated — ignore energy is wasted" [1]. |
| `dissipation` flashcard "Phrases never to leave bare…" | ""Energy is lost", "not 100% efficient", "sound" — ignored in 2024 unless qualified" → ""Energy is lost", "energy is wasted", "sound" — ignored unless qualified" | ECS Q1(c) as above; B Q9(b) "ignore sound energy"; ECS Q6(b) "ignore references to sound". |
| `explain-dissipation` | "not 100% efficient" taken out of the ignored list in the explanation; checklist "Never write "energy is lost", "not 100% efficient" or "sound"…" → "…"energy is lost", "energy is wasted" or "sound"…"; blurb "the phrases the mark schemes reject" → "the phrases that do not score on their own". | ECS Q1(c) as above (the schemes say ignore, not reject). |
| `explain-dissipation` | `en-t8-q6` tagged **H**; `en-t8-q4` tagged **P**. | Spec 4.1.2.2 "(HT only) Students should be able to describe ways to increase the efficiency of an intended energy transfer"; Spec "Required practical activity 2 (physics only)". |
| `insulation` | `en-n10-q5` tagged **P**. Flashcard "What is thermal conductivity?" left out. | Spec RP 2 "(physics only)"; Spec 4.1.2.1 "Students do not need to know the definition of thermal conductivity." |
| `thermal-insulation` | Vacuum-flask sentence deleted from the explanation; "The spec's examples:" → "Examples:"; checklist and examples card lose "a vacuum flask"; `pm-n8-q3` and the card "How does a vacuum flask reduce transfer?" left out. | Spec 4.1.2.1 has only "rate of energy transfer by conduction", lubrication and thermal insulation; "convection" does not occur in the specification, and it gives no list of examples. |
| `lubrication` | `fe-n9-q1` ("…increases its efficiency") tagged **H**. | Spec 4.1.2.2 HT only, as above. |
| `efficiency-hard` | "Increasing efficiency (spec 3.12)" → "Increasing efficiency (Higher tier)"; checklist line gains "; Higher tier"; `en-t6-q6` tagged **H**. | Spec 4.1.2.2 HT only. "3.12" is an Edexcel number. |
| `resources` | Blurb replaced: no "seven", no "comparing … is not on the spec", no Edexcel 6-marker; it now says AQA asks for uses, reliability and environmental impact. | Spec 4.1.3: nine resources; "compare ways that different energy resources are used…", "understand why some energy resources are more reliable than others", "describe the environmental impact…". Set in B Q2(d), Q4, Q6(b), Q12(a); ECS Q3(c). |
| `resources` | Part title "The seven sources" → "The energy resources"; checklist "Name the seven sources on the spec…" → "Name the energy resources AQA lists…"; card "The seven sources named in the spec?" → "The energy resources AQA names?" with geothermal and water waves added; renewables card gains geothermal and water waves; two table rows added (Geothermal, Water waves). | Spec 4.1.3 "fossil fuels (coal, oil and gas), nuclear fuel, bio-fuel, wind, hydro-electricity, geothermal, the tides, the Sun and water waves". The for / against entries in the two new rows are mine, not from a scheme. |
| `resources` | Worked example "Describing how a source is used" (part 1), `en-n11-q3`, `en-n11-q6`, the card "How does a fossil-fuel power station work?" and the paragraph "Most power stations work the same way…" left out; checklist "Describe how each source is used to generate electricity or for heating / transport" → "State what each resource is used for: transport, electricity generation or heating". | Spec 4.1.3 "Descriptions of how energy resources are used to generate electricity are not required." |
| `resources`, `keywords-energy` | Renewable: "replaced as fast as it is used" → "being (or can be) replenished as it is used" (3 hits in `resources`, 2 in `keywords-energy`, plus the renewables card). | Spec 4.1.3 "A renewable energy resource is one that is being (or can be) replenished as it is used." |
| `resources` table | Nuclear fuel "(uranium)" → "(uranium or plutonium)". Hydroelectricity "reliable, quick to start / floods valleys, few suitable sites" → "no fuel, quick to start / output depends on rainfall, floods valleys". Solar "no fuel, works anywhere sunny / nothing at night, weather-dependent" → "no fuel, no carbon dioxide / low power output, so a large area of land is needed; nothing at night". | B Q12(b) "uranium or plutonium". ECS Q3(c) "allow power output of hydroelectric generator depends on rainfall". B Q2(d) "a really large area of land would need to be covered with solar cells" [1] "due to the low useful power output of the solar cells" [1]. |
| `keywords-energy` | "Thermal conductivity" table row deleted; `en-kw-q9` and the card "State what is meant by: thermal conductivity." left out. | Spec 4.1.2.1 "Students do not need to know the definition of thermal conductivity." |
| `store-changes` | `en-t1-q5` distractor "GPE turns into KE" → "KE turns into GPE" (wrong direction, so still wrong; correct index unchanged). Table heading "Situation (spec 3.5)" → "Situation (AQA 4.1.1.1)". | ECS Q4(b): "the baby has gravitational potential energy — allow Ep" … "is transferred to kinetic energy — allow Ek". The five situations are AQA 4.1.1.1 word for word. |
| `power-hard` | "Measuring your own power (the suggested practical):" → "Measuring your own power:" | "Suggested practical" is Edexcel's term; AQA has none here (it set the experiment in ECS Q6). |
| `resources-trends` | "carbon dioxide (climate change) and other pollution," → "carbon dioxide (global warming),"; the paragraph "You do not need to compare sources against each other…" deleted; `en-t9-q4` model loses "(it is "cleaner")". | B Q6(b) "less carbon dioxide released (per kg of fuel burned) … less global warming — allow less climate change … ignore less air pollution". Spec 4.1.3 requires comparison. |
| `planning-energy` | Blurb "the two suggested practicals in these topics" → "two practicals in this topic". | Edexcel term, as above. |

## Not applied

- **Stores and pathways (A, C)**: kept as the author's framing. Items that rest only on "pathway", a word AQA does not use: `en-n1-q2`, `en-n1-q6`, `en-kw-q10`, `en-n9-q5`, the "Pathway" keyword row, cards "Name the four pathways", "Is "light energy" a store?", "State what is meant by: pathway."
- **The eight stores (C)**: kept. `en-n1-q5` and the two "eight stores" cards. The specification does not list them.
- **Sankey section (C)**: kept, whole section. "Sankey" is not in the specification or the papers.
- **`energy-graphs` (C)**: kept, author's call. Area under a force–distance graph, KE against $v^2$ and the force–extension area (`en-t7-q1`, `en-t7-q3a/b`, `en-t7-q4`, the worked example) are not in 8463; the evidence is absence only, and removing them leaves two questions.
- **`thermal-insulation` (C)**: "convection" stays in the trapped-air explanation, the hot-drink worked example, `pm-n8-q1` and one card; `pm-n8-q2` (cable coating, from an Edexcel report) stays. Not contradicted by AQA, only absent from 4.1.2.1.
- **`planning-energy` `en-t11-q2` (pulley efficiency)** and the Edexcel levels paragraph: kept; no AQA evidence against.
- **`keywords-energy` "Work done" and "Joule" rows, `en-kw-q2`**: AQA content of 4.5.2; kept.
- **Flashcard `[efficiency-hard]` "How can efficiency be increased?"**: HT only, but a flashcard cannot be tagged. Left untagged.
- **RP 2 flashcard `[insulation]` "Where must the thermometer be…"**: Physics only by the specification; cannot be tagged.
- **"By heating" against AQA's "by conduction"** for thermal conductivity (B): left; the page's wording is not wrong.
- **Closed system (B)**: AQA marks "the total energy … is constant"; the page's definition and `en-n2-q3` explanation already carry it.
- **Edexcel tariff claims** (for example "153 600 "kJ" scores 1", "with 25 left in cm … scored the first mark only"): true of Edexcel's 2-mark questions; AQA's 4-mark versions lose one mark for the conversion. Left under rule 2.
- **New content (D, H)**: nothing added. Comparison of resources, RP 2, elastic → height / speed, the factor of eight, the stairs follow-ups and the cyclist wait for the author.
- **Efficiency given as a decimal, kJ / MJ / kW data, "Use the Physics Equations Sheet" (F)**: style of AQA questions, no page text to correct.

## Symbols

AQA writes $E_k$, $E_p$ (with $h$, not $\Delta h$), $E_e = \tfrac{1}{2}ke^2$ with $e$ for extension, $\Delta E = mc\Delta\theta$, and $v^2 - u^2 = 2as$. The page writes KE, $\Delta$GPE $= mg\Delta h$, $E = \tfrac{1}{2}kx^2$ with $x$, $\Delta\theta = E \div (mc)$, and "$v^2 - u^2 = 2ax$" in `gpe-ke`. Schemes allow "Ee / EPE", "Ep", "Ek" as answers. None changed.

## Found wrong on the Edexcel page itself

None found.

## Summary

34 replacement pairs in 11 sections (13 sections touched); 4 questions left out (`en-n11-q3`, `en-n11-q6`, `en-kw-q9`, `pm-n8-q3`); 1 worked example left out (part 1 of `resources`); 4 flashcards left out; 5 question tags (3 H, 2 P); 1 blurb replaced.

Unsure about:
- the for / against entries in the new Geothermal and Water waves rows, which are standard facts but not from an AQA scheme;
- tagging `fe-n9-q1` and `en-t8-q6` H, since lubrication itself is both tiers and only the link to efficiency is HT;
- tagging the insulation-experiment questions P, since the paper file does not flag its RP 2 question as Physics only although the specification does;
- running `build_aqa.py` rewrote `data/aqa-*.json`, as the build does.

## After the independent check

Counts after this round: 39 replacement pairs, 4 questions and 1 worked example left out, 3 flashcards left out, 4 question tags (3 H, 1 P), 1 blurb replaced. `build_aqa.py` runs with no problem lines.

- **Error 1 (`dissipation`, two boards in one paragraph): fixed.** The sentence now reads "In June 2024 an Edexcel mark scheme (2H Q9(b)(ii)) ignored … earlier Edexcel schemes let "lost" through…", and the AQA sentence gives its question first: "An AQA question asked why a pod thrown upwards by stretched bungee cords reaches a lower height than the calculation gives. AQA's mark scheme gave one mark for naming air resistance, allowed "the energy transfer is not 100% efficient" or "some energy is dissipated" for the second mark, and ignored "energy is wasted"." Checked again against Set-C Energy Change in a System Q1(c).
- **Error 2 (`thermal-insulation`, "(T6)"): fixed.** "In the SHC practical (T6) the beaker" → "In the specific heat capacity practical the beaker". The target section is on the Particle model page, so the pointer is removed, not linked.
- **Error 3 (`store-changes` `en-t1-q5` explanation): fixed.** The sentence quoting the November 2020 scheme ("KE to GPE in lifting") is replaced by: "The bob loses height and gains speed, so energy goes from the gravitational potential store to the kinetic store: "KE turns into GPE" has the direction backwards. A short answer the right way round, such as "GPE to KE", does score." Correct index unchanged.
- **D1 (flashcard mixes boards): left.** The card names no board and each phrase is ignored by one of them; the checker judged it acceptable.
- **D2 (9.8 N/kg): fixed.** Both places now say "AQA papers usually print 9.8 N/kg".
- **D3 (thermal-conductivity card): fixed.** The `insulation` card is no longer left out. Its existing text is reworded by two replace pairs: "What is thermal conductivity?" → "What does a higher thermal conductivity mean?"; answer → "A higher rate of energy transfer by conduction through the material. Metals high; air, foam, wool low." (specification 4.1.2.1 wording). No new card.
- **D4 (`en-t8-q4` tagged P): fixed.** Tag removed; the question only reads data. `en-n10-q5` keeps P.
- **D5 (`resources` table "How it is used" column still describes generation): left.** The cells are short, not wrong, and also carry the uses AQA asks for; cutting them is a content decision for the author.
- **D6 (new Geothermal and Water waves rows): left**, as the checker accepted; the for / against entries are mine, not from a scheme.
- **D7 (`planning-energy` "The mark schemes for both are levelled"): left.** It is an unnamed Edexcel statement, which the page's how-to line covers, and no AQA paper read contradicts it or supports a replacement.
- **D8 (global warming / climate change): fixed.** `resources-trends` keeps the page's "carbon dioxide (climate change)"; only "and other pollution" is dropped.
- **D9 (flashcard "Why do mechanical processes become wasteful?"): left.** Physics correct; not contradicted by AQA.
- **Explain-dissipation's "The June 2024 scheme for that question…"**: left unnamed. No AQA sentence shares that string, so FIX.md point 3 does not apply.

### Edexcel section numbers

Searched the Edexcel source strings of all 24 sections on the page (and their flashcards) for N or T followed by one or two digits. Two hits:
- `thermal-insulation`: "In the SHC practical (T6)", fixed as above.
- `planning-energy`: "<a href='#key-concepts/planning-practical'>Topic 1, T6</a>", already reworded to "the Skills page" by the page-wide rule in `build_aqa.py`; nothing to add.

No others.
