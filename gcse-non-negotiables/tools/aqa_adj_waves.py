# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Page: aqa-waves (AQA 4.6). The evidence for each change is in the
# applied report kept with the review; the specification references are
# to AQA 8463.

H = ["H"]
P = ["P"]
HP = ["H", "P"]

ADJ = {
    "aqa-waves": {

        # ---- 4.6.1 ---------------------------------------------------

        "transverse-longitudinal": {
            "replace": [
                (r"(and ultrasound and infrasound)", r"(and ultrasound)"),
            ],
            # 4.6.1.5 (P and S waves) is Higher tier and Physics only
            "question_tags": {"wv-n3-q3": HP, "wv-n3-q4": HP},
        },

        "wave-equations": {
            "replace": [
                (r"both on the list", r"both on the equation sheet (AQA writes the second as $s = v t$)"),
            ],
            # ultrasound is 4.6.1.5
            "question_tags": {"wv-n4-q2": HP},
        },

        "period-nn": {
            "replace": [
                (r"before you read anything off (T1).",
                 r"before you read anything off (see <a href='#aqa-waves/wave-graphs-hard'>Reading wave graphs</a>)."),
            ],
        },

        "measuring-wave-speed": {
            "replace": [
                (r"June 2025 Q3(a)(iii) gave two marks for either way:",
                 r"In June 2025 an Edexcel mark scheme gave two marks for either way:"),
                (r"In June 2025 (Q3(a)(iii)) the mark scheme gave no mark for",
                 r"In June 2025 an Edexcel mark scheme gave no mark for"),
                (r"mark two points a measured distance apart on the screen and <b>time a crest</b> travelling between them (or time it crossing the whole tank); $v = x/t$.",
                 r"measure the distance between two marks with a <b>metre rule</b> (or measure the length of the tank), and use a <b>stopwatch</b> to <b>time a crest</b> travelling that distance; $v = x/t$. Name both instruments. AQA's mark scheme for this method gave one mark for the distance measured with a metre rule, one for the time measured with a timer or stopwatch, and the third mark, for dividing the distance by the time, only when the first two had been scored."),
                (r"<b>Time a crest</b> travelling a <b>measured distance</b> (two marks on the screen / across the tank)…",
                 r"Measure a distance along the tank with a <b>metre rule</b> and <b>time a crest</b> travelling it with a <b>stopwatch</b>…"),
                (r"Time a crest over a measured distance ($v = x/t$)",
                 r"Time a crest with a stopwatch over a distance measured with a metre rule ($v = x/t$)"),
            ],
        },

        "boundaries": {
            "replace": [
                (r"The frequency never changes (T3).",
                 r"The frequency never changes (see <a href='#aqa-waves/wave-refraction'>Refraction of waves</a>)."),
            ],
            # the direction sound refracts is not in 8463
            "omit": ["wv-n7-q1"],
            # 4.6.1.3 (reflect, absorb, transmit at a boundary) is Physics only;
            # refraction from the change of speed, and effects that vary with
            # wavelength, are Higher tier (4.6.2.2). The section stays untagged
            # because its refraction row is for everyone.
            "question_tags": {"wv-n7-q2": P, "wv-n7-q4": P, "wv-n7-q5": P,
                              "wv-n7-q3": H, "wv-n7-q6": H},
        },

        "sound-ear": {
            "replace": [
                (r"\text{infrasound} < 20\ \text{Hz}", r"\text{ultrasound: partially reflected at a boundary}"),
                (r"; <b>infrasound</b> is sound with a frequency <b>below 20 Hz</b>. Both are longitudinal, like all sound; we just cannot hear them.",
                 r". It is longitudinal, like all sound; we just cannot hear it."),
                (r"A microphone's diaphragm works the same way;",
                 r"A microphone's diaphragm works the same way (a microphone converts the pressure variations in a sound wave into variations in current or potential difference);"),
                (r""" June 2025 Q1(c): why infrasound is not heard — either "the <b>frequency is too low</b>" or "the <b>eardrum</b> (named part) does not vibrate / respond at that frequency" — scored; describing ultrasound by mistake did not. "<b>Below 20 Hz</b>" on its own was worth both marks, and the named-part route needs the <b>effect</b> ("the eardrum cannot vibrate / is too stiff at that frequency").""",
                 r""),
                (r"Uses of ultrasound and infrasound", r"Uses of ultrasound, and seismic waves"),
                (r"(infrasound / seismic waves)", r"(seismic waves)"),
                (r"It is infrasound", r"25 kHz is below the range of human hearing"),
                (r"Recall the range of human hearing and the definitions of ultrasound and infrasound",
                 r"State the range of human hearing and the definition of ultrasound"),
                (r"Give the spec uses of ultrasound and infrasound",
                 r"Give the uses of ultrasound, and say what seismic waves are used for"),
                (r" Above that range is ultrasound; below it, infrasound.", r" Above that range is ultrasound."),
                (r"Ultrasound? Infrasound?", r"Ultrasound?"),
                (r" Above 20 000 Hz. Below 20 Hz.", r" Above 20 000 Hz."),
                (r"Infrasound/seismic waves: exploring", r"Seismic waves: exploring"),
                (r"Uses of ultrasound on the spec?", r"Uses of ultrasound?"),
                (r"Sonar (depth), foetal scanning (echoes from tissue boundaries).",
                 r"Echo sounding (sonar, for depth) and medical imaging such as foetal scanning (echoes from tissue boundaries)."),
                (r"distance = speed × time ÷ 2 (T4)",
                 r"distance = speed × time ÷ 2 (see <a href='#aqa-waves/echo-distances'>Echoes and ultrasound</a>)"),
                (r"changes with depth (T5)",
                 r"changes with depth (see <a href='#aqa-waves/seismic'>Seismic waves</a>)"),
            ],
            "note": "AQA calls sonar <b>echo sounding</b>, and calls scanning with ultrasound <b>medical and industrial imaging</b>. Ultrasound is <b>partially reflected</b> at a boundary between two different media.",
        },

        "keywords-waves": {
            "replace": [
                (r"""<tr><td><b>Infrasound</b></td><td>Sound with a frequency <b>below 20 Hz</b>.</td><td>"very quiet sound"</td></tr>""", r""),
                (r"absorption, ultrasound and infrasound", r"absorption and ultrasound"),
            ],
            "note": "AQA's own wording for wavelength is \"the distance from a point on one wave to the equivalent point on the adjacent wave\". Ultrasound is Higher tier and Physics only.",
        },

        # ---- 4.6.2 ---------------------------------------------------

        "em-waves": {
            "replace": [
                (r"(and almost the same in air). They slow down",
                 r"(and almost the same in air). They need no medium, so they can travel through a vacuum. They slow down"),
                (r"<b>transfer energy from the source to the observer</b> (the absorber)",
                 r"<b>transfer energy from the source to an absorber</b>"),
                (r"<li>They all <b>transfer energy</b> from a source to an observer (absorber).</li>",
                 r"<li>They all <b>transfer energy</b> from the source to an absorber.</li><li>Two more that score: they can all <b>travel through a vacuum</b> (they need no medium), and they are all <b>electromagnetic</b> waves. An AQA question gave energy transfer in the question and asked for three other similarities, so know all five.</li>"),
                (r"transfer energy from source to observer", r"transfer energy from source to absorber"),
                (r"transfers energy from a source to an observer. (2)", r"transfers energy from the source to an absorber. (2)"),
                (r"is absorbed by your skin (observer)", r"is absorbed by your skin (the absorber)"),
            ],
            # ultrasound is 4.6.1.5; the speed change in glass is 4.6.2.2 Higher tier
            "question_tags": {"le-n6-q2": HP, "le-n6-q6": H},
        },

        "refraction": {
            "replace": [
                (r"It is totally internally reflected", r"It is reflected back along its own path"),
            ],
            # the direction sound refracts is not in 8463
            "omit": ["le-n2-q6"],
            # refraction explained by the change of speed is Higher tier (4.6.2.2)
            "question_tags": {"le-n2-q2": H, "le-n2-q3": H, "le-n2-q5": H},
        },

        "dangers": {
            "blurb": "Ultraviolet, X-rays and gamma rays can damage body tissue. The harm depends on the type of radiation and on the size of the dose.",
            "replace": [
                (r"The four harms", r"The harms"),
                (r"Harm from excessive exposure (5.21)", r"Harm from excessive exposure"),
                (r"<tr><td><b>Microwaves</b></td><td><b>internal heating of body cells</b></td><td>absorbed by water in cells, which heats up</td></tr><tr><td><b>Infrared</b></td><td><b>skin burns</b></td><td>absorbed at the surface of the skin, heating it</td></tr>",
                 r""),
                (r"<b>damage to surface cells and eyes</b>, leading to <b>skin cancer</b> and eye conditions (cataracts)",
                 r"makes skin <b>age prematurely</b> and <b>increases the risk of skin cancer</b>; it can also damage the eyes"),
                (r"<b>mutation or damage to cells</b> in the body, which can cause <b>cancer</b>",
                 r"<b>mutation of genes</b> (damage to the DNA in cells), which can cause <b>cancer</b>"),
                (r"That is why we wear sunscreen for UV but not for radio.</p>",
                 r"That is why we wear sunscreen for UV but not for radio.</p><p><b>Dose:</b> the harm also depends on the size of the dose. Radiation dose is measured in sieverts (Sv), and 1000 millisieverts (mSv) = 1 sievert. A question that uses the unit gives it to you.</p>"),
                (r"this can lead to <b>skin cancer</b> and eye conditions such as cataracts;",
                 r"this makes the skin age prematurely and increases the risk of <b>skin cancer</b>;"),
                (r"they can damage or <b>mutate cells</b> (their DNA)",
                 r"they can cause the <b>mutation of genes</b> (damage the DNA in cells)"),
                (r"UV damages surface cells; IR burns, microwaves heat internally.",
                 r"Ultraviolet makes skin age prematurely and increases the risk of skin cancer."),
                (r"Give the named harm for microwaves, infrared, ultraviolet and X-rays/gamma",
                 r"Give the harm for ultraviolet, and for X-rays and gamma rays"),
                (r"UV: damage to surface cells and eyes → skin cancer, eye conditions. X and gamma: mutation or damage to cells → cancer.",
                 r"UV: skin ages prematurely, higher risk of skin cancer. X-rays and gamma: ionising, mutation of genes → cancer."),
            ],
            "omit": ["le-n9-q2"],
            "omit_facts": ["Harm from microwaves"],
        },

        "uses": {
            "blurb": "AQA's specification gives example uses for each part of the spectrum. A question may ask for a use, or (Higher tier) for the reason the wave suits the job, or for the energy transfer that makes the use work.",
            "replace": [
                (r"<th>Uses on the spec (5.22)</th><th>Why that wave</th>", r"<th>Uses</th><th>Why that wave (Higher tier)</th>"),
                (r"broadcasting (TV, radio), communications, satellite transmissions",
                 r"television and radio (broadcasting), communications"),
                (r"cooking, communications (mobile phones, Wi-Fi), satellite transmissions",
                 r"satellite communications, cooking food, mobile phones and Wi-Fi"),
                (r"cooking (grills, toasters), thermal imaging, short-range communications, optical fibres, TV remote controls, security systems",
                 r"electrical heaters, cooking food (grills, toasters), infrared cameras (thermal imaging), TV remote controls, optical fibres"),
                (r"<td>vision, photography, illumination</td>",
                 r"<td>fibre optic communications, vision, photography, illumination</td>"),
                (r"security marking, fluorescent lamps, detecting forged bank notes, disinfecting water",
                 r"energy efficient lamps, sun tanning, security marking, detecting forged bank notes, disinfecting water"),
                (r"observing the internal structure of objects, airport security scanners, medical X-rays",
                 r"medical imaging (bones) and treatments, airport security scanners, observing the internal structure of objects"),
                (r"sterilising food and medical equipment, detecting and treating cancer",
                 r"medical imaging (a tracer and a gamma camera), medical treatments (radiotherapy), sterilising medical equipment"),
                (r" A <b>harm</b> counts as a result too: infrared — skin burns; microwaves — internal heating of body cells; ultraviolet — damage to surface cells.",
                 r""),
                (r"Gamma: <b>sterilising</b> food / medical equipment, or <b>detecting and treating cancer</b>.",
                 r"Gamma: <b>medical imaging</b> (a tracer, a gamma camera), <b>medical treatment</b> (radiotherapy), or sterilising medical equipment."),
                (r"X-rays: <b>medical X-rays</b> (seeing bones)", r"X-rays: <b>medical imaging</b> (seeing bones)"),
                (r"Infrared (and visible light)", r"Visible light (and infrared)"),
                (r"Infrared and visible light are totally internally reflected along the glass fibre.",
                 r"AQA gives fibre optic communications as its use of visible light. Infrared is sent along glass fibres too."),
                (r"makes a current in an aerial…)", r"makes a current in an aerial…) (Higher tier)"),
                (r"Broadcasting, communications, satellite transmissions.", r"Television and radio, communications."),
                (r"Cooking, communications (mobile phones), satellite transmissions.",
                 r"Satellite communications, cooking food, mobile phones."),
                (r"Cooking, thermal imaging, short-range communications, optical fibres, TV remote controls, security systems.",
                 r"Electrical heaters, cooking food, infrared cameras, TV remote controls, optical fibres."),
                (r"Security marking, fluorescent lamps, detecting forged bank notes, disinfecting water.",
                 r"Energy efficient lamps, sun tanning, security marking, detecting forged bank notes, disinfecting water."),
                (r"Observing the internal structure of objects, airport security scanners, medical X-rays.",
                 r"Medical imaging and treatments, airport security scanners, observing the internal structure of objects."),
                (r"Sterilising food and medical equipment, detecting and treating cancer.",
                 r"Medical imaging and treatments, sterilising medical equipment."),
            ],
            # 4.6.2.4: why a wave suits its use is Higher tier
            "question_tags": {"le-n8-q5": H},
        },

        "colour": {
            "replace": [
                (r"there is no blue to reflect, so the car appears",
                 r"there is no blue to reflect, so no light is reflected and the car appears"),
            ],
        },

        "keywords-light": {
            "replace": [
                (r"""<tr><td><b>Critical angle</b></td><td>The <b>angle of incidence</b> (in the denser medium) at which the <b>angle of refraction is 90°</b>.</td><td>"the angle where it reflects"</td></tr><tr><td><b>Total internal reflection</b></td><td><b>All</b> the light is reflected back inside the denser medium, when the angle of incidence is <b>greater than the critical angle</b>.</td><td>"the light stays in"</td></tr>""",
                 r""),
                (r"""<tr><td><b>Power of a lens</b></td><td><b>1 ÷ focal length</b> (in metres), in dioptres; higher power = more curved = shorter focal length.</td><td>"how strong it is"</td></tr>""",
                 r""),
                (r"<b>Converging lens</b></td><td>A lens (convex, fatter in the middle)",
                 r"<b>Convex lens</b></td><td>A lens (converging, fatter in the middle)"),
                (r"<b>Diverging lens</b></td><td>A lens (concave, thinner in the middle)",
                 r"<b>Concave lens</b></td><td>A lens (diverging, thinner in the middle)"),
                (r"State what is meant by: converging lens.", r"State what is meant by: convex lens."),
                (r"State what is meant by: diverging lens.", r"State what is meant by: concave lens."),
                (r"A lens (convex, fatter in the middle)", r"A lens (converging, fatter in the middle)"),
                (r"A lens (concave, thinner in the middle)", r"A lens (diverging, thinner in the middle)"),
                (r"(ionise them): UV, X-rays, gamma.", r"(ionise them): X-rays and gamma rays."),
                (r"Define normal, angle of incidence, angle of refraction, critical angle and total internal reflection",
                 r"Define normal, angle of incidence and angle of refraction"),
                (r"Define focal length, power, real image and virtual image",
                 r"Define focal length, real image and virtual image"),
            ],
            # lenses are Physics only (4.6.2.5)
            "question_tags": {"le-kw-q2": P, "le-kw-q3": P},
            "note": "AQA's papers say <b>convex</b> lens for a converging lens and <b>concave</b> lens for a diverging lens. The lens rows and the specular and diffuse rows are Physics only.",
        },

        "thermal-radiation": {
            "replace": [
                (r"anything above absolute zero gives out", r"every object, whatever its temperature, gives out"),
                (r"at every wavelength, and so in total.",
                 r"at every wavelength, and so in total. The shorter the wavelength, the more rapid the increase."),
                (r"(about 5800 K)", r"(about 5500 °C)"),
            ],
        },

        # ---- the tricky bits ----------------------------------------

        "explain-wave-types": {
            "replace": [
                (r" — the evidence for 4.2.", r" — the evidence that the wave travels and the medium does not."),
            ],
        },

        "wave-refraction": {
            # 4.6.1.2: sound passing from one medium to another is Physics only, both tiers.
            # 4.6.2.2: explaining refraction by the change of speed, with wave fronts, is Higher tier.
            # The section stays untagged because it holds both.
            "question_tags": {"wv-t3-q1": P, "wv-t3-q4": P,
                              "wv-t3-q2": H, "wv-t3-q3": H, "wv-t3-q6": H},
        },

        "seismic": {
            "replace": [
                (r"They are infrasound", r"They are longitudinal"),
            ],
        },

        "ray-practical": {
            # required practical 9 is Physics only, but drawing a ray diagram of
            # refraction (4.6.2.2) is for everyone, so the questions carry the tag.
            "question_tags": {"le-t1-q2": P, "le-t1-q3": P, "le-t1-q4": P, "le-t1-q6": P},
            "replace": [
                (r"<p>Draw a <b>labelled diagram</b> as part of the answer — the examiners say so every year.</p>",
                 r"<p>A <b>labelled diagram</b> helps you put the steps in order.</p>"),
                (r"were the three marks in Nov 2021 Q5(a)(iii).",
                 r"were the three marks in an Edexcel mark scheme in November 2021."),
                (r"repeat for at least five angles of incidence (repeat readings, average)",
                 r"repeat for angles of incidence from 10° to 70° in 10° steps (repeat readings, average)"),
                (r"""(what a 4-mark "describe how" answer needs — June 2025 Q5(a) gave one mark each, any four, for: <b>draw around the block</b>; <b>shine a ray</b> at it; <b>mark where the ray enters</b>; <b>mark where it exits</b>; <b>join the entry point to the exit point</b>. "Draw the light rays" with no marking of points was worth 1 mark at most):""",
                 r"""(AQA has set this as a 6-mark question marked in levels. The top level needs all the main steps, in a sensible order, in a method that would give valid results):"""),
                (r"(e.g. 10° to 70°)", r"(e.g. from 10° to 70° in 10° steps)"),
                (r"depends on the angle of incidence. (4 marks)", r"depends on the angle of incidence. (6 marks)"),
                (r"Use a <b>narrow</b> ray (single slit) and mark its position with crosses <b>far apart</b>, so the line through them is accurate;",
                 r"Use a <b>narrow</b> ray (single slit): it is harder to judge where the centre of a wide ray is, so the uncertainty is larger. Mark its position with crosses <b>far apart</b>, so the line through them is accurate;"),
            ],
        },

        "refraction-explain": {
            # 4.6.2.2: explaining refraction by the change of speed is Higher tier.
            # le-t2-q5 (ripples: wavelength and frequency) is for everyone, so
            # the section stays untagged and the questions carry the tag.
            "question_tags": {"le-t2-q1": H, "le-t2-q2": H, "le-t2-q3": H, "le-t2-q4": H},
        },

        "absorb-transmit": {
            "replace": [
                (r"<td>colour (5.3P)</td>", r"<td>colour</td>"),
            ],
        },

        "em-calc-hard": {
            "replace": [
                (r"P = \dfrac{1}{f}", r"f = \dfrac{v}{\lambda}"),
                (r"<p><b>Lens power:</b> 20 cm is 0.20 m; $P = 1/0.20 = 5$ D. A diverging lens has a negative focal length and so a negative power. Finish the calculation — the 2022 report: candidates stopped at $1/f$ without working out $f$.</p>",
                 r""),
                (r"Convert cm to m before $P = 1/f$, and give lens power with a sign",
                 r"Convert cm and nm to m before substituting a wavelength"),
                (r", a time for light to travel, and powers of lenses from focal lengths in centimetres.",
                 r" and a time for light to travel."),
            ],
            # the power of a lens is not in 8463
            "omit": ["le-t9-q5", "le-t9-q6"],
        },

        "lens-diagrams": {
            "replace": [
                (r"on the far side (converging)", r"on the far side (convex lens)"),
                (r"on the near side (diverging)", r"on the near side (concave lens)"),
                (r"(Converging only)", r"(Convex lens only)"),
                (r"<td>Converging, object", r"<td>Convex, object"),
                (r"<td>Diverging, any position", r"<td>Concave, any position"),
                (r"converging lens", r"convex lens"),
                (r"Converging lens", r"Convex lens"),
                (r"diverging lens", r"concave lens"),
                (r"Diverging lens", r"Concave lens"),
                (r"<b>smaller</b>", r"<b>diminished</b>"),
                (r"real, inverted and smaller — a camera", r"real, inverted and diminished (smaller) — a camera"),
                (r"a virtual, upright, smaller image", r"a virtual, upright, diminished image"),
                (r"Real, inverted, smaller,", r"Real, inverted, diminished,"),
                (r"Always virtual, upright and smaller,", r"Always virtual, upright and diminished,"),
                (r"<ol><li>A ray <b>parallel to the axis</b> refracts",
                 r"<p>AQA's papers call a converging lens a <b>convex</b> lens and a diverging lens a <b>concave</b> lens, and call a smaller image <b>diminished</b>.</p><ol><li>A ray <b>parallel to the axis</b> refracts"),
                (r"This one is not on the equation list — a question that needs it gives it.",
                 r"This equation is on the AQA equation sheet. Measure both heights in the same unit (mm or cm)."),
                (r"(shorter focal length, higher power)", r"(shorter focal length)"),
                (r"<b>higher power / shorter focal length / fatter / more curved</b>",
                 r"<b>shorter focal length / fatter / more curved</b>"),
                (r"<p>June 2024 Q6(c) gave the mark for any one of:", r"<p>In June 2024 an Edexcel mark scheme gave the mark for any one of:"),
                (r"June 2025 Q7(b) asked for an example of each", r"An Edexcel question in June 2025 asked for an example of each"),
                (r'The scheme said "do not accept telescope', r'The Edexcel scheme said "do not accept telescope'),
                (r"the 2022 report's two warnings", r"the two warnings in Edexcel's 2022 examiners' report"),
                (r"In June 2025 (Q7(b)(i)) the mark scheme did not accept", r"In June 2025 an Edexcel mark scheme did not accept"),
            ],
        },

        "radiation-practical": {
            "replace": [
                (r"white is a good reflector, poor absorber; matt surfaces beat shiny ones.",
                 r"white is a good reflector, poor absorber. Compare one thing at a time: black against white with the same finish, or matt against shiny with the same colour. In one AQA question the shiny black face of the cube gave a higher reading than the matt white face."),
                (r"matt black best emitter and absorber, shiny worst",
                 r"matt black best emitter and absorber, shiny silver worst"),
                (r"The June 2023 scheme (Q8(b)(i), 2 marks)", r"An Edexcel mark scheme in June 2023 (2 marks)"),
            ],
        },
    },
}
