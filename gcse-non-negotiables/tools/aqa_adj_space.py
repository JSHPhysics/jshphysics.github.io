# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Space physics (AQA 4.8). Evidence for each change is in the review report
# (aqa-space.md) and the applied report (space-applied.md) kept with the
# session's notes; the short reason is beside each group below.

ADJ = {
    "aqa-space": {

        # 4.8.1.1 has no comet orbits; the row stays as a type of object.
        "solar-system": {
            "replace": [
                (r"icy bodies in long, highly elliptical orbits; grow a tail of gas and dust near the Sun",
                 r"icy bodies that orbit the Sun; grow a tail of gas and dust near the Sun"),
            ],
        },

        # AQA's own word is "size" (4.8.1.2 and its 6-mark scheme); stability is
        # "gravitational force inwards and forces as a result of fusion reactions
        # outwards ... in equilibrium / balanced"; the stage verbs are expand,
        # collapse (allowed: outer layers ejected), cool.
        "star-cycles": {
            "replace": [
                (r'''<p>The June 2025 report (Q10(a)): the key variable deciding the end of a star is its <b>mass</b> — not its age, and not its size. Write "the <b>greatest mass</b>" or "much <b>heavier</b> than the Sun": the scheme ignores "biggest" on its own (it could mean radius) and ignores any reference to age. "Older stars are more likely to become black holes" was the common wrong answer; the heaviest stars have the <i>shortest</i> lives.</p>''',
                 r'''<p>What decides the end of a star is how <b>massive</b> it is, not its age. AQA's specification says that the life cycle is determined by the <b>size</b> of the star, and an AQA mark scheme compared stars "about the same size as the Sun" with stars "much bigger than the Sun". So AQA uses both "bigger" and "more massive"; "much more massive than the Sun" is the more exact. The most massive stars have the <i>shortest</i> lives.</p>'''),
                (r'''(write "temperature increases" — "hot / heat" is ignored, June 2019 Q10(a)(i))''',
                 r'''(write "temperature increases": in June 2019 an Edexcel mark scheme ignored "hot" and "heat")'''),
                (r"the star is <b>stable</b> because the outward pressure from the hot gas balances gravity",
                 r"the star is <b>stable</b> because the gravitational force inwards and the forces outwards from the fusion reactions are balanced (in equilibrium)"),
                (r"the outer layers drift away; the small, very hot, dense core is left with <b>no fusion</b>, slowly cooling…",
                 r"the outer layers are ejected and the star <b>collapses</b> to a small, very hot, dense core with <b>no fusion</b>, which slowly <b>cools</b>…"),
                (r"…until it no longer glows",
                 r"…to become a black dwarf, which no longer glows"),
                (r"the star is stable for billions of years, the outward pressure balancing gravity",
                 r"the star is stable for billions of years, because the gravitational force inwards and the forces outwards from the fusion reactions are balanced"),
                (r"the outer layers are shed, leaving a hot dense core with no fusion that <b>cools</b> into a white dwarf and eventually a black dwarf.",
                 r"the outer layers are ejected and the star <b>collapses</b> to become a white dwarf, a hot dense core with no fusion. The white dwarf <b>cools</b> to become a black dwarf."),
                (r"It is stable because the <b>outward pressure</b> of the hot gas (thermal expansion) <b>balances the inward pull of gravity</b>.",
                 r"It is stable because the <b>gravitational force inwards</b> and the <b>forces outwards from the fusion reactions</b> are <b>balanced</b> (in equilibrium)."),
                (r"a Sun-like star sheds its outer layers",
                 r"a Sun-like star ejects its outer layers and collapses"),
            ],
        },

        # 4.8.1.3 has planets, moons and artificial satellites in circular
        # orbits held by gravity: no comet ellipses, no geostationary or polar
        # orbits. The note is dropped because the text now says what it said.
        "orbits": {
            "title": "Orbits: planets, moons and artificial satellites",
            "note": "",
            "blurb": "Everything in orbit is held there by gravity. Planets go round the Sun and moons go round planets in near-circles at nearly steady speed; artificial satellites are put into orbit round the Earth.",
            "omit_parts": [1],
            "omit": ["as-n3-q1", "as-n3-q2", "as-n3-q3", "as-n3-q6"],
            "omit_facts": [
                "Describe the orbit of a comet",
                "What is a geostationary orbit",
                "What is a low polar orbit",
                "Why does a comet speed up",
            ],
            "replace": [
                (r"The four kinds", r"The three kinds"),
                # the omitted comet question shares its words with the checklist line below
                (r"Explain why a comet speeds up as it approaches the Sun. (2)",
                 r"Explain why a comet gets faster as it approaches the Sun. (2)"),
                (r"\text{comets: highly elliptical}",
                 r"\text{gravity provides the force}"),
                (r"<tr><td><b>Comets</b></td><td>the Sun</td><td><b>highly elliptical</b>: far out for most of the orbit, then a fast swing round the Sun; <b>fastest when closest</b> to the Sun, slowest when furthest; grow a tail near the Sun</td></tr>",
                 r""),
                (r"<b>geostationary</b>: high (36 000 km), above the equator, period <b>24 hours</b> so it stays over the same point — TV and communications; <b>polar / low orbit</b>: a few hundred km up, period about 90 minutes, passes over the whole surface as the Earth turns — weather, imaging, mapping",
                 r"near-circular orbits at many different heights; the higher the orbit, the longer one orbit takes"),
                (r"<p>Why a comet speeds up: as it falls towards the Sun, gravity does work on it — energy is transferred from its gravitational potential store to its kinetic store — and the gravitational force is stronger closer in; on the way out the reverse happens.</p>",
                 r"<p>What they share: planets, moons and artificial satellites are all kept in their orbits by the force of <b>gravity</b>. What differs: planets orbit the Sun, moons orbit a planet, and artificial satellites are made by people and mostly orbit the Earth. Anything that orbits a planet is a <b>satellite</b>; a moon is a natural satellite.</p>"),
                (r"Describe the orbits of planets, moons, comets and artificial satellites",
                 r"Describe the orbits of planets, moons and artificial satellites"),
                (r"Describe geostationary and polar (low) orbits and what each is used for",
                 r"Describe the similarities and differences between planets, moons and artificial satellites"),
                (r"Explain why a comet speeds up as it approaches the Sun",
                 r"State what provides the force that keeps a planet or a satellite in orbit"),
            ],
        },

        # AQA's two orbit schemes run: gravity causes the satellite to accelerate
        # towards the Earth; the acceleration changes the direction (not the
        # speed); so the velocity changes. "Constantly accelerating" is allowed.
        "circular-orbits": {
            "replace": [
                (r"<p><b>Velocity is a vector</b>: speed <i>and</i> direction. In a circular orbit the <b>speed is constant</b> but the <b>direction is changing continuously</b>, so the <b>velocity is changing</b>, so the planet is <b>accelerating</b> — towards the centre. An acceleration needs a resultant force, and that force is <b>gravity</b>, acting <b>towards the Sun</b>, <b>at right angles to the velocity</b>. Because it is at right angles it does no work: it <b>changes the direction</b> of the motion but <b>not the speed</b>.</p>",
                 r"<p><b>Velocity is a vector</b>: speed <i>and</i> direction. In a circular orbit the force of <b>gravity</b> acts <b>towards the Sun</b>, <b>at right angles to the velocity</b>, so the planet is <b>accelerating</b> towards the Sun. Because the force is at right angles to the motion it does no work: the acceleration <b>changes the direction</b> of the motion but <b>not the speed</b>. The <b>velocity changes because the direction changes</b>.</p>"),
                (r'''<p>The June 2024 marks (Q9(a)): the resultant force on a body in circular motion points <b>towards the centre</b> (not along the motion, no vertical component for a horizontal circle); and it asked for one reason why the <b>velocity</b> is continuously changing (June 2024 Q9(a)(ii), June 2025 Q6(b)(i)): "its <b>direction is continuously changing</b>", "there is a <b>resultant force</b>" or "<b>velocity is a vector</b>" each scored. "It is accelerating", "the speed is changing" and "centripetal force" were all <b>ignored</b> — they are not reasons for the velocity changing.</p>''',
                 r'''<p>An AQA mark scheme for explaining why the velocity of a satellite changes gave three marks: gravity causes the satellite to <b>accelerate</b> towards the Earth; the acceleration causes a <b>change in direction</b>; the velocity changes because the direction changes. It allowed "the satellite is constantly accelerating" for the first mark. An answer that said the acceleration causes a change in <b>speed</b> did not score the second mark.</p>'''),
                (r"<b>Speed and radius</b> (7.7P, qualitative)",
                 r"<b>Speed and radius</b> (qualitative)"),
                (r"<b>Velocity is a vector</b>, with direction as well as size; in a circle the <b>direction is continuously changing</b>, so the velocity changes even though the speed does not.",
                 r"<b>Gravity</b> acts on the satellite, <b>towards the centre</b> of the Earth, so the satellite is <b>accelerating</b> towards the Earth."),
                (r"<b>A changing velocity is an acceleration</b>, which needs a <b>resultant force</b>.",
                 r"The force is at <b>right angles to the velocity</b>, so the acceleration <b>changes the direction</b> of the motion but not the speed."),
                (r"That force is <b>gravity</b>, acting <b>towards the centre</b> of the Earth, at <b>right angles to the velocity</b> — so it changes the direction but not the speed.",
                 r"Velocity is a vector, with direction as well as size, so the <b>velocity changes because the direction changes</b>."),
                (r" (spec 7.7P)", r""),
            ],
        },

        # "ignore light waves are stretched"; "(directly) proportional"; no
        # equation for red-shift in 4.8.2 and no "T3" on this page.
        "redshift": {
            "title": "Red-shift",
            "blurb": "Light from a galaxy that is moving away from us is observed with a longer wavelength and a lower frequency. Light from almost every distant galaxy is shifted towards the red end of the spectrum, and the further the galaxy, the bigger the shift.",
            "replace": [
                (r"The Doppler effect and red-shift", r"Moving galaxies and red-shift"),
                (r"<p>When a <b>wave source moves relative to an observer</b>, the observed wavelength and frequency change. Moving <b>away</b>: each wave is emitted a little further off than the last, so the waves arrive <b>stretched out</b> — <b>longer wavelength, lower frequency</b>. Moving <b>towards</b>: squashed — <b>shorter wavelength, higher frequency</b>. You hear it in the drop in pitch of a siren as it passes.</p>",
                 r"<p>When a <b>source of light moves relative to an observer</b>, the observed wavelength and frequency change. Moving <b>away</b>: the observed <b>wavelength increases</b> and the frequency decreases. Moving <b>towards</b>: the observed <b>wavelength decreases</b> and the frequency increases. Sound does the same: you hear it in the drop in pitch of a siren as it passes.</p>"),
                (r"the <b>bigger its red-shift</b>, so the <b>faster it is moving away</b>.</p>",
                 r"the <b>bigger its red-shift</b>, so the <b>faster it is moving away</b>. The speed of a galaxy is <b>directly proportional</b> to its distance from us.</p>"),
                (r"The June 2024 scheme (Q1(c)(ii), 3 marks): red-shift means",
                 r"In June 2024 an Edexcel mark scheme gave three marks for these points: red-shift means"),
                (r"…because the source (galaxy) is <b>moving away</b> from us. In June 2018 (Q4(c)(i)) the mark scheme gave one mark for each.",
                 r"…because the galaxy is <b>moving away</b> from us. An AQA mark scheme gave one mark for each of these two points."),
                (r" A question may give the equation $z = \dfrac{\Delta\lambda}{\lambda}$ (change in wavelength ÷ original wavelength); it is not on the equation list, so it will be supplied. When calculating with it, keep both wavelengths in the same form — both in nm, or both in metres in standard form — the 2022 report's advice (the arithmetic is in T3).",
                 r''' An AQA mark scheme for describing what is meant by red-shift gave one mark for the observed increase in wavelength of the light and one for the galaxies moving away from us. It ignored "light waves are stretched".'''),
                (r"A source of waves moves away from an observer. State what happens to the observed wavelength and frequency. (2)",
                 r"A galaxy is moving away from the Earth. State what happens to the observed wavelength and frequency of its light. (2)"),
                (r"The <b>wavelength</b> of the light is <b>increased</b> (frequency decreased)",
                 r"The observed <b>wavelength</b> of the light is <b>increased</b> (frequency decreased)"),
                (r"Describe how the observed wavelength and frequency change when a source moves away or towards an observer",
                 r"Describe how the observed wavelength and frequency change when a galaxy moves away from or towards the Earth"),
                (r"A wave source moves away from you. What happens to the observed wavelength and frequency?",
                 r"A galaxy moves away from us. What happens to the observed wavelength and frequency of its light?"),
                (r"A wave source moves towards you. What happens to the observed wavelength and frequency?",
                 r"A galaxy moves towards us. What happens to the observed wavelength and frequency of its light?"),
                (r"The increase in wavelength of light from a source moving away — spectral lines shifted towards the red end.",
                 r"The observed increase in wavelength of light from a galaxy moving away from us — spectral lines shifted towards the red end."),
            ],
        },

        # The three rows the old note told students to skip are taken out, so
        # the note goes. Big Bang: "(extremely) hot and dense; ignore very small".
        "keywords-astronomy": {
            "note": "",
            "omit_facts": ["steady state"],
            "replace": [
                (r'''<tr><td><b>Geostationary orbit</b></td><td>An orbit above the equator with a <b>period of 24 hours</b>, so the satellite stays over the same point.</td><td>"a satellite that does not move"</td></tr>''',
                 r""),
                (r'''<tr><td><b>Cosmic microwave background (CMB)</b></td><td><b>Microwave radiation</b> coming from <b>all directions</b> in space — left over from the hot early Universe.</td><td>"radiation from the Sun"</td></tr>''',
                 r""),
                (r'''<tr><td><b>Steady State theory</b></td><td>The Universe has <b>always existed</b>, expanding while <b>new matter is created</b> so it always looks the same.</td><td>"the Universe does not change"</td></tr>''',
                 r""),
                (r"An <b>icy</b> body in a <b>highly elliptical</b> orbit around the Sun, fastest when nearest the Sun.",
                 r"An <b>icy</b> body that orbits the Sun and grows a tail of gas and dust near it."),
                (r"The <b>increase in wavelength</b> of light from a source moving <b>away</b> — spectral lines shifted towards the red end.",
                 r"The observed <b>increase in wavelength</b> of light from a galaxy moving <b>away</b> from us — spectral lines shifted towards the red end."),
                (r"The Universe began from a <b>very small, hot, dense</b> point and has been <b>expanding</b> ever since.",
                 r"The Universe began from a very small region that was <b>extremely hot and dense</b>, and has been <b>expanding</b> ever since."),
                (r"with outward pressure balancing gravity",
                 r"with the gravitational force inwards balanced by the forces outwards from fusion"),
                (r"with the outward pressure balancing gravity",
                 r"with the gravitational force inwards balanced by the forces outwards from fusion"),
                (r"The <b>wavelength</b> of the light is <b>increased</b> (frequency decreased)",
                 r"The observed <b>wavelength</b> of the light is <b>increased</b> (frequency decreased)"),
                (r"…because the source is <b>moving away</b> from the observer.",
                 r"…because the galaxy is <b>moving away</b> from us."),
                (r"Space itself began expanding from a tiny, hot, dense point — it was not an explosion into existing space",
                 r"Space itself began expanding from a very small region that was extremely hot and dense"),
                (r"The expansion is of space, not of matter through space.",
                 r"The expansion is of space, not of matter through space. It was not an explosion into space that was already there."),
                (r"Define natural and artificial satellite, dwarf planet, comet, orbit and geostationary",
                 r"Define natural and artificial satellite, dwarf planet, comet and orbit"),
                (r"Define red-shift, the CMB, and the two theories",
                 r"Define red-shift and the Big Bang theory"),
            ],
        },

        # Stability in AQA's words (see star-cycles); white dwarf by collapse.
        "star-balance": {
            "blurb": "The questions are 'explain how a star forms', 'explain why a main sequence star is stable' and 'explain what happens when the fuel runs out'. All three come down to the same two things: the gravitational force inwards, and the forces outwards from the fusion reactions.",
            "replace": [
                (r"\text{gravity (in)} = \text{pressure from fusion (out)}",
                 r"\text{gravitational force (inwards)} = \text{forces from fusion (outwards)}"),
                (r"Gravity versus pressure", r"Gravity versus fusion"),
                (r"The June 2023 scheme (Q4(d), explaining how a protostar becomes a main sequence star): ",
                 r"In June 2023 an Edexcel mark scheme for explaining how a protostar becomes a main sequence star gave its marks for these points: "),
                (r"in June 2019 (Q10(a)(i)) the mark scheme ignored",
                 r"in June 2019 an Edexcel mark scheme ignored"),
                (r"<th>Outward pressure</th>", r"<th>Outward forces</th>"),
                (r"the energy heats the gas, whose <b>pressure pushes outwards</b>",
                 r"the energy released by fusion gives <b>forces outwards</b>, against gravity"),
                (r"<td>outward, from the hot gas</td><td><b>balanced</b> — the star",
                 r"<td>outward, from the fusion reactions</td><td><b>balanced</b> (in <b>equilibrium</b>) — the star"),
                (r"the core shrinks to a <b>white dwarf</b>, which slowly cools",
                 r"the star <b>collapses</b> to become a <b>white dwarf</b>, which cools to become a black dwarf"),
                (r'''not "atoms" or "particles".</p>''',
                 r'''not "atoms" or "particles". AQA's mark scheme for explaining why a main sequence star is stable gave the first mark for "gravitational force inwards and forces as a result of fusion reactions outwards" and the second for saying that they are in equilibrium, or balanced. An answer that said only that the forces are in equilibrium scored one mark.</p>'''),
                (r"It stays the same size because the <b>outward pressure</b> of the hot gas, kept up by fusion, <b>balances the inward force of gravity</b>.",
                 r"It stays the same size because the <b>gravitational force inwards</b> and the <b>forces outwards from the fusion reactions</b> are <b>in equilibrium</b>."),
                (r"<b>Fusion</b> of hydrogen into helium releases energy, so the hot gas exerts an <b>outward pressure</b>.",
                 r"The <b>gravitational force</b> acts <b>inwards</b> and the forces from the <b>fusion</b> reactions act <b>outwards</b>."),
                (r"This outward pressure <b>balances the inward pull of gravity</b>, so the star neither expands nor collapses.",
                 r"These forces are <b>balanced</b> (in equilibrium), so the star neither expands nor collapses."),
                (r"so the outward pressure falls", r"so the outward forces fall"),
                (r"so its core just shrinks to a white dwarf",
                 r"so the Sun will just collapse to become a white dwarf"),
                (r"The outward pressure of the hot gas (from fusion) balances the inward pull of gravity.",
                 r"The gravitational force inwards and the forces outwards from the fusion reactions are balanced (in equilibrium)."),
                (r"then gravity and the outward pressure balance",
                 r"then the gravitational force inwards and the forces outwards from fusion balance"),
            ],
        },

        # Same chain as circular-orbits; comets and geostationary orbits go.
        "orbit-explain": {
            "blurb": "Two questions come up again and again: why a satellite at steady speed has a changing velocity, and why a closer orbit is faster. Each has a particular chain of words.",
            "omit": ["as-t2-q4", "as-t2-q6"],
            "replace": [
                (r"Three chains", r"Two chains"),
                (r'''<p><b>Chain 1 — constant speed but accelerating:</b> velocity is a <b>vector</b> → the <b>direction</b> of motion is <b>continuously changing</b> → so the <b>velocity is changing</b> → a changing velocity is an <b>acceleration</b> → it needs a <b>resultant force</b> → that force is <b>gravity</b>, acting <b>towards the centre</b>. Trap: "it is accelerating because it is speeding up" — it is not; and in the one-mark "why is the velocity changing" (June 2024, June 2025) "centripetal force", "it is accelerating" and "the speed is changing" were all ignored — the credited reasons are the changing <b>direction</b>, velocity being a <b>vector</b>, or a <b>resultant force</b>. For the force that keeps a satellite in orbit, "gravitational" or "centripetal" both scored (June 2018 Q4(b)(i)); name it and give its direction.</p>''',
                 r'''<p><b>Chain 1 — constant speed but changing velocity:</b> <b>gravity</b> acts on the satellite, <b>towards the centre</b> → so the satellite is <b>accelerating</b> towards the centre → the acceleration <b>changes the direction</b> of the motion but <b>not the speed</b> → the <b>velocity changes because the direction changes</b> (velocity is a vector). Trap: "the acceleration changes its speed". It does not, and in AQA's mark scheme an answer that said so did not score the mark for the change in direction. For the force that keeps a satellite in orbit, AQA's mark scheme gave the mark for "gravity".</p>'''),
                (r"The spec's wording (7.7P): <i>if the speed of an orbiting body changes, the radius of its orbit must change too</i>",
                 r"AQA's specification puts it this way: <i>for a stable orbit, the radius must change if the speed changes</i>"),
                (r"<p><b>Chain 3 — comets:</b> highly elliptical orbit → gravitational force from the Sun is <b>stronger when closer</b> → the comet <b>speeds up as it falls towards the Sun</b> (gravitational potential store → kinetic store) and <b>slows as it climbs away</b> → fastest at the closest point, slowest at the furthest. Trap: a comet's orbit is not a circle, so its speed is <b>not</b> constant, unlike a planet's.</p>",
                 r""),
                (r"<p><b>Geostationary explained:</b> there is only one height (about 36 000 km) at which the orbital period is exactly 24 hours; placed there above the equator, moving the same way the Earth turns, a satellite stays over one point. Lower → period shorter → it drifts ahead of the ground.</p>",
                 r""),
                (r"A satellite moves in a circular orbit at constant speed. Explain why there must be a resultant force on it, and state what provides the force. (3)",
                 r"A satellite moves in a circular orbit around the Earth at constant speed. Explain the effect of the Earth's gravitational force on the motion of the satellite. (3)"),
                (r"<td>Vector</td><td>Velocity is a vector; the satellite's <b>direction is continuously changing</b>, so its <b>velocity is changing</b>.</td>",
                 r"<td>Acceleration</td><td>The gravitational force causes the satellite to <b>accelerate towards the Earth</b>.</td>"),
                (r"<td>Acceleration</td><td>A change in velocity is an <b>acceleration</b>, and an acceleration needs a <b>resultant force</b>.</td>",
                 r"<td>Direction</td><td>This <b>changes the direction</b> of the motion, but <b>not the speed</b>.</td>"),
                (r"<td>Force</td><td>The force is <b>gravity</b>, acting <b>towards the centre</b> of the Earth.</td>",
                 r"<td>Velocity</td><td>So the <b>velocity</b> of the satellite <b>changes</b>, because velocity has direction as well as size.</td>"),
                (r"Explain circular motion using 'velocity is a vector' and 'force towards the centre'",
                 r"Explain circular motion in the order: gravity, acceleration towards the centre, change of direction, change of velocity"),
                (r"Describe how a comet's speed changes around its orbit, and why",
                 r"State what provides the force that keeps a satellite in orbit"),
            ],
        },
    },
}
