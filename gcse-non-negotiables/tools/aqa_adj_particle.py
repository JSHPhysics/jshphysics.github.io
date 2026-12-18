# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Page: aqa-particle-model (AQA 4.3, with 4.1.1.3 and required practicals 1 and 5).
# Evidence and reasons: tools/aqa_notes.md and the review report for this page.
# The find text of every pair is the Edexcel source text in data/particle-model.json.

DISPLACEMENT_CAN = (
    r"An object too big for the measuring cylinder goes in a <b>displacement can</b>: "
    r"fill the can until water runs from the spout and stops, lower the object in, collect the water that "
    r"overflows in a measuring cylinder and read its volume. That volume is the volume of the object"
)

REPEATS = (
    r"Repeat the readings and calculate a mean. In an AQA question that asked why repeat readings give more "
    r"accurate data, the mark scheme gave three reasons: a mean can be calculated, the effect of random errors "
    r"is reduced and anomalous results can be identified"
)

ADJ = {
    "aqa-particle-model": {

        "three-states": {
            "replace": [
                # AQA ticks "random directions" and "a range of speeds" for a gas
                (r"in <b>random directions</b>, colliding with each other and the walls",
                 r"in <b>random directions</b>, with a <b>range of speeds</b>, colliding with each other and the walls"),
                (r"Fast, in straight lines, in random directions; far apart;",
                 r"Fast, in straight lines, in random directions, with a range of speeds; far apart;"),
            ],
        },

        "density-nn": {
            "replace": [
                # no AQA calculation in the papers read has a mark for rounding
                (r"unless the question says otherwise — and for sensible rounding.",
                 r"unless the question says otherwise."),
            ],
        },

        "density-practical": {
            "replace": [
                # the displacement can is AQA's own method (required practical 5)
                (r"A liquid: pour a measured volume into a cylinder on a balance. When the question gives you a measuring cylinder, describe that method: in 2023 a displacement can scored nothing.",
                 r"A liquid: pour a measured volume into a cylinder on a balance. An object too big for the cylinder goes in a displacement can, and the water that overflows is measured."),
                (r"""But "describing a <b>displacement (Eureka) can</b> … scored nothing" — the question had given a measuring cylinder, and the can is a different method (collect the overflow and measure that; useful for an object too big for a cylinder, but not the one asked for); and measurements not relevant to volume, such as the metal's mass, were ignored — as were "repeat and average", spillage and the meniscus: in that 2-mark volume question only the before-reading, full immersion and the subtraction scored.""",
                 r"Measurements not relevant to volume, such as the metal's mass, were ignored, as were spillage and the meniscus: in that 2-mark volume question only the before-reading, full immersion and the subtraction scored. "
                 + DISPLACEMENT_CAN + r"."),
                (r"for each. The June 2023 report (Q3(d),", r"for each. Edexcel's June 2023 report (Q3(d),"),
                (r"The June 2024 scheme (Q3(d)) had students", r"Edexcel's June 2024 mark scheme (Q3(d)) had students"),
                # AQA names the micrometer for required practical 5
                (r"with a ruler (or vernier callipers)",
                 r"with a ruler (or a micrometer or vernier callipers, which have a higher resolution)"),
                # repeats are credited by AQA
                (r""" The mark scheme ignored "repeat and average".</li></ul>""",
                 r"</li></ul>"),
                (r"In 2019 and 2023 the mark schemes for the density method ignored 'repeat the readings' on its own; measuring at several places along a side checks it is uniform, and a larger block makes the percentage error smaller.",
                 r"Measuring at several places along a side checks it is uniform, and a larger block makes the percentage error smaller. " + REPEATS + r"."),
                # the flashcard, turned round
                (r"The eureka-can trap?",
                 r"Volume of an irregular solid too big for a measuring cylinder?"),
                (r"When the question gives a measuring cylinder, describe that method: in 2023 a displacement can scored nothing there.",
                 r"Use a displacement can: fill it until water stops running from the spout, lower the object in, collect the water that overflows in a measuring cylinder and read its volume."),
            ],
        },

        "thermal-equations": {
            "replace": [
                # no kelvin scale in 8463
                (r"using Δθ (a change, the same in °C or K) and keeping",
                 r"using Δθ (a change in temperature, in °C) and keeping"),
                (r"(final − initial); the same number in °C or K — and if",
                 r"(final − initial), in °C — and if"),
                (r"Δθ is the change, same in °C or K.",
                 r"Δθ is the change in temperature, in °C."),
            ],
        },

        "shc-slh-defined": {
            "replace": [
                # an Edexcel specification number
                (r"<b>The difference</b> (14.7): specific", r"<b>The difference</b>: specific"),
            ],
        },

        "gas-pressure": {
            "replace": [
                # Edexcel specification numbers
                (r"<b>Why a gas has a pressure</b> (14.12):", r"<b>Why a gas has a pressure</b>:"),
                (r"<b>Heating a fixed mass of gas at constant volume</b> (14.13): the particles gain kinetic energy and move <b>faster</b> (the average speed rises); so they <b>collide with the walls more often</b> (more collisions per second) <b>and harder</b> (each collision exerts a larger force); so the <b>total force</b> on the walls increases; so the <b>pressure increases</b>.",
                 r"<b>Heating a fixed mass of gas at constant volume</b>: the particles have a higher <b>mean kinetic energy</b> and move <b>faster</b>; so there are <b>more collisions with the walls each second</b>, and a <b>greater force in each collision</b>; so there is a <b>greater force on the same area</b> of wall; so the <b>pressure increases</b>. Write that the particles of a gas move faster. In one AQA question about a gas that was heated, the mark scheme did not accept 'the particles vibrate more'."),
                (r"""The chain needs <b>both</b> "more frequent" and "harder" (greater force per collision) for full marks""",
                 r"""The chain needs <b>both</b> "more collisions each second" and "a greater force in each collision" for full marks"""),
                # the chain in AQA's words
                (r"Write the chain in the mark-scheme words: faster → more frequent and harder collisions → greater force → greater pressure",
                 r"Write the chain in the words AQA credits: higher mean kinetic energy of the particles → more collisions with the walls each second → greater force in each collision → greater force on the same area → greater pressure"),
                (r"So they <b>collide with the walls</b> of the can <b>more frequently</b> and with <b>more force</b> each time (harder).",
                 r"So there are <b>more collisions with the walls</b> of the can <b>each second</b>, and a <b>greater force in each collision</b>."),
                (r"<li>The particles move <b>faster</b> (greater average speed / kinetic energy).</li><li>So they hit the walls <b>more often</b> and <b>harder</b> (greater force per collision).</li><li>The volume is constant, so the total force per unit area — the <b>pressure</b> — <b>increases</b>.</li>",
                 r"<li>The particles have a higher <b>mean kinetic energy</b> (they move faster).</li><li>So there are <b>more collisions with the walls each second</b>, and a <b>greater force in each collision</b>.</li><li>The volume is constant, so there is a greater force on the same area of wall: the <b>pressure increases</b>.</li>"),
                (r"Particles faster → collide with the walls more often and harder → greater total force → pressure increases.",
                 r"Higher mean kinetic energy of the particles (faster) → more collisions with the walls each second → greater force in each collision → greater force on the same area → pressure increases."),
                # momentum is Higher only in 8463; this is a both-tier question
                (r"The mean size of the momentum of the particles",
                 r"The mean kinetic energy of the particles"),
            ],
        },

        "compressing-gas": {
            "replace": [
                # Edexcel specification numbers
                (r"<b>Compressing and expanding</b> (14.16P, 14.17P):", r"<b>Compressing and expanding</b>:"),
                (r"$P_1 V_1 = P_2 V_2$ (14.19P), pressure", r"$P_1 V_1 = P_2 V_2$, pressure"),
                (r"14.17P: a net force at right angles to any surface.",
                 r"The pressure of a gas produces a net force at right angles to any surface."),
                # AQA's first mark is "particles are closer together"
                (r"<b>The volume chain</b> (14.18P), at constant temperature so the particles' <b>speed is unchanged</b>: a smaller volume means the particles have <b>less distance to travel between the walls</b>,",
                 r"<b>The volume chain</b>, at constant temperature so the particles' <b>speed is unchanged</b>: a smaller volume means the particles are <b>closer together</b> and have <b>less distance to travel between the walls</b>,"),
                (r"but there are more of them on a smaller area, so the <b>force per unit area</b> — the pressure — <b>increases</b>.",
                 r"but there are more of them, so there is a larger total force on a smaller area: the <b>force per unit area</b> — the pressure — <b>increases</b>."),
                (r"<li>The particles' <b>speed is unchanged</b> (same temperature), but they have <b>less distance to travel between the walls</b>…</li>",
                 r"<li>The particles are <b>closer together</b> in the smaller volume. Their <b>speed is unchanged</b> (same temperature), but they have <b>less distance to travel between the walls</b>…</li>"),
                (r"Less distance between walls → more frequent collisions (same speed, not harder) → higher pressure.",
                 r"Particles closer together → more frequent collisions with the walls (same speed, not harder) → larger total force on a smaller area → higher pressure."),
            ],
        },

        "keywords-particle": {
            # the two rows are deleted below, so the note telling students to leave them goes too
            "note": "",
            "replace": [
                # no absolute zero or kelvin scale in 8463
                (r"""<tr><td><b>Absolute zero</b></td><td>The <b>lowest possible temperature</b>, <b>−273 °C</b> (0 K), at which the particles have the <b>least possible movement</b> (energy).</td><td>"when everything freezes"</td></tr><tr><td><b>Kelvin scale</b></td><td>The temperature scale that starts at <b>absolute zero</b>: $T(\text{K}) = \theta(°\text{C}) + 273$; the same size of degree as Celsius.</td><td>a scale with a different degree size</td></tr>""",
                 r""),
                (r"Define gas pressure, absolute zero, the kelvin scale and a thermal insulator",
                 r"Define gas pressure and a thermal insulator"),
            ],
        },

        "density-hard": {
            # upthrust in 8463 is 4.5.5.1.2 (Higher, Physics only) and is qualitative:
            # the specification has no "upthrust = weight of fluid displaced"
            "omit": ["pm-t2-q3"],
            "omit_facts": ["Volume from an upthrust"],
            "replace": [
                (r"want a reading off a measuring-cylinder scale, or hand you a volume from an upthrust and expect you to carry it into $\rho = m/V$. And the rounding mark is real.",
                 r"or want a reading off a measuring-cylinder scale that you then carry into $\rho = m/V$."),
                (r"Carry a volume found earlier (from a difference, or from an upthrust) into the density",
                 r"Carry a volume found earlier (from a difference of two readings) into the density"),
                (r"<p><b>The upthrust route</b> (Topic 15 meets Topic 14, June 2025 Q9(a)): weigh an object in air and in water: the reading falls because of the <b>upthrust</b> — the block's <b>apparent loss in weight</b> in the liquid — which is <b>equal to the weight of liquid displaced</b> (the 2-mark explanation in June 2025 Q9(a)(i)); so the mass of water displaced $= \text{upthrust} \div g$, and its volume = that mass ÷ 1000 kg/m³ — and that is the <b>volume of the object</b>. Then $\rho = m \div V$ for the object (the mass from its weight in air). The scheme gave $1.43 \times 10^{-4}$ m³ and $4.9 \times 10^3$ kg/m³, with error carried forward from the volume into the density.</p>",
                 r""),
            ],
        },

        "density-plan": {
            "title": "Planning the density practical: the method, and mass against volume",
            # pm-t3-q2 stores "scores nothing" for a displacement can, which is AQA's own method
            "omit": ["pm-t3-q2"],
            "replace": [
                (r"A method question on density wants the measuring-cylinder method, named apparatus and the subtraction",
                 r"A method question on density wants named apparatus, the readings and the subtraction"),
                (r"The June 2023 report: the measuring-cylinder method", r"Edexcel's June 2023 report: the measuring-cylinder method"),
                (r" — and when the question gives a measuring cylinder, that is the method to describe: in 2023 a displacement can scored nothing. The seven-step",
                 r". For an irregular solid AQA's practical uses displacement: in a measuring cylinder, or with a displacement can when the object is too big for one. The seven-step"),
                (r"""; the <b>displacement (eureka) can</b> "scored nothing" — the question had given a measuring cylinder, and the can is a different method, fine for an object too big for a cylinder but not the one asked for — and measurements "not relevant to volume, such as the metal's mass" earned nothing in a volume question.</p>""",
                 r"""; measurements "not relevant to volume, such as the metal's mass" earned nothing in a volume question. """
                 + DISPLACEMENT_CAN + r".</p>"),
                # repeats are credited by AQA
                (r"""("Repeat and average" is ignored in the density method schemes, 2019 and 2023.)""",
                 REPEATS + r"."),
                (r"Repeat each reading and take a mean. Write it, but in 2019 and 2023 the mark schemes for the density method ignored it. The accuracy marks are eye level, full immersion and a right-sized cylinder.",
                 r"Repeat each reading and calculate a mean. This reduces the effect of random errors and lets you identify anomalous results."),
                (r""" The mark schemes for this method ignore "repeat and average".</li></ul>""",
                 r"</li></ul>"),
            ],
        },

        "water-practical": {
            "title": "The specific heat capacity required practical: the method with an electric heater",
            "blurb": "Required practical 1: heat a measured mass of a material with an electric heater, measure the energy supplied and the temperature rise, and calculate the specific heat capacity. This section uses water. What an answer needs is the temperature change, the energy supplied, and how $c$ comes out of them.",
            "note": "AQA's required practical 1 is to find the specific heat capacity of one or more materials. This section uses water; the same measurements (mass, temperature change, energy supplied) and the same equation give $c$ for any other material.",
            # the melting-ice graph is not part of AQA's required practical 1
            "omit": ["pm-t6-q2"],
            "omit_facts": ["Melting-ice half"],
            "replace": [
                (r"<p><b>The melting-ice half</b>: crushed ice in a beaker, thermometer in, heat gently (or let it stand), record the temperature every minute. The temperature rises to 0 °C and then <b>stays at 0 °C while the ice melts</b>, though energy is still going in; once it has all melted, the water warms. The flat section is the evidence that a change of state happens at a constant temperature.</p>",
                 r""),
                (r"Describe the melting-ice half and sketch its graph",
                 r"Say how to reduce the energy transferred to the surroundings, and what that energy does to the value of $c$"),
                # the "For AQA" note now sits in front of this sentence
                (r"<p>The June 2024 scheme (Q9(d), 6 marks):", r"<p>Edexcel's June 2024 mark scheme (Q9(d), 6 marks):"),
                # the model answer said "one mark per row" and then that it is not
                (r"<p><b>6 marks</b> — one mark per row.</p>", r"<p><b>6 marks</b> — the points an answer needs.</p>"),
                # $E = IVt$ is not on AQA's equation sheet; $P = VI$ and $E = Pt$ are
                (r"\Delta Q = E = P t \text{ (or } I V t\text{)}",
                 r"\Delta Q = E = P t \text{ (with } P = V I\text{)}"),
                (r"energy on the joulemeter or $E = I V t$ with an ammeter, voltmeter and stopwatch",
                 r"energy on the joulemeter, or $P = V I$ from an ammeter and voltmeter and then $E = P t$ with a stopwatch"),
                (r"or from the ammeter and voltmeter readings: $E = I V t$.",
                 r"or from the ammeter and voltmeter readings and the time: $P = V I$, then $E = P t$."),
                (r"with a stopwatch so that $E = I V t$)",
                 r"with a stopwatch so that $P = V I$ and then $E = P t$)"),
                (r"(joulemeter or $I V t$)",
                 r"(joulemeter, or $P = V I$ then $E = P t$)"),
                # repeats are credited by AQA
                (r"""take readings every minute and use the gradient of the graph — in "improve the method" questions "repeat the readings" is <b>ignored</b> (2018, 2020); lid, lagging, stirrer, heater fully under the water and a larger temperature rise are what score""",
                 r"repeat the experiment and calculate a mean value of $c$ (this reduces the effect of random errors and shows up anomalous results), or take readings every minute and use the gradient of the graph"),
                (r""" The mark schemes for this method ignore "repeat".</td>""",
                 r"</td>"),
            ],
        },

        "explaining-pressure": {
            "replace": [
                # the temperature chain in AQA's words
                (r"particles move <b>faster</b> → collide with the walls <b>more often</b> and <b>harder</b> (greater force each) → greater total force on the walls → <b>pressure up</b>",
                 r"particles have a higher mean kinetic energy and move <b>faster</b> → <b>more collisions with the walls each second</b> and a <b>greater force in each collision</b> → greater force on the same area of wall → <b>pressure up</b>"),
                (r"<li>The particles gain energy and move <b>faster</b>.</li><li>They collide with the walls <b>more often</b> and <b>harder</b> (a greater force in each collision).</li>",
                 r"<li>The particles have a higher <b>mean kinetic energy</b> and move <b>faster</b>.</li><li>There are <b>more collisions with the walls each second</b>, and a <b>greater force in each collision</b>.</li>"),
                # AQA's first mark for the volume chain
                (r"particles have <b>less distance to travel</b> between the walls → collide",
                 r"particles are <b>closer together</b>, with <b>less distance to travel</b> between the walls → collide"),
                (r"→ more collisions per second on a smaller area → <b>pressure up</b>",
                 r"→ larger total force on a smaller area → <b>pressure up</b>"),
                (r"they simply have less distance to travel between the walls.",
                 r"they are closer together, with less distance to travel between the walls."),
            ],
        },

        "work-on-gas": {
            "replace": [
                # AQA 4.3.3.3 is worded with internal energy
                (r"energy is transferred <b>to</b> the gas</td>",
                 r"energy is transferred <b>to</b> the gas, so its <b>internal energy</b> increases</td>"),
                # the Edexcel specification statement, replaced by AQA's
                (r"""The spec statement is 14.20P: "explain why doing work on a gas can increase its temperature, including a bicycle pump" — Higher Physics only.""",
                 r"The AQA specification (4.3.3.3, Higher tier, Physics only) says that doing work on a gas increases the internal energy of the gas and can cause an increase in its temperature."),
                (r"Work is done on the gas; particles rebound from the moving piston faster; their KE and the temperature rise.",
                 r"Work is done on the gas, so its internal energy increases; particles rebound from the moving piston faster; their kinetic energy and the temperature rise."),
            ],
        },
    },
}
