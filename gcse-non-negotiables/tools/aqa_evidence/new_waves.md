# aqa-waves: evidence for the AQA-only sections (`tools/aqa_new_waves.py`)

Sources: the AQA Higher questions and mark schemes in the three Waves topic packs (kept out of the repository; referred to here as Set-B Waves, Set-C Waves in Air, Fluids and Solids = "Set-C WAFS", Set-C Electromagnetic Waves), and the AQA specification 8463, section 4.6. The packs do not say which series a question is from, so the page gives no year or question number. Figures are missing from the text of the papers; where a section depends on a figure this file says so.

Scheme words are quoted exactly. *allow*, *ignore*, *do not accept* and *insufficient* are the scheme's own labels.

## W1 `aq-magnification-nn` + type `aq-magnification` (N, P) — spec 4.6.2.5

| Asked | Marks | Words used |
|---|---|---|
| Spec only for the calculation. No question in the three Waves packs asks for a magnification (searched "magnif": no hit). The draft list said "Asked"; the lens question that was set (Set-B Waves Q1) asks for image words, a ray diagram, a curve description and an uncertainty. | – | Spec 4.6.2.5: "The magnification produced by a lens can be calculated using the equation: magnification = image height / object height. Magnification is a ratio and so has no units. Image height and object height should both be measured in either mm or cm." "Students should be able to apply this equation which is given on the Physics equation sheet." |
| Set-B Waves Q1(a): two other words for the image formed by a concave lens | 1 | "virtual; diminished; *allow* a description of diminished (eg smaller / reduced)". Used for the word "diminished" in the table (magnification below 1). |

Tags: 4.6.2.5 is "Lenses (physics only)", so P. Not HT only. The type's `boards` are Foundation and Higher.

## W2 `aq-transparent-translucent` (N, P) — spec 4.6.2.6

Spec only; no question in the packs (searched "transluc", "opaque", "transparent").

Spec 4.6.2.6 "Visible light (physics only)": "The colour of an opaque object is determined by which wavelengths of light are more strongly reflected. Wavelengths that are not reflected are absorbed." "Objects that transmit light are either transparent or translucent." "Colour filters work by absorbing certain wavelengths (and colour) and transmitting other wavelengths (and colour)."

The specification does not define the three words. The definitions (transparent: transmitted without scattering; translucent: transmitted and scattered; opaque: none transmitted) are the standard ones and are mine, not AQA's wording. The section makes no claim about AQA's marking.

## W3 `aq-black-body` (N, P) — spec 4.6.3.1 (and the graph of 4.6.3.2)

| Asked | Marks | Scheme words |
|---|---|---|
| Set-B Waves Q12(b): "What is meant when an object is described as a perfect black body?" | 1 | "the object absorbs all of the radiation incident on it *or* the object does not reflect or transmit any radiation *or* the object is the best possible emitter of radiation" |
| Set-B Waves Q12(a): a ray of light enters a tin can through a small hole; "Explain why the small hole looks black." | 2 | "light (inside the tin can) is reflected many times before incident on the hole [1]; at each reflection energy / light is absorbed so (very) little light / energy leaves the hole [1]" |
| Set-B Waves Q7(g): albedo defined in the stem (perfect reflector 1.0, perfect absorber 0.0); "What is the Albedo value of a perfect black body?" | 1 | "0.0; *allow* 0; *allow* zero" |
| Set-B Waves Q12(c): what the intensity–wavelength figure shows as temperature increases | 3 | "the intensity of every wavelength increases [1]; the shorter the wavelength the more rapid the increase in intensity [1]; the peak intensity occurs at shorter wavelength [1]" |
| Set-B Waves Q12(d): Sun's peak wavelength given; "Estimate the surface temperature of the Sun. Use Figure 2." | 1 | "accept any value between 1600 (°C) and 10 000 (°C)" |

Spec 4.6.3.1: "A perfect black body is an object that absorbs all of the radiation incident on it. A black body does not reflect or transmit any radiation. Since a good absorber is also a good emitter, a perfect black body would be the best possible emitter."

New contexts: a kiln spy-hole (worked), the windows of an unlit house (`aq-wv-bb-q4`). The graph in `aq-wv-bb-q6` is computed in the module from Planck's law for 4000, 5000 and 6000 °C; it is not AQA's figure (which I could not see). The estimate is set as a choice between ranges because AQA's own tolerance was wide.

## W4 `aq-rp9-errors` (T, P) — spec 4.6.1.3 and 4.6.2.2, required practical 9 (physics only)

| Asked | Marks | Scheme words |
|---|---|---|
| Set-B Waves Q9(a): type of error that gives each angle of reflection a range of values | 1 | "random; *human error is insufficient*" |
| Set-B Waves Q9(b): what the student may have done to cause it | 1 | "accept any practical suggestion that could cause a range of values e.g. misjudging the centre of the ray; e.g. not replacing mirror / ray box in the same position; *measuring the angle incorrectly is insufficient; moving the mirror / ray box is insufficient*" |
| Set-C WAFS Q3(c): type of error and one cause | 2 | "random [1]; any one from: the student's eye / head might not be in the same position each time (*allow* parallax) • the centre of the ray may not have been marked correctly • the mirror / ray box may not have been (re)placed correctly (*allow* protractor not in the correct position); *incorrect measurement of the angle(s) is insufficient* [1]" |
| Set-B Waves Q9(c): estimate the uncertainty at 50° (56°, 49°, 53°, 46°) | 2 | "range = 10 *or* mean of 51 calculated [1]; 5(°) [1]" |
| Set-B Waves Q4(d): uncertainty from 28°, 25°, 22° | 2 | "mean = 25 [1]; 3 (degrees) [1]; *allow alternative method* 28 – 22 = 6 (1); = 3 (degrees) (1)" |
| Set-B Waves Q1(d): uncertainty from 1.9, 1.7, 2.2, 1.4 cm (lens image distance) | 2 | "uncertainty = (±) 0.4 (cm)" (the first line of the scheme, the half-range fraction, is an image missing from the text; the first review read it from the PDF as "(2.2 − 1.4) / 2", with the mean route allowed) |
| Set-B Waves Q9(d): agree or not that angle of incidence = angle of reflection, using the table | 2 | "within experimental accuracy the angle of incidence and the angle of reflection are the same; *allow* the angle of incidence is nearly the same as the angle of reflection *or* the angle of reflection is usually different to the angle of incidence; *allow* only a few of the values are the same / similar; *allow* the idea of a range of values [1]; relevant use of data e.g. at 20° / 30° / 40° there is at least one measurement of angle of reflection that is exactly the same *or* at 50° there are big differences; *allow* 50° includes anomalous results; an answer in terms of calculated mean(s) may score both marks [1]" |
| Set-B Waves Q9(e): extra evidence | 1 | "results could be collected for angles (of incidence) not yet measured; *allow* a stated angle of incidence e.g. 10° or 60°; *changing the mirror is insufficient; ignore* repeat the measurements" |
| Set-B Waves Q9(f): change to investigate diffuse reflection | 1 | "replace the mirror with an irregular reflecting surface; *allow* use an irregular reflecting surface; *replace mirror with paper is insufficient; do not accept* use a glass block" |
| Set-C WAFS Q3(e): readings 6.0°, 6.3°, 6.4°, 5.8° from the protractor in the figure | 2 | "the resolution (of the protractor) is 1(°) [1]; (so) could not be used to measure the difference between the results; *allow* (so) could not be used to measure to 1 decimal place [1]" |
| Set-B Waves Q4(a): why a narrow ray | 2 | "it is harder to judge where the centre of a wider ray is [1]; causing a larger uncertainty (in the measurements); *allow* increasing random errors (in the measurements) [1]" |

New data throughout: a four-row table at 15°, 35°, 55°, 75° (`aq-wv-rp9-q1`), three refraction readings 31°, 35°, 39° (`q2`), protractor readings 13.2°, 13.6°, 12.9° (`q3`), lens image distances 23.5 to 24.9 cm (worked). Every set of repeats was chosen so that half the range and "mean to furthest reading" give the same value, as they do in AQA's three questions. Where they would differ, AQA's schemes do not say which is wanted; the page teaches half the range first.

`aq-wv-rp9-q5` (precise = repeats cluster) rests on Set-B Waves Q7(e), quoted under W5.

## W5 `aq-rp10-quality` (T; tagged for all students, see the note) — spec 4.6.2.2, required practical 10

| Asked | Marks | Scheme words |
|---|---|---|
| Set-B Waves Q7(c): "Boiling water is a hazard… Suggest how the risk of harm could be reduced" | 1 | "accept a sensible practical suggestion eg complete the investigation standing up • use (slightly) cooler water • do not touch the hot cube; *do not accept* use cold water; *pour water in carefully is insufficient; ignore* wear safety goggles or gloves" |
| Set-B Waves Q7(d): the control variable | 1 | "distance between each side (of the cube) and the (infrared) detector; *allow* distance between cube and detector" |
| Set-B Waves Q7(e): why the four values cannot show the detector gives precise readings | 1 | "measurements (for each surface) have not been repeated (to show that they cluster closely); *do not accept* any answer for measurement should be repeated for any reason other than to show they cluster eg to show accuracy / average / anomalies would be wrong" |
| Set-B Waves Q7(f): conclusion "A black surface always emits more infrared radiation than a white surface"; effect of a detector with a resolution of 1 °C (table: matt black 68.0, matt white 65.6, shiny black 66.3, shiny silver 28.0) | 2 | "(the student) could not conclude that black surfaces always emit more (infrared) than a white surface; a (matt) white surface (appears to) emit(s) the same amount (of infrared) as a (shiny) black surface; *the conclusion is wrong is insufficient* [1]; (as) the reading for the matt white and shiny black would both be 66 (°C); *allow* (as) the reading for the matt white and shiny black would be the same [1]" |

New data: two cubes with different readings (worked 74.6 / 72.4 / 71.8 / 33.5; practice 70.9 / 69.2 / 68.7 / 30.4). Both keep AQA's order (shiny black a little above matt white), which the borrowed `radiation-practical` section already mentions, and both make the two middle readings round to the same whole degree. The practice question uses a different conclusion ("a shiny black surface emits more than a matt white surface") from AQA's.

The sentence explaining why standing up helps is mine; the scheme only lists it.

**Tag.** The approved list has W5 as "(T, P)". The specification puts required practical 10 in 4.6.2.2, which is not physics only (4.6.2.2 carries no "(physics only)" label, and the borrowed `radiation-practical` section is already untagged on this page for that reason); Set-B Waves Q7(c)–(f) are not marked "(separate only)" either, while Q7(g)–(h) are. So the section is untagged. Adding `tags=["P"]` in the module is a one-word change if the author wants it as listed.

## W6 `aq-ps-gap-trace` (T, H, P) — spec 4.6.1.5 "(physics only) (HT only)"

| Asked | Marks | Scheme words |
|---|---|---|
| Set-C WAFS Q1(d): "Describe the relationship between the distance from the earthquake to the seismometer and the time between the P-wave and the S-wave arriving." | 2 | "the distance is (directly) proportional to the time between the two waves arriving (at the seismometer); *allow* they are (directly) proportional [2]; *allow* a greater distance means a greater time for 1 mark; *allow* there is a positive correlation for 1 mark" |
| Set-C WAFS Q1(c): S-wave, 3.6 Hz, 4.5 km/s, wavelength | 3 | "4500 = 3.6 × λ; *allow* a correct substitution of an incorrectly / not converted value for v [1]; [rearrangement] *allow* a correct re-arrangement using an incorrectly / not converted value for v [1]; λ = 1250 (m); *allow* 1300 (m); *only allow an answer consistent with a correctly converted value for v* [1]" |
| Set-B Waves Q6(b): 2 microseconds as a power of ten | 1 | "2 × 10−6" |
| Set-B Waves Q6(c): ultrasound at 6300 m/s in aluminium; "Determine the depth of the crack… Use information from Figure 1. Give your answer to two significant figures." | 4 | "an answer 0.025 (m) scores 4 marks; time = 8µs = 8 × 10−6 (s) *or* 4 × their answer to part (b); *subsequent marks may be scored if the number of squares is miscounted or t = 2µs is used* [1]; distance = ½ × 6300 × 8 × 10−6 [1]; distance = 0.0252 (m) [1]; distance = 0.025 (m); *allow* a calculated value correctly rounded to 2 sig figs; *an answer 0.050 (m) scores 3 marks; an answer 0.05 or 0.0504 (m) scores 2 marks* [1]" |

The page's sentence "one mark only for a greater distance means a greater time" and "three of the four marks to an answer that was correct except for the halving" come from the lines above. The scheme's "(directly)" is in brackets, so "proportional" alone scored; the page teaches "directly proportional".

New numbers: P 6.0 and S 3.6 km/s at 360 km (worked); 5.0 and 3.0 km/s at 450 km, then a 150 s gap (`aq-wv-ps-q3`); S-wave 2.5 Hz at 3.2 km/s (`q4`); steel 5900 m/s, 5 μs per division, 5 divisions (worked); brass 4700 m/s, 4 μs per division, 6 divisions (`q5`); an echo sounder at 20 ms per division (`q6`). The two screens are drawn by `trace_svg()` in the module. AQA's Figure 1 was not visible to me; from the scheme it had the pulses 4 squares apart at 2 μs per square.

The derivation that the gap is proportional to distance assumes each wave keeps a steady speed, and the section says so. In the real Earth the speeds change with depth; AQA's scheme does not go into that.

## W7 `aq-clouds-night` (T, H, P) — spec 4.6.3.2 "(HT only)", inside 4.6.3 "(physics only)"

| Asked | Marks | Scheme words |
|---|---|---|
| Set-B Waves Q7(h): albedo of the Earth's surface 0.3, of thick cloud 0.6 to 0.9; point A under clear sky, point B under cloud (from the scheme); "At night the air at point A cools faster than the air at point B. Explain why." | 3 | "at night, more radiation is emitted from the Earth than absorbed from space [1]; cloud reflects radiation (towards the Earth); *allow* solar radiation for radiation [1]; at A, (there is no cloud cover so) a larger proportion of radiation will be emitted into space [1]" |
| Set-B Waves Q7(g): albedo of a perfect black body | 1 | "0.0; *allow* 0; *allow* zero" |
| Set-B Waves Q12(e): figure of incident radiation from space and radiation emitted into space over 200 years; "Explain how the temperature of the Earth and its atmosphere has changed over the last 200 years." | 3 | "the temperature has increased [1]; as 200 years ago the energy / radiation from space = energy / radiation emitted (and reflected) into space [1]; but now less radiation is emitted so there is a net absorption; *allow* energy for radiation [1]" |

Spec 4.6.3.2 (HT only): "A body at constant temperature is absorbing radiation at the same rate as it is emitting radiation. The temperature of a body increases when the body absorbs radiation faster than it emits radiation." "The temperature of the Earth depends on many factors including: the rates of absorption and emission of radiation, reflection of radiation into space." "Students should be able to use information, or draw / interpret diagrams to show how radiation affects the temperature of the Earth's surface and atmosphere."

The stem of AQA's question defines albedo ("a measure of the amount of solar radiation reflected by an object compared to the total solar radiation incident on the object. A perfect reflector has an Albedo value of 1.0. A perfect absorber has an Albedo value of 0.0"). The page presents albedo as a quantity a question defines, and `aq-wv-cloud-q3` defines it again in its own stem before using it.

New contexts: frost after a clear night (worked), two deserts (`q2`), snow and open sea with an albedo calculation (`q3`: the calculation is mine, AQA asked only for the value 0), a graph of absorbed and emitted radiation 1800–2000 in arbitrary units drawn in the module (`q5`; AQA's Figure 3 was not visible to me, so the shape of my graph, level and equal until 1850 then emitted falling to 97, is an assumption that fits the scheme). The day-time half of `q6` (cloud reflects the Sun's radiation into space) is from the specification line on reflection into space and matches the borrowed `le-t6-q4`; no AQA question in the packs asks it.

## Not done, or uncertain

- **W1 is "spec only" for the calculation**, although the approved list says "Asked": no magnification question is in the three packs.
- **W5 is not tagged P** (see the note under W5). The list said P; the specification and the paper say all students.
- **Figures.** The packs' text has no figures. The tin can, the oscilloscope screen, the clear-sky and cloud diagram, the intensity–wavelength curves and the 200-year graph on the page are my own drawings, built from what the questions and schemes say.
- **No draw question for a ray diagram to scale** was added to W1 (measuring the two heights from a ray diagram is described in words and the heights are given as numbers).
- **Not written because they are not on my list** (the first review, section D, found them): the 4-mark levelled "compare" on hearing and age, extrapolating a line of best fit, scientific models, "two differences between radio waves and sound", and why repeats are taken in the ripple-tank practical ("to reduce the effect of random errors"; "ignore reference to anomalous results").
- The borrowed `thermal-radiation` section already teaches the three changes to the intensity–wavelength curve in words; W3 adds the graph and the "use the graph" question and links back to it.

## After the independent check

A separate agent checked the built sections blind (only the JSON, the specification and the papers). It found no wrong stored answer, correct index, physics error or unsupported AQA claim, and listed twelve things. What was done, all in `aqa_new_waves.py`, no id changed:

| # | Finding | Action |
|---|---|---|
| 1 | `aq-wv-rp10-q1d`: the default 2% tolerance accepted 68, 70 and the unrounded 69.2 | `tolerance=0.001` stored, so only 69 is marked correct |
| 2 | `aq-wv-cloud-q4` asked for an albedo without defining it (albedo is not in 8463) | The stem now opens with the definition (fraction of incident radiation reflected; perfect reflector 1, perfect absorber 0), as AQA's own question did |
| 3 | `aq-wv-rp9-q5` and `aq-wv-rp10-q2` were the same question | `aq-wv-rp9-q5` re-set: readings 43°, 43°, 44°, 43° for an incidence of 40° (precise but not accurate; systematic error). Correct index still 0 |
| 4 | Two claims in the plural that only one scheme supports ("human error is insufficient"; "moving the mirror is insufficient") | Reworded: both schemes gave "random" and one said "human error" was insufficient; "measuring the angle incorrectly" was insufficient in both, "moving the mirror" in one |
| 5 | `aq-wv-ps-q5b`: "to 2 significant figures" was not enforced | `tolerance=0.005`, which accepts 0.056 and not 0.0564, 0.055 or 0.057; the hint now says to round |
| 6 | Worked example in `aq-rp10-quality`: 33.5 sits on the rounding boundary | Reading changed to 33.6 (shows as 34) |
| 7 | Worked example in `aq-rp9-errors` named one of two equally far readings | Now "the readings furthest from it are 23.5 cm and 24.9 cm, each 0.7 cm away" |
| 8 | Second worked example in `aq-ps-gap-trace` said "the trace above" | The worked question now carries its own copy of the screen drawing |
| 9 | `aq-black-body` spec reference one statement short | Now "4.6.3.1, 4.6.3.2" |
| 10 | Type `aq-magnification`, common error "a unit such as cm or ×": no scheme supports the "×" | "or ×" dropped |
| 11 | Blurb of `aq-rp9-errors` generalised ("mostly about") | Now "Several of AQA's questions on … have been about …" |
| 12 | μ in unit text (μs, μm) outside `$…$` | Left as it is, as instructed: these are units in plain text, like m/s |

Rebuilt and re-run after the fixes: `check_topic.js aqa-waves` and `--filter Foundation` both pass.

Text put through the humanizer skill on 2026-12-18: 19 strings changed.
