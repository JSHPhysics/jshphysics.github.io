# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
# Page: aqa-energy (AQA 4.1). Evidence for every entry is in
# tools/aqa_notes.md and the review file aqa-energy.md / energy-applied.md.

RENEWABLE = (r"replaced as fast as it is used", r"being (or can be) replenished as it is used")

ADJ = {
    "aqa-energy": {

        # g is given in every AQA question (9.8 N/kg in the papers read).
        # The practice questions keep 10 N/kg; only the "know 10" lines go.
        "gpe": {
            "replace": [
                (r"g = 10\ \text{N/kg}", r"g \text{ is given in the question}"),
                (r"gravitational field strength (10 N/kg on Earth)",
                 r"gravitational field strength (given in the question; AQA papers usually print 9.8 N/kg)"),
                (r"10 N/kg (also written 10 m/s²).",
                 r"Use the value the question gives. AQA papers usually print 9.8 N/kg; the practice questions on this page give 10 N/kg."),
            ],
        },

        # AQA allows "not 100% efficient" and "some energy is dissipated";
        # it ignores "energy is wasted". The quoted spec line was Edexcel's.
        "dissipation": {
            "replace": [
                (r"The spec wording: <b>mechanical processes become wasteful when they cause a rise in temperature, dissipating energy by heating the surroundings.</b>",
                 r"""AQA's wording: <b>in all system changes energy is dissipated, so that it is stored in less useful ways.</b> This energy is often described as being "wasted"."""),
                (r'''The June 2024 scheme (2H Q9(b)(ii)) <b>ignores</b> unqualified "energy is lost / wasted", "not 100% efficient" and arguments about sound; earlier schemes let "lost" through, so never rely on it.''',
                 r'''In June 2024 an Edexcel mark scheme (2H Q9(b)(ii)) <b>ignored</b> unqualified "energy is lost / wasted" and arguments about sound; earlier Edexcel schemes let "lost" through, so never rely on it. An AQA question asked why a pod thrown upwards by stretched bungee cords reaches a lower height than the calculation gives. AQA's mark scheme gave one mark for naming air resistance, allowed "the energy transfer is not 100% efficient" or "some energy is dissipated" for the second mark, and ignored "energy is wasted".'''),
                (r'''"Energy is lost", "not 100% efficient", "sound" — ignored in 2024 unless qualified;''',
                 r'''"Energy is lost", "energy is wasted", "sound" — ignored unless qualified;'''),
            ],
        },

        "explain-dissipation": {
            "replace": [
                (r'''unqualified "energy is lost / wasted", "not 100% efficient" and arguments about sound.''',
                 r'''unqualified "energy is lost / wasted" and arguments about sound.'''),
                (r'''Never write "energy is lost", "not 100% efficient" or "sound" as the whole answer''',
                 r'''Never write "energy is lost", "energy is wasted" or "sound" as the whole answer'''),
                (r"the phrases the mark schemes reject", r"the phrases that do not score on their own"),
            ],
            # increasing efficiency is HT only (4.1.2.2); the insulation
            # experiment is required practical 2, Physics only
            "question_tags": {"en-t8-q6": ["H"]},
        },

        # Required practical 2 is Physics only. AQA: "Students do not need to
        # know the definition of thermal conductivity."
        "insulation": {
            "question_tags": {"en-n10-q5": ["P"]},
            # the card stays, reworded from a definition to what AQA marks
            "replace": [
                (r"What is thermal conductivity?", r"What does a higher thermal conductivity mean?"),
                (r"How quickly energy is transferred through a material by heating. Metals high; air, foam, wool low.",
                 r"A higher rate of energy transfer by conduction through the material. Metals high; air, foam, wool low."),
            ],
        },

        # The vacuum flask (convection and radiation across a gap) is not in
        # 4.1.2.1, which has conduction, lubrication and insulation only.
        "thermal-insulation": {
            "replace": [
                (r" The <b>vacuum flask</b> removes the air altogether between its double walls (no conduction or convection) and silvers the surfaces (less radiation).", r""),
                (r"The spec's examples:", r"Examples:"),
                (r"In the SHC practical (T6) the beaker", r"In the specific heat capacity practical the beaker"),
                (r"Give examples: lagging, loft insulation, double glazing, a vacuum flask",
                 r"Give examples: lagging, loft insulation, double glazing, a lid"),
                (r"double glazing, a lid, a vacuum flask.", r"double glazing, a lid."),
            ],
            "omit": ["pm-n8-q3"],
            "omit_facts": ["How does a vacuum flask reduce transfer"],
        },

        # 4.1.2.2: ways to increase efficiency are HT only
        "lubrication": {
            "question_tags": {"fe-n9-q1": ["H"]},
        },

        "efficiency-hard": {
            "replace": [
                (r"<b>Increasing efficiency</b> (spec 3.12)", r"<b>Increasing efficiency</b> (Higher tier)"),
                (r"Explain how the efficiency of a device can be increased (reduce the wasted transfer)",
                 r"Explain how the efficiency of a device can be increased (reduce the wasted transfer; Higher tier)"),
            ],
            "question_tags": {"en-t6-q6": ["H"]},
        },

        # 4.1.3 names nine resources, asks for comparison, reliability and
        # environmental impact, and says descriptions of how resources are
        # used to generate electricity are not required.
        "resources": {
            "blurb": "The energy resources AQA names, whether each is renewable, and what each is used for: transport, electricity generation or heating. AQA also asks you to compare resources: how reliable each is, and what its use does to the environment.",
            "replace": [
                (r"One replaced as fast as it is used — will not run out: bio-fuel, wind, hydroelectricity, tides, the Sun.",
                 r"One that is being (or can be) replenished as it is used — will not run out: bio-fuel, wind, hydroelectricity, geothermal, tides, the Sun, water waves."),
                RENEWABLE,
                (r"The seven sources named in the spec?", r"The energy resources AQA names?"),
                (r"Fossil fuels, nuclear fuel, bio-fuel, wind, hydroelectricity, the tides, the Sun.",
                 r"Fossil fuels (coal, oil and gas), nuclear fuel, bio-fuel, wind, hydroelectricity, geothermal, the tides, the Sun and water waves."),
                (r"Name the seven sources on the spec and say which are renewable",
                 r"Name the energy resources AQA lists and say which are renewable"),
                (r"Describe how each source is used to generate electricity or for heating / transport",
                 r"State what each resource is used for: transport, electricity generation or heating"),
                (r"The seven sources", r"The energy resources"),
                (r"<b>Nuclear fuel</b> (uranium)", r"<b>Nuclear fuel</b> (uranium or plutonium)"),
                (r"<td>reliable, quick to start / floods valleys, few suitable sites</td>",
                 r"<td>no fuel, quick to start / output depends on rainfall, floods valleys</td>"),
                (r"<td>no fuel, works anywhere sunny / nothing at night, weather-dependent</td></tr></table><p>Most power stations work the same way: <b>something heats water → steam → spins a turbine → turns a generator</b>. Wind, hydro and tidal skip the steam and turn the turbine directly. Solar cells skip the turbine altogether.</p>",
                 r"<td>no fuel, no carbon dioxide / low power output, so a large area of land is needed; nothing at night</td></tr><tr><td><b>Geothermal</b></td><td>Yes</td><td>Hot rocks underground heat water, for heating buildings or for generating electricity</td><td>reliable, no fuel / few suitable sites</td></tr><tr><td><b>Water waves</b></td><td>Yes</td><td>The motion of waves at sea drives a generator</td><td>no fuel, no carbon dioxide / output depends on the weather, few suitable sites</td></tr></table>"),
            ],
            "omit_parts": [1],
            "omit": ["en-n11-q3", "en-n11-q6"],
            "omit_facts": ["How does a fossil-fuel power station work"],
        },

        "keywords-energy": {
            "replace": [
                (r"""<tr><td><b>Thermal conductivity</b></td><td>A measure of how <b>quickly energy is transferred through a material</b> by heating; low conductivity = good insulator.</td><td>"how hot it gets"</td></tr>""", r""),
                RENEWABLE,
            ],
            "omit": ["en-kw-q9"],
            "omit_facts": ["State what is meant by: thermal conductivity"],
        },

        # AQA credits "gravitational potential energy ... is transferred to
        # kinetic energy" (Ep, Ek allowed), so the old distractor was right.
        "store-changes": {
            "replace": [
                (r"GPE turns into KE", r"KE turns into GPE"),
                (r"Situation (spec 3.5)", r"Situation (AQA 4.1.1.1)"),
                (r'''A short answer such as "GPE to KE" scores both marks: in November 2020 (1H Q2(a)) the mark scheme accepted "chemical to (G)PE" and "KE to GPE in lifting".''',
                 r'''The bob loses height and gains speed, so energy goes from the gravitational potential store to the kinetic store: "KE turns into GPE" has the direction backwards. A short answer the right way round, such as "GPE to KE", does score.'''),
            ],
        },

        "power-hard": {
            "replace": [
                (r"<b>Measuring your own power</b> (the suggested practical):", r"<b>Measuring your own power</b>:"),
            ],
        },

        "resources-trends": {
            "replace": [
                (r"<b>carbon dioxide</b> (climate change) and other pollution,", r"<b>carbon dioxide</b> (climate change),"),
                (r"<p>You do not need to compare sources against each other — just read the data and explain the change.</p>", r""),
                (r""" than coal (it is "cleaner"), so""", r" than coal, so"),
            ],
        },

        "planning-energy": {
            "replace": [
                (r"applied to the two suggested practicals in these topics:", r"applied to two practicals in this topic:"),
            ],
        },
    },
}
