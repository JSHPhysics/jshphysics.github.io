# AQA-only sections on `aqa-electricity`: evidence

Module: `tools/aqa_new_electricity.py`. Five sections, codes L1 to L5 of the approved list in `tools/aqa_notes.md`.

Papers: the AQA Higher questions and mark schemes in the Physics & Maths Tutor topic packs for 4.2 Electricity (kept out of the repository). "B-El" is the Set-B Electronics pack; "C-CPR" Set-C Current, Potential Difference and Resistance; "C-St" Set-C Static Electricity; "C-ET" Set-C Energy Transfers; "C-SP" Set-C Series and Parallel Circuits. The packs do not say which series a question is from, so the sections give no year or question number. No question was copied: every practice question is on new numbers and a new context. Specification quotations are from AQA 8463.

## L1 `aq-el-rp3` — Required practical 3: what changes the resistance of a circuit (T)

| Asked | Marks | Scheme words the section is built on |
|---|---|---|
| Specification 4.2.1.3 | spec only | "Required practical activity 3: Use circuit diagrams to set up and check appropriate circuits to investigate the factors affecting the resistance of electrical circuits. This should include: the length of a wire at constant temperature; combinations of resistors in series and parallel." |
| B-El Q7 stem | — | "A student investigated how the total resistance of identical resistors connected in parallel varied with the number of resistors. The student used an ohmmeter to measure the total resistance of the resistors." |
| B-El Q7(a) missing repeat from a mean | 2 | "15.7 = (15.8 + 15.3 + X) / 3 (1) / X = 16.0 (Ω) (1)" |
| B-El Q7(b) why a fourth reading did not improve precision | 2 | "precise results show little variation (1) / the 4th result was further away from the mean than the other values; allow the range of values has increased; ignore the 4th result was an anomaly (1)" |
| B-El Q7(c) number of resistors inversely proportional to mean total resistance, "Use data from the graph" | 3 | "two pairs of values of n and R showing that n × R = constant e.g. 2 × 24 = 48, 3 × 16 = 48 … (1) / third pair of values of n and R showing that n × R = constant (1) / (so) n × R = constant (showing the student was correct) (1); allow 1 mark each for two statements relating the change in number of resistors to the change in (mean total) resistance; allow 1 mark for use of data from graph to confirm at least one statement" |
| B-El Q7(d) why adding resistors in parallel decreases the total resistance | 2 | "multiple paths for charge / electrons to flow; allow current for charge (1) / total current is greater (for the same potential difference when more resistors are added) (1)". Used in the explanation of `aq-el-rp3-q8`; the question itself is already on the page (`el-n6-q4`). |
| C-CPR Q3(a), six-mark method (required practical 4), for the shape of a levelled method | 6 | Levels: "Level 3: The method would lead to the production of a valid outcome. The key steps are identified and logically sequenced." Indicative content includes "range of p.d.", "interval of p.d.", "take repeat readings and calculate a mean", "discard anomalies". |

The wire-length half has no question in the six packs. Its method (ammeter in series, voltmeter across the length under test, crocodile clip on a metre rule, small current and switching off to keep the temperature constant, straight line through the origin) is written from the specification statement; the six-mark model in `aq-el-rp3-q1` is laid out on the pattern of the C-CPR Q3(a) indicative content and is introduced as levelled, with no claim about per-point marks. The remark that a line may miss the origin because of a zero error in the clip position or contact resistance is physics, not from a scheme.

## L2 `aq-el-mains-situations` — Mains situations (N)

| Asked | Marks | Scheme words |
|---|---|---|
| B-El Q9(b) why an electrician replacing a switch would get a shock unless the circuit was disconnected from the mains | 3 | "one wire in the switch is live; allow the switch / circuit is live; allow one wire is at a potential of 230 V (1) / the electrician is earthed or the electrician is at earth potential (1) / (so) there will be a (large) potential difference between the live wire and the electrician / earth (if the electrician touched the wire) (1)" |
| B-El Q1(c) effect of closing a switch connected in parallel with a variable resistor | 2 | "current would be (almost) zero (in the variable resistor) (1) / (because) the switch has (effectively) zero resistance or the potential difference across the variable resistor is (effectively) zero; the switch's resistance is much lower than the variable resistor; allow the switch creates a short circuit (1)" |
| B-El Q9(a) resistance of a person from power and pd (context for `-q6`) | 5 | "5.75 = I × 230 … I = 0.025 (A) … R = 9200 (Ω)" |
| Specification 4.2.3.2 | spec only | "Students should be able to explain: that a live wire may be dangerous even when a switch in the mains circuit is open; the dangers of providing any connection between the live wire and earth." "The potential difference between the live wire and earth (0 V) is about 230 V." |

The open-switch situation has no question in the packs; it is written from the specification bullet. The sentence that a live-to-neutral short circuit gives a very large current that heats the cable is physics consistent with the borrowed `mains-safety` section, which the new section links to for the fuse and earth wire.

## L3 `aq-el-fuse-led-diode` — The fuse, diode and LED symbols, and the diode in required practical 4 (N)

| Asked | Marks | Scheme |
|---|---|---|
| C-CPR Q2(a) (also filed as Set-C Domestic Q2(b)) "Draw the circuit symbol for a fuse" | 1 | A drawing: a rectangle with the wire passing straight through it. |
| C-CPR Q4(a) "Draw the circuit symbol for an LED" | 1 | A drawing: the diode triangle and bar inside a circle with two arrows pointing away; "allow:" the same without the circle (checked on the PDF page). |
| C-CPR Q1(d) "Draw the circuit symbol for a thermistor" | 1 | A drawing: a rectangle with a diagonal line through it ending in a short horizontal tail. |
| B-El Q3 Figure 2 | — | The LDR is printed as a resistor inside a circle with two arrows pointing in. |
| Specification 4.2.1.4 | spec only | "The current through a diode flows in one direction only. The diode has a very high resistance in the reverse direction." "Required practical activity 4: use circuit diagrams to construct appropriate circuits to investigate the I–V characteristics of a variety of circuit elements, including a filament lamp, a diode and a resistor at constant temperature." |
| C-CPR Q3(a) six-mark method for the filament lamp | 6 | Indicative content: "ammeter in series with filament lamp / current measured with an ammeter / voltmeter in parallel with filament lamp / p.d. measured with a voltmeter / variable resistor (or variable power pack or variable number of cells) used to vary current in and p.d. across filament lamp / range of p.d. of 0 to 6 V / interval of p.d. of 1 V / reverse connections to power supply to obtain negative values / take repeat readings and calculate a mean / discard anomalies. Indicative content may be seen in a circuit diagram. Level 3 answer: needs to include a circuit which would work (if included) and a method to obtain negative values." |

No pack has a question on the diode in the practical. The protective resistor, the milliammeter and the small steps of potential difference are the standard method for the diode (AQA's practical handbook was not available to this session), stated as method, not as marking. No turn-on voltage is given, because 4.2.1.4 does not have one.

## L4 `aq-el-sensor-calcs` — Sensor circuits with numbers, and answers in the units asked for (T)

| Asked | Marks | Scheme words |
|---|---|---|
| C-CPR Q1(e) pd across a thermistor at 20 °C from a resistance–temperature graph, 400 Ω in series, 12 V; "Determine" | 5 | "R_Total = 400 + 80 (= 480 Ω) (1) / 12 = I × 480 or I = 12/480; allow a correct substitution / rearrangement with R_Total in range 470 – 490 Ω (1) / I = 0.025 (A) (1) / V = 0.025 × 80 (1) / V = 2.0 (V) (1) OR total R = 400 + 80 (= 480) (1) / ratio (Th:R) = 80:480 (1) / ratio = 1:6 (1) / V = 1/6 × 12 (1) / V = 2.0 (V) (1); allow a range of R_Th between 70 and 90 Ω; allow an answer in the range 1.8 (V) to 2.2 (V)" |
| B-El Q3(d) LDR and fixed resistor as the light intensity decreases | 2 | "potential difference increases (1) / current decreases (1)" |
| B-El Q3(e) resistance of the LDR when the pd across it is 4 V, with a reason | 2 | "1000 (Ω); reason only scores if R = 1000 (Ω) (1) / potential difference is shared in proportion to the resistance; allow a justification using a correct calculation (1)" |
| B-El Q3(f) current to 2 significant figures | 4 | "12 = I × 7000 (1) / I = 12/7000 (1) / I = 1.71 × 10⁻³ (A); an answer that rounds to 1.7 × 10⁻³ (A) scores 3 marks (1) / I = 1.7 × 10⁻³ (A); this answer only; or I = 0.0017 (A) (1)" |
| B-El Q1(b) show current inversely proportional to resistance from a graph | 2 | "the product of current and resistance = a constant (1) / calculation of constant (2.88) using three or more pairs of values (1); if no other marks scored allow for one mark a statement that doubling one quantity (R or I) halves the other quantity" |
| B-El Q1(a) pd from a power in mW and a current read from a graph; "Determine" | 4 | "I = 0.08 (A); an incorrect value of I from the graph can score all subsequent marks (1) / 0.230 = 0.08 × V; allow a correct substitution of an incorrectly/not converted value of P (1) / [rearrangement] (1) / V = 2.875 (V) (1)" |
| C-CPR Q1(b) resistance from 340 mW and 0.75 A | 4 | "340 mW = 0.34 W (1) / 0.34 = 0.75² × R; allow a correct substitution of an incorrectly / not converted value of P (1) / allow a correct rearrangement of an incorrectly / not converted value of P (1) / R = 0.60 (Ω); allow an answer consistent with an incorrectly / not converted value of P; allow a correct answer given to more than 2 sf (1)" |
| C-CPR Q2(b) current from 2.0 C in 400 ms | 4 | "t = 0.400 (s) (1) / 2.0 = I × 0.400 (1) / [rearrangement] (1) / I = 5.0 (A) (1)" with the same "incorrectly / not converted" allowances |
| C-St Q1(d) (also C-ET Q1) pd from 0.60 J and 2.0 μC | 4 | "Q = 2 × 10⁻⁶ (C) (1) / 0.6 = 2 × 10⁻⁶ × V (1) / [rearrangement] (1) / V = 300 000 (V) (1)" |
| B-El Q6(b) charge from 2.5 kV and 0.0050 J | 3 | "Q = 2.0 × 10⁻⁶ (C) or Q = 0.0000020 (C); these answers only; an answer of 2 × 10⁻³ (C) scores 2 marks" |
| C-ET Q4 charge flow from 3.24 × 10¹¹ J at 230 V, to 3 significant figures | 4 | "3.24 × 10¹¹ = Q × 230 (1) / [rearrangement] (1) / Q = 1408 695 652 (C) (1) / Q = 1.41 × 10⁹ (C); allow correct rounding of an incorrect answer using data from the question (1)" |
| B-El Q4(c) current from 1.8 kW and 32 Ω | 3 | "1800 = I² × 32 (1) / I² = 1800/32 or I² = 56.25 (1) / I = 7.5 (A); this answer only (1); an answer of 0.237 (A) scores 2 marks" |

The sentence "In AQA mark schemes for four-mark calculations the conversion was the first mark, and the marks for substitution, rearrangement and the answer could still be given to a student who had not converted" rests on the three Set-C schemes above (C-CPR Q1(b), Q2(b), C-St Q1(d)). The older Set-B schemes mark differently (a missed conversion loses the answer mark only); the sentence does not say "always". The spark in `-q6` is not tagged P: $E = QV$ on a spark is filed for both courses (B-El Q6(b), C-ET Q1).

## L5 `aq-el-sphere-field` — The field of an isolated charged sphere (N, P)

| Asked | Marks | Scheme words |
|---|---|---|
| Specification 4.2.5.2 (physics only) | spec only | "A charged object creates an electric field around itself. The electric field is strongest close to the charged object. The further away from the charged object, the weaker the field. A second charged object placed in the field experiences a force. The force gets stronger as the distance between the objects decreases. Students should be able to: draw the electric field pattern for an isolated charged sphere; explain the concept of an electric field; explain how the concept of an electric field helps to explain the non-contact force between charged objects as well as other electrostatic phenomena such as sparking." |
| C-St Q1(b) "What is an electric field?" | 1 | "the region (around a charged object) where another charged object experiences a force; allow space / area for region; allow particle for object" |
| C-St Q1(c) field strength as the distance from the dome increases | 1 | "(electric field strength) decreases" |
| C-St Q1(a) why the student's hair stands on end (negatively charged dome) | 3 | "electrons are transferred to the student (1) / (so) her hair is negatively charged; allow each hair has the same (negative) charge (1) / (and) like charges repel (1); do not accept student being positively charged for MP1 and MP2" |
| C-St Q1(e) which change increases the distance a spark can jump (tick one) | 1 | "decreased electrical resistance of air" (the other boxes: decreased charge on the dome, decreased electric field strength, decreased potential difference) |
| B-El Q6(a) force on charged hair | 2 | "non-contact (force)" is the first mark |

No pack asks for the drawing itself; the drawing rules are from the specification and agree with the borrowed `electric-fields` and `field-diagrams` sections. Tag P from "4.2.5 Static electricity (physics only)". Model answers for a charged object that moves follow the author's rule (force on the named object, then its acceleration), which adds to what the AQA scheme credits and does not conflict with it.

## Could not do, or uncertain

- **The diode in a circle.** The module draws the diode inside a circle, as AQA draws the LED. The LED is confirmed by the C-CPR Q4(a) scheme; the plain diode appears in no question in the packs and AQA's symbol chart is a figure that is not in the specification text this session had. Check against the chart on the specification's page for 4.2.1.1.
- **The diode method** (protective resistor, milliammeter, small steps) is not from an AQA document; see L3.
- **The wire-length method** is from the specification statement alone; no AQA question or scheme for it was available.
- Things the first review listed that are outside the five approved codes and were not written: choosing the most suitable of several thermistors from a graph (B-El Q8(d)); why a filament lamp's power does not quadruple when the pd doubles (C-CPR Q3(d)); switches that add parallel branches and raise the power output (C-SP Q1(b)); the pd–distance line for a spark in humid air (B-El Q2(c)); electrical energy into heating water (B-El Q5(c)).
- The borrowed `electric-fields` figure still shows parallel plates beside the point charge (with a caption that AQA asks only for the first). The new section's figure has no plates; the old figure is in the Edexcel module and was not touched.

## After the independent check

A separate agent read the built sections cold against the specification and the papers and reported nine findings; no stored answer and no AQA marking claim was wrong. All nine were accepted.

| # | Finding | What was done |
|---|---|---|
| 1 | `aq-el-rp3` wire figure: the voltmeter leads joined the wire inside the clips, so it was not across the length under test. | The leads now go to the two clips (x = 120 and x = 372). |
| 2 | `aq-el-mains-situations` figure: the parallel switch is drawn open but was labelled "closed". | Label now reads "when closed: almost zero resistance, so the current goes this way" (the question uses the drawing for both cases). |
| 3 | `aq-el-sensor-calcs-q3` repeated the data of the explanation above it. | Re-set on new numbers (10 Ω 0.48 A, 16 Ω 0.30 A, 24 Ω 0.20 A, 40 Ω 0.12 A; product 4.8, checked in the module). |
| 4 | `aq-el-fuse-led-diode`: the six-mark scheme quoted beside the diode method was for the filament lamp. | The sentence now says "for the filament lamp in this practical", keeps the scheme's "if one was drawn", and adds that the diode needs the protective resistor and smaller steps. |
| 5 | `aq-el-rp3-q5` depended on the question before it. | The three readings and the mean are now in its own stem. |
| 6 | `aq-el-rp3-q3` used the wire of the graph above, so both answers could be read off it. | Re-set on a different wire: 1.5 V and 0.60 A at 50 cm (2.5 Ω), then 80 cm (4.0 Ω), computed in the module. |
| 7 | Two hints did the step. | `-q3b`: "Compare the two lengths." `aq-el-mains-situations-q4b`: "What is the resistance of the closed switch?" |
| 8 | `aq-el-sensor-calcs-q6` used a spark (physics only) in a both-course section. | Context changed to an X-ray tube; same numbers, same answer (120 kV), no tag needed. |
| 9 | T junctions had no dots. | Junction dots added to the diode circuit, the short-circuit drawing and the ohmmeter rails. |

Also, at the coordinator's request, whole-number answers with a wrong whole number inside the default 2% were given a tolerance of 0.001: `aq-el-fuse-led-diode-q7b` (200 Ω), `aq-el-sensor-calcs-q2a` (6000 Ω), `-q6` (120 kV) and `-q7` (3.26 × 10⁷ C; the unrounded 32 608 696 still passes). The graph-reading chain `-q1a` to `-q1c` keeps its wider tolerances on purpose. No id changed. The drawings were rendered and looked at again; both tiers pass `check_topic.js`.

Text put through the humanizer skill on 2026-12-18: 12 strings changed.
