# aqa-space: the AQA-only sections (evidence)

Module: `tools/aqa_new_space.py` (page `aqa-space`). Five sections, all tagged P (4.8 is Physics only). None is tagged H: the only Higher-only content in 4.8 is the two "(HT only)" bullets of 4.8.1.3 (changing velocity at unchanged speed; radius and speed of a stable orbit), which stay in the borrowed `circular-orbits` and `orbit-explain`. The one paper part marked "(HT only)" is SS Q2(c), which none of these sections answers.

Paper short names: **B** = Set-B Space Physics (H) (separate only); **RS** = Set-C Red Shift (H); **SS** = Set-C Solar System, Stability of Orbital Motions & Satellites (H). "Spec" = AQA 8463. Question papers and mark schemes were read as text; figures are missing from the text files and were not opened in the PDFs for this pass (the first review, `review/aqa-space.md`, checked them). No question was copied: every question in the module has new wording, new numbers and new contexts.

## S1 `aq-space-big-bang` (N, P) The Big Bang and the expanding universe — 4.8.2

| AQA asked | Marks | Scheme words the section is built on |
|---|---|---|
| B Q2(b) "How does the Big Bang theory describe the universe when it began?" | 1 | "(extremely) hot and dense / ignore very small" |
| B Q2(c) "Describe the relationship between the speed of a galaxy and the distance the galaxy is from the Earth." (straight-line graph) | 1 | "(directly) proportional / allow a correct description of direct proportionality / ignore positive correlation" |
| B Q2(e) "Explain how the data in the figure above supports the suggestion that the universe began from a very small region." | 2 | "the furthest galaxies are moving the fastest [1]; (this suggests) the universe is expanding (from a very small region) [1]" |
| RS Q3(b) "Explain how above diagram provides evidence for the Big Bang theory." (galaxies with velocity arrows relative to the Milky Way) | 2 | "the furthest galaxies are moving away (from the Milky Way) the fastest [1]; (which suggests that) at some time all galaxies / matter started at the same point [1]" |
| B Q1(c) "Which galaxy would show the smallest observed change in the wavelength of visible light? Give a reason for your answer." (scatter of four galaxies) | 2 | "A [1]; it is (moving away from Earth) the slowest or it is the closest (to the Earth) / reason only scores if A is chosen [1]" |
| RS Q1(a) "Explain what these light spectra tell us about the velocities of galaxy A and galaxy B." (Sun and two galaxies) | 3 | "both show red-shift so both are moving away from us or the wavelength of the (absorption) lines has increased so both are moving away from us [1]; A shows a greater red-shift (than B) [1]; so A is travelling faster (than B) [1]" |
| RS Q2(a) "Explain what conclusions can be made about galaxies A and B." | 3 | "galaxy A has the greater red shift [1]; (so) A is travelling (away from us) faster (than B) [1]; (because) A is further away (from us than B) / if no other marks awarded, allow 1 mark for galaxy A and galaxy B are moving away from us [1]" |

Specification 4.8.2: "The Big Bang theory suggests that the universe began from a very small region that was extremely hot and dense."; "The further away the galaxies, the faster they are moving and the bigger the observed increase in wavelength."; "The observed red-shift provides evidence that space itself (the universe) is expanding and supports the Big Bang theory."; "the change of each galaxy's speed with distance is evidence of an expanding universe"; "how red-shift provides evidence for the Big Bang model". 4.8.1.1: "Our solar system is a small part of the Milky Way galaxy."

Where each is used: the worked example follows RS Q1(a); `aq-sp-bb-q5` follows RS Q2(a) (with the roles of the two galaxies swapped and the fallback mark quoted); `q4a`–`q4c` follow B Q1(c) and B Q2(e); `q6` follows RS Q3(b); `q1`, `q2` follow B Q2(b), (c).

Not from a scheme:
- `aq-sp-bb-q8` (4 marks, "Explain how red-shift provides evidence for the Big Bang theory") is the specification bullet written as one chain from the two 2-mark schemes above and RS Q3(a). No paper in the files sets it as a 4-mark question.
- The sentence "It does not show that we are at the centre of the universe" is not in the specification or a scheme. It is there because RS Q3's diagram puts the Milky Way in the middle.
- The graph is in millions of light-years and thousands of km/s (2000 km/s per 100 million light-years, about 61 km/s per megaparsec). AQA's own graph used "m/s × 10⁷" and "terametres × 10¹²"; the light-year is not a specification term, so the text defines it in a bracket and says the axis may carry a power of ten. The app's axis labels cannot show a power of ten reliably, which is why.

## S4 `aq-space-elements` (T, P) Where the elements come from — 4.8.1.2 — spec only

Specification 4.8.1.2: "Fusion processes in stars produce all of the naturally occurring elements. Elements heavier than iron are produced in a supernova. The explosion of a massive star (supernova) distributes the elements throughout the universe. Students should be able to explain how fusion processes lead to the formation of new elements."

Nearest scheme lines: SS Q3(a) indicative content "fusion of small nuclei into larger nuclei (hydrogen into helium)"; B Q4(c) "explosion of a red super giant or a supernova".

No paper in the files asks this, so the model answers are written from the specification's sentences. Three things go a little past its wording and should be read with that in mind: "the larger nucleus has more protons, so it is a different element" (my explanation of "formation of new elements"); "fusion in a star makes elements up to iron" (the specification says only that the heavier ones are made in a supernova; the borrowed `star-cycles` table already says "up to iron"); and the inference that the Sun's nebula held material from an earlier supernova (`aq-sp-el-q5`, the worked example), which is a common use of this content but is not in the specification.

## S5 `aq-space-compare-stars` (T, P) Comparing the two life cycles; the temperature–luminosity diagram — 4.8.1.2

| AQA asked | Marks | Scheme words |
|---|---|---|
| SS Q3(a) "Compare the formation and life cycles of stars with a similar mass to the Sun to stars with a much greater mass than the Sun." | 6 | "Level 2: Scientifically relevant features are identified; the way(s) in which they are similar/different is made clear and (where appropriate) the magnitude of the similarity/difference is noted. 4−6. Level 1: Relevant features are identified and differences noted. 1−3." Indicative content: "all stars: • form in a cloud of gas and dust (nebula) by gravity – mostly hydrogen • forms a protostar • fusion begins • fusion of small nuclei into larger nuclei (hydrogen into helium) • main sequence star – stable period where gravitational forces (inwards) balance forces (outwards) due to fusion processes. comparisons: • stars about the same size as the Sun expand to become a red giant, stars much bigger than the Sun expand to become a red super giant • stars about the same size as the Sun contract (and temperature increases) to become a white dwarf, stars much bigger than the Sun explode in a supernova • stars about the same size as the Sun (cool to) become a black dwarf, stars much bigger than the Sun become either a neutron star or black hole" |
| B Q1(b) "Describe what will happen to the star between the main sequence stage and the end of the star's life cycle. You should include the names of the stages…" | 3 | "(the star will) expand to become a red giant / the answers must be in the correct sequence to score all 3 marks [1]; (the star will) collapse to become a white dwarf / allowed outer layers ejected for collapsed [1]; (the star will) cool to become a black dwarf / if no other marks score, allow red giant, white dwarf, black dwarf in the correct order for 1 mark [1]" |
| B Q4(h) "Describe what will happen to the Sun between it leaving the main sequence group and becoming a white dwarf. Use information from the diagram." (diagram of four groups of stars; "A star with a relative luminosity of 1 emits the same amount of energy every second as the Sun.") | 4 | "Level 2: Scientifically relevant facts, events or processes are identified and given in detail to form an accurate account. 3-4. Level 1: Facts, events or processes are identified and simply stated but their relevance is not clear. 1-2." Indicative content: "• Sun goes from main sequence to red giant • then from red giant to white dwarf • when the Sun changes to a red giant the surface temperature will decrease • and the relative luminosity will increase • when changing from a red giant to a white dwarf the surface temperature increases • and the relative luminosity decreases" |

Notes:
- The six-mark question can only be asked one way, so the worked example and `aq-sp-cmp-q1` both answer it; the practice stem is new (two named stars, twenty times the Sun's mass, "what will happen to each in the future").
- The diagram is my own drawing (four groups: main sequence, red giants, supergiants, white dwarfs; log scales; temperature decreasing to the right, as the first review says AQA's x-axis runs). The names of AQA's four groups could not be read from the text file. The worked example is the Sun's path, as AQA asked; the practice four-marker (`q7`) starts from a red giant and adds the white dwarf cooling, which is from the B Q1(b) scheme ("cool to become a black dwarf") and not from the B Q4(h) content.
- The page writes "red supergiant"; AQA prints "red super giant". The section says so once.

## S6 `aq-space-orbit-calc` (T, P) Orbit calculations from a graph — 4.8.1.3 (with $s = vt$ from 4.5.6.1.2)

| AQA asked | Marks | Scheme words |
|---|---|---|
| B Q3(b) graph of orbit length against height; "A satellite orbits 300 km above the Earth's surface at a speed of 7.73 km/s. Calculate how many complete orbits of the Earth the satellite will make in 24 hours." | 5 | "length of orbit taken from graph = 42 100 (km) [1]; 42 100 = 7.73 × time or allow their distance = 7.73 × time [1]; time (1 orbit) = 5446(s) / allow a value consistent with their distance [1]; = 15.86 / allow a value consistent with their distance [1]; number of orbits = 15 / allow a value consistent with their distance / an answer of 16 scores 4 marks [1]"; alternative: "length of orbit taken from graph = 42 100 (km) (1); distance = 667 872 (km) (1); = 15.86 (1) allow a value consistent with their two distances; number of orbits = 15 (1)"; "up to full marks can be awarded for a method calculating velocity in km/h and time in hours / an answer of 15 scores 5 marks" |

The fraction lines of the scheme are lost in the text file, so "time = distance ÷ 7.73" and "86 400 ÷ time" are understood, not quoted.

Numbers in the module are new and computed in Python: the graph is the line length = 40 000 km + 6.25 km per km of height (the true value is 2π ≈ 6.28, chosen so that 400, 800, 1200 and 1600 km fall on major gridlines); speeds are circular-orbit speeds for those heights to 3 s.f. The worked example (400 km, 7.67 km/s) gives 15.6 → 15, so the rounding trap is in it; `q4` (km/h route) gives 14.9 → 14. The three "complete orbits" answers are stored as whole numbers with a 0.5% tolerance so that the unrounded value and the rounded-up value are both marked wrong.

## S2 `aq-space-not-understood` (T, P) What is not yet understood — 4.8.2

| AQA asked | Marks | Scheme words |
|---|---|---|
| B Q2(f) "The Big Bang theory suggested that gravity would slow the rate at which galaxies move away from the Earth. New observations suggest that distant galaxies are moving away from the Earth at an increasingly fast rate. What do the new observations suggest is happening to the universe?" | 1 | "expanding at (an ever) greater rate / allow expanding faster" |
| RS Q3(c) "Sometimes scientists have to change theories about the universe. Give the reason why." | 1 | "there are new observations / evidence that does not fit into current theory / model / allow specific examples of new observations / theories such as dark matter or dark energy" |
| B Q2(g) "Give one reason why peer review is an important process." | 1 | "any one from: • detects false claims / allow provides credibility • detects inaccurate data / allow detects mistakes • detects bias / allow removes bias • verifies new data / allow checks validity • provides a consensus (of opinion) / ignore shows data is accurate / ignore proves a theory" |
| B Q3(c) "The predicted data can be considered to be accurate. Give the reason why." | 1 | "the predicted data is very close to the actual data" |
| B Q3(d) "Explain why the discovery of Uranus was important." | 2 | "supported the prediction (made by Bode) / allow predicted and actual values are very close [1]; so provides evidence that the equation is true / correct / works / accurate / allow proves for provides evidence [1]" |

Specification 4.8.2: "Since 1998 onwards, observations of supernovae suggest that distant galaxies are receding ever faster."; "how scientists are able to use observations to arrive at theories such as the Big Bang theory"; "that there is still much about the universe that is not understood, for example dark mass and dark energy." Specification 4.8 introduction: "'Dark matter', which bends light and holds galaxies together but does not emit electromagnetic radiation, is everywhere – what is it? And what is causing the universe to expand ever faster?"

Notes:
- What dark matter and dark energy are is in the section only as far as the specification's introduction goes (the table's two rows). No paper asks what either is; (Both were cut back after the independent check: see the end of this file.)
- "The universe is expanding on its own says nothing new" is my reading of the scheme (the answer has to be about the rate); the scheme does not list it as an ignore.
- `aq-sp-nu-q7` re-sets B Q3(c), (d) and B Q2(g) on the prediction and discovery of Neptune (1846, found within one degree of the predicted position). The history is from memory and was not looked up.
- The peer-review and prediction marks overlap the Skills page's A4 (written by another writer). This section keeps to the three rows of one table and one question group, because AQA set these marks inside space questions.

## Could not do, or unsure

- **Figures were not seen.** The spectra, the velocity-arrow diagram, the speed–distance graphs, the orbit-length graph and the star-group diagram are missing from the text files; the drawings and graphs here are new ones made from the question wording and the first review's description.
- **"universe" in lower case**, as AQA prints it, in these five sections; the borrowed sections on the page write "Universe". Likewise "solar system".
- **A figure cannot sit inside a question** (question text is rendered inside a paragraph), so the spectra for `aq-sp-bb-q5` are in a short part headed "Figure for the practice questions" just above the practice, and `q5`, `q6` and the star-group questions point to their figures in words. If the app later lets a question carry a diagram, move them.
- **No calculation type** was asked for or added (TYPES is empty); the orbit calculation is practised inside its section only.
- **No blind check by a separate agent** was run on these sections; `check_topic.js` passes on both tiers.

## After the independent check

The blind check (`review/blind-aqa-space.md`) found no wrong stored answer, correct index or physics error, and eleven other things. All eleven were accepted. No id changed; no question was deleted. `build_aqa.py` runs clean for this page and `check_topic.js aqa-space` passes on both tiers afterwards (numeric 7 of 7; choice 31 of 31 Higher, 26 of 26 Foundation).

1. **`aq-space-not-understood`, worked example repeated by q1, q4, q5.** Fixed by re-setting the three practice questions; the worked example stays. `aq-sp-nu-q1` now gives the answer "The universe is expanding" and asks why it does not answer the question (2 marks). `aq-sp-nu-q4` is a new context (a theory predicts a star dimming, a new telescope shows it brightening; 2 marks). `aq-sp-nu-q5` asks why the Big Bang theory is not a complete explanation, with two examples (2 marks).
2. **`aq-space-compare-stars`, worked six-marker repeated by q1.** `aq-sp-cmp-q1` is now a different task: a student's two separate paragraphs are given and have to be rewritten as a comparison, adding what is the same for both stars. The content is necessarily the same indicative content (SS Q3(a)).
3. **Spectra: "three marks, one for each step".** The table now has four rows (moving away; greater red-shift; travelling faster; further away) and the sentence says how AQA set the three marks each way (RS Q1(a) for velocities, RS Q2(a) for conclusions).
4. **Star X outside the white dwarf group.** X moved to 14 000 K, relative luminosity 10^-2.7 (about (268, 247), inside the ellipse); the group's label moved left so the dot does not sit on it. `aq-sp-cmp-q4` still holds (hotter than the Sun, lower luminosity).
5. **Galaxy A's shift equal to the spacing of two Sun lines.** A's shift is now 44 px and practice galaxy Y's 46 px (its 52 px put a line 6 px from a Sun line); no shifted line is within 14 px of a reference line. A > B and Y > X as before.
6. **Link from the orbit calculation to the Higher-only `circular-orbits`.** Sentence and link removed.
7. **Dark matter detail beyond the specification.** The two-row table is gone; the section now says only that the specification names dark mass (dark matter) and dark energy as examples of what is not understood. `aq-sp-nu-q6` was re-set as "Which pair are examples of things … not yet understood?" (same id, still a choice, correct index 0). The flashcards "Why can dark matter not be seen?" and "What is dark energy the name for?" were removed (this section now has 5 cards; 31 new cards on the page).
8. **Unsourced marking remarks.** "Links 2 and 3 are where the marks usually are" removed; the two flashcards now say "An AQA mark scheme gave the mark for "hot and dense" and ignored "very small"" and "An AQA mark scheme ignored "positive correlation"".
9. **`aq-sp-bb-q3` check line.** Now "6 000 ÷ 300 = 20 km/s for each million light-years, and 20 × 500 = 10 000 km/s", computed in the module.
10. **`aq-space-elements` blurb.** Replaced with the suggested sentence. The flashcard "Which process in stars produces all of the naturally occurring elements?" was left: it is the specification's own sentence.
11. **Neptune group.** The stem and part (b) now name the theory of gravity; part (c) opens "Scientists publish new results so that other scientists can check them. This is called peer review."

The new drawings were not re-photographed after findings 4 and 5; the positions were checked by arithmetic.

Text put through the humanizer skill on 2026-12-18: 19 strings changed.
