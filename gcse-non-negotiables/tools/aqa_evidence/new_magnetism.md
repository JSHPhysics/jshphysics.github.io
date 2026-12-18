# AQA-only sections on `aqa-magnetism`: evidence

Module: `tools/aqa_new_magnetism.py`. Papers: the AQA Higher questions and mark schemes on
Magnetism and Electromagnetism from Physics & Maths Tutor's topic packs (files
`7-Magnetism-and-Electromagnetism__*`, not in the repository). "Set-B" is the file
"Magnetism and Electromagnetism (H)"; "Set-C Motor" is "The Motor Effect (H)"; "Set-C Induced"
is "Induced Potential, Transformers and the National Grid (H)". The packs do not give the series,
so the page gives no year or question number. Scheme words are quoted exactly.

No question was copied: every question in the module has new numbers and its own wording. The
rod on rails, the current balance and the door lock keep AQA's contexts because the approved list
names them; the relay, the bell, the headphones and the hot-wire cutter are new contexts.

## G1 · `aq-mag-devices` (tricky, P) — Reading a diagram of an electromagnetic device

| What AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| Set-B Q3(c): "Which material should the bolt be made from?" (tick box: aluminium, brass, copper, iron) | 1 | "Iron" |
| Set-B Q3(d): "Explain why the door unlocks when the switch is closed." | 3 | "there is a current in the solenoid / circuit — allow a charge flows through the solenoid / circuit [1]; creating a magnetic field — allow the solenoid / coil is magnetised [1]; attracting the bolt [1]" |
| Set-B Q3(f): "Give two ways the resultant force on the bolt could be increased." | 2 | "Any two from: increase the current (in the solenoid / circuit) — allow any sensible suggestion for increasing the current such as increasing the p.d. / power of the battery OR using lower resistance wire in the solenoid; add more turns to the solenoid — do not allow increase the number of coils; use a spring with a lower spring constant — allow use a weaker spring" |
| Set-B Q6(b): "Explain why the iron rods move apart when the switch is closed." (two rods in a solenoid) | 2 | "the rods become (induced) magnets — allow the rods are (temporarily) magnetised; ignore rods repel; do not accept rods become charged [1]; with the same polarity (at each end) [1]" |
| Specification 4.7.2.1 | – | "(Physics only) Students should be able to interpret diagrams of electromagnetic devices in order to explain how they work." |

- The four-step chain (current in the solenoid → magnetic field → iron part attracted → it moves)
  is the three marks of Q3(d) plus the job the movement does. The lock's worked example (a) uses
  the three scheme points in order; part (b) (switch opened) is the same steps reversed and is not
  from a scheme.
- `aq-mag-dev-q5` (two ways to increase the resultant force) is Q3(f); the
  model gives the scheme's three answers and says AQA "did not allow" the number of coils.
- `aq-mag-dev-q6` (nails in a solenoid) is Q6(b) with nails for rods; the note says the scheme
  "ignored" "they repel" and "did not accept" "they become charged", as the scheme has it.
- **The relay and the bell were not set in these papers.** Their explanations are standard
  physics written on the door-lock scheme's three steps; no AQA scheme words are claimed for them.
- `aq-mag-dev-q7` (battery reversed, the bolt is still attracted) is not from a paper; it is the
  induced-magnetism idea of 4.7.1.1 ("Induced magnetism always causes a force of attraction").
- **Tag: a point for the author.** The approved list has G1 as (T) with no P, with the note that
  the paper did not mark its device parts Physics only (Q3(c), (d), (f) carry no "(separate only)"
  label; Q3(a), (b) in the same question do). The specification sentence is marked "(Physics
  only)", and the standing rule takes tags from the AQA specification, so after the independent
  check the section is tagged `["P"]`. Nothing in it is Higher tier. If the author wants Trilogy
  students to see it, remove the tag in the module.
- `aq-mag-dev-q5` is now asked about the bolt of the door lock, as AQA asked it (see below).

## G2 · `aq-mag-two-equations` (tricky, H; transformer questions H and P) — Two equations in one question

| What AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| Set-B Q1(c): copper rod on rails, "accelerated uniformly from rest for 0.15 s", current, mass in g, length, flux density given; "Calculate the maximum possible velocity of the copper rod when it left the magnetic field." | 6 | "F = 0.30 × 1.7 × 0.050 [1] F = 0.0255 (N) [1] m = 0.004(0 kg) [1] 0.0255 = 0.0040 × a — this mark may be awarded if m is incorrectly / not converted and / or F is incorrectly calculated [1] a = 0.0255 / 0.0040 or a = 6.375 — this mark may be awarded if m is incorrectly / not converted and / or F is incorrectly calculated [1] Δv = 6.375 × 0.15 = 0.95625 (m/s) — allow a correct calculation using an incorrectly / not converted m and / or an incorrectly calculated F; allow 0.96 or 0.956 (m/s) [1]"; an alternative method is also given |
| Set-B Q11(c): current balance, "The wire X is 5 cm long and carries a current of 1.5 A. The small weight causes a clockwise moment of 4.8 × 10−4 Nm. Calculate the magnetic flux density … Give the unit." | 6 | "4.8 × 10−4 = F × 8 × 10−2 [1] F = 6 × 10−3 (N) [1] 6 × 10−3 = B × 1.5 × 5 × 10−2 [1] B = … [1] B = 8 × 10−2 or 0.08 [1] — allow 8 × 10−2 or 0.08 with no working shown for 5 marks; a correct method with correct calculation using an incorrect value of F gains 3 marks. Tesla — accept T [1] — do not accept t" |
| Set-C Induced Q5(f) (the same question as Set-C Motor Q2): "State one assumption you made in your calculation" | 1 | "the wire / force is at right angles to the magnetic field — allow the current is constant; allow the cable is straight; allow the field is uniform; allow the force is constant" |
| Set-C Motor Q1(b), Q2(b): one-equation F = BIl with mA and µT | 4 each | "16 mA = 0.016 A [1] 0.013 = B × 0.016 × 6.5 — allow correct substitution using incorrectly / not converted current [1] … B = 0.125 (T) — allow 0.13 (T) [1]" (used only for the conversion habit; the borrowed section `motor-force-hard` already teaches these) |
| Set-C Induced Q3(b): "Determine the current in the secondary coil when the power output of the transformer is 6.9 W. The transformer is 100% efficient. Use the Physics Equations Sheet." (HT only) (Physics only) | 5 | "230/Vs = 2000/40 [1] Vs = (40/2000) × 230 — subsequent marks can only be awarded if the first equation is correct and has been used [1] Vs = 4.6 (V) [1] 4.6 × Is = 6.9 — this mark may be awarded if the pd is incorrectly calculated [1] Is = 1.5 A [1] OR 6.9 = Ip × 230 (1) … Ip = 0.03 (A) (1) … Is = 1.5 (A) (1)" |
| Set-B Q8(d): spot-welder, "Calculate the current from the power supply needed to provide a power output of 336 W. … The transformer is 100% efficient." (separate only) | 5 | "640/4 = Vp/1.75 [1] Vp = (640 × 1.75)/4 [1] Vp = 280 (V) [1] 280 × Ip = 336 — allow their calculated Vp × Ip = 336 [1] Ip = 1.2 (A) [1]"; "an answer of 1.2 (A) scores 5 marks" |
| Specification 4.7.2.2 (HT only); 4.7.3.4 (HT only, inside 4.7.3 physics only) | – | "force = magnetic flux density × current × length, F = B I l"; "Vp/Vs = np/ns"; "Vs × Is = Vp × Ip — Where Vs × Is is the power output (secondary coil) and Vp × Ip is the power input (primary coil)" |

- "How the marks fall" in the section states the six marks of Q1(c) and that the F = ma marks
  "could still be given when the mass was not converted or the force was wrong", and that the
  unrounded answer was the scheme's answer with the 2 s.f. value allowed.
- The unit sentence ("accepted 'tesla' or T and did not accept a lower-case t") is Q11(c).
- The assumption sentence lists three of the scheme's four "allow" lines (not "the force is
  constant", which only makes sense for that cable).
- The transformer paragraph says "the mark schemes accepted either route": both Q3(b) and Q8(d)
  print two routes. `aq-mag-chain-q7` has the shape of Q8(d) with one step more (the secondary pd
  comes from power ÷ current); its turns and currents are new.
- Symbols: AQA's $n_p$, $n_s$ and $V_s I_s = V_p I_p$; the section says the borrowed sections'
  $N_p$, $N_s$ mean the same. Moment is $M = Fd$ as on the sheet.
- Tags: the section is H (4.7.2.2 is HT only, not Physics only). `aq-mag-chain-q6` and `-q7`
  are tagged H and P. One checklist line and one row of the table mention the transformer pair
  and say "Physics only" in words, because a checklist line or a table row cannot carry a tag.
- All answers are computed in the module (`w_*` … `e_*`); checked through the UI by
  `check_topic.js`.

## G3 · `aq-mag-speaker-six` (tricky, H and P) — The loudspeaker 6-mark question

| What AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| Set-B Q12(c): "Explain how the loudspeaker converts current in an electrical circuit to a sound wave." (separate only) | 6 | "Level 3 (5–6 marks): A detailed explanation linking variations in current to the pressure variations of a sound wave, with a logical sequence. Level 2 (3–4 marks): A number of relevant points made, but not precisely. A link between the loudspeaker and a sound wave is made. Level 1 (1–2 marks): Some relevant points but fragmented with no logical structure." Indicative content: "the current in the electrical circuit is varying; the current passes through the coil; the coil experiences a force (inwards or outwards); reversing the current reverses the force; the size of the current affects the size of the force; the varying current causes the coil to vibrate; the (vibrating) coil causes the cone to vibrate; the vibrating cone causes the air molecules to move; the movement of the air molecules produces the pressure variations in the air needed for a sound wave; the air molecules bunch together forming compressions and spread apart forming rarefactions" |
| Set-B Q2(b): "Explain how a moving-coil loudspeaker produces a sound wave." (separate only) | 4 | "current creates a magnetic field (around the coil) [1]; (which) interacts with the permanent magnet field [1]; producing a (resultant) force causing the coil/cone to move [1]; (when the) direction of the current reverses, the direction of the (resultant) force reverses (producing a sound wave) — allow coil/cone for force; allow backwards for reverses [1]" |
| Specification 4.7.2.4 (physics only) (HT only) | – | "Loudspeakers and headphones use the motor effect to convert variations in current in electrical circuits to the pressure variations in sound waves. Students should be able to explain how a moving-coil loudspeaker and headphones work." |

- The first half of the answer is the author's standard loudspeaker chain, imported as
  `SPEAKER_CHAIN` from `ei_nn.py` and never retyped: `chain_list(SPEAKER_CHAIN)` in the explain
  part, and the chain's own strings inside the worked answer and the model answers
  (`SIX_POINTS`). The chain's steps 2 to 4 are the first three marks of Q2(b).
- The second half (`AIR_CHAIN`) is the last five lines of the Q12(c) indicative content, in the
  scheme's words.
- The table of links (reverses / larger / higher frequency) is "reversing the current reverses
  the force" and "the size of the current affects the size of the force" from the indicative
  content; the frequency row is step 7 of the author's chain. Loudness and pitch are the
  section's own words for larger pressure variations and a higher frequency.
- `aq-mag-spk-q1` uses headphones because the specification names them and no borrowed section
  explains them.
- The section takes the place of the borrowed `mic-vs-speaker` (`REMOVE`). The microphone chain
  is still on the page in `speaker-microphone`.

## Could not do, or left for the author

1. (Since fixed in `build_aqa.py` by the coordinator; the build exits 0.) **`REMOVE = ["mic-vs-speaker"]` made `build_aqa.py` exit with an error**, because
   `tools/aqa_adj_magnetism.py` still holds an adjustment block for `mic-vs-speaker`
   ("aqa-magnetism: adjustment for a section the page does not have: mic-vs-speaker"). The page
   is still written and passes `check_topic.js`, but the block in `aqa_adj_magnetism.py` (and the
   `B(… "mic-vs-speaker" …)` line in `build_aqa.py`, if wanted) needs deleting by whoever owns
   those files. This writer was told to edit only its own two files.
2. G1's tag: now P, from the specification, against the approved list's (T); see G1.
3. The figures in the papers were not available (text only), so the drawings of the lock, the
   relay, the bell, the rails and the current balance are this module's own, not copies of AQA's.
4. From the first review's section D, not on the approved list and not written: the 5-mark
   "explain how Fleming's left-hand rule can be used" answer, µT and mA conversions as a tick box,
   the validity of an investigation that changes two variables, the adjustable-turns transformer,
   reading transformer pds from a graph, and the dynamo sketch for a stated number of revolutions.

## After the independent check

A separate agent checked the built sections blind (11 findings). All were accepted.

| # | Finding | What was done |
|---|---|---|
| 1 | `aq-mag-devices` lacks the P tag the specification gives the skill | Section tagged `["P"]`; recorded above as a point for the author, because the approved list had no P. |
| 2 | The moment chain in `aq-mag-two-equations` is Physics only (4.5.4) and was not marked | `aq-mag-chain-q3` tagged `["H","P"]`; "(Physics only)" added in words to the table row, the current-balance paragraph, the checklist line and the two flashcards (current balance, transformer); the practice intro now names both; `spec` now "4.7.2.2, 4.7.3.4, 4.5.4, 4.5.6.2". The equation strip cannot carry a tag or words and is unchanged. |
| 3 | Stray backslashes before the quotation marks round "tesla" | Removed (the quotation marks went with them: "accepted tesla or T"). No `\"` is left in the built page. |
| 4 | `aq-mag-dev-q5` asked for the resultant force on the lower end of the relay's armature, where the spring does not act | Same id, now asked about the bolt of the door lock, where the solenoid's force and the spring's force act along one line; the model names the solenoid and the bolt. |
| 5 | Blurb overstated: "the later marks do not depend on the earlier numbers being right" | Limited to the rod-on-rails question: "In AQA's rod-on-rails question a wrong number on one line did not lose the marks for the working on the later lines". |
| 6 | The loudspeaker chain was run together and altered in the worked example and two model answers | `SIX_POINTS` is now AQA's opening point on a line of its own, then the author's seven steps (`SPEAKER_CHAIN`) as seven separate lines, word for word, then AQA's "reversing … larger current" point on its own line, then the three air lines. `aq-mag-spk-q2` now starts from the chain's step 1 and its model is steps 2 to 7 as six separate lines ("any three, in this order"). |
| 7 | `aq-mag-spk-q1` duplicated the worked example | Same id, re-set as a 4-mark question on headphones: the current is made larger and then of higher frequency; explain each change in the sound wave. The model uses "the size of the current affects the size of the force" and the chain's step 7 idea; it is not a levels question. |
| 8 | `aq-mag-spk-q7` explanation called the reversed list a microphone | Now "has the loudspeaker's steps backwards"; no microphone claim. |
| 9 | `aq-mag-dev-q7` hint gave the answer | Hint is now "What kind of magnet does the iron bolt become?". The options of `aq-mag-dev-q1` are the four materials of AQA's tick box and were left: the checker said it is no rule breach and they are the natural distractors. |
| 10 | "pulls it back" against "pushes it back"; "straight away" against the specification's "quickly" | The general table says the spring "returns it"; "quickly" replaces "straight away" / "as soon as" in the paragraph, the `q1` explanation and the flashcard. |
| 11 | "2 significant figures allowed" where the scheme allowed 0.96 or 0.956 | Now "2 or 3 significant figures". |

After the fixes: `build_aqa.py` exits 0; `check_topic.js aqa-magnetism` passes on the default tier
and with `--filter Foundation`; `validate.py data/aqa-magnetism.json` is OK. No id changed.

Text put through the humanizer skill on 2026-12-18: 11 strings changed.
