# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Magnetism and electromagnetism (AQA 4.7). The record of what each change
# rests on is in the applied report that went with this file
# (review/magnetism-applied.md) and should be copied into tools/aqa_notes.md.
#
# The numbered motor-effect, loudspeaker and induction chains are the
# author's standard wording and are not reworded here. The one change inside
# them is "closed circuit" -> "complete circuit" (AQA's underlined words).

FLHR_NOTE = (
    "In AQA's \"explain\" questions on the motor effect, the mark schemes gave no mark for naming "
    "Fleming's left-hand rule; one of them ignored it. The rule is still how you find the direction "
    "of the force, and it is marked when the question asks you to use it."
)

ADJ = {
    "aqa-magnetism": {

        # ---------------- 4.7.1 ----------------

        "permanent-induced": {
            "replace": [
                (r"that is why it is also called a <b>temporary</b> magnet.</p>",
                 r'''that is why it is also called a <b>temporary</b> magnet. An AQA mark scheme said that "temporary magnet" alone was insufficient as the meaning of an induced magnet: say that it becomes a magnet when it is placed in a magnetic field.</p>'''),
                (r"<b>hard</b> magnetic material: hard to magnetise", r"hard to magnetise"),
                (r"<b>soft</b> magnetic material: easy to magnetise", r"easy to magnetise"),
                (r"Iron is a <b>soft</b> magnetic material, so when", r"Iron is easy to magnetise and demagnetise, so when"),
            ],
            "omit": ["mg-n2-q5"],
        },

        "compass-earth": {
            "omit": ["mg-n4-q2", "mg-n4-q5"],
            "omit_facts": ["Which magnetic pole is near geographic north"],
            "replace": [
                (r"\text{geographic north} = \text{a magnetic S pole}",
                 r"\text{points north everywhere} \rightarrow \text{the Earth has a magnetic field}"),
                (r" Because a compass's <b>N pole</b> is attracted to it, the pole near <b>geographic north is a magnetic S pole</b>.",
                 r""),
                (r"so the <b>Earth has a magnetic field</b> — the Earth's <b>core must be magnetic</b>, acting like a bar magnet inside the Earth.",
                 r"so the <b>Earth has a magnetic field</b>."),
                (r"The needle's N pole is attracted to an <b>unlike pole</b>, so the magnetic pole near geographic north is a <b>magnetic S pole</b>.",
                 r"The field has the shape of a bar magnet's field, so the <b>core of the Earth must be magnetic</b>, as if there were a bar magnet inside the Earth."),
                (r"State which magnetic pole is near geographic north, and why a compass points north",
                 r"Explain why a compass points north"),
            ],
            "note": "AQA's specification asks how a compass gives evidence that the Earth has a magnetic field and that its core must be magnetic. It does not ask which magnetic pole is near geographic north.",
            "blurb": "A plotting compass is a small magnet on a pivot: its N pole points along the field at that spot, so moving it step by step traces a field line. Away from any magnet it points north, because the Earth has a magnetic field. That is evidence that the Earth's core is magnetic.",
        },

        "keywords-magnetism": {
            "blurb": "One-mark definitions in the form of words the mark schemes credit. The bold words are the ones the marks are attached to. The last four terms (motor effect onwards) are Higher only.",
            "replace": [
                (r'''<td>"a weak magnet"</td>''', r'''<td>"a weak magnet"; "a temporary magnet" on its own</td>'''),
                (r"T (= N/A m)", r"T"),
            ],
        },

        "magnet-force-chains": {
            "replace": [
                (r" (the Higher-only link, 12.11)", r""),
            ],
        },

        "field-diagrams-mag": {
            "blurb": "A field-diagram question is usually two marks: one for the shape, one for the direction. The shapes to know are the bar magnet, two unlike poles facing, the straight wire, and the solenoid. What loses the mark: lines that cross or touch, no arrows, arrows into N, lines that stop in mid-air.",
            "replace": [
                (r"(June 2023 Q5(a) and the general schemes)",
                 r"(Edexcel's June 2023 Q5(a) and its other schemes)"),
                (r"<td>out of N, into S</td><td>N3</td>",
                 r"<td>out of N, into S</td><td><a href='#aqa-magnetism/field-lines'>Magnetic field lines</a></td>"),
                (r"<td>N → S across the gap</td><td>N3</td>",
                 r"<td>N → S across the gap</td><td><a href='#aqa-magnetism/field-lines'>Magnetic field lines</a></td>"),
                (r"<td>right-hand grip rule</td><td>N5</td>",
                 r"<td>right-hand grip rule</td><td><a href='#aqa-magnetism/wire-field'>The straight wire</a></td>"),
                (r"<td>through the inside and out of the N end</td><td>N6</td>",
                 r"<td>through the inside and out of the N end</td><td><a href='#aqa-magnetism/solenoid'>The solenoid</a></td>"),
                (r"The five patterns and the marking", r"The four patterns and the marking"),
                (r"<tr><td><b>N facing N</b> (or S facing S)</td><td>lines <b>curve away</b> from each other; a <b>neutral point</b> midway where the field is zero (no lines)</td><td>out of both N poles</td><td>—</td></tr>", r""),
                (r"Field lines inside the magnet are not needed at GCSE and are ignored if drawn.</p>",
                 r"Field lines inside the magnet are not needed at GCSE and are ignored if drawn.</p><p>AQA's mark schemes also gave one mark for the pattern and one for the direction. For a straight wire the pattern mark was for at least three circles. For a solenoid it was for field lines going in, through and out of the solenoid.</p>"),
                (r"Draw the five standard field patterns", r"Draw the four standard field patterns"),
                (r"Describe the field between two like poles", r"Describe the field of a straight wire and of a solenoid"),
            ],
            "omit_parts": [1],
            "omit": ["mg-t3-q2"],
            "omit_facts": ["Field between two like poles facing"],
        },

        # ---------------- 4.7.2 ----------------

        "solenoid": {
            "replace": [
                (r"Each turn has the circular field of N5.",
                 r"Each turn has the circular field of a current in a wire (see <a href='#aqa-magnetism/wire-field'>the straight wire</a>)."),
                (r"switches off with the current (N2).",
                 r"switches off with the current (see <a href='#aqa-magnetism/permanent-induced'>permanent and induced magnets</a>)."),
                (r''' The spec's own words (12.9): the fields from individual coils "<b>add together</b> to form a very strong almost uniform field along the centre" and "<b>cancel</b> to give a weaker field outside".</p>''',
                 r''' AQA's specification says that the magnetic field inside a solenoid is "strong and uniform", and that the field around a solenoid has a similar shape to that of a bar magnet.</p>'''),
                (r"<b>Reverse the current</b> and the poles swap.</p>",
                 r'''<b>Reverse the current</b> and the poles swap. Write more <b>turns</b>: an AQA mark scheme did not allow "increase the number of coils".</p>'''),
            ],
        },

        "motor-effect": {
            "replace": [
                (r"(direction from Fleming's left-hand rule, N8)",
                 r"(direction from <a href='#aqa-magnetism/flhr'>Fleming's left-hand rule</a>)"),
                (r"or more wire in the field (N9).</p>",
                 r"or more wire in the field (see <a href='#aqa-magnetism/motor-force-nn'>the size of the force</a>).</p>"),
                (r'''</b> (12.11) — not "the magnet pushes the wire"''', r'''</b> — not "the magnet pushes the wire"'''),
            ],
            "note": FLHR_NOTE,
        },

        "flhr": {
            "replace": [
                (r'''<b>mutually perpendicular</b>: the rule represents "the relative directions of the force, the current and the magnetic field for cases where they are mutually perpendicular" (12.12).''',
                 r'''<b>mutually perpendicular</b>. AQA's specification says the rule represents "the relative orientation of the force, the current in the conductor and the magnetic field".'''),
            ],
        },

        "motor-force-nn": {
            "replace": [
                (r"The June 2023 report (Q5(c)(ii)):",
                 r"Edexcel's June 2023 report (Q5(c)(ii)):"),
                (r"the June 2024 scheme (Q5(b)(iii)) gave one mark",
                 r"Edexcel's June 2024 scheme (Q5(b)(iii)) gave one mark"),
                (r"B \text{ in tesla (T)} = \text{N/A m}", r"B \text{ in tesla (T)}"),
                (r"in <b>tesla</b> (T); 1 T = 1 N/A m, i.e. the field in which 1 m of wire carrying 1 A feels 1 N — a large unit",
                 r"in <b>tesla</b> (T); 1 T is the field in which 1 m of wire carrying 1 A, at right angles to the field, feels a force of 1 N. It is a large unit"),
                (r"with full marks for a correct answer without working.</p>",
                 r"with full marks for a correct answer without working. AQA's mark schemes for 4-mark $F = BIl$ questions gave the unit conversion a mark of its own (16 mA = 0.016 A, for example), then one mark each for the substitution, the rearrangement and the answer. The later marks were still given when the conversion was missed.</p>"),
                (r"Tesla, T (= N/A m).", r"Tesla, T."),
            ],
            "omit": ["mg-n9-q5"],
        },

        "motor-force-hard": {
            "title": "F = BIl the hard way: rearranging and the length in the field",
            "blurb": "The harder $F = BIl$ questions hide one of two things: the length is only the part of the wire inside the field, or the current comes from another equation first ($V = IR$). Watch the units as well: AQA has given the current in mA.",
            "replace": [
                (r"<p>The June 2024 scheme (Q5(b)(iii), 2 marks):",
                 r"<p>Edexcel's June 2024 scheme (Q5(b)(iii), 2 marks):"),
                (r"<tr><td>A coil of <b>N turns</b> with one side in the field</td><td>the force on that side is $N$ times the force on one wire: $F = B I l N$ — the question will say so, or ask for the force on one wire</td></tr>", r""),
                (r"<tr><td>An <b>unfamiliar equation</b> is given</td><td>June 2025 Q7(c): an equation linking $B$ and distance $d$ — substitute and rearrange exactly as you would for $F = B I l$; finding the constant and stopping scored 1 of 3</td></tr>", r""),
                (r"that line is a mark on its own if the arithmetic goes wrong.</p>",
                 r"that line is a mark on its own if the arithmetic goes wrong.</p><p>AQA's mark schemes for 4-mark $F = BIl$ questions gave one mark for the unit conversion, one for the substitution, one for the rearrangement and one for the answer.</p>"),
                (r"Use an unfamiliar given equation with the same care as a familiar one", r"Find the current from $V = IR$ first when it is not given"),
            ],
            "omit": ["mg-t6-q4", "mg-t6-q5", "mg-t6-q6"],
            "omit_facts": ["Force on a coil side with N turns", "The 2025 unfamiliar equation"],
        },

        "dc-motor": {
            "replace": [
                (r"The June 2025 scheme (Q6(c)) had three marks",
                 r"Edexcel's June 2025 scheme (Q6(c)) had three marks"),
                (r"The two forces make a <b>turning effect</b> about the axle.</p>",
                 r"The two forces have <b>turning effects (moments)</b> about the axle that act in the same direction (both clockwise, or both anticlockwise), so the coil rotates.</p>"),
                (r'''because "the motor does not produce a current".</p>''',
                 r'''because "the motor does not produce a current". AQA's mark scheme for "explain why the coil rotates continuously" gave one mark for the two halves of the commutator swapping from one brush to the other each half-revolution, and one mark for the commutator reversing the current in the coil (or keeping the forces in the same direction).</p>'''),
                (r"(the two forces give a turning effect about the axle)", r"(the turning effects, or moments, of the two forces about the axle act in the same direction)"),
            ],
        },

        # ---------------- 4.7.3 ----------------

        "inducing-pd": {
            "replace": [
                (r"an open coil and a closed coil",
                 r"an open coil and a coil in a complete circuit"),
                (r"Open coil vs closed coil?",
                 r"Open coil vs a coil in a complete circuit?"),
                (r"what matters is that the conductor experiences a <b>changing magnetic field</b>. The standard",
                 r"what matters is that the conductor experiences a <b>changing magnetic field</b>. This is electromagnetic induction; AQA calls it the <b>generator effect</b>. The standard"),
                (r"closed circuit", r"complete circuit"),
                (r"the circuit is closed", r"the circuit is complete"),
                (r"the <b>closed</b> circuit", r"the <b>complete</b> circuit"),
                (r"\text{current if closed}", r"\text{current if complete circuit}"),
                (r" <b>On a large scale</b>: a power-station generator turns a coil (or turns magnets past coils) continuously, driven by a turbine, so the coil experiences a continuously changing field and a pd is induced continuously — the same physics as the meter kick, just never stopping.</p>", r"</p>"),
                (r"Describe how electricity is generated on a large scale", r"Name the effect: the generator effect"),
            ],
            "omit": ["ei-n1-q6"],
            "omit_facts": ["How does a power station generate continuously"],
        },

        "induced-size-direction": {
            "replace": [
                (r'''"very few" gave this (T2).</p>''',
                 r'''"very few" gave this (see <a href='#aqa-magnetism/dynamo-harder'>why the dynamo gets harder to turn</a>).</p>'''),
                (r"<b>The field opposes the change</b> (13.2): when", r"<b>The field opposes the change</b>: when"),
                (r"13.2: the induced current's field", r"The induced current's field"),
                (r"closed circuit", r"complete circuit"),
            ],
        },

        "speaker-microphone": {
            "replace": [
                (r"sound moves a diaphragm with a coil on it through the field, the coil experiences",
                 r"sound makes a diaphragm vibrate, the coil fixed to it vibrates in the field, the coil experiences"),
                (r"the diaphragm moves further and faster, so a larger pd",
                 r"the diaphragm vibrates with a larger amplitude, so a larger pd"),
                (r"Coil moved by sound in a field: a pd is induced.",
                 r"The sound makes the coil vibrate in a magnetic field, so a pd is induced."),
                (r"pushing the air in and out and making a <b>sound wave of the same frequency</b> as the current;",
                 r"making the air molecules move. This produces the pressure variations of a sound wave (compressions where the molecules bunch together, rarefactions where they spread apart): a <b>sound wave of the same frequency</b> as the current;"),
                (r"makes the <b>diaphragm vibrate</b>; the <b>coil attached to it moves</b> back and forth through the magnetic field of the permanent magnet;",
                 r"makes the <b>diaphragm vibrate</b>; the diaphragm makes the <b>coil attached to it vibrate</b>, so the coil moves through the magnetic field of the permanent magnet;"),
                (r''' The June 2023 6-marker (Q10(c), compare the two) reached Level 3 only with the <b>interaction of the coil's field and the magnet's field</b> for the speaker <b>and</b> "electromagnetic induction as a result of a coil moving in a magnetic field" for the microphone (the microphone-versus-loudspeaker section).</p>''',
                 r''' AQA's mark schemes for the microphone wanted <b>vibrate</b> for both the diaphragm and the coil: "diaphragm moves" was insufficient, and "moves the coil up and down" was not accepted. AQA calls this the <b>generator effect</b>.</p>'''),
                (r"makes the <b>diaphragm vibrate</b>, and the coil fixed to it <b>moves with it</b>.",
                 r"makes the <b>diaphragm vibrate</b>, and the diaphragm makes the coil fixed to it <b>vibrate</b>."),
                (r"closed circuit", r"complete circuit"),
                (r"Electromagnetic induction", r"The generator effect (electromagnetic induction)"),
                (r"(electromagnetic induction).</li>", r"(the generator effect).</li>"),
            ],
            "note": "In AQA's \"explain\" questions on the loudspeaker, the mark schemes gave no mark for naming Fleming's left-hand rule. The rule is still how you find the direction of the force, and it is marked when the question asks you to use it.",
        },

        "transformer": {
            "replace": [
                (r"<p>The June 2025 scheme (Q6(a)(i), 3 marks):",
                 r"<p>Edexcel's June 2025 scheme (Q6(a)(i), 3 marks):"),
                (r"the 2019 scheme (Q6(b)(i))",
                 r"Edexcel's 2019 scheme (Q6(b)(i))"),
                (r"in the same ratio as the turns (N6),",
                 r"in the same ratio as the turns (see <a href='#aqa-magnetism/turns-ratio'>the turns ratio</a>),"),
                (r"<b>current changes the other way</b> (N8):",
                 r"<b>current changes the other way</b> (see <a href='#aqa-magnetism/transformer-power'>power in and out of a transformer</a>):"),
                (r'''ignored "alternating voltage" for that mark. The core''',
                 r'''ignored "alternating voltage" for that mark. AQA's mark scheme for the same explanation gave the first mark for a changing magnetic field <b>around the primary coil</b>, the second for a changing magnetic field <b>in the core</b>, and the third for an alternating potential difference <b>induced</b> across the secondary coil. The core'''),
                (r"<b>What it does</b> (13.6): changes", r"<b>What it does</b>: changes"),
                (r"produces a magnetic field in the iron core that is <b>changing</b> (continuously reversing).",
                 r"causes a <b>changing magnetic field around the primary coil</b>, and so a magnetic field in the iron core that is <b>changing</b> (continuously reversing)."),
                (r"An alternating current in the primary coil produces a changing magnetic field in the core;",
                 r"An alternating current in the primary coil causes a changing magnetic field around the primary coil and in the core;"),
                (r"Alternating current in the primary → changing magnetic field in the iron core →",
                 r"Alternating current in the primary → changing magnetic field around the primary coil → changing magnetic field in the iron core →"),
            ],
        },

        "transformer-power": {
            "replace": [
                (r'''the spec words it "for transformers with 100% efficiency".''',
                 r'''AQA's specification says "If transformers were 100% efficient, the electrical power output would equal the electrical power input."'''),
            ],
        },

        "transmission-loss": {
            "tags": [],
            "replace": [
                (r" The transformer equations (N6, N8) supply the pd and current on each side.</p>",
                 r"</p>"),
                (r"(1) $P = IV$ — or, if the paper gives it, $V_p I_p = V_s I_s$ (June 2018 2H Q9(c)): stepping the pd up",
                 r"(1) $P = IV$: stepping the pd up"),
                (r"That is 13.11P: the advantage of high-voltage transmission,", r"That is the advantage of high-voltage transmission,"),
            ],
        },

        "keywords-induction": {
            "blurb": "One-mark definitions in the form of words the mark schemes credit. On the AQA course this section is Higher tier and Physics only. The National Grid is also in the Electricity topic, for both tiers.",
            "replace": [
                (r"<td><b>Electromagnetic induction</b></td>", r"<td><b>Electromagnetic induction</b> (the <b>generator effect</b>)</td>"),
                (r"the circuit is closed", r"the circuit is complete"),
            ],
        },

        "induction-chain-exam": {
            "replace": [
                (r"closed circuit", r"complete circuit"),
                (r"the circuit is closed", r"the circuit is complete"),
                (r"\text{current if closed}", r"\text{current if complete circuit}"),
            ],
            "omit": ["ei-t1-q4"],
        },

        "dynamo-harder": {
            "blurb": "A bicycle dynamo turning a voltmeter turns freely; connect a lamp and the handle stiffens. AQA asks it the other way round: disconnect the lamp and the dynamo becomes much easier to turn. The marks are on one chain: no induced current, so no magnetic field around the coil, so nothing to oppose the movement of the coil.",
            "replace": [
                (r"The 2023 question",
                 r"Harder to turn with a lamp"),
                (r"Two explanations — either scores, so give both", r"The field that opposes the movement"),
                (r"<p>The June 2023 report (Q10(a)(ii)): many said",
                 r'''<p>AQA's mark schemes for "explain why the alternator (or dynamo) becomes much easier to turn when it is disconnected" gave three marks, all for the field explanation: after disconnection there is <b>no induced current</b>; so there is <b>no magnetic field</b> around the coil; so nothing <b>opposes the movement of the coil</b>. With the lamp connected it runs the other way: there is an induced current in the coil, the current produces a magnetic field around the coil, and this field opposes the movement of the coil. The energy explanation in the table is true, but those AQA mark schemes gave it no mark.</p><p>An Edexcel paper asked it the first way round (why is the dynamo harder to turn with the lamp connected?). The June 2023 report (Q10(a)(ii)): many said'''),
                (r" (the induced current's field opposes the change causing it, 13.2) — the turning has to overcome this force",
                 r" (the induced current's field opposes the change causing it); the turning has to overcome this force"),
                (r"<p>The same idea is why a motor draws a large current when it starts and less once it is turning (its turning coil induces a pd that opposes the supply), and why an electric car's regenerative braking slows the car: the opposing force on the generator's coil is the braking force.</p>", r""),
                (r"With the lamp connected, the circuit has a low resistance, so the induced pd drives a <b>current</b>; the lamp <b>transfers energy</b> (lights up). By conservation of energy this energy must come from the <b>work done turning the handle</b>, so more effort is needed.",
                 r"With the lamp connected the circuit is complete and has a low resistance, so there is an <b>induced current</b> in the coil."),
                (r"Also, the induced current in the coil produces its own <b>magnetic field</b>, which interacts with the magnet's field to give a force on the coil that <b>opposes its rotation</b>.",
                 r"The induced current produces its own <b>magnetic field</b> around the coil, and this field <b>opposes the movement of the coil</b>, so more force is needed to turn the handle."),
                (r"so there is no opposing force and no energy to supply — the handle turns freely.",
                 r"so there is no magnetic field around the coil to oppose its movement, and the handle turns freely."),
                (r"A current now flows: the lamp needs energy, which comes from extra work turning the handle, and the current's field opposes the motion",
                 r"The induced current produces a magnetic field that opposes the movement of the coil"),
                (r"which is why current flows.",
                 r"which is why there is now a current. The induced current in the coil has its own magnetic field, and that field opposes the movement of the coil."),
                (r"Say where the energy goes or what opposes the motion.", r"Say what opposes the movement of the coil."),
                (r"Explain the extra effort by conservation of energy", r"Explain why the dynamo is easier to turn when the lamp is disconnected"),
                (r"A current flows: the lamp needs energy, which comes from extra work turning the handle; and the induced current's field opposes the coil's motion.",
                 r"There is an induced current in the coil. It produces a magnetic field around the coil, and this field opposes the movement of the coil."),
                (r"no opposing field, almost no energy transferred.", r"no magnetic field around the coil to oppose its movement."),
            ],
        },

        "mic-vs-speaker": {
            "blurb": "AQA's six-mark question in this part of the course asked how a loudspeaker converts the current in a circuit to a sound wave. The top level needed a detailed explanation, in a logical order, linking the variations in current to the pressure variations of the sound wave. The microphone has been set as shorter questions, so both chains are here side by side.",
            "replace": [
                (r"so the cone vibrates and produces a sound wave of that frequency.",
                 r"so the cone vibrates and makes the air molecules move, producing the pressure variations (compressions and rarefactions) of a sound wave of that frequency."),
                (r"and the cone vibrates, producing sound of that frequency.",
                 r"and the cone vibrates and makes the air molecules move, producing the pressure variations (compressions and rarefactions) of a sound wave of that frequency."),
                (r"The microphone is the one to practise.",
                 r"On that Edexcel question the microphone was the weaker half."),
                (r"<p>The June 2023 report (Q10(c)): Level 1 gave basic facts;",
                 r"<p>AQA's six-mark question asked how a loudspeaker converts current in an electrical circuit to a sound wave. Six-mark questions are marked in three levels, and the top level here needed a detailed explanation linking the variations in current to the pressure variations of a sound wave, in a logical sequence. So carry the answer on past the cone: the varying current makes the coil vibrate, the coil makes the cone vibrate, the cone makes the air molecules move, and the molecules bunch together (compressions) and spread apart (rarefactions). A larger current gives a larger force.</p><p>An Edexcel paper set the comparison of the two devices. The June 2023 report (Q10(c)): Level 1 gave basic facts;"),
                (r"so the cone vibrates and makes a <b>sound wave of that frequency</b></td>",
                 r"so the cone vibrates and makes the air molecules move, producing the pressure variations of a <b>sound wave of that frequency</b></td>"),
                (r"closed circuit", r"complete circuit"),
                (r"(electromagnetic induction); a current", r"(the generator effect); a current"),
                (r"<li>Six-mark questions are marked in three levels. The top level (5–6 marks) needs the field interaction for the speaker AND induction from a coil moving in a field for the microphone; one device may be thinner than the other if both are there.</li>",
                 r"<li>Six-mark questions are marked in three levels. On the Edexcel comparison question the top level (5–6 marks) needed the field interaction for the speaker AND induction from a coil moving in a field for the microphone. AQA's six-mark question was on the loudspeaker alone, and its top level needed the variations in current linked to the pressure variations of the sound wave.</li>"),
                (r"Know what Level 3 needs for each device", r"Link the variations in current to the pressure variations of the sound wave"),
            ],
        },

        "transformer-six": {
            "replace": [
                (r"The 2025 three-marker (N5) is",
                 r"The 2025 three-marker (see <a href='#aqa-magnetism/transformer'>the transformer</a>) is"),
                (r"in the primary coil produces a <b>changing magnetic field</b> in the iron core.",
                 r"in the primary coil causes a <b>changing magnetic field</b> around the primary coil and in the iron core."),
                (r"in the primary produces a <b>changing magnetic field</b> in the core.",
                 r"in the primary causes a <b>changing magnetic field</b> around the primary coil and in the core."),
            ],
            "question_tags": {"ei-t5-q4": ["H", "P"]},
        },

        "poles": {
            "replace": [
                (r"induces the opposite pole in the material (N2).",
                 r"induces the opposite pole in the material (see <a href='#aqa-magnetism/permanent-induced'>permanent and induced magnets</a>)."),
            ],
        },

        "turns-ratio": {
            "replace": [
                (r"(that one needs currents — N8)",
                 r"(that one needs currents: see <a href='#aqa-magnetism/transformer-power'>power in and out of a transformer</a>)"),
            ],
        },

        "electromagnet-practical": {
            "replace": [
                (r"hence the 2025 test for permanent magnetism (T2).</p>",
                 r"hence the 2025 test for permanent magnetism (see <a href='#aqa-magnetism/magnet-test'>Is it a magnet?</a>).</p>"),
            ],
        },
    },
}
