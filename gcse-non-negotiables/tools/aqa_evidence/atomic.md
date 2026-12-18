# aqa-atomic-structure: adjustments applied

File written: `gcse-non-negotiables/tools/aqa_adj_atomic.py` (page id `aqa-atomic-structure`). `python3 tools/build_aqa.py` reports nothing for this page's sections. Every find text was taken from the decoded strings of `data/radioactivity.json` and occurs exactly once in its section; every changed string was re-read for balanced tags and `$`.

Short names for the evidence: **B** = Set-B Atomic Structure (H); **Iso** = Set-C Atoms and Isotopes (H); **NR** = Set-C Atoms and Nuclear Radiation (H). "Spec" = AQA 8463 section 4.4.

## What changed

| Section | Change (old → new) | AQA evidence |
|---|---|---|
| `atom` | Positron row of the table removed; checklist "Recall … electron and positron" → "State … proton, neutron and electron"; flashcard "p, n, e, e⁺?" → "p, n, e?" with "Positron 1/1836, +1." removed; note emptied (the text now agrees with it). | Spec 4.4.1.1 has no positron. |
| `atom` | After the sizes: added "AQA puts it this way: the radius of an atom is about $1 \times 10^{-10}$ m, and the radius of a nucleus is less than 1/10 000 of the radius of the atom." | Spec 4.4.1.1: "Atoms are very small, having a radius of about 1 × 10-10 metres… The radius of a nucleus is less than 1/10 000 of the radius of an atom." |
| `electrons-ions` | "(the Bohr model, T1)" → "(the Bohr model)". | Dangling pointer to Edexcel numbering. |
| `radiation-types` | β⁺ column removed from all six table rows; header "Beta-minus β⁻" → "Beta β (beta-minus)"; "(N7). All of alpha, β⁻, β⁺ and gamma are" → "Alpha, beta and gamma are all"; blurb "(minus or plus)" removed; note rewritten (beta = high-speed electron; Edexcel's name is beta-minus). | Spec 4.4.2.1: "a beta particle (β) – a high speed electron ejected from the nucleus as a neutron turns into a proton". No β⁺. |
| `decays` | β⁺ row removed; equation strip "β⁺: Z−1" → "neutron: A−1"; the paragraph "Two things the examiners' reports pick out. β⁺ is not just…" cut down to "The beta symbol needs its charge: …"; "(6.21)" removed; part title "The five decays" → "The four decays"; two checklist lines reworded without β⁺; note rewritten (beta decay; mass number / atomic number in words; element symbols are given). | Spec 4.4.2.2: "single alpha (α) and beta (β) decay… The identification of daughter elements from such decays is not required." B Q3(a) and NR Q3(b) give the element symbols and ask for the numbers ("85 … 37 … this order only"). |
| `dangers-precautions` | Added: "An AQA mark scheme credited "DNA / genetic mutation" and ignored "mutates cells"; it also ignored "death"." | Iso Q1(f): "DNA / genetic mutation — ignore mutates cells … ignore death". |
| `dangers-precautions` | The Edexcel sentence "The 2022 report: two precautions must be different kinds … protective clothing and shielding or limited time or distance scored two. Lead was credited; aluminium ignored." → a new paragraph giving AQA's two lists (reduce the dose / avoid contamination) and what was ignored. | NR Q1(c): "increase distance between source and teacher • limit exposure time • use tongs / forceps • wear a lead apron • keep source in box unless in use • stand behind safety screen • point source away from teacher … ignore wear PPE unqualified ignore examples of additional clothing". NR Q1(d): "wear gloves / apron or wear a lab coat or handle source with tongs / forceps — allow no eating / drinking … allow do not touch the source (with bare hands) — ignore wear a mask, ignore wear safety glasses, ignore protective clothing unqualified, ignore wear a hazmat suit, ignore wear PPE unqualified". |
| `dangers-precautions` | Worked step "many cells are damaged or mutated … the source cannot be shielded or removed once inside" → "many cells are damaged and their DNA may mutate … this goes on until the radioactive material is removed or excreted from the body". | B Q3(b): "until the radioactive material is removed / excreted"; Iso Q1(f) as above. |
| `dangers-precautions` | Film badges removed: "(6.31): staff wear film badges to monitor their dose" → "staff have their dose monitored"; ra-n8-q2 model loses "/ film badge to monitor the dose"; flashcard "…film badge to monitor dose" → "dose monitored". | Spec names only the Geiger-Muller tube; no film in any question. Edexcel spec number removed. |
| `dangers-precautions` | ra-n8-q6 tagged P. | Dose to a patient having a tracer scan is 4.4.3.3 (physics only). |
| `background` | "artificial" → "man-made" (three places); "nuclear industry and weapons-test fallout" → "fallout from nuclear weapons testing and nuclear accidents"; photographic film sentence, checklist words, blurb sentence removed; ra-n5-q5 (film badge) omitted; flashcard "Two detectors of radiation?" omitted. | Spec 4.4.3.1: "man-made sources such as the fallout from nuclear weapons testing and nuclear accidents". B Q2(a): "Give one other man-made source…". |
| `uses-radioactivity` | Smoke-alarm row: "long half-life means it never needs replacing" → "…means the count rate at the detector stays almost constant". Worked step 3 rewritten: constant count rate; with a short half-life the count rate falls below the level that sets the alarm off; AQA said "so you don't have to replace the source" was insufficient. | B Q4(d): "(a long half-life means) the count rate is (approximately) constant … or a short half-life means the count rate decreases quickly [1]; … after 1.3 half-lives the smoke alarm will be activated all the time [1]; so don't have to replace source or smoke detector is insufficient". |
| `uses-radioactivity` | PET row removed; "; T5" pointer removed; checklist "the spec uses" → "these uses"; note rewritten. | Spec 4.4.3.3 names two medical uses only. |
| `uses-radioactivity` | Section tags P → both; ra-n9-q2, ra-n9-q5, ra-n9-q6 tagged P. | B Q4(a)–(c) (smoke alarm) carry no Physics-only label, Q4(d),(e) do. Spec 4.4.2.1 (not physics only): "apply their knowledge to the uses of radiation and evaluate the best sources of radiation to use in a given situation"; 4.4.3.2 and 4.4.3.3 are physics only. |
| `keywords-radioactivity` | Positron row removed; "artificial" → "man-made"; ra-kw-q5 (background radiation) tagged P; note rewritten ("What is meant by…"). | Spec 4.4.3 is physics only. Command words in B Q1(d), Iso Q1(b). |
| `atomic-model` | Caption and SVG label "bounce back" → "are deflected through large angles" / "turn back"; flashcard "Very few bounced back" → "Very few deflected through large angles"; worked step "it must have met something" → "it must have been repelled by something". | Iso Q2(c): "any mention of particle B colliding with the nucleus scores zero". B Q7(a): "very few alpha particles are deflected through a large angle". |
| `atomic-model` | Edexcel sentence ""Bounce back" and "repelled" were allowed" → ""Repelled" was allowed", followed by: never write that an alpha particle hits or bounces off the nucleus; AQA's scheme said colliding scores zero; both positive, like charges repel, so a force is exerted on the alpha particle (away from the nucleus) and its path curves away; closer → stronger force. | Iso Q2(b): "both the alpha particles and the (gold) nucleus have positive / same charge [1] so the alpha particle and the gold nucleus repel each other [1]". Q2(c): "particle B passes closer to the nucleus [1] so experiences a stronger (repulsive) force [1]". |
| `atomic-model` | ra-t1-q4 model: "fixed orbits (energy levels) at set distances" → "orbit the nucleus at specific distances (energy levels)"; second bullet → "Because Bohr's calculations agreed with experimental observations." | Iso Q2(e): "electrons orbit (the nucleus) at specific distances — allow energy levels or shells". Spec 4.4.1.3: "The theoretical calculations of Bohr agreed with experimental observations… Details of experimental work supporting the Bohr model are not required." |
| `choosing-source` | Table: "Danger (6.30)" → "Danger"; "high dose rate while it lasts, but it does not stay radioactive" → "high activity, so a large dose each second while it lasts; the activity decreases quickly, so the risk of harm does too"; "PET" removed. New paragraph: the word to use is activity, with what AQA's schemes credited and ignored. | Iso Q1(d): "greatest activity … ignore shortest half-life [1] (so) greatest dose of radiation absorbed (per second) [1]". B Q2(e): "activity decreases quickly … ignore waste is radioactive for less time [1] risk of harm decreases quickly [1]". |
| `choosing-source` | ra-t2-q1, q2, q4, q5, q6 tagged P. | 4.4.3.2 (half-life and hazard) and 4.4.3.3 (medical uses) are physics only. |
| `half-life-hard` | ra-t3-q3, ra-t3-q4, ra-t3-q5 (and its parts a, b) tagged H. | Spec 4.4.2.3: "(HT only) … calculate the net decline, expressed as a ratio, in a radioactive emission after a given number of half-lives." |
| `contamination-explain` | "(give different kinds)" → "(say which hazard each one reduces)" (also checklist and blurb); "film badge (dose monitored)" → "dose monitored"; "full protective suit and breathing apparatus" → "gloves and overalls"; "damaging and mutating cells" → "damaging cells and mutating their DNA"; ra-t4-q5 tagged P. | NR Q1(c),(d) and Iso Q1(f), quoted above. |
| `fission-reactor` | Fission paragraph rewritten: absorbs a neutron (not "slow"), two smaller nuclei roughly equal in size, two or three neutrons **and gamma rays**, all fission products have kinetic energy; "write nucleus, not atom" with what AQA's scheme said; Edexcel numbers 6.37P, 6.38P, 6.39P, 6.42P removed. Gamma rays also added to the equation strip, worked step 1, ra-t7-q1 row 3, checklist and flashcard. | B Q2(c): "neutron absorbed by a uranium nucleus [1] nucleus splits into two parts [1] and (2/3) neutrons (are released) [1] and gamma rays (are emitted) [1]". B Q5(c): "a description in terms of only atoms negates first two marking points". Spec 4.4.4.1. |
| `fission-reactor` | Moderator and coolant removed: two table rows; the "Moderator vs control rods" and "energy chain" paragraphs replaced by one paragraph on control rods with AQA's two marks; equation strip; worked question ("the roles of the moderator and the control rods" → "the role of the control rods"), its moderator step replaced by "Why it must be controlled", its last step loses "coolant", its control-rod step gains "and the energy released decreases"; two checklist lines; blurb; distractor "The moderator would melt" → "The control rods would melt" (correct option unchanged); ra-t7-q2, ra-t7-q4, ra-t7-q7 omitted; flashcards "Moderator vs control rods?" and "Energy chain in a reactor?" omitted. | Spec 4.4.4.1 has no moderator or coolant. B Q8(b): "lowering the control rods increases the number of neutrons absorbed [1] (so) energy released decreases [1]". |
| `fusion` | Title → "Fusion: light nuclei join and mass becomes energy"; blurb replaced; definition, ra-t8-q1 model and two flashcards in AQA's words (light nuclei, heavier nucleus, some of the mass converted to energy); "(6.43P)" removed. | B Q2(d): "lighter nuclei join to form heavier nuclei [1] some of the mass (of the nuclei) is converted to energy (of radiation) [1]". B Q6(b). Spec 4.4.4.2. |
| `fusion` | Removed: the "Started by" table row; the three paragraphs on temperature and pressure, $E = mc^2$ and "why no fusion power station yet"; the worked example (part 1); ra-t8-q2, ra-t8-q5; two flashcards; two checklist lines replaced. | Spec 4.4.4.2 is two sentences; none of this is in it. |
| `fusion` | Products row "helium (not radioactive), neutrons" → "helium, neutrons; little radioactive waste, with shorter half-lives"; ra-t8-q4 second bullet no longer says fusion's helium is not radioactive (now: fission is started by absorbing a neutron, fusion is not; or more energy from each kilogram of fuel). | B Q2(e) stem: "Nuclear fusion power stations will produce radioactive waste. This waste will have a much shorter half-life…". B Q6(c): "releases more energy (per kg) … allow produces little / no radioactive waste". |
| `nuclear-power` | "No carbon dioxide (or other greenhouse gas) … does not add to climate change" → "No carbon dioxide … does not cause global warming. Name carbon dioxide: an AQA mark scheme said "no greenhouse gases" was insufficient". Section tags P → both. | B Q5(a): "no carbon dioxide emitted (to produce electricity) — no greenhouse gases is insufficient • doesn't cause global warming". B Q5(a),(b) carry no Physics-only label; spec 4.1.3 is for everyone. |

## Sections to drop

None. (`pet-scanners` was already left off the page.)

## For the coordinator: changes that need `build_aqa.py`

- `uses-radioactivity` is now both-sciences with three P questions, but its entry still has spec "4.4.3.3" and sub-topic `s3`, whose title says "(Physics only)". It would sit better as spec "4.4.2.1, 4.4.3.3" and sub-topics `["s2", "s3"]`.
- `nuclear-power` is now both-sciences but sits in sub-topic `s4` "Nuclear fission and fusion (Physics only)". Either accept that, or revert its `tags` to `["P"]` (delete the `tags` line in the adjustment file). The evidence is PMT's lack of a label on B Q5(a),(b) plus spec 4.1.3; it is the least certain of the tag changes.
- The page lede says "the uses of radiation … are Physics only"; after the change only the medical uses and the half-life reasons are.
- Flashcards cannot be tagged, so the cards under `choosing-source` and `uses-radioactivity` that are Physics-only (tracer, half-life and danger) show for Combined students.

## Not applied

- **A: smoke alarm described as ionised air and a current** (`uses-radioactivity` ra-n9-q1, table, card). AQA describes source, detector and count rate, but the page's "smoke absorbs the alpha particles" is the credited phrase (B Q4(a)), so the model scores. Left; a rewrite would be a new model answer.
- **A/C: the worked "6-marker" in `fission-reactor` and the "Level-3 evaluate answer" in `nuclear-power`.** No AQA 6-mark question on these exists in the files, but nothing contradicts them as practice. Reworded only where they named the moderator or coolant.
- **B: half-life, irradiation, contamination, isotope and random-decay definitions.** The page's wording is credited by AQA as it stands (Iso Q1(b), Q1(e), Q1(a); B Q1(d)). Left.
- **B: "highly ionising" / "low penetrating ability" against the page's "strongly ionising"; "low ionising power" against "weakly ionising".** Same meaning, no scheme ignores the page's words. Left.
- **B: isotopes "compare" needs "same number of electrons"** (Iso Q1(a)). The page's definition question is a different question and its answer is right; adding the comparison is a new question (heading D).
- **B: "radioactive for days / stays radioactive"** in ra-t2-q1, ra-t2-q4, ra-t7-q5, ra-t9-q2. AQA ignores "radioactive for less time" (B Q2(e)); the page text now teaches "activity" in the `choosing-source` explanation. The model answers already lead with activity or with Edexcel-credited wording, so they were left.
- **C: radon "the largest share in the UK" and ra-n5-q2; food irradiation, sterilising, leak tracing, thickness gauging; the RTG / space probe (ra-t2-q2, kept and tagged P); the marble model (ra-t1-q6); the Bohr "spiral into the nucleus" sentence in the explanation.** Reported as the author's call or as legitimate applications under 4.4.2.1. Kept.
- **C: `tumours`** — the sentences "The June 2024 scheme (Q4(a)) …" and "gamma is the spec's answer" refer to Edexcel. No AQA question tests tumour treatment in these files, so nothing contradicts them. Left.
- **C: Edexcel report and scheme sentences** elsewhere (0.15 nm; June 2024 charge on alpha; the Nov 2021 / June 2025 six-markers in `radiation-types`; kidney scan; Mars rover; June 2025 fission report; "atoms or particles instead of nuclei"). AQA does not contradict them (for the last, AQA allows "particles" on the mass mark only, B Q6(b); "say nuclei" is still right). Left under rule 2.
- **E: `background` stays P** (spec 4.4.3.1), although an unlabelled AQA scheme uses "count rate decreases to background radiation" (NR Q1(a)).
- **E: PMT's "(separate only)" on random decay, the alpha arrow and the decay chain (B Q1(c)–(e)) and its "(HT only)" labels** have no basis in the specification. No tag changed.
- **E: ra-n8-q2 (technician injecting a tracer)** left both: the marks are for precautions (4.4.2.4).
- **F: counts per minute in the background work** against AQA's counts per second. Units of a worked calculation; stored answers cannot change. Left.
- **F: electron relative mass 1/1836.** Not in the 8463 physics specification, not wrong. Left.

## Symbols

- The page uses the letters **A** and **Z** throughout (table headers, equation strips, flashcards, the `nuclear-notation` and `nuclear-equations` calculation types). AQA papers and the specification write "mass number" and "atomic number" in words and never use A, Z or "nucleon number". Not changed; the new `decays` note tells students.
- The page offers ${}^{4}_{2}\alpha$ and ${}^{0}_{-1}\beta$ beside ${}^{4}_{2}\mathrm{He}$ and ${}^{0}_{-1}\mathrm{e}$. AQA prints the He and e forms (B Q3(a), NR Q3(b)). Not changed.
- "Beta-minus" and β⁻ remain in the `decays` table, worked example, ra-n6-q1, the keyword table and cards. AQA says "beta". The notes on `radiation-types` and `decays` say they are the same thing.

## Found wrong on the Edexcel page itself

- `uses-radioactivity` table: the cancer rows point at "T6" and "T5". On the Edexcel page those numbers should be checked against the current order of the tricky sections.
- `fusion` comparison table: "Products: helium (not radioactive), neutrons" is true of the helium, but read as "fusion makes no radioactive waste" it is not right (neutrons activate the reactor structure); ra-t8-q4's bracket says the same.
- `atomic-model` SVG label and caption say alpha particles "bounce back". Edexcel allowed it; it still describes a collision that does not happen.
- `atom` flashcard: "nucleus about 10⁻¹⁵ m (1/10 000 of the atom)" is 1/100 000 by its own numbers (atom about 10⁻¹⁰ m). Found by the independent check; not changed here.

## Summary

92 replacement pairs across 14 sections. Omitted: 6 questions (ra-n5-q5, ra-t7-q2, ra-t7-q4, ra-t7-q7, ra-t8-q2, ra-t8-q5), 1 whole part (the fusion worked example), 5 flashcards. Tags: 2 section tags changed (`uses-radioactivity` and `nuclear-power`, P → both) and 16 question tags set (11 P, 5 H). 5 notes rewritten or emptied, 1 title and 1 blurb replaced. No id, stored answer, tolerance or correct index changed; one distractor reworded.

Unsure about: (1) making `nuclear-power` both-sciences while it sits in a sub-topic titled "(Physics only)"; (2) tagging the percentage-remaining questions ra-t3-q3 and ra-t3-q4 as H, which reads the HT-only "net decline, expressed as a ratio" statement broadly (the ratio question ra-t3-q5 is the clear case); (3) an empty `note` is used to remove the `atom` note, which the app treats as no note, but `validate.py` was not run; (4) the SVG label change ("turn back") was not looked at in a browser; (5) `build_aqa.py` rewrote `data/aqa-*.json` when run as the check, as the instructions required.

## After the independent check

Counts now: 112 replacement pairs across 14 sections; 6 questions omitted; 1 part; 5 flashcards; 1 section tag change (`uses-radioactivity`); 12 question tags; 5 notes. `python3 tools/build_aqa.py` runs with no line naming an atomic section. Each error was checked against `pmt/txt/` or `aqa/body.txt` before fixing.

Errors

- E1 (twelve strings with unnamed Edexcel references): fixed in all twelve. Named as Edexcel's where the statement is about marking: `atom` ("In 2022 an Edexcel examiners' report said that converting … 'was difficult'"), `electrons-ions`, `radiation-types` (June 2019 comparison mark), `decays`, `atomic-model` (bracket now opens "In June 2022 an Edexcel mark scheme gave…" and closes before the AQA sentences), `choosing-source` (kidney scan report, Mars rover scheme), `nuclear-power` ("In November 2020 an Edexcel mark scheme also credited…"). Reference removed where the sentence is plain physics or method: `radiation-types` (alpha charge +2), `background`, `uses-radioactivity`, `contamination-explain`. `fission-reactor`: replaced by "Give the steps in order: …" with the gamma rays in the chain. `fusion`: now "Say <b>nuclei</b>, not atoms." (confirmed: Set-B mark scheme says "allow particles for nuclei").
- E2 (`fusion` part title): fixed, "Fusion and fission".
- E3 (`decays` note): fixed with the checker's text (specification 4.4.2.2: identification of daughter elements is not required).
- E4 (`uses-radioactivity` note): fixed, "How the hazard of a source depends on its half-life is Physics only."
- E5 (`atomic-model` force → acceleration): fixed. "The positive nucleus repels the positive alpha particle, so a force is exerted on the alpha particle (away from the nucleus), so the alpha particle accelerates away from the nucleus and its path curves."
- E6 (`choosing-source` "it" was a different paper): fixed, "Another AQA mark scheme, for a question on waste with a shorter half-life, gave marks for…".

Doubts

- D1: fixed both. "One AQA question asked about the two hazards separately."; "<b>Control rods:</b> AQA's mark scheme for a question on moving them gave…".
- D2: fixed, "so that the DNA mutates; a cell with mutated DNA that keeps dividing is cancer".
- D3 (coordinator ruling): fixed. ra-t2-q4 both bullets, ra-t2-q6 bullet 1 and ra-t2-q1 bullet 2 now speak of activity decreasing quickly or slowly and the risk of harm, not "stays radioactive".
- D4 (ruling): H removed from ra-t3-q3 and ra-t3-q4 (percentage remaining is not the HT-only "net decline as a ratio"). H kept on ra-t3-q5 and its parts, where part (b) is the ratio.
- D5 (ruling): `tags` line removed from `nuclear-power`; it is Physics only again. Its blurb still cites Edexcel papers by date; left, because the blurb is a string I did not otherwise change.
- D6 (ruling): ra-n9-q6 untagged.
- D7: fixed, "AQA gives the sizes as radii: …". The flashcard "(1/10 000 of the atom)" against its own $10^{-15}$ m is an Edexcel-page inconsistency; added to "Found wrong on the Edexcel page".
- D8: fixed, checklist ends "tracers, gauging and treating cancer".
- D9: fixed, "Name a fuel used for fission (uranium or plutonium)" (specification 4.4.4.1).
- D10: part title now "A long answer, in order". The "(6 marks)" on the worked question is left as a practice tariff; the worked answer still has enough points for it.
- D11: fixed, "(Two different kinds of precaution.)" deleted.
- D12 (scope): left. Each added paragraph replaces Edexcel marking text that was removed, and each sentence is from an AQA mark scheme.

Note for the coordinator: `build_aqa.py` still has `tags=P` on `uses-radioactivity`; this file sets `tags: []` with P on ra-n9-q2 and ra-n9-q5 only.
