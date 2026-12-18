# AQA-only sections on `aqa-forces`: evidence

Module: `tools/aqa_new_forces.py`. Seven sections (codes F1 to F7 of the approved list in `aqa_notes.md`).
Papers: the AQA Higher questions and mark schemes in the Forces topic packs (the files name no series, so no year is given on the page).
References below are to the pack and question, for the author only; the page gives none. Specification quotations are from AQA 8463.

Tags were checked against the specification: 4.5.6.2.1 inertia "(HT only)"; 4.5.6.1.5 counting squares "(HT only)"; 4.5.6.3.4 "(HT only) estimate the forces involved in the deceleration of road vehicles";
4.5.4 "(physics only)"; 4.5.5 "(physics only)" and 4.5.5.1.2 "(HT only)"; 4.5.1.4 resolving a force into components "(HT only)".

## F1 · `aq-forces-centre-of-mass` (N, both tiers) — 4.5.1.3

| What AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| Set-C Forces and Elasticity Q1(a): "What is meant by 'centre of mass'?" | 1 | "the point at which weight may be considered to act / allow the point through which the line of action of the weight acts / or / the point where the mass appears to be concentrated / allow the point at which the mass is concentrated" |
| Set-C Forces and Elasticity Q1(b): mean weight of one item from a balance reading for five, g = 9.8 N/kg | 3 | "mass of 5 tomatoes = 0.425 (kg) (1) / mass of 1 tomato = 0.085 (kg), allow an incorrect and / or not converted reading correctly divided by 5 (1) / W = (0.085 × 9.8) = 0.833 (N), allow a correct calculation using their value of mass (1)" |
| Set-C Forces and Elasticity Q1(d): "Explain one property of the spring that makes it suitable for use in the balance." | 2 | "deforms elastically (1) / (so) will return to its original length / shape (after force is removed) (1) / OR / compression is directly proportional to the force (applied) (1) / (so) gives a linear scale (1) / allow easy to calibrate" |
| Set-B Forces Q8(b): a weight read in kN, mass to 2 significant figures, g = 9.8 N/kg | 4 | "weight = 25 kN, allow 24 to 25 kN inclusive (1) / 25 000 = mass × 9.8 (1) / m = 2551 kg (1) / m = 2600 kg, allow a calculated answer correctly rounded to 2 significant figures (1)" (as quoted in the first review) |

Specification: "The weight of an object may be considered to act at a single point referred to as the object's 'centre of mass'." "Weight is measured using a calibrated spring-balance (a newtonmeter)."
The table of where the centre of mass is for uniform objects is ordinary physics, not from a scheme.

## F2 · `aq-forces-inertia` (N, H) — 4.5.6.2.1

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-B Forces Q3(a): "An adult of mass 80 kg has more inertia than a child of mass 40 kg. What is inertia?" | 1 | "the tendency of an object to continue in its state of rest or motion / allow how difficult it is to change the velocity of an object" |

Specification: "(HT only) The tendency of objects to continue in their state of rest or of uniform motion is called inertia."
The bus examples and "inertia is not a force" are teaching, not scheme words. The section links to the borrowed `inertial-mass` and does not repeat its F ÷ a definition.

## F3 · `aq-forces-braking` (T, both tiers; one question H) — 4.5.6.3.4

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-C Forces and Motion Q3(d): "Explain why the temperature of the brakes increases as they are used." | 2 | "work is done due to friction (in the brakes) / ignore friction alone (1) / (causing) an increase in the internal / thermal energy (of the brakes) (1)" |
| Set-C Forces and Motion Q2(b): "Explain what happens to the braking force as the train decelerates. Use information from the figure above." | 3 | "the gradient is less after 720 s / allow the gradient is less after (velocity decreases to) 20 m/s (1) / so the deceleration is smaller (1) / so the braking force is smaller (1)" |
| Set-C Forces and Motion Q2(c): "Determine the maximum deceleration of the train." | 3 | "correct section of line identified / judge by values used (1) / attempt to calculate a gradient using values from the correct section of the graph (1) / correct calculation using their correct values, eg a = (–)0.3 (m/s2) (1)" |
| Set-C Forces and Motion Q2(d): braking distance from a constant braking force, mass and speed (labelled Physics only on the paper) | 6 | "(–)270 000 = 240 000 × a … a = (–) 1.125 (m/s2) / the equation F = ma must have been used to score subsequent marks … 0 = 60² + (2 × (–1.125) × s) … s = 1600 (m)", OR the kinetic-energy route "= 432 000 000 (1)" with ΔEk = work done; a third route through momentum is also credited (first review, G) |

Specification (the source for the dangers; no question in the files asks them): "When a force is applied to the brakes of a vehicle, work done by the friction force between the brakes and the wheel reduces the kinetic energy of the vehicle and the temperature of the brakes increases. The greater the speed of a vehicle the greater the braking force needed to stop the vehicle in a certain distance. The greater the braking force the greater the deceleration of the vehicle. Large decelerations may lead to brakes overheating and/or loss of control." "explain the dangers caused by large decelerations"; "(HT only) estimate the forces involved in the deceleration of road vehicles in typical situations on a public road."

- `aq-fo-br-q6` (the estimate) is tagged H from that last line. No AQA question in the files asks for such an estimate, so it is modelled on the specification and on the borrowed `estimation-motion`.
- `aq-fo-br-q5` (the two routes) is left untagged: the paper labelled its question Physics only, but the specification does not mark 4.5.6.3.4, F = ma, v² − u² = 2as or kinetic energy as Physics only. The first review raised the same doubt about `braking-v-squared`. For the author to decide.
- The explanation of loss of control ("the tyres cannot provide a friction force that large, so the wheels lock and the vehicle skids") is physics added to the specification's two words; Set-B Forces Q11(d) says only "Applying the brakes with too much force can cause a car to skid."

## F4 · `aq-forces-vt-squares` (T, H) — 4.5.6.1.5

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-B Forces Q10(d): "Estimate the distance travelled by the train along the section of the journey shown in Figure 2. To gain full marks you must show how you worked out your answer." | 3 | "number of squares below line = 17 / accept any number between 16 and 18 inclusive (1) / each square represents 500 m (1) / distance = number of squares × value of each square correctly calculated − 8500 m (1)" |

Specification: "(HT only) measure, when appropriate, the area under a velocity–time graph by counting squares."
The three graphs are drawn with `revlib.graph` with `minor=1` on both axes, so every grid square is one major division. The stored count for each is computed in the module by the rule the section teaches (a square counts when half or more of it is under the line) and an `assert` keeps it within one square of the true area. The stored distances carry a 10% tolerance (about two or three squares), wider than the scheme's one square either side, because the app's curve is drawn through sampled points.
"Smaller squares give a better estimate" is not from a scheme.

## F5 · `aq-forces-rp7-stopwatch` (T, both tiers; the tilt question H) — 4.5.6.2.2, RP 7

All from Set-C Forces and Motion Q1 (9 marks):

| Part | Marks | Scheme words |
|---|---|---|
| (a) "What name is given to force F?" (the force which acts through the string) | 1 | "tension" |
| (b) "Give one variable that should have been a control variable in this investigation." | 1 | "(combined) mass of trolley and mass hanger / allow mass / weight of trolley / hanger" |
| (c) "Describe how the acceleration of the trolley can be calculated using the time taken and distance travelled by the trolley." | 3 | "divide distance travelled by time taken to give (average / mean) velocity / allow speed for velocity throughout (1) / double mean velocity (to give maximum velocity) (1) / divide change in velocity by time taken (to give acceleration) / allow divide maximum velocity by time (to give acceleration) / allow use of v2 = u2 + 2as / allow correct use of [s = ut + ½at², printed as an image] (1)" |
| (d) "Calculate the uncertainty in the values of acceleration." (1.36, 1.39, 1.33 m/s²) | 2 | "(range =) 0.06 (m/s2) or (mean =) 1.36 (m/s2) (1) / uncertainty = ±0.03 (m/s2) (1)" |
| (e) "Explain how the acceleration was affected by raising the end of the runway." (force through the string the same) | 2 | "a component of the weight of the trolley acts parallel to runway (1) / (so) resultant force increases so acceleration increases (1)"; "allow work is done (by raising the trolley) so the trolley gains gravitational potential energy (1) gravitational potential energy is transferred to kinetic energy increasing the final velocity and the acceleration (1)" |

- The figure for (e) is missing from the text file. The scheme says the acceleration increases, so the section states that the end the trolley starts from is raised.
- `aq-fo-rp-q6` is tagged H because its first mark is a component of a force (4.5.1.4, HT only). The paper is a Higher paper and does not label the part. The energy route is given as the allowed alternative.

## F6 · `aq-forces-resting-on-bottom` (T, H, P) — 4.5.5.1.2

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-C Pressure in Fluids Q2(a): "Explain why the forces on the brick at the bottom of the pool cause the brick to be stationary." | 3 | "upthrust acts (upwards on the brick) (1) / normal contact force acts upwards (on the brick) (1) / weight is equal to upthrust plus normal contact force / allow resultant force is equal to zero only if all three forces are given (1)" |
| Set-B Forces Q7(a): "Complete the diagram above to show the height of the water in tubes 2, 3 and 4. (separate only)" | 1 | "all heights drawn the same as tube 1 / judge by eye" |

- The reason for the same level (pressure depends on depth, not width; the pressures where the tubes join must be equal) is physics from 4.5.5.1.2 ("the pressure at a point in a liquid … p = h ρ g"), not from a scheme: the paper asked only for the drawing. `aq-fo-bt-q7` therefore has a model answer of my own wording.
- Q2(a) on the paper carries no tier label; (b) and (c) are "(HT only)". The whole section is tagged H P as the approved list says, since upthrust is in 4.5.5.1.2.
- The page cannot offer a "complete the diagram" question, so the tubes are a drawn figure and a choice question.

## F7 · `aq-forces-chained-calculations` (T; section P, pressure questions H P) — 4.5.3, 4.5.4, 4.5.5

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-B Forces Q6(b): a ramp balanced horizontal by a spring; "the moment caused by the weight of the ramp = 924 Nm, the spring is stretched by 0.250 m. Calculate the elastic potential energy stored in the stretched spring. Use data from Figure 2. (separate only)" | 6 | "an answer of 770 scores 6 marks / 924 = F × 0.15 (1) / F = 6160 (N) (1) / allow use of E = ½ F e instead of k = F ÷ e and E = ½ × k × e2 / 6160 = k × 0.25, allow their calculated F = k × 0.25 (1) / k = 24640 (N/m), allow a value for k calculated using their calculated F (1) / allow E = ½ × their calc. k × 0.25² (1) / E = 770 (J), allow an answer consistent with their calculated k (1)" |
| Set-C Pressure in Fluids Q2(b): force on the top of a brick 637 N at 2.50 m, g = 9.8 N/kg; "Calculate the density of the water in the swimming pool. (HT only)" | 6 | "A = 0.25 × 0.10 = 0.025 m2 (1) / [substitution into p = F/A] allow correct substitution of incorrectly calculated value of A (1) / P = 25 480 (Pa) … to gain further marks, P = F/A or an incorrect rearrangement of P = F/A must have been used with the given data (1) / 25 480 = 2.5 × ρ × 9.8, allow correct substitution of incorrectly calculated value of P (1) / [rearrangement] allow use of h = 2.6 (m) (1) / ρ = 1040 kg/m3 (1)"; alternative method through the volume and weight of the water column |
| Set-C Pressure in Fluids Q2(c): the force at a greater depth in a different pool, "Give your answer to 3 significant figures. (HT only)" | 3 | "[first line printed as an image] allow calculation of density = 1008.979 (kg/m3) (1) / F = 12 335.28 (1) / F = 12 300 (N), allow correct rounding of an incorrectly calculated value of F (1)" (first review) |
| Set-B Forces Q7(c): "Give the unit." for a pressure | 1 of 4 | "pascals or Pa / do not accept pa / allow N/m2" |

- Tags. The approved list has F7 as "T" with the questions tagged. Moments (4.5.4) are Physics only as well as pressure, so every question in the section is Physics only: the section carries P, and the three pressure questions carry H P. The pressure chain is therefore set as practice questions with full walkthroughs and not as a worked example, because a worked example cannot carry a tag and would show under the Foundation filter. Each pressure question is a single numeric question, not a multi-part group: the app hides a tagged part of a group under the Foundation filter but still shows the stem of a group whose own tag is H, so a Higher group would leave an empty stem on Foundation. The explain table marks its pressure row "(Higher tier)".
- The page's statement of the marking ("one mark for each line … a value that was calculated wrongly in one line could still be used correctly in the next … the correct final answer on its own scored all six") joins the two schemes; "an answer of 770 scores 6 marks" is in Set-B Q6(b) only (the Set-C scheme does not print that line).
- `E = ½ F e` (allowed by the scheme) is not taught: it is not on the equation sheet.

## Could not do, or uncertain

- Figures are missing from the text files, so the worked examples and graphs are new drawings on new numbers; none reproduces an AQA figure.
- No AQA question in the files asks for the dangers of large decelerations or for an estimate of a braking force: those parts of F3 are from the specification.
- "Complete the diagram" (the tubes) and "complete the free body diagram" cannot be asked in the app's question types.
- The borrowed `braking-v-squared` already says, after its AQA adjustment, that work is done by friction and that an AQA mark scheme ignored "friction" alone. F3 repeats that one point with its two marks set out, because the approved list names it; the rest of F3 links to `braking-v-squared` and does not repeat its kinetic-energy algebra.
- The practice questions in the new sections use g = 9.8 N/kg and AQA's symbols; the borrowed sections beside them still use 10 N/kg and Edexcel's letters, as the notes file records.

## After the independent check

A separate agent checked the built sections blind (13 findings). What was done with each:

| # | Finding | Action |
|---|---|---|
| 1 | `aq-fo-com-q4`: 12 kN gave 1200 kg, which is also the g = 10 answer | Re-set to 28 kN: 28 000 ÷ 9.8 = 2857 → **2900 kg** (2 s.f.), `tolerance` 0.01. g = 10 gives 2800 (rejected); the unrounded 2857 is also rejected, as the question asks for 2 s.f. |
| 2 | `aq-fo-ch-q4` (800 kg/m³): g = 10 gives 784, exactly 2% low and accepted | `tolerance` 0.01 |
| 3 | `aq-fo-ch-q5` (12 m): g = 10 rounded (11.8) accepted | `tolerance` 0.01 |
| 4 | Where the answer comes from multiplying by g, the g = 10 answer is rejected, and so is the correct answer rounded to 2 s.f. (`com-q7` 2.5, `bt-q3` 15, `rp-q3c` 1.3) | Left as they are, as the checker advised: accepting 2.5 would accept g = 10. For the author to know. |
| 5 | F7 explain said the answer alone scored all six in both schemes; only the moment scheme says so | Reworded: "In one of them the correct final answer on its own scored all six." The liquid scheme's condition ("to gain further marks, P = F/A … must have been used with the given data") is in the table above and is not on the page. |
| 6 | The paper labels the acceleration-from-distance-and-time part and the uncertainty part "(HT only)"; the page has them both-tier | Left both-tier: the specification is the authority for tags and makes neither Higher only. **For the author:** the pack labels those two parts of the RP 7 question "(HT only)", labels the whole train velocity–time question "(HT only)" and its 6-mark braking-distance part "(Physics only)"; the page follows the specification (4.5.6.2.2, 4.5.6.3.4) in all three cases. |
| 7 | F4 gave two margins ("one square either side" in the explain, "one or two" in the walkthroughs) | The explain now adds "On the graphs in this section a count two either side is still marked correct." Tolerance 0.1 unchanged. |
| 8 | `aq-fo-in-q4`: a roundabout (circular motion) and 15 m/s² on a child | Now two people on sledges pushed in a straight line with a resultant force of 120 N: 1.5 and 3 m/s². Ids unchanged. |
| 9 | `aq-fo-br-q6`: tolerance 0.2 did nothing | Tolerance removed; the stem now says "Use these typical values". Stored 9000 N. |
| 10 | Three hints gave the method away (`ch-q6`, `rp-q3b`, `sq-q3a`) | Replaced with the checker's suggested prompts. |
| 11 | F4 flashcard on "Estimate the distance" did not say the graph is curved | Now "A question on a curved velocity–time graph says…". |
| 12 | F4 explain table had plain-text arithmetic | Both lines of the "What to write" column are now in `$…$`. The count of 23 on two different graphs is a coincidence and was left. |
| 13 | Connected-tubes figure: tubes drawn full to the brim | Redrawn with the liquid level well below the tops of the tubes; rendered and looked at. |

After these changes `check_topic.js aqa-forces` passes on Higher and on Foundation.

Text put through the humanizer skill on 2026-12-18: 18 strings changed (25 edits).
