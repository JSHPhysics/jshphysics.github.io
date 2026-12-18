# aqa-energy: evidence for the AQA-only sections (`tools/aqa_new_energy.py`)

Papers read: `1-Energy__Set-B Energy (H)`, `1-Energy__Set-C Energy Change in a System (H)` and `1-Energy__Set-C Conservation and Dissipation of Energy (H)`, question papers and mark schemes (the third file repeats four questions of the second). The Particle model and Forces files were searched for the insulation practical and for elastic-energy chains and have neither (the only hit, Set-B Forces, is a single $E_e$ calculation). The specification is AQA 8463, section 4.1. References are in the short form used in `energy.md`: "Set-B Qn", "Set-C ECS Qn". No question is copied: every question in the module is on new numbers and a new context.

Scheme lines are quoted exactly. Lines the text extraction lost (the first mark of Set-B Q2(d) and Q4(d)) are quoted from the first review (`review/aqa-energy.md`), which read them from the PDF.

## E3 · `aq-energy-resources-compare` Comparing energy resources (N, 4.1.3)

Specification 4.1.3: "The uses of energy resources include: transport, electricity generation and heating." "compare ways that different energy resources are used, the uses to include transport, electricity generation and heating"; "understand why some energy resources are more reliable than others"; "describe the environmental impact arising from the use of different energy resources". "Descriptions of how energy resources are used to generate electricity are not required."

| What AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| Set-B Q2(d): why solar power is unlikely to generate all the UK's electricity | 2 | "a really large area of land would need to be covered with solar cells" [1]; "due to the low useful power output of the solar cells — allow due to the low efficiency of the solar cells or number of hours of daylight is too low (in UK) or low solar intensity (in UK) or solar radiation (in UK) is too low or material for construction of solar cells and/or lithium batteries is in limited supply" [1] |
| Set-B Q2(c): useful power output from 7.8 kW and efficiency 0.15 | 3 | "useful power output = 0.15 × 7800"; "useful power output = 1170 (W) — this answer only but allow 1200 (W) if correct working shown"; "allow a correct substitution of an incorrectly/not converted value of total power input" |
| Set-B Q4(a): electric against diesel car, time for a journey longer than the electric range | 2 | "electric car journey will take a (much) longer time — allow diesel car journey will take a shorter time" [1]; "(because) battery will need recharging or (because) the car will need to stop for 40 minutes — allow diesel car will not need to be refuelled" [1] |
| Set-B Q4(b): "Show why" the diesel car has the greater range, with calculations | 3 | "energy stored in diesel = 45 × 51 = 2295 (MJ)" [1]; "energy stored in batteries = 0.95 × 280 = 266 (MJ)" [1]; "(so) the diesel stores more energy than the battery (and the diesel car has a higher range) — this mark is dependent on correct calculations of energy stored" [1] |
| Set-B Q4(d): parked electric cars and peaks in demand | 2 | "when cars are plugged in" [1]; "the energy from car batteries could be transferred back to the National Grid — allow mains supply for National Grid — allow energy from car batteries could be used to power household appliances" [1] |
| Set-B Q6(b): two environmental advantages of gas-fired over coal-fired | 2 | "Any two from: no sulfur dioxide released; doesn't cause acid rain; no particulates released; doesn't cause global dimming; less carbon dioxide released (per kg of fuel burned); less global warming — allow less climate change — allow less greenhouse gases; no solid waste; gas mining is less destructive than coal mining — ignore less air pollution" |
| Set-B Q12(a): advantages of nuclear power compared with shale gas | 3 | "no carbon dioxide emitted (to produce electricity) — no greenhouse gases is insufficient"; "doesn't cause global warming — allow climate change or greenhouse effect for global warming"; "nuclear power doesn't cause earthquakes"; "more energy released per kg of fuel (compared to shale gas)" |
| Set-C ECS Q3(b): time for a 3.0 kW generator to transfer 2.16 × 10⁷ J, in standard form | 5 | "3 kW = 3000 W" [1]; "all subsequent marks can score using an incorrectly / not converted value of P"; "t = 7200 (s)" [1]; "t = 7.2 × 10³ (s)" [1] |
| Set-C ECS Q3(c): why adding a solar power system makes a hydroelectric village's supply more reliable (graph of power over a year) | 2 | "in the summer the power output from the hydroelectric generator is lower but the solar power output would be greater — allow power output of hydroelectric generator depends on rainfall and power output of solar power system depends on light intensity" [1]; "so less variation in total power output (which improves the reliability of the supply) — allow electricity supply for total power output" [1]; "allow reference to specific months eg April to September" |

Where each went: `aq-en-rc-q3` (solar), `q4` (gas and coal), `q5` (nuclear against gas; the earthquake point belongs to the shale-gas stem and is left out), `q6` (wind-and-solar island, standing in for the hydroelectric village; q6c on a battery is from the stem of Set-B Q2, no scheme), `q7` and the worked example (energy stored from a table, then range and journey time), `q10` (efficiency), `q11` (vehicles back to the grid). `q1`, `q2`, `q8`, `q9` and the uses and reliability tables are from the specification; no paper in the files asks about geothermal or water waves.

Not from a scheme, and said without attribution: the per-resource impacts in the table other than those quoted above (noise and landscape for wind, flooded valleys, estuary habitats, radioactive waste, land for bio-fuel).

## E4 · `aq-energy-science-limits` What science can and cannot solve (T, 4.1.3)

Spec only. Specification 4.1.3: "consider the environmental issues that may arise from the use of different energy resources"; "show that science has the ability to identify environmental issues arising from the use of energy resources but not always the power to deal with the issues because of political, social, ethical or economic considerations."

No paper in the files asks for the four considerations. One part uses a scheme:

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-B Q6(c): how a graph of mean sea surface temperature suggests a student who does not believe in climate change is wrong | 2 | "mean sea surface temperature shows a (steady) increase" [1]; "over the time period on the graph — conditional on scoring 1st marking point — allow between a correct pair of dates at least 10 years apart — or from 16.45 (°C) to 16.96 (°C) — allow a correct pair of temperatures at least 10 years apart" [1] |
| Set-B Q6(a), Q10(d): percentage increase | 2 each | "% increase = … × 100"; "(1.5 / 9.5) × 100 = 15.8 (%)" |

Used in `aq-en-sl-q4a` and `q4b` (a table of air temperatures). The examples in the table of considerations, the worked example and `q1`, `q2`, `q3`, `q4c`, `q5` are mine, written from the specification sentence.

## E6 · `aq-energy-elastic-chains` Elastic energy handed on (T, 4.1.1.2)

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-C ECS Q1(a): energy store that increases as cords are stretched | 1 | "elastic potential (energy) — allow Ee / EPE" |
| Set-C ECS Q1(b): pod on two stretched cords, maximum height (labelled "Physics only" in the file) | 6 | "Ee = 0.5 × 735 × 8.0²" [1] ("allow a correct substitution using k = 1470 (N/m) and e = 8 (m) or k = 1470 (N/m) and e = 16 (m) or k = 735 (N/m) and e = 16 (m)"); "Ee = 23 520 (J) — this answer only" [1]; "total Ee = 47 040 (J) — this answer only" [1]; "47 040 = 240 × 9.8 × h — allow a correct substitution of their calculated value of Ee (using Ee = 0.5ke²)" [1]; rearrangement, "allow a correct rearrangement using their calculated value of Ee" [1]; "h = 20 (m) — allow an answer consistent with their value of Ee" [1] |
| Set-C ECS Q1(c): why the real height is lower | 2 | "air resistance (opposes the motion of the pod upwards)" [1]; "(so) not all of the elastic potential energy will be transferred to gravitational potential energy — allow the energy transfer is not 100% efficient — allow some energy is transferred to the surroundings — allow some energy is dissipated — ignore energy is wasted — ignore reference to mass of person in pod" [1] |
| Set-C ECS Q7(a): toy aeroplane launched by a spring, maximum speed, "Give the unit" | 6 | "Ee = 0.5 × 50 × 0.12²" [1]; "Ee = 0.36 (J)" [1]; "0.36 = 0.5 × 0.020 × v² — allow a correct substitution of their calculated value of Ee" [1]; rearrangement "or v² = 36" [1]; "speed = 6.0" [1]; "m/s or metres/second" [1]. "Alternative approach: (F = ke) … (maximum) F = 6.0 (N) (1) (F = ma) … (maximum) a = 300 (m/s²) (1) mean a = 150 (m/s²) (1) (v² − u² = 2as) v² = 2 × 150 × 0.12 (1) or v² = 36; v = 6.0 (1); m/s (1)" |
| Set-C ECS Q7(c): one factor that would increase the horizontal distance | 1 | "increasing the extension of the spring or more elastic potential energy or increase the angle of release (to the horizontal by a small amount) — allow other factors that would increase the horizontal distance travelled eg a tail-wind — ignore factors without a change specified e.g. extension unqualified would not score — ignore changing the spring or changes to the toy aeroplane" |
| Set-C ECS Q4(b): baby bouncer, energy transfers between two stationary positions | 3 | "(in position A) the baby has gravitational potential energy — allow Ep" [1]; "(as the baby moves down this) is transferred to kinetic energy (of the baby) and / then elastic potential energy (of the spring) — allow Ek, Ee" [1]; "(in position B) all the energy is elastic potential energy — ignore energy dissipated to the surroundings" [1] |

Where each went: the two "Where the six marks are" paragraphs; the worked example and `aq-en-ec-q4` (two springs, to a height); `q2` (to a speed); `q3` (cm conversion, to a height, then why the real height is lower); `q5` (the chain backwards; mine); `q6` (three stages, a climber on a rope); `q7` (a change, with its direction; the stem asks for launch speed, so only the first two alternatives of Q7(c) are used).

Tag: none. The specification does not mark 4.1.1.2 as Physics only; the "(Physics only)" label on ECS Q1(b) is the paper file's. See "Not done".

## E7 · `aq-energy-power-context` Power in context (T, 4.1.1.4)

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-B Q13(a): mass of air passing each second from volume and density | 3 | "m = 1.2 × 2.3 × 10⁴"; "m = 27 600 (kg) — allow an answer of 28 000 (kg) or 2.8 × 10⁴ (kg)" |
| Set-B Q13(b): "The power output of the turbine is directly proportional to the kinetic energy of the air passing the blades each second." Effect of halving the wind speed | 3 | "mass of air passing the turbine blades is halved which decreases kinetic energy by a factor of two" [1]; "(wind speed is halved) decreasing kinetic energy by a factor of four" [1]; "so kinetic energy decreases by a factor of eight" [1]; "allow power output for kinetic energy throughout" |
| Set-B Q13(c): speed of the air from 388 kW and 13 800 kg each second, 100% efficient | 3 | "388 000 = 0.5 × 13 800 × v² — this mark may be awarded if P is incorrectly / not converted" [1]; "v² = 56.2" [1]; "v = 7.50 (m/s) — an answer that rounds to 7.50 (m/s) only" [1] |
| Set-C ECS Q6(a): power of a girl running upstairs (60.0 kg, 175 cm, 1.40 s, 9.8 N/kg) | 5 | "h = 1.75 (m)" [1]; "Ep = 60 × 9.8 × 1.75" [1]; "Ep = 1029 (J)" [1]; "allow a correct substitution using their calculated value of Ep" [1]; "P = 735 (W)" [1] |
| Set-C ECS Q6(b): two reasons the total power output was greater | 2 | "girl increases her kinetic energy (as well as increasing her gravitational potential energy)" [1]; "some energy is wasted in her muscles or some energy transferred as thermal energy (to surroundings) — allow some energy transferred due to air resistance — ignore unqualified references to friction — ignore references to sound" [1] |
| Set-C ECS Q6(c): a boy takes longer with the same power | 1 | "the boy's mass was greater than the girl's mass" |
| Set-B Q10(a): cyclist at constant speed (two gaps) | 2 | "chemical" [1]; "equal to — allow the same as" [1]; "in this order only". The sentence the second gap sits in did not survive the text extraction beyond "The speed of the cyclist is constant when the work done by the cyclist is"; the section states the physics (work done by the cyclist equals the work done against the resistive forces) without attributing it. |
| Set-B Q10(d): percentage increase in speed read from a power–speed graph | 2 | "11 − 9.5 = 1.5 (m/s)"; "(1.5 / 9.5) × 100 = 15.8 (%)"; "an answer of 16 (%) scores 2 marks" |
| Set-B Q10(e): effect of cycling uphill on maximum speed | 3 | "maximum speed is lower" [1]; "because maximum power output of cyclist is constant — allow maximum force on pedals is constant" [1]; "(but) additional work is done (against gravity) — do not accept additional work done against friction or air resistance — or gravitational potential energy (of cyclist) is increased" [1] |

Where each went: `aq-en-pc-q1` and the worked example (mass each second, then speed), `q2` (doubling, factor of eight), `q3` (a tidal-stream turbine at one third of the speed: factors 3, 9, 27; the scheme's structure on a different ratio), `q4` (stairs; q4c turns Q6(c) round: greater mass, same power, longer time), `q5` (steady speed), `q6` (an electric scooter uphill), `q7` (percentage increase from given readings).

## E2 · `aq-energy-insulation-practical` Required practical 2 (T, P; 4.1.2.1)

Specification: "Required practical activity 2 (physics only): investigate the effectiveness of different materials as thermal insulators and the factors that may affect the thermal insulation properties of a material." 4.1.2.1: "The higher the thermal conductivity of a material the higher the rate of energy transfer by conduction across the material." The section is tagged P from the specification; the paper file does not label its question Physics only.

| What AQA asked | Marks | Scheme words |
|---|---|---|
| Set-C ECS Q5, the method as printed: "Wrap insulating material around the can"; "Put a fixed volume of boiling water in the can"; "Place the lid on the top of the can"; "Measure the time taken for the temperature of the water to decrease by a fixed amount"; "Repeat steps 1 – 4 using the same thickness of different insulating materials" | | (the method is paraphrased in the section's four steps; the quoted phrase "the same thickness of different insulating materials" is given in the text) |
| Set-C ECS Q5(a): independent and dependent variable | 2 | "independent variable: (type of) insulation / material — do not accept thickness of material" [1]; "dependent variable: time" [1] |
| Set-C ECS Q5(b): resolution of a thermometer | 1 | "0.1 (ºC)" |
| Set-C ECS Q5(c): why one thermometer is more likely to be misread | 1 | "viewing angle affects measurement or parallax error — allow judgement needed in reading the position (of the liquid in the thermometer) — allow the level of the liquid may be between lines — allow number of lines may be miscounted — ignore harder to read — ignore lines are close together — ignore human error" |
| Set-C ECS Q5(d): mass of water from 10.5 kJ, 85.0 °C to 65.0 °C | 3 | "E = 10 500 (J)" [1]; "allow a correct substitution and rearrangement using an incorrectly / not converted value of E" [1]; "m = 0.125 (kg)" [1] |
| Set-C ECS Q5(e): how two times compare the thermal conductivity of two materials | 2 | "(same) temperature decrease in a shorter time means a higher thermal conductivity — allow converse answer" [1]; "(because) the rate of energy transfer is higher" [1] |
| Set-B Q1(a): why the initial temperature of each ice cube was the same | 1 | "Initial temperature was a control variable" |
| Set-B Q1(b): which metal had the highest thermal conductivity, with a reason | 2 | "copper" [1]; "greater change in mass (than the other metals) — this mark is dependent on scoring the first mark — allow more ice melted (than the other metals) — allow the ice melted faster (than the other metals)" [1] |
| Set-B Q1(c): one source of random error | 1 | "variation in initial mass of ice cube — allow variation in initial volume of ice cube — or surface area of the ice cube touching the metal — allow melting of ice while handling — allow variation in room temperature — allow initial temperature of metal block" |

Where each went: `aq-en-rp2-q1` (variables and the comparison), `q2` (resolution), `q3` (misreading), `q4` (the $\Delta E = mc\Delta\theta$ step), `q5` (ice on plates of four materials for a fixed time), `q6`, `q7` and the worked example (thickness and number of layers).

The second half of the practical ("the factors that may affect the thermal insulation properties": thickness, number of layers) is from the specification; no paper in the files sets it. The layers data and the sentences on it carry no marking claim. The reasons given for the lid and for the fixed temperature decrease are mine, not a scheme's. The random-error examples for the can experiment (starting temperature, how tightly the material is wrapped, room temperature, the lid) are mine; only the ice-cube list is AQA's and it is the only one attributed.

## Not done, and uncertain

- **No AQA examiners' report and no Foundation paper** was available, so every marking statement rests on one Higher mark scheme and is worded "an AQA mark scheme".
- **E4 has no paper evidence** beyond the trend question. Which considerations AQA would credit for a given situation is my reading of the specification sentence.
- **E6 tag.** The paper file labels the two-cord question "(Physics only)". The specification does not, and the approved list has E6 untagged, so the section is untagged. If the author wants to follow the paper, `aq-en-ec-q4` and the worked example are the two-cord items.
- **E2 and the Particle model page.** `aq-en-rp2-q4` uses $\Delta E = mc\Delta\theta$, which is taught on the Particle model page; the section gives the equation in its strip and says the specific heat capacity is given.
- **Symbols.** These sections use AQA's $e$, $E_e$, $E_p$, $E_k$ and $g$ = 9.8 N/kg; the borrowed sections beside them use $x$, KE, GPE and 10 N/kg. The elastic-chains section says so in its first paragraph.
- **Set-B Q4(c)** (advantages of charging lanes in the road) and **Q3(c), Q5(c), Q9(c)** (minimum kinetic energy for a loop; why speeds are equal or differ) were not turned into questions: they are not on the approved list for this page.
- A drawing was made only for required practical 2 (the can, lid, thermometer and stopwatch).

## After the independent check

A second agent, given the built page and the papers but not this file, checked the five sections. It found no wrong stored answer, no wrong `correct` index, no false AQA marking claim (27 checked) and no physics error that changes an answer. Its 14 findings, all acted on; no id changed.

| # | Finding | What was done |
|---|---|---|
| 1 | `aq-en-rc-q10` stored 1170 W with 2 s.f. data, so a rounded 1200 was marked wrong; the answer also equalled the real paper's | Re-set on 8.5 kW and 0.14: 1190 W (1200 is now inside the 2% band) |
| 2 | `aq-en-ec-q3b`, `q4`: g = 10 landed on the edge of the 2% band | `tolerance` 0.01 on both; `q5` left (g = 10 rounds to the same answer) |
| 3 | `aq-en-sl-q4b`: a percentage increase of a Celsius temperature has no physical meaning | Re-set: mean increase per decade, 0.33 °C (computed in the module) |
| 4 | The flashcard turned one scheme's "at least 10 years apart" allowance into a rule | Flashcard now says "the time period, or the first and last values"; the `q4a` sentence, which reports the one question, is kept |
| 5 | The section gave time-for-a-fixed-decrease as the only method | One sentence added on the fixed-time method and its dependent variable; the flashcard mentions it |
| 6 | `aq-en-rp2-q1`: aluminium foil cannot be the same thickness as felt and works mainly by radiation | Foil replaced by newspaper in the table and in `q1d` |
| 7 | `aq-en-rp2-q5`: the stem said the plates start at room temperature, against the model's random errors | "and start at room temperature" removed from the stem |
| 8 | Tidal-barrage worked example called a reason "social, or environmental"; `aq-en-sl-q1` had a government deciding on cost | Reason 2 is now "social"; `q1` is now "A company decides" |
| 9 | Hints in `aq-en-ec-q2b`, `q3b` showed the answer to part (a); `aq-en-rp2-q1d` gave most of the marks | Hints rewritten to point at the step only |
| 10 | "$P = \tfrac{1}{2} m v^2$" for a turbine: units do not balance | Now the kinetic energy of the air passing in one second, with the power output directly proportional to it |
| 11 | Worked example's $E_e$ was 9.8 J, the same digits as g | Re-set: 500 N/m, 0.20 m, 0.50 kg gives 10 J, 20 J, 4.08 m (4.1 m to 2 s.f.) |
| 12 | `aq-en-rp2-q5b` model repeated itself | Second half now gives the rate of energy transfer |
| 13 | `aq-en-sl-q4c` model assumed a fossil-fuel link the stem did not give | The stem now states the link |
| 14 | Hydroelectricity listed as weather-dependent without qualification | Table and flashcard now say a generator without a large reservoir depends on rainfall; a reservoir stores water for release when needed |

The checker also noted that the live page lists the borrowed section id `insulation` twice. That is in `build_aqa.py`, not in these sections, and was left for the coordinator.

After the fixes: `build_aqa.py` and `build_manifest.py` pass; `check_topic.js aqa-energy` passes on Higher and on Foundation.

Text put through the humanizer skill on 2026-12-18: 16 strings changed.
