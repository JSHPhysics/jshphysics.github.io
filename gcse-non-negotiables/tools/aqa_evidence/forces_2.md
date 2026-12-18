# forces_2: AQA adjustments applied (aqa-forces, 4.5.6 and 4.5.7)

File: `gcse-non-negotiables/tools/aqa_adj_forces_2.py`. `python3 tools/build_aqa.py` reports nothing for these sections. Every pair was applied to the source section in Python and the changed strings read back: each find hits exactly once, no odd `$`, no broken tags.

Evidence short names: **B** = Set-B Forces (H); **C** = Set-C Forces and Motion (H); **spec** = AQA 8463 subject content.

## Changes

| Section | What changed (old → new) | AQA evidence |
|---|---|---|
| force-momentum | Chain paragraph "The chain the schemes credit (Nov 2020 …): (1) the momentum change is the same … (3) force = change in momentum ÷ time, so (4) the force … is smaller" → three links: time taken to stop increases → rate of change of momentum decreases → force smaller; says AQA did not accept "slows down time", and that "reduces momentum" / "reduces impact" were each not enough in one scheme. Same wording put into the explain sentence, the t2-t9-q5 model answer, the t2-t9-q6 explanation, the airbag flashcard and the blurb. | B Q2(c): "increase the time taken to stop … do **not** allow slows down time" / "so the rate of change of momentum decreases" / "reducing the force". B Q3(b): same, plus "reduces momentum is insufficient". C Q4(c): same, plus "reduces impact is insufficient". Spec 4.5.7.3: "with reference to the concept of rate of change of momentum". |
| keywords-motion | Does-not-score cell `"momentum stays the same" — whose momentum? the total` → `"the momentum of one object stays the same" — it is the total momentum of all the objects that is conserved`. | B Q2(a): "(total) momentum before = (total) momentum after / allow (total) momentum stays the same". |
| keywords-motion | Centripetal force row deleted; t2-kw-q10 omitted; flashcard "Define centripetal force" omitted. Rows Inertial mass, Momentum, Conservation of momentum labelled "(Higher tier)"; t2-kw-q8 tagged H. | "Centripetal" is not in the 8463 content. Spec 4.5.6.2.2 "(HT only) … inertial mass"; "4.5.7 Momentum (HT only)". |
| typical-speeds | Blurb "Numbers you must simply know …" → plain description. Equation strip g = 10 → g ≈ 9.8. Checklist "Recall that g = 10 m/s²" → "Use the value of g the question gives … (AQA papers print 9.8 N/kg)". Free-fall sentence reworded the same way; "Free fall 10 m/s²" in the rough-size table → "about 10 m/s²". Flashcard "Value of g?" answer → use the value given, AQA prints 9.8 N/kg. The worked example and t2-n7-q4, q5 now say "take g = 10 m/s²" (stored answers unchanged). | B Q7(c) and Q8(b) print "gravitational field strength = 9.8 N/kg". Spec 4.5.6.1.5: "an acceleration of about 9.8 m/s2". |
| typical-speeds | Table "Sound in air, about 340 m/s" → "about 330 m/s (the typical value in AQA's specification …)"; flashcard 340 → 330; t2-n7-q2 explanation now says the spec gives 330 and that 340 is the option of the right size (options and correct index untouched). That explanation also said "the last option", which breaks the shuffle rule; it now names the value. | Spec 4.5.6.1.2: "A typical value for the speed of sound in air is 330 m/s." |
| suvat, kinematics-route, resultant-acceleration | "a = g = 10 m/s²", '"falls freely" → 10 m/s²', "W = m × g with g = 10 N/kg", flashcard "g = 10 m/s² downwards …" → use the value the question gives (AQA prints 9.8 N/kg). t2-t4-q2 and t2-t4-q5 now state g = 10 N/kg in the question. | as above |
| trolley-practical, reaction-time | Questions that needed g without giving it (worked example, t2-n12-q1, t2-t12-q1, t2-t12-q2) now say "take g = 10". Step 2 of the method gains "The force that acts through the string is called the tension." | g as above. C Q1(a): "tension". |
| vt-graphs | t2-n6-q1b, q1c, q2b tagged H; "Area under the line" row, checklist line and flashcard marked "Higher tier"; For AQA note. | Spec 4.5.6.1.5: "(HT only) The distance travelled … can be calculated from the area under a velocity–time graph". C Q2 and Q3(b) "(HT only)". |
| graphs-hard | t2-t1-q1a, q2a, q2c, q2d tagged H; For AQA note (worked example is Higher). | same |
| curved-graphs | t2-t2-q2 and its three parts tagged H, P (section stays H). | Spec: "(Physics only) … draw and interpret velocity–time graphs for objects that reach terminal velocity". |
| resultant-motion | Section tags H → none; fe-t4-q1, fe-t4-q6 tagged P; For AQA note; "(9.5)" removed; blurb's "Topic 2 has the full treatment; this is the Paper 2 phrasing" removed. | Spec: "(Physics only) … interpret the changing motion in terms of the forces acting"; C Q6(a), Q6(b) "(Physics only)". Nothing in 4.5.6.2.1/2 is HT except inertia and inertial mass. |
| resultant-acceleration | t2-t4-q2, t2-t4-q3 tagged P; For AQA note. | same |
| estimation-motion | t2-t13-q2, q3, q4 tagged H; For AQA note (worked example is Higher). | Spec 4.5.6.3.4: "(HT only) estimate the forces involved in the deceleration of road vehicles". |
| conservation-momentum | t2-t8-q1, q2, q3, q4, q6 tagged H, P; For AQA note (calculations Physics only). Newton's-third-law derivation removed: parts 2 and 3, t2-t8-q7, t2-t8-q8, the flashcard "Why is momentum conserved (4 steps)?", the sentence "This follows from Newton's third law", and checklist line 5 reworded. | B Q2(b) "(separate only)"; spec 4.5.7.2 "(physics only) complete calculations". The derivation is not in 4.5.7.2. |
| third-law-trap | "Collisions" paragraph cut to the third-law statement with both forces named (no momentum derivation); checklist line 3 reworded; t2-t5-q4 omitted. t2-t5-q5 explanation now names the forward force as friction. | C Q4(a): "the force of the car on the barrier is equal to the force of the barrier on the car and in the opposite direction". B Q1(a): "friction". |
| circular-motion | Cut to a stub (see below). | Spec 4.5.6.1.3: "(HT only) … motion in a circle involves constant speed but changing velocity." B Q10(c): "train changes direction so velocity changes" / "acceleration is the rate of change of velocity". |
| planning-trolley | t2-tp-q2 (ramp, v² against x) omitted; blurb and one sentence changed from two questions to one. | Spec RP 7 is force and mass against acceleration only. |
| force-pairs | "(9.1c)" removed. | Edexcel statement number. |
| stopping-distance-nn | Braking factors "state of the road (wet, icy, gravel) — anything that changes the friction" → "a wet or icy road, and going downhill"; flashcard to match. New paragraph: write "wet or icy" (AQA ignored "weather"), and the three-link answer for "why does X increase the stopping distance". | C Q5(a): "wet / icy road conditions (ignore weather) … negative gradient of the road (allow going downhill)". C Q2(e), Q3(c): "stopping distance includes both braking distance and thinking distance". B Q11(b): "(increases stopping distance is insufficient)". |
| braking-v-squared | First sentence now says work is done by the friction force in the brakes, raising their internal (thermal) energy and temperature, and that AQA ignored "friction" alone. | C Q3(d): "work is done due to friction (in the brakes) / ignore friction alone"; "increase in the internal / thermal energy (of the brakes)". Spec 4.5.6.3.4. |
| inertial-mass | Inertia sentence → "the tendency of an object to continue in its state of rest or of uniform motion". | B Q3(a): "the tendency of an object to continue in its state of rest or motion". Spec 4.5.6.2.1. |

## circular-motion: kept as a stub, not dropped

Kept (Higher): the first explain paragraph; a rewritten second paragraph (acceleration is the rate of change of velocity, so the object is accelerating; an accelerating object has a resultant force on it); the satellite worked example with "Gravity is the centripetal force" taken out of the last step; t2-t6-q1 with the second AQA mark added to its model; the flashcard "Why does an object in a circle at constant speed accelerate?". Removed: the centripetal-force table and paragraphs, t2-t6-q2 to q6, three flashcards. Three checklist lines were reworded, not deleted, because a checklist line cannot be removed by `replace` without leaving an empty item. The worked example still says gravity acts towards the centre of the orbit; that is 4.8.1.3 content and uses no "centripetal".

## Sections to drop

None.

## Not applied

- **Required practical 7** (acceleration from distance and time, uncertainty, raising the runway), **F2, F3, F4**, and every D and H item: new content, waiting for the author. Only the word "tension" and the brakes sentence were added, as single mark points.
- **braking-v-squared stays P.** The evidence is mixed (C Q2(d) is labelled Physics only; 4.5.6.3.4 and B Q11(c) are not). Author's call.
- **Flashcards and calculation types cannot be tagged from an adjustments file.** Still untagged for AQA: the momentum cards under `keywords-motion` ("State the principle of conservation of momentum", "Define inertial mass"), `[acceleration-nn]` "Unit of acceleration? of momentum?", `[scalars-vectors]` "momentum? energy?"; the `vt-graph` type's area questions (H); the `conservation-of-momentum` type (H, P; the section note says so). Worked examples cannot be tagged either; the notes cover them.
- **Momentum in the both-tier vector lists** of `scalars-vectors` (table, t2-n1-q2 option): left; a Foundation student loses nothing by seeing it.
- **`resultant-motion` "Systems" paragraph and fe-t4-q3** (tow bar): not in 8463 by name but ordinary F = ma; kept, number removed.
- **`trolley-practical-analysis`** (gradient 1/m, friction intercept), **`measuring-speed` t2-n8-q7**, **`reaction-time` x = ½gt²**: kept, low cost; the page already says the equation is supplied.
- **`planning-trolley` levels table**: Edexcel's; no AQA 6-mark RP 7 question in the files contradicts it.
- **Newton's third law marking sentences** (`newton-third`, `force-pairs`, `keywords-motion`): Edexcel citations AQA does not contradict. AQA's one-mark version needs both named forces, which the page already teaches.
- **Prose values of 10 m/s² left as they are**: the falling-object table and "at the top of a throw" in `resultant-acceleration` (t2-t4-q6's correct option is "10 m/s² downwards"), the `third-law-trap` worked example (2 kg bag, 20 N), `resultant-motion` fe-t4-q1 row 1, `curved-graphs` t2-t2-q2a walkthrough. No stored answer, option or tolerance was changed anywhere.
- **Large decelerations** (`force-momentum` t2-t9-q7): the spec's dangers are brakes overheating and loss of control; that is F3.

## Symbols

- Distance: page $x$; AQA $s$ ($s = vt$, $v^2 - u^2 = 2as$).
- Acceleration: page $a = (v - u)/t$; AQA $a = \Delta v / t$.
- Force and momentum: page $F = (mv - mu)/t$; AQA $F = m\Delta v/\Delta t$.
- Kinetic energy: page $KE$; AQA $E_k$.

## Found wrong on the Edexcel page itself

- `typical-speeds` t2-n7-q2 explanation says "The last option is the speed of light": options are shuffled, so it must not refer to position. (Fixed in the AQA copy only.)

## Possible clash with forces_1

`resultant-motion` (4.5.1 and 4.5.6) and `force-pairs` are adjusted here. If `aqa_adj_forces_1.py` also sets `tags`, `note` or `blurb` on `resultant-motion`, the later file wins; if it lists the same find text with a different replacement, the build will report "replacement text not found". That file did not exist when this was checked.

## Summary

56 replacements across 18 sections; 10 questions omitted (t2-t6-q2 to q6, t2-t5-q4, t2-tp-q2, t2-kw-q10, t2-t8-q7, t2-t8-q8), 2 parts omitted (conservation-momentum 2 and 3), 5 flashcards omitted. Tags: 1 section re-tagged (resultant-motion H → none), 24 question tags (11 H, 4 P, 9 H+P). 6 "For AQA" notes and 4 blurbs set.

Unsure about: (1) changing the `typical-speeds` equation strip from 10 to 9.8 while its questions say "take g = 10"; it follows decision 3 but the strip is a number. (2) Adding "take g = 10" to seven question stems: stored answers are unchanged, but the question text is. (3) The possible clash with forces_1 on `resultant-motion`. (4) `braking-v-squared` left as P.

## After the independent check

Build re-run: no line names these sections. Every find still hits exactly once; the file now has 64 replacements and 22 question tags.

Errors
- **1 estimation-motion note**: checker right (4.5.6.2.2 has no HT label; only 4.5.6.3.4 "(HT only) estimate the forces involved in the deceleration of road vehicles"). Fixed with the proposed wording. The section's spec label should also carry 4.5.6.2.2; that is set in `build_aqa.py`, not in an adjustments file, so it is for the coordinator.
- **2 braking-v-squared**: right. Fixed: the bare "June 2019 Q1(b)" now reads 'an Edexcel mark scheme said the answer "must include destination of final energy"'.
- **3 resultant-acceleration**: right. Fixed: "Accelerates at $g$ (about 10 m/s²)" in the table and "still $g$ (about 10 m/s²) downwards" at the top of a throw.
- **4 keywords-motion third-law row**: right. Fixed: "in two Edexcel mark schemes this scored one mark at most on its own …", paper tags removed.

Doubts
- **1 circular-motion t2-t6-q1**: fixed. Stem now "Explain why the car is accelerating even though its speed is not changing", so the model's last bullet answers the question (id and model unchanged).
- **2 circular-motion checklist**: fixed. Line 4 is now "Explain why a satellite in a circular orbit is accelerating".
- **3 P tags**: fixed. fe-t4-q6 and t2-t4-q2 untagged (state at terminal velocity only); both notes now say "the question badged P", and the resultant-acceleration note says the zero resultant at terminal velocity is for everyone.
- **4 g not stated**: fixed in stems only, as instructed: t2-t4-q6 "(Ignore air resistance; take $g = 10$ m/s².)", t2-t4-q3 "(… take $g = 10$ N/kg.)", third-law-trap worked example "(Take $g = 10$ N/kg.)". The t2-t4-q3 model itself is unchanged.
- **5 typical-speeds t2-n7-q2**: fixed by keeping the page on the question's value. Table and flashcard read "about 340 m/s" and add that AQA's specification gives 330 m/s as a typical value; the explanation says the same. Options and correct index untouched.
- **6 force-momentum "reduces impact"**: fixed. Sentence now adds 'although the other two allowed "impact" for "force"'.
- **7 large decelerations (brakes overheating, loss of control)**: left. New content (draft item F3), waits for the author.
- **8 braking-v-squared stays P**: left. Whether the work-done-in-the-brakes paragraph should reach Combined students is a tag decision on the section, or new text in `stopping-distance-nn`; both are for the author.
- **9 force-pairs**: fixed. "In June 2025 an Edexcel mark scheme gave a mark for …", and the June 2022 tag became "In that scheme and in one from June 2022 …"; "1H" and question numbers removed.
- **10 stopping-distance-nn paragraph length**: left, as the checker advises.

Naming the board: the only other Edexcel tag in a string I changed was "Nov 2020 Q9(b)" in force-momentum, already removed in the second job.
