"""AQA-only sections for aqa-energy. Built into data/aqa-energy.json by build_aqa.py.

E2  aq-energy-insulation-practical  Required practical 2 (tricky, P)
E3  aq-energy-resources-compare     Comparing energy resources (nn)
E4  aq-energy-science-limits        What science can and cannot solve (tricky)
E6  aq-energy-elastic-chains        Elastic energy handed on to height or speed (tricky)
E7  aq-energy-power-context         Power in context (tricky)

Evidence: tools/aqa_evidence/new_energy.md.
"""

from revlib import (
    choice, diagram, ewau, explain, fact, group, mark_scheme, marks, numeric,
    practice, section, sf, worked, written,
)
from le_diagrams import ACCENT, INK, INK2, LINE, solid, text

PAGE = "aqa-energy"

G = 9.8

SECTIONS = []
FACTS = []
TYPES = []
REMOVE = []


def close(a, b):
    """True when two computed numbers agree (guards the figures typed into walkthroughs)."""
    return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))


# =====================================================================
# E3 · Comparing energy resources (N)
# =====================================================================

RC = "aq-energy-resources-compare"

USES_TABLE = (
    "<table class='tbl'><tr><th>Use</th><th>Resources used for it</th><th>What to notice</th></tr>"
    "<tr><td><b>Transport</b></td><td>Oil (as petrol, diesel and aircraft fuel); bio-fuel; electricity from any resource (trains, electric cars)</td>"
    "<td>A vehicle has to carry its energy store with it. A liquid fuel stores far more energy in each kilogram than a battery does, and a tank is refilled in minutes.</td></tr>"
    "<tr><td><b>Electricity generation</b></td><td>All nine: fossil fuels, nuclear fuel, bio-fuel, wind, hydroelectricity, geothermal, the tides, the Sun, water waves</td>"
    "<td>Electricity is needed every second of the day, so the questions here are about reliability and about what generating it does to the environment.</td></tr>"
    "<tr><td><b>Heating</b></td><td>Gas, oil and coal (burned in boilers and fires); bio-fuel (wood); geothermal (hot water from underground); the Sun (solar water heating); electricity</td>"
    "<td>Burning a fuel in a boiler heats the building directly. Geothermal and solar heating need no fuel at all.</td></tr></table>"
)

RELIABLE_TABLE = (
    "<table class='tbl'><tr><th>How reliable?</th><th>Resources</th><th>The reason to give</th></tr>"
    "<tr><td><b>Reliable</b>: available whenever it is needed</td><td>Fossil fuels, nuclear fuel, bio-fuel, geothermal</td>"
    "<td>The fuel is stored and can be used at any time (the rocks underground are always hot). The output does not depend on the weather.</td></tr>"
    "<tr><td><b>Predictable</b>, but it varies</td><td>The tides</td>"
    "<td>The times of the tides are known years ahead, but the output rises and falls every day.</td></tr>"
    "<tr><td><b>Depends on the weather or the season</b></td><td>Wind, the Sun, water waves, hydroelectricity</td>"
    "<td>Wind: depends on the wind speed. The Sun: depends on the light intensity, and there is nothing at night. Water waves: depend on the wind at sea. Hydroelectricity: a generator on a river without a large reservoir depends on rainfall, so its output can be lower in a dry season. (A dam with a large reservoir stores water and can release it when it is needed.)</td></tr></table>"
)

IMPACT_TABLE = (
    "<table class='tbl'><tr><th>Resource</th><th>What its use does to the environment</th></tr>"
    "<tr><td>Coal, oil, gas</td><td>Burning them releases <b>carbon dioxide</b>, which causes <b>global warming</b>. Coal also releases <b>sulfur dioxide</b>, which causes <b>acid rain</b>, and <b>particulates</b>, which cause <b>global dimming</b>. Coal leaves solid waste (ash), and mining damages the land. Gas releases less carbon dioxide than coal, no sulfur dioxide and no particulates.</td></tr>"
    "<tr><td>Nuclear fuel</td><td><b>No carbon dioxide is emitted</b> to produce the electricity, so it does not cause global warming. It leaves <b>radioactive waste</b> that has to be stored safely for a very long time.</td></tr>"
    "<tr><td>Bio-fuel</td><td>Carbon dioxide is released when it burns, but the crops took in carbon dioxide as they grew. Large areas of land are needed to grow the crops.</td></tr>"
    "<tr><td>Wind</td><td>No carbon dioxide emitted while generating. Turbines are noisy for people nearby and change the look of the landscape.</td></tr>"
    "<tr><td>Hydroelectricity</td><td>No carbon dioxide emitted while generating. Building the dam floods a valley and destroys habitats.</td></tr>"
    "<tr><td>The tides</td><td>No carbon dioxide emitted while generating. A barrage across an estuary changes the habitats of the birds and fish that live there.</td></tr>"
    "<tr><td>The Sun</td><td>No carbon dioxide emitted while generating. Solar cells have a low power output, so a very large area of land has to be covered.</td></tr>"
    "<tr><td>Geothermal, water waves</td><td>No carbon dioxide emitted while generating. Only a few places are suitable.</td></tr></table>"
)

# worked example: a van
van_batt = 0.90 * 420
van_diesel = 45 * 60
assert close(van_batt, 378) and close(van_diesel, 2700)

# q5: island wind turbine
rc_t = 8.1e7 / 4500
assert close(rc_t, 18000)

# q6: buses
bus_h = 120 * 32
bus_b = 0.75 * 3200
assert close(bus_h, 3840) and close(bus_b, 2400)

# q10: solar cells
rc_out = 0.14 * 8500
assert close(rc_out, 1190)

ISLAND_TABLE = (
    "<table class='tbl'><tr><th>Season</th><th>Mean power output of the wind turbine in kW</th></tr>"
    "<tr><td>Winter</td><td>5.2</td></tr><tr><td>Spring</td><td>3.6</td></tr>"
    "<tr><td>Summer</td><td>1.9</td></tr><tr><td>Autumn</td><td>4.1</td></tr></table>"
)

BUS_TABLE = (
    "<ul><li><b>Hydrogen bus:</b> the hydrogen stores 120 MJ of energy per kilogram; a full tank holds 32 kg of hydrogen; range 400 km; 10 minutes to refill.</li>"
    "<li><b>Battery bus:</b> the battery stores 0.75 MJ of energy per kilogram; the battery has a mass of 3200 kg; range 250 km; 4 hours to recharge.</li></ul>"
)

s = section(
    RC, "nn", "Comparing energy resources", "4.1.3",
    blurb="AQA asks you to compare energy resources in three ways: what each is used for, how reliable it is, and what its use does to the environment. The marks go to a comparison that names the difference and gives its reason, often with a calculation from a table of data.",
    checklist=[
        "Compare how resources are used for transport, for electricity generation and for heating",
        "Explain why some resources are more reliable than others, naming what the output depends on",
        "Describe the environmental impact of a resource by naming what is released and the effect it has",
        "Write a comparison that says which resource, in what way, and why",
        "Use data from a table to show which power source stores more energy",
    ],
    parts=[
        explain(
            "Three uses",
            "<p>The list of resources, and which are renewable, is in <a href='#aqa-energy/resources'>Energy resources</a>. This section is about comparing them. Start with what the energy is wanted for.</p>" + USES_TABLE +
            "<p>You do not have to describe how a power station generates electricity, only why one resource suits a use better than another.</p>",
        ),
        explain(
            "Reliability",
            "<p>A <b>reliable</b> resource supplies energy whenever it is needed. An unreliable one has an output that changes with something nobody controls. When you say a resource is unreliable, say what its output <b>depends on</b>.</p>" + RELIABLE_TABLE +
            "<p><b>Two resources together are more reliable than one.</b> If one has its lowest output at the time of year when the other has its highest, the total varies less. An AQA question gave a graph of a hydroelectric generator's power output over a year and asked why adding a solar power system made a village's supply more reliable. The mark scheme gave one mark for saying that in the summer the power output from the hydroelectric generator is lower but the solar power output would be greater, and one for <b>so there is less variation in the total power output</b>.</p>"
            "<p><b>Storing energy</b> also helps. A battery charged when the output is high can supply energy when the output is low or when demand suddenly rises.</p>",
        ),
        explain(
            "Environmental impact",
            "<p>Name <b>what is released</b> and <b>the effect it has</b>. \"It pollutes\" and \"it is bad for the environment\" say neither.</p>" + IMPACT_TABLE +
            "<p>How AQA has marked these answers:</p><ul>"
            "<li>For two environmental advantages of a gas-fired power station compared with a coal-fired one, an AQA mark scheme accepted any two of: no sulfur dioxide released; doesn't cause acid rain; no particulates released; doesn't cause global dimming; less carbon dioxide released; less global warming (it allowed \"less climate change\" and \"less greenhouse gases\"); no solid waste; gas mining is less destructive than coal mining. It ignored \"less air pollution\".</li>"
            "<li>For the advantages of nuclear power compared with burning gas, an AQA mark scheme accepted \"no carbon dioxide emitted\" and \"doesn't cause global warming\" (it allowed \"climate change\" or \"greenhouse effect\"), and \"more energy released per kg of fuel\". It said that \"no greenhouse gases\" was insufficient.</li>"
            "<li>For why solar power is unlikely to generate all the electricity the UK needs, an AQA mark scheme gave one mark for \"a really large area of land would need to be covered with solar cells\" and one for the reason: the low useful power output of the solar cells. It allowed low efficiency, too few hours of daylight, or low solar intensity in the UK as the reason.</li></ul>",
        ),
        explain(
            "Writing the comparison",
            "<p>A comparison has three pieces: <b>which</b> resource, <b>in what way</b> it differs, and <b>why</b>.</p><ul>"
            "<li>Use comparing words: <i>more</i>, <i>less</i>, <i>longer</i>, <i>no</i>. \"Gas releases <b>less</b> carbon dioxide than coal\" compares. \"Gas releases carbon dioxide\" does not.</li>"
            "<li>Answer for the resource the question asks about. If it asks for the advantages of nuclear power, write about nuclear power.</li>"
            "<li>When there is a table, use its numbers. A question that says \"Show why\" or \"Include calculations\" wants a calculation for each resource and then a sentence that compares the two results.</li>"
            "<li>A question about <b>environmental</b> advantages is not asking about cost.</li></ul>",
        ),
        worked(
            "Show why, with data",
            "<p>A delivery company compares a battery van with a diesel van.</p>"
            "<table class='tbl'><tr><th>Power source</th><th>Energy stored per kilogram in MJ/kg</th><th>Mass of the power source in kg</th></tr>"
            "<tr><td>Battery</td><td>0.90</td><td>420</td></tr><tr><td>Diesel fuel</td><td>45</td><td>60</td></tr></table>"
            "<p>Show why the diesel van can travel further than the battery van before it has to stop. Assume the two vans have the same efficiency. Include calculations in your answer. (3 marks)</p>",
            [
                r"<b>Energy stored in the battery:</b> $0.90 \times 420 = 378$ MJ.",
                r"<b>Energy stored in the diesel:</b> $45 \times 60 = 2700$ MJ.",
                "<b>Compare:</b> the diesel stores more energy than the battery, so (with the same efficiency) the diesel van has the greater range.",
                "The third mark is for the sentence that compares. In an AQA question of this kind it was given only when both calculations were correct, so two numbers with no conclusion would have scored 2 of the 3 marks.",
            ],
        ),
        practice("Comparing resources", [
            choice("aq-en-rc-q1", "Which of these energy resources is used mostly as a fuel for transport?",
                   ["Oil", "Nuclear fuel", "The tides", "Geothermal"], 0,
                   "Petrol, diesel and aircraft fuel are made from oil. Nuclear fuel and the tides are used to generate electricity; geothermal is used for heating and for generating electricity."),
            choice("aq-en-rc-q2", "Which pair of resources both have an output that depends on the weather?",
                   ["Wind and the Sun", "Nuclear fuel and gas", "Geothermal and coal", "Bio-fuel and nuclear fuel"], 0,
                   "The output of a wind turbine depends on the wind speed and the output of a solar cell depends on the light intensity. Fuels are stored and used when needed, and the rocks used for geothermal energy are always hot."),
            written("aq-en-rc-q3", "A company claims that solar farms alone could generate all the electricity a large city in the UK needs. Explain why this is unlikely. (2)",
                    marks(["A <b>very large area of land</b> would need to be covered with solar cells…",
                           "…because the <b>useful power output</b> of the solar cells is <b>low</b> (their efficiency is low; the light intensity in the UK is low; there are too few hours of daylight, and none at night)."]), lines=3,
                    hint="One mark for what would be needed, one for the reason."),
            written("aq-en-rc-q4", "Give two environmental advantages of generating electricity in a gas-fired power station compared with a coal-fired power station. (2)",
                    marks(["Any two: <b>less carbon dioxide</b> released, so less global warming; <b>no sulfur dioxide</b> released, so it doesn't cause acid rain; <b>no particulates</b> released, so it doesn't cause global dimming; no solid waste; extracting gas is less destructive than mining coal.",
                           "An AQA mark scheme ignored \"less air pollution\". Name what is released, or the effect."]), lines=3),
            written("aq-en-rc-q5", "A country plans to replace a gas-fired power station with a nuclear power station. Describe the advantages of the nuclear power station compared with the gas-fired one. (3)",
                    marks(["<b>No carbon dioxide is emitted</b> to produce the electricity…",
                           "…so it <b>doesn't cause global warming</b> (climate change).",
                           "<b>More energy is released per kilogram of fuel</b> than from gas.",
                           "An AQA mark scheme said that \"no greenhouse gases\" was insufficient for the first point; name carbon dioxide."]), lines=4),
            group("aq-en-rc-q6", "An island gets its electricity from one wind turbine. The table shows the mean power output of the turbine in each season." + ISLAND_TABLE, [
                numeric("aq-en-rc-q6a", r"On one day the power output of the turbine is a steady 4.5 kW. Calculate the time taken for the turbine to transfer $8.1 \times 10^{7}$ J of energy.", sf(rc_t, 4), "s",
                        r"Convert kW to W, then $t = \dfrac{E}{P}$.",
                        [r"<b>Convert:</b> $4.5$ kW $= 4500$ W.",
                         r"<b>Equation:</b> $P = \dfrac{E}{t}$, so $t = \dfrac{E}{P}$",
                         r"<b>Working:</b> $t = \dfrac{8.1 \times 10^{7}}{4500}$",
                         r"<b>Answer:</b> $t = 18\,000$ s, which is $1.8 \times 10^{4}$ s in standard form."], label="a"),
                written("aq-en-rc-q6b", "The islanders add a solar power system. Explain why this improves the reliability of the island's electricity supply. Use information from the table. (2)",
                        marks(["In the <b>summer</b> the power output of the wind turbine is at its <b>lowest</b> (1.9 kW), but the power output of the solar power system is at its <b>greatest</b> (the turbine's output depends on the wind speed; the solar output depends on the light intensity)…",
                               "…so there is <b>less variation in the total power output</b> over the year."]), lines=4, label="b",
                        hint="When is each one at its best? What happens to the total?"),
                written("aq-en-rc-q6c", "The islanders also install a large battery. Suggest how the battery makes the supply more reliable. (2)",
                        marks(["The battery <b>stores energy</b> when the power output is greater than the island needs…",
                               "…and <b>supplies energy</b> when the output is low (no wind, or at night) or when demand is high."]), lines=3, label="c"),
            ]),
            group("aq-en-rc-q7", "A town compares a hydrogen bus with a battery bus. Assume the two buses have the same efficiency and travel at the same speed." + BUS_TABLE, [
                numeric("aq-en-rc-q7a", "Calculate the energy stored in a full tank of hydrogen. Give your answer in MJ.", sf(bus_h, 4), "MJ",
                        "Energy stored = energy per kilogram × mass.",
                        [r"<b>Working:</b> $120 \times 32$", r"<b>Answer:</b> $3840$ MJ"], label="a"),
                numeric("aq-en-rc-q7b", "Calculate the energy stored in the fully charged battery. Give your answer in MJ.", sf(bus_b, 4), "MJ",
                        "Energy stored = energy per kilogram × mass.",
                        [r"<b>Working:</b> $0.75 \times 3200$", r"<b>Answer:</b> $2400$ MJ"], label="b"),
                written("aq-en-rc-q7c", "Use your answers to explain why the hydrogen bus has the greater range. (1)",
                        marks(["The hydrogen <b>stores more energy</b> than the battery (3840 MJ compared with 2400 MJ), and the efficiency is the same, so the hydrogen bus can travel further."]), lines=2, label="c"),
                written("aq-en-rc-q7d", "Each bus sets off full on a 300 km route. Explain the difference in the time the two buses take to complete the route. (2)",
                        marks(["The <b>battery bus takes (much) longer</b>…",
                               "…because its range is only 250 km, so its <b>battery needs recharging</b> on the way (a stop of 4 hours). The hydrogen bus has a range of 400 km and does not need to refuel."]), lines=3, label="d",
                        hint="Compare each range with 300 km."),
            ]),
            choice("aq-en-rc-q8", "A village is heated by hot water pumped up from rocks deep underground. Which energy resource is this?",
                   ["Geothermal", "Bio-fuel", "Water waves", "Hydroelectricity"], 0,
                   "Geothermal energy comes from hot rocks underground. Here it is used for heating directly, with no electricity generated."),
            written("aq-en-rc-q9", "A coastal town can generate electricity from geothermal energy or from water waves. Compare the reliability of the two resources. (2)",
                    marks(["<b>Geothermal is more reliable</b>: the rocks are always hot, so its output does not depend on the weather.",
                           "The output from <b>water waves depends on the weather</b> (the wind at sea), so it varies and may be low when electricity is needed."]), lines=3),
            numeric("aq-en-rc-q10", "At one time the total power input to the solar cells on a school roof is 8.5 kW. The efficiency of the solar cells is 0.14. Calculate the useful power output of the solar cells.", sf(rc_out, 4), "W",
                    r"$\text{efficiency} = \dfrac{\text{useful power output}}{\text{total power input}}$; convert kW to W first.",
                    [r"<b>Convert:</b> $8.5$ kW $= 8500$ W.",
                     r"<b>Equation:</b> $\text{efficiency} = \dfrac{\text{useful power output}}{\text{total power input}}$",
                     r"<b>Working:</b> $\text{useful power output} = 0.14 \times 8500$",
                     r"<b>Answer:</b> $1190$ W. Less than a fifth of the power input is useful, which is why solar power needs so much land."]),
            written("aq-en-rc-q11", "A bus company keeps its electric buses plugged in to the mains supply overnight. Suggest how the buses could help when the demand for electricity suddenly rises. (2)",
                    marks(["While the buses are <b>plugged in</b>…",
                           "…energy stored in their <b>batteries</b> could be transferred <b>back to the National Grid</b>."]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "resources"
SECTIONS.append(s)

FACTS += [
    fact("What are the three uses of energy resources that AQA names?", "Transport, electricity generation and heating.", RC),
    fact("What does it mean to say an energy resource is reliable?", "It can supply energy whenever it is needed; its output does not depend on the weather.", RC),
    fact("Which resources have an output that depends on the weather or the season?", "Wind (wind speed), the Sun (light intensity; nothing at night), water waves (wind at sea) and hydroelectricity without a large reservoir (rainfall).", RC),
    fact("Why are two different resources together more reliable than one?", "When the output of one is low the output of the other can be high, so there is less variation in the total power output.", RC),
    fact("Two environmental advantages of gas over coal for generating electricity?", "Any two: less carbon dioxide (less global warming); no sulfur dioxide (no acid rain); no particulates (no global dimming); no solid waste.", RC),
    fact("The environmental advantage of nuclear power over burning a fossil fuel?", "No carbon dioxide is emitted to produce the electricity, so it does not cause global warming.", RC),
    fact("Why can solar power not easily supply all the UK's electricity?", "The useful power output of solar cells is low, so a very large area of land would have to be covered.", RC),
    fact("A question says \"Show why… Include calculations.\" What does the answer need?", "A calculation for each resource, then a sentence that compares the two results.", RC),
]

# =====================================================================
# E4 · What science can and cannot solve (T)
# =====================================================================

SL = "aq-energy-science-limits"

LIMITS_TABLE = (
    "<table class='tbl'><tr><th>Kind of consideration</th><th>What it is about</th><th>Example</th></tr>"
    "<tr><td><b>Political</b></td><td>Decisions made by governments, and agreements between countries</td><td>A government decides whether to allow a new nuclear power station. Countries have to agree to cut their carbon dioxide emissions together.</td></tr>"
    "<tr><td><b>Social</b></td><td>How people live, and what they will accept</td><td>People who live near a planned wind farm object to the noise and to the change in the landscape. A town's jobs depend on its coal mine.</td></tr>"
    "<tr><td><b>Ethical</b></td><td>What is right or fair</td><td>Is it fair to leave radioactive waste for people who are not yet born? Is it fair to ask poorer countries not to use the cheap fuels that richer countries used?</td></tr>"
    "<tr><td><b>Economic</b></td><td>Cost and money</td><td>A tidal barrage costs a great deal to build. Electricity from an existing gas-fired power station may be cheaper than building something new.</td></tr></table>"
)

TEMP_TABLE = (
    "<table class='tbl'><tr><th>Year</th><th>Mean air temperature in °C</th></tr>"
    "<tr><td>1990</td><td>9.2</td></tr><tr><td>2000</td><td>9.5</td></tr>"
    "<tr><td>2010</td><td>9.8</td></tr><tr><td>2020</td><td>10.2</td></tr></table>"
)

s = section(
    SL, "tricky", "What science can and cannot solve", "4.1.3",
    blurb="Science can show that using an energy resource causes an environmental problem. Dealing with the problem is a decision for people and governments, and it depends on political, social, ethical and economic considerations. A question on this gives you a situation and asks you to pick these out.",
    checklist=[
        "Describe an environmental issue that science has identified from the use of an energy resource",
        "Explain why identifying an issue does not always mean it is dealt with",
        "Sort a reason into political, social, ethical or economic",
        "Use data to support the statement that an environmental change is happening",
    ],
    parts=[
        explain(
            "Identifying an issue and dealing with it",
            "<p><b>What science can do.</b> Scientists measure, and the measurements show what is happening and why. Measurements of the atmosphere and of temperatures around the world show that burning fossil fuels releases carbon dioxide and that this causes global warming. Measurements near coal-fired power stations linked sulfur dioxide to acid rain.</p>"
            "<p><b>What science cannot always do.</b> Knowing the cause does not remove it, because replacing the world's fossil-fuel power stations, cars and boilers needs decisions, money and agreement. The AQA specification names four kinds of consideration that can stand in the way.</p>" + LIMITS_TABLE +
            "<p>In an answer, give the <b>issue</b> that science has identified, then the <b>reason</b> it is hard to deal with, and say which kind of reason it is if the question asks.</p>",
        ),
        worked(
            "A tidal barrage",
            "<p>Scientists advise that a tidal barrage across an estuary would generate electricity without emitting carbon dioxide. The barrage has not been built. Suggest two reasons why not, and say what kind of consideration each is. (2 marks)</p>",
            [
                "<b>Reason 1 (economic):</b> the barrage would cost a very large amount of money to build.",
                "<b>Reason 2 (social):</b> people who live or fish there object, because the barrage would destroy the habitats of birds and fish.",
                "Other answers work too. Political: the government has to decide to approve it and pay for it, and may prefer to spend the money elsewhere.",
                "In every one of these answers the barrage would work. The reasons are about cost and about what people want.",
            ],
        ),
        practice("Science and its limits", [
            choice("aq-en-sl-q1", "A company decides not to build a wind farm because the electricity would cost more than electricity from its gas-fired power stations. What kind of consideration is this?",
                   ["Economic", "Ethical", "Social", "Scientific"], 0,
                   "The reason is about cost, so it is economic."),
            choice("aq-en-sl-q2", "People argue that it is unfair to leave radioactive waste to be looked after by people who are not yet born. What kind of consideration is this?",
                   ["Ethical", "Economic", "Political", "Scientific"], 0,
                   "The argument is about what is right or fair, so it is ethical."),
            written("aq-en-sl-q3", "Scientists have shown that burning coal to generate electricity releases carbon dioxide, which causes global warming. Many countries still burn coal. Suggest two reasons why. (2)",
                    marks(["<b>Economic:</b> coal-fired power stations already exist and coal is cheap; replacing them costs a great deal.",
                           "<b>Social or political:</b> many jobs depend on coal mining and the power stations; a government may not want to close them, or countries may not agree to cut emissions together.",
                           "Any two sensible reasons that are about cost, people or decisions. A reason that says the science is wrong does not answer the question."]), lines=4),
            group("aq-en-sl-q4", "The table shows the mean air temperature of a region, measured in four different years." + TEMP_TABLE, [
                written("aq-en-sl-q4a", "A student says that the climate of the region is not changing. Explain how the data in the table suggests the student is wrong. (2)",
                        marks(["The mean air temperature shows a <b>(steady) increase</b>…",
                               "…<b>over the 30 years</b> in the table: from <b>9.2 °C</b> in 1990 to <b>10.2 °C</b> in 2020.",
                               "In an AQA question like this the second mark was for the time period or for a pair of values at least 10 years apart, and it was given only if the increase had been stated."]), lines=3, label="a",
                        hint="Say what the temperature does, then quote the figures."),
                numeric("aq-en-sl-q4b", "Calculate the mean increase in air temperature per decade (10 years) from 1990 to 2020. Give your answer to 2 significant figures.", sf((10.2 - 9.2) / 3, 2), "°C",
                        "Find the total increase, then divide by the number of decades.",
                        [r"<b>Increase:</b> $10.2 - 9.2 = 1.0$ °C over 30 years, which is 3 decades.",
                         r"<b>Working:</b> $\dfrac{1.0}{3} = 0.333$",
                         r"<b>Answer:</b> $0.33$ °C per decade (to 2 significant figures)"], label="b"),
                written("aq-en-sl-q4c", "Scientists link the increase to carbon dioxide released by burning fossil fuels. Explain why scientists cannot solve this problem on their own. (2)",
                        marks(["Dealing with it means <b>using less fossil fuel</b>, which is a decision for governments, companies and people…",
                               "…and it depends on <b>political, social, ethical or economic</b> considerations (for example the cost of replacing power stations, or countries having to agree)."]), lines=3, label="c"),
            ]),
            choice("aq-en-sl-q5", "Which of these is something that science can do on its own?",
                   ["Show that the gases from a coal-fired power station cause acid rain",
                    "Decide whether a country should close its coal-fired power stations",
                    "Decide who should pay for a new power station",
                    "Decide whether a wind farm near a village is fair to the people who live there"], 0,
                   "Measurement and evidence can show what causes acid rain. The other three are decisions, and they depend on political, economic and ethical considerations."),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "resources-trends"
SECTIONS.append(s)

FACTS += [
    fact("What can science do about the environmental issues that come from using energy resources?", "Identify them: show by measurement what is happening and what causes it.", SL),
    fact("Why can science not always deal with an environmental issue it has identified?", "Because of political, social, ethical or economic considerations.", SL),
    fact("\"A new power station would cost too much to build.\" What kind of consideration?", "Economic.", SL),
    fact("\"It is unfair to leave radioactive waste for future generations.\" What kind of consideration?", "Ethical.", SL),
    fact("How do you use a table of data to show that a temperature is rising?", "Say it shows an increase, then quote the time period, or the first and last values.", SL),
]

# =====================================================================
# E6 · Elastic energy handed on to height or speed (T)
# =====================================================================

EC = "aq-energy-elastic-chains"

# worked example: two-spring toy rocket launcher
w_each = 0.5 * 500 * 0.20 ** 2
w_total = 2 * w_each
w_h = w_total / (0.50 * G)
assert close(w_each, 10) and close(w_total, 20) and sf(w_h, 3) == 4.08 and sf(w_h, 2) == 4.1

# q2 catapult
c_ee = 0.5 * 100 * 0.20 ** 2
c_v2 = 2 * c_ee / 0.040
c_v = c_v2 ** 0.5
assert close(c_ee, 2.0) and close(c_v2, 100) and close(c_v, 10)

# q3 jumping toy
j_ee = 0.5 * 800 * 0.035 ** 2
j_h = j_ee / (0.020 * G)
assert close(j_ee, 0.49) and close(j_h, 2.5)

# q4 two cords
t_each = 0.5 * 98 * 0.60 ** 2
t_total = 2 * t_each
t_h = t_total / (1.2 * G)
assert close(t_each, 17.64) and close(t_total, 35.28) and close(t_h, 3.0)

# q5 reverse
r_ep = 0.10 * G * 2.0
r_e2 = 2 * r_ep / 392
r_e = r_e2 ** 0.5
assert close(r_ep, 1.96) and close(r_e2, 0.01) and close(r_e, 0.10)

CHAIN_TABLE = (
    "<table class='tbl'><tr><th>Stage</th><th>Handed on to height</th><th>Handed on to speed</th></tr>"
    r"<tr><td>1. Energy in the spring</td><td>$E_e = \tfrac{1}{2} k e^2$ with $e$ in metres</td><td>$E_e = \tfrac{1}{2} k e^2$ with $e$ in metres</td></tr>"
    r"<tr><td>2. More than one spring?</td><td colspan='2'>Find $E_e$ for one, then multiply by the number of springs</td></tr>"
    r"<tr><td>3. Hand it on</td><td>$E_p = E_e$, so $E_e = m g h$</td><td>$E_k = E_e$, so $E_e = \tfrac{1}{2} m v^2$</td></tr>"
    r"<tr><td>4. Rearrange</td><td>$h = \dfrac{E_e}{m g}$</td><td>$v^2 = \dfrac{2 E_e}{m}$, then take the square root</td></tr></table>"
)

s = section(
    EC, "tricky", "Elastic energy handed on: to height or to speed", "4.1.1.2",
    equations=[r"E_e = \tfrac{1}{2} k e^2", r"E_p = m g h", r"E_k = \tfrac{1}{2} m v^2"],
    blurb=r"A stretched spring is released and throws something upwards or forwards. The elastic potential energy becomes gravitational potential energy at the top, or kinetic energy at launch. AQA sets this as a 6-mark calculation with no steps given: find $E_e$, hand that number to the second equation, then rearrange.",
    checklist=[
        r"Use $E_e = \tfrac{1}{2} k e^2$ and then $E_p = m g h$ to find the maximum height",
        r"Use $E_e = \tfrac{1}{2} k e^2$ and then $E_k = \tfrac{1}{2} m v^2$ to find the maximum speed",
        "Deal with two springs by finding the energy in one and doubling it",
        "Explain why the real height or speed is lower than the calculated one",
        "Describe the energy transfers in three stages, naming each energy",
    ],
    parts=[
        explain(
            "The chain",
            "<p>The single equations are in <a href='#aqa-energy/energy-stored'>The energy stored in a stretched spring</a>, <a href='#aqa-energy/gpe'>Gravitational potential energy</a> and <a href='#aqa-energy/ke'>Kinetic energy</a>. Those sections write the extension as $x$; the AQA equation sheet writes it as $e$, and this section does too. Here the answer to one equation is the starting number for the next.</p>" + CHAIN_TABLE +
            r"<p>The word <b>maximum</b> in the question tells you to assume that all of the elastic potential energy is transferred. The mass is not needed until stage 3.</p>"
            r"<p><b>Two springs.</b> Each spring stores $\tfrac{1}{2} k e^2$, so two identical springs store twice that. Do not double the extension: $e$ is squared, so doubling it would make the energy four times as big.</p>",
        ),
        explain(
            "Where the six marks are",
            r"<p>An AQA mark scheme for a pod launched upwards by two stretched cords gave the six marks like this: the substitution into $E_e = \tfrac{1}{2} k e^2$; the value of $E_e$ for one cord; the total for the two cords; the substitution into $E_p = m g h$; the rearrangement; the height. After a wrong value of $E_e$ the last three marks could still be earned by using that value correctly.</p>"
            r"<p>An AQA mark scheme for a toy launched by a spring, where the question said &quot;Give the unit&quot;, gave: the substitution into $E_e$; the value of $E_e$; the substitution into $E_k = \tfrac{1}{2} m v^2$; the rearrangement (or the value of $v^2$); the speed; and the sixth mark for the unit, m/s.</p>"
            r"<p>So write every line. A wrong final answer on its own shows nothing that can be given a mark, but a student who writes the value of $E_e$ and then goes wrong has two or three marks already.</p>"
            r"<p>The same AQA scheme gave full marks for another route to the speed: the maximum force from $F = ke$, the maximum acceleration from $F = ma$, the mean acceleration as half the maximum, then $v^2 - u^2 = 2as$. That route takes more steps than the energy route.</p>",
        ),
        worked(
            "Two springs, to a height",
            r"<p>A toy rocket of mass 0.50 kg sits on a launcher with two identical springs. Each spring has a spring constant of 500 N/m and is compressed by 0.20 m. The springs are released.</p><p>gravitational field strength = 9.8 N/kg</p><p>Calculate the maximum height reached by the rocket. (6 marks)</p>",
            [
                r"<b>One spring:</b> $E_e = \tfrac{1}{2} k e^2 = 0.5 \times 500 \times 0.20^2$",
                r"$E_e = 10$ J",
                r"<b>Two springs:</b> total $E_e = 2 \times 10 = 20$ J",
                r"<b>Hand on:</b> $E_p = m g h$, so $20 = 0.50 \times 9.8 \times h$",
                r"<b>Rearrange:</b> $h = \dfrac{20}{0.50 \times 9.8}$",
                r"<b>Answer:</b> $h = 4.08$ m, which is 4.1 m to 2 significant figures",
            ],
        ),
        practice("Elastic energy chains", [
            choice("aq-en-ec-q1", "The rubber band of a catapult is pulled back. Which energy store increases as the rubber band is stretched?",
                   ["Elastic potential energy", "Kinetic energy", "Gravitational potential energy", "Chemical energy"], 0,
                   "Stretching an elastic object stores elastic potential energy in it."),
            group("aq-en-ec-q2", "A catapult behaves like a spring with a spring constant of 100 N/m. It is stretched by 0.20 m and used to launch a stone of mass 0.040 kg.", [
                numeric("aq-en-ec-q2a", "Calculate the elastic potential energy stored in the catapult.", sf(c_ee, 4), "J",
                        r"$E_e = \tfrac{1}{2} k e^2$",
                        ewau(r"E_e = \tfrac{1}{2} k e^2", r"E_e = 0.5 \times 100 \times 0.20^2", "2.0", "J"), label="a"),
                numeric("aq-en-ec-q2b", "Calculate the maximum speed of the stone just after it is launched.", sf(c_v, 4), "m/s",
                        r"Use your answer to part (a) as $E_k$, then $E_k = \tfrac{1}{2} m v^2$.",
                        [r"<b>Hand on:</b> $E_k = \tfrac{1}{2} m v^2$, so $2.0 = 0.5 \times 0.040 \times v^2$",
                         r"<b>Rearrange:</b> $v^2 = \dfrac{2.0}{0.5 \times 0.040} = 100$",
                         r"<b>Answer:</b> $v = \sqrt{100} = 10$ m/s. When a question says &quot;Give the unit&quot;, the unit is a mark of its own."], label="b"),
                choice("aq-en-ec-q2c", "The catapult is now stretched by 0.40 m, twice as far, and still behaves like a spring. The maximum speed of the same stone is…",
                       ["twice as great", "four times as great", "the same", "half as great"], 0,
                       r"$E_e$ depends on $e^2$, so the energy is four times as great. $E_k$ depends on $v^2$, so $v^2$ is four times as great and $v$ is twice as great: 20 m/s.", label="c"),
            ]),
            group("aq-en-ec-q3", "A jumping toy of mass 0.020 kg has a spring with a spring constant of 800 N/m. The spring is compressed by 3.5 cm and then released. (gravitational field strength = 9.8 N/kg)", [
                numeric("aq-en-ec-q3a", "Calculate the elastic potential energy stored in the compressed spring.", sf(j_ee, 4), "J",
                        "Convert 3.5 cm to metres before you square it.",
                        [r"<b>Convert:</b> $e = 3.5$ cm $= 0.035$ m",
                         r"<b>Equation:</b> $E_e = \tfrac{1}{2} k e^2$",
                         r"<b>Working:</b> $E_e = 0.5 \times 800 \times 0.035^2$",
                         r"<b>Answer:</b> $E_e = 0.49$ J"], label="a"),
                numeric("aq-en-ec-q3b", "Calculate the maximum height the toy could reach.", sf(j_h, 4), "m",
                        r"Use your answer to part (a) as $E_p$, then $E_p = m g h$.",
                        [r"<b>Hand on:</b> $E_p = m g h$, so $0.49 = 0.020 \times 9.8 \times h$",
                         r"<b>Rearrange:</b> $h = \dfrac{0.49}{0.020 \times 9.8}$",
                         r"<b>Answer:</b> $h = 2.5$ m"], label="b", tolerance=0.01),
                written("aq-en-ec-q3c", "The height the toy actually reaches is lower than the answer to part (b). Explain why. (2)",
                        marks(["<b>Air resistance</b> acts on the toy (it opposes the motion of the toy upwards)…",
                               "…so <b>not all of the elastic potential energy is transferred to gravitational potential energy</b>: some energy is dissipated to the surroundings.",
                               "An AQA mark scheme for a question like this allowed \"the energy transfer is not 100% efficient\" and \"some energy is transferred to the surroundings\" for the second mark, and ignored \"energy is wasted\"."]), lines=3, label="c"),
            ]),
            numeric("aq-en-ec-q4", "A model of a fairground ride has a capsule of mass 1.2 kg held between two identical elastic cords. Each cord has a spring constant of 98 N/m and is stretched by 0.60 m. The capsule is released and moves upwards. (gravitational field strength = 9.8 N/kg) Calculate the maximum height reached by the capsule.", sf(t_h, 4), "m",
                    r"Find $E_e$ for one cord, double it, then use $E_p = m g h$.",
                    [r"<b>One cord:</b> $E_e = 0.5 \times 98 \times 0.60^2 = 17.64$ J",
                     r"<b>Two cords:</b> total $E_e = 2 \times 17.64 = 35.28$ J",
                     r"<b>Hand on:</b> $35.28 = 1.2 \times 9.8 \times h$",
                     r"<b>Rearrange:</b> $h = \dfrac{35.28}{1.2 \times 9.8}$",
                     r"<b>Answer:</b> $h = 3.0$ m"], tolerance=0.01),
            numeric("aq-en-ec-q5", "A spring with a spring constant of 392 N/m is used to launch a ball of mass 0.10 kg straight up. The ball must reach a height of 2.0 m. (gravitational field strength = 9.8 N/kg) Calculate the smallest compression of the spring that will do this. Give your answer in metres.", sf(r_e, 4), "m",
                    r"Work backwards: find $E_p$ at the top, set $E_e$ equal to it, then find $e$.",
                    [r"<b>Energy needed:</b> $E_p = m g h = 0.10 \times 9.8 \times 2.0 = 1.96$ J",
                     r"<b>Hand back:</b> $E_e = \tfrac{1}{2} k e^2$, so $1.96 = 0.5 \times 392 \times e^2$",
                     r"<b>Rearrange:</b> $e^2 = \dfrac{1.96}{0.5 \times 392} = 0.010$",
                     r"<b>Answer:</b> $e = \sqrt{0.010} = 0.10$ m"]),
            written("aq-en-ec-q6", "A climber slips from a ledge and falls a short distance before her stretchy safety rope stops her. She is stationary on the ledge and stationary again at the lowest point of the fall. Describe the energy transfers as she moves from the ledge to the lowest point. (3)",
                    mark_scheme([
                        ("At the start", "On the ledge the climber has <b>gravitational potential energy</b>."),
                        ("On the way down", "As she falls this is transferred to <b>kinetic energy</b> and then to <b>elastic potential energy</b> of the rope."),
                        ("At the end", "At the lowest point <b>all</b> the energy is <b>elastic potential energy</b> (she is stationary, so she has no kinetic energy)."),
                    ], extra=["An AQA mark scheme for a three-stage question like this gave one mark for each stage. It allowed $E_p$, $E_k$ and $E_e$ for the names and ignored energy dissipated to the surroundings."]), lines=4,
                    hint="Three stages: the energy at the start, what it becomes on the way, and the energy at the end."),
            written("aq-en-ec-q7", "A student launches a paper dart with a stretched rubber band. Give one change that would make the dart leave the rubber band at a greater speed. (1)",
                    marks(["<b>Increase</b> the extension of the rubber band (pull it back further), so that it stores <b>more</b> elastic potential energy.",
                           "Say which way the change goes. In an AQA question that asked for a factor, the mark scheme ignored a factor given without a change, such as \"the extension\" on its own."]), lines=2),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "gpe-ke"
SECTIONS.append(s)

FACTS += [
    fact("A spring launches an object upwards. Which two equations find the maximum height?", r"$E_e = \tfrac{1}{2} k e^2$, then $E_p = m g h$ with $E_p$ equal to $E_e$.", EC),
    fact("A spring launches an object. Which two equations find the maximum speed?", r"$E_e = \tfrac{1}{2} k e^2$, then $E_k = \tfrac{1}{2} m v^2$ with $E_k$ equal to $E_e$.", EC),
    fact("Two identical stretched springs launch one object. How do you find the total energy?", r"Find $E_e$ for one spring and double it. Do not double the extension.", EC),
    fact("Why is the real maximum height lower than the calculated one?", "Air resistance acts, so not all of the elastic potential energy is transferred to gravitational potential energy; some is dissipated to the surroundings.", EC),
    fact("An object falls and is brought to rest by a spring or elastic rope. What are the energy transfers?", "Gravitational potential energy, to kinetic energy, then to elastic potential energy. At the lowest point all of it is elastic potential energy.", EC),
    fact("The extension of a catapult is doubled. What happens to the launch speed?", r"It doubles: $E_e$ is four times as great, so $v^2$ is four times as great.", EC),
]

# =====================================================================
# E7 · Power in context (T)
# =====================================================================

PC = "aq-energy-power-context"

# worked: wind turbine
pw_v2 = 2 * 216000 / 12000
pw_v = pw_v2 ** 0.5
assert close(pw_v2, 36) and close(pw_v, 6.0)

# q1
p1_m = 1.2 * 1.5e4
p1_v2 = 2 * 441000 / p1_m
p1_v = p1_v2 ** 0.5
assert close(p1_m, 18000) and close(p1_v2, 49) and close(p1_v, 7.0)

# q4 stairs
p4_ep = 54.0 * G * 2.50
p4_p = p4_ep / 2.10
assert close(p4_ep, 1323) and close(p4_p, 630)

# q7 percentage
p7 = (10.4 - 8.0) / 8.0 * 100
assert close(p7, 30)

s = section(
    PC, "tricky", "Power in context: wind turbines, stairs and hills", "4.1.1.4",
    equations=[r"P = \dfrac{E}{t}", r"P = \dfrac{W}{t}", r"E_k = \tfrac{1}{2} m v^2", r"E_p = m g h"],
    blurb="Three situations AQA has used to test power as energy transferred each second: the wind passing a turbine, a person running up stairs, and a cyclist on the level and on a hill. Each is asked as an explanation as well as a calculation.",
    checklist=[
        "Explain why the power of a wind turbine changes by a factor of eight when the wind speed doubles or halves",
        "Find the speed of the air from the power output and the mass of air passing each second",
        "Explain why a person's true power climbing stairs is greater than the calculated value",
        "Compare two people who climb the same stairs",
        "Explain why a cyclist's maximum speed is lower uphill",
    ],
    parts=[
        explain(
            "Wind turbines: the factor of eight",
            r"<p>The power output of a wind turbine depends on the <b>kinetic energy of the air that passes the blades each second</b>. The kinetic energy of the air passing in one second is $E_k = \tfrac{1}{2} m v^2$, with $m$ the mass of air passing in that second. The power output is directly proportional to this.</p>"
            r"<p>When the wind speed changes, two things in that equation change:</p><ul>"
            r"<li>the <b>mass of air</b> passing the blades each second: faster air means more of it arrives each second, so doubling the speed doubles the mass;</li>"
            r"<li>the <b>speed squared</b>: doubling the speed makes $v^2$ four times as great.</li></ul>"
            r"<p>Together: $2 \times 4 = 8$. Doubling the wind speed makes the power output <b>eight times</b> as great, and halving the wind speed cuts it to <b>one eighth</b>.</p>"
            r"<p>An AQA mark scheme for the effect of halving the wind speed gave three marks: the mass of air passing the turbine blades is halved, which decreases the kinetic energy by a factor of two; the lower speed decreases the kinetic energy by a factor of four; so the kinetic energy decreases by a factor of eight. It allowed &quot;power output&quot; in place of &quot;kinetic energy&quot; throughout. An answer that gives only the factor of four from $v^2$ has one of the two reasons.</p>",
        ),
        explain(
            "Stairs: why the true power is greater",
            r"<p>The method is in <a href='#aqa-energy/power-hard'>Power the hard way</a>: gravitational potential energy gained, $E_p = m g h$, divided by the time. That gives the power needed to raise the person's body and nothing else. The person's <b>total</b> power output is greater, for two reasons:</p><ul>"
            r"<li>the person also <b>increases their kinetic energy</b> (they start at rest and are running by the top);</li>"
            r"<li>some energy is <b>wasted in the muscles</b>, transferred as thermal energy to the surroundings.</li></ul>"
            r"<p>An AQA mark scheme gave one mark for each of these. For the second it allowed energy transferred due to air resistance, and it ignored &quot;friction&quot; with nothing said about where, and sound.</p>"
            r"<p><b>Comparing two people on the same stairs.</b> $P = \dfrac{m g h}{t}$, and $g$ and $h$ are the same for both. If the two have the <b>same power</b>, the one who takes <b>longer</b> has the <b>greater mass</b>. If the two have the <b>same mass</b>, the one who takes longer has the lower power.</p>",
        ),
        explain(
            "A cyclist: steady speed and hills",
            r"<p><b>Steady speed on a level road.</b> The cyclist does work each second, and energy in the chemical store in the cyclist's body decreases. The kinetic energy is not changing, so all of that work is done against air resistance and friction. The work done by the cyclist equals the work done against the resistive forces.</p>"
            r"<p><b>Uphill.</b> The cyclist's <b>maximum power output is constant</b>: the muscles cannot transfer energy any faster on a hill. On the hill, <b>additional work is done against gravity</b> each second, because the cyclist's gravitational potential energy is increasing. Less of the power is left to do work against air resistance, so the <b>maximum speed is lower</b>.</p>"
            r"<p>An AQA mark scheme gave three marks for this: maximum speed is lower; because the maximum power output of the cyclist is constant; additional work is done against gravity (or the gravitational potential energy of the cyclist is increased). It did not accept &quot;additional work done against friction or air resistance&quot;: the extra work on a hill comes from gaining height.</p>",
        ),
        worked(
            "Speed of the wind from the power",
            r"<p>A wind turbine has a power output of 216 kW. The mass of air passing the blades each second is 12 000 kg. Calculate the speed of the air passing the blades. Assume that the process is 100% efficient. (3 marks)</p>",
            [
                r"<b>Convert:</b> $216$ kW $= 216\,000$ W, so the kinetic energy of the air passing each second is $216\,000$ J.",
                r"<b>Substitute:</b> $E_k = \tfrac{1}{2} m v^2$, so $216\,000 = 0.5 \times 12\,000 \times v^2$",
                r"<b>Rearrange:</b> $v^2 = \dfrac{216\,000}{0.5 \times 12\,000} = 36$",
                r"<b>Answer:</b> $v = \sqrt{36} = 6.0$ m/s. Stopping at $v^2 = 36$ loses the last mark.",
            ],
        ),
        practice("Power in context", [
            group("aq-en-pc-q1", "At one wind speed, a volume of $1.5 \\times 10^{4}$ m³ of air passes the blades of a wind turbine each second. The density of air is 1.2 kg/m³.", [
                numeric("aq-en-pc-q1a", "Calculate the mass of air passing the blades each second.", sf(p1_m, 4), "kg",
                        r"$\rho = \dfrac{m}{V}$, so $m = \rho V$.",
                        [r"<b>Equation:</b> $\rho = \dfrac{m}{V}$, so $m = \rho V$",
                         r"<b>Working:</b> $m = 1.2 \times 1.5 \times 10^{4}$",
                         r"<b>Answer:</b> $m = 18\,000$ kg"], label="a"),
                numeric("aq-en-pc-q1b", "At this wind speed the power output of the turbine is 441 kW. Calculate the speed of the air passing the blades. Assume that the process is 100% efficient.", sf(p1_v, 4), "m/s",
                        r"The kinetic energy of the air passing each second is 441 000 J. Use $E_k = \tfrac{1}{2} m v^2$.",
                        [r"<b>Convert:</b> $441$ kW $= 441\,000$ W",
                         r"<b>Substitute:</b> $441\,000 = 0.5 \times 18\,000 \times v^2$",
                         r"<b>Rearrange:</b> $v^2 = \dfrac{441\,000}{0.5 \times 18\,000} = 49$",
                         r"<b>Answer:</b> $v = \sqrt{49} = 7.0$ m/s"], label="b"),
            ]),
            choice("aq-en-pc-q2", "The wind speed at a turbine doubles. The power output of the turbine is directly proportional to the kinetic energy of the air passing the blades each second. The power output becomes…",
                   ["eight times as great", "four times as great", "twice as great", "sixteen times as great"], 0,
                   r"Twice the mass of air passes each second ($\times 2$) and $v^2$ is four times as great ($\times 4$), so the kinetic energy passing each second is $2 \times 4 = 8$ times as great."),
            written("aq-en-pc-q3", "A turbine is fixed to the sea bed in a tidal stream. Its power output is directly proportional to the kinetic energy of the water passing its blades each second. Describe the effect on the power output when the speed of the water falls to one third of its value. (3)",
                    mark_scheme([
                        ("Mass", "The <b>mass of water passing the blades each second</b> falls to one third, which decreases the kinetic energy by a <b>factor of three</b>."),
                        ("Speed", r"The speed falls to one third, which decreases the kinetic energy by a <b>factor of nine</b> (because of $v^2$)."),
                        ("Together", r"So the kinetic energy passing each second, and the power output, decreases by a <b>factor of 27</b> ($3 \times 9$)."),
                    ]), lines=4,
                    hint="Two things in the kinetic energy change. Deal with each, then combine them."),
            group("aq-en-pc-q4", "A boy does an experiment to determine his power output by running to the top of a flight of stairs. His mass is 54.0 kg. The height of the stairs is 250 cm. He reaches the top in 2.10 s. (gravitational field strength = 9.8 N/kg)", [
                numeric("aq-en-pc-q4a", "Calculate the power output of the boy.", sf(p4_p, 4), "W",
                        r"Convert the height to metres, find $E_p = m g h$, then divide by the time.",
                        [r"<b>Convert:</b> $h = 250$ cm $= 2.50$ m",
                         r"<b>Energy:</b> $E_p = m g h = 54.0 \times 9.8 \times 2.50 = 1323$ J",
                         r"<b>Power:</b> $P = \dfrac{E}{t} = \dfrac{1323}{2.10}$",
                         r"<b>Answer:</b> $P = 630$ W"], label="a"),
                written("aq-en-pc-q4b", "The total power output of the boy was greater than the answer to part (a). Suggest two reasons why. (2)",
                        marks(["He also <b>increases his kinetic energy</b> (as well as his gravitational potential energy).",
                               "Some energy is <b>wasted in his muscles</b>, transferred as <b>thermal energy</b> to the surroundings."]), lines=3, label="b"),
                choice("aq-en-pc-q4c", "A girl runs up the same stairs with the same power output as the boy. Her mass is greater than his. The time she takes is…",
                       ["longer than 2.10 s", "shorter than 2.10 s", "equal to 2.10 s"], 0,
                       r"$P = \dfrac{m g h}{t}$ with the same $P$, $g$ and $h$: a greater mass means more energy to transfer at the same rate, so a longer time.", label="c"),
            ]),
            choice("aq-en-pc-q5", "A cyclist rides at a constant speed along a level road. The work done by the cyclist each second is…",
                   ["equal to the work done against air resistance and friction",
                    "greater than the work done against air resistance and friction",
                    "less than the work done against air resistance and friction",
                    "zero"], 0,
                   "The speed is constant, so the kinetic energy is not changing. All the work the cyclist does is done against the resistive forces."),
            written("aq-en-pc-q6", "The motor of an electric scooter has a constant maximum power output. On a level road the maximum speed of the scooter is 7 m/s. Explain how riding up a hill affects the maximum speed of the scooter. (3)",
                    mark_scheme([
                        ("Effect", "The maximum speed is <b>lower</b>."),
                        ("Power", "The <b>maximum power output</b> of the motor is <b>constant</b>."),
                        ("Work", "Uphill, <b>additional work is done against gravity</b> each second (the gravitational potential energy of the scooter and rider is increasing)."),
                    ], extra=["An AQA mark scheme for a cyclist going uphill did not accept additional work done against friction or air resistance for the third point."]), lines=4),
            numeric("aq-en-pc-q7", "When the power output of a cyclist rises from 150 W to 300 W, her steady speed on a level road rises from 8.0 m/s to 10.4 m/s. Calculate the percentage increase in her speed.", sf(p7, 4), "%",
                    "Percentage increase = increase ÷ original value × 100.",
                    [r"<b>Increase:</b> $10.4 - 8.0 = 2.4$ m/s",
                     r"<b>Working:</b> $\dfrac{2.4}{8.0} \times 100$",
                     r"<b>Answer:</b> $30$ %. The power doubled but the speed rose by less than a third."]),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "power-hard"
SECTIONS.append(s)

FACTS += [
    fact("The wind speed at a turbine doubles. By what factor does the power output change, and why?", r"Eight: twice the mass of air passes each second, and $v^2$ is four times as great.", PC),
    fact("What does the power output of a wind turbine depend on?", "The kinetic energy of the air passing the blades each second.", PC),
    fact("A student calculates her power running upstairs from her gain in gravitational potential energy. Why is her true power output greater?", "She also gains kinetic energy, and some energy is wasted in her muscles as thermal energy.", PC),
    fact("Two people run up the same stairs with the same power. One takes longer. What can you conclude?", "The one who takes longer has the greater mass.", PC),
    fact("Why is a cyclist's maximum speed lower uphill?", "The maximum power output is constant, and additional work is done against gravity each second.", PC),
    fact("A cyclist rides at a steady speed on a level road. What can you say about the work the cyclist does?", "It equals the work done against air resistance and friction; the kinetic energy does not change.", PC),
]

# =====================================================================
# E2 · Required practical 2 (T, P)
# =====================================================================

RP = "aq-energy-insulation-practical"


def rp2_svg():
    svg = ""
    # insulation round the can
    svg += "<rect x='96' y='78' width='148' height='150' rx='6' style='fill:%s;fill-opacity:0.22;stroke:%s;stroke-width:1.4;stroke-dasharray:5 3'/>" % (LINE, INK2)
    # can
    svg += "<path d='M 116 84 L 116 216 L 224 216 L 224 84' style='fill:none;stroke:%s;stroke-width:2'/>" % INK
    # water
    svg += "<rect x='117' y='104' width='106' height='111' style='fill:%s;fill-opacity:0.15'/>" % ACCENT
    # lid
    svg += "<rect x='106' y='72' width='128' height='12' rx='3' style='fill:%s;fill-opacity:0.35;stroke:%s;stroke-width:1.6'/>" % (LINE, INK)
    # thermometer through the lid
    svg += "<rect x='166' y='24' width='8' height='170' rx='4' style='fill:none;stroke:%s;stroke-width:1.4'/>" % INK
    svg += "<rect x='168' y='110' width='4' height='82' style='fill:%s'/>" % ACCENT
    # labels
    svg += solid(174, 36, 262, 36, LINE, 1.2) + text(268, 40, "thermometer", 12, INK2, anchor="start")
    svg += solid(234, 78, 262, 66, LINE, 1.2) + text(268, 70, "lid", 12, INK2, anchor="start")
    svg += solid(244, 130, 262, 124, LINE, 1.2) + text(268, 128, "insulating material", 12, INK2, anchor="start")
    svg += solid(214, 170, 262, 166, LINE, 1.2) + text(268, 170, "hot water", 12, INK2, anchor="start")
    svg += solid(224, 208, 262, 204, LINE, 1.2) + text(268, 208, "metal can", 12, INK2, anchor="start")
    # stopwatch
    svg += "<circle cx='46' cy='150' r='24' style='fill:none;stroke:%s;stroke-width:1.8'/>" % INK
    svg += "<rect x='42' y='118' width='8' height='8' style='fill:none;stroke:%s;stroke-width:1.6'/>" % INK
    svg += solid(46, 150, 46, 134, INK, 1.6) + solid(46, 150, 58, 156, INK, 1.6)
    svg += text(46, 194, "stopwatch", 12, INK2)
    return svg


RP_FIGURE = diagram(rp2_svg(), 420, 240, "Required practical 2: the time for the water to cool by a fixed amount is measured for each insulating material.")

RP_VARIABLES = (
    "<table class='tbl'><tr><th></th><th>Investigation 1: which material?</th><th>Investigation 2: how thick?</th></tr>"
    "<tr><td><b>Independent variable</b> (what you change)</td><td>The <b>type of material</b></td><td>The <b>thickness</b> of one material, or the <b>number of layers</b></td></tr>"
    "<tr><td><b>Dependent variable</b> (what you measure)</td><td colspan='2'>The <b>time</b> taken for the temperature of the water to decrease by a fixed amount</td></tr>"
    "<tr><td><b>Control variables</b> (what you keep the same)</td><td>Thickness of the material; volume of water; starting temperature; the temperature decrease; the same can and lid</td><td>Type of material; volume of water; starting temperature; the temperature decrease; the same can and lid</td></tr></table>"
)

RP_MATERIALS = (
    "<table class='tbl'><tr><th>Material round the can</th><th>Time for the temperature to decrease by 15 °C in seconds</th></tr>"
    "<tr><td>None</td><td>250</td></tr><tr><td>Newspaper</td><td>380</td></tr>"
    "<tr><td>Bubble wrap</td><td>520</td></tr><tr><td>Felt</td><td>610</td></tr></table>"
)

RP_LAYERS = (
    "<table class='tbl'><tr><th>Number of layers of newspaper</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr>"
    "<tr><td>Time for the temperature to decrease by 20 °C in seconds</td><td>210</td><td>340</td><td>450</td><td>540</td><td>610</td></tr></table>"
)

RP_PLATES = (
    "<table class='tbl'><tr><th>Material of the plate</th><th>Mass of ice melted in 2 minutes in grams</th></tr>"
    "<tr><td>Aluminium</td><td>4.6</td></tr><tr><td>Glass</td><td>1.2</td></tr>"
    "<tr><td>Plastic</td><td>0.6</td></tr><tr><td>Steel</td><td>3.1</td></tr></table>"
)

rp_m = 12600 / (4200 * 15.0)
assert close(rp_m, 0.20)

s = section(
    RP, "tricky", "Required practical 2: testing thermal insulators", "4.1.2.1 · RP 2",
    tags=["P"],
    equations=[r"\Delta E = m c \Delta\theta"],
    blurb="You wrap insulation round a can of hot water and time how long the water takes to cool. AQA gives you the method and asks about it: which variable is which, how good the thermometer is, where the errors come from, and what the times tell you about thermal conductivity.",
    checklist=[
        "Describe the method: time how long hot water takes to cool by a fixed amount with each insulator",
        "Identify the independent, dependent and control variables for the material test and for the thickness test",
        "State the resolution of a thermometer and give a reason why a reading may be wrong",
        "Suggest a source of random error in a thermal experiment",
        "Use the results to compare thermal conductivity, in terms of the rate of energy transfer",
    ],
    parts=[
        explain(
            "The method, and the two investigations",
            RP_FIGURE +
            "<ol><li>Wrap the insulating material round the can.</li>"
            "<li>Put a fixed volume of very hot water in the can and put the lid on.</li>"
            "<li>Measure the <b>time taken</b> for the temperature of the water to decrease by a <b>fixed amount</b> (for example from 80 °C to 65 °C).</li>"
            "<li>Repeat with the next material, or the next thickness.</li></ol>"
            "<p>The practical has two parts, and they differ in one variable only.</p>" + RP_VARIABLES +
            "<p>Read the method to see which investigation it is. In an AQA question the method said \"the same thickness of different insulating materials\". The mark scheme gave the independent variable as the type of insulation or material and did <b>not accept</b> \"thickness of material\", because thickness was being kept the same. The dependent variable was \"time\".</p>"
            "<p>Some methods do it the other way round: they fix the <b>time</b> and measure the <b>temperature decrease</b>. Then the temperature decrease is the dependent variable, and a smaller decrease means a better insulator.</p><p>Why these choices are in the method: the lid means energy leaves mainly through the insulation being tested. The same temperature decrease from the same starting temperature means the same amount of energy leaves the water each time (the volume of water is the same), so only the time differs.</p>",
        ),
        explain(
            "What the times mean",
            "<p>The same amount of energy leaves the water in every test. So:</p><ul>"
            "<li>a <b>shorter time</b> means a <b>higher rate of energy transfer</b> through the material, which means a <b>higher thermal conductivity</b>: a worse insulator;</li>"
            "<li>a <b>longer time</b> means a lower rate of energy transfer and a lower thermal conductivity: a better insulator.</li></ul>"
            "<p>An AQA mark scheme for comparing two materials from their times gave one mark for \"(same) temperature decrease in a shorter time means a higher thermal conductivity\" (it allowed the converse) and one for \"the rate of energy transfer is higher\". Link the time to the conductivity through the <b>rate</b> of energy transfer.</p>"
            "<p>Other thermal conductivity experiments are read the same way. If blocks of different metals each melt ice for one minute, the metal that melts the <b>greatest mass of ice</b> has the highest thermal conductivity.</p>",
        ),
        explain(
            "The measurement questions",
            "<ul><li><b>Resolution</b> is the smallest change in the quantity that the instrument can show. A digital thermometer that reads 72.4 °C has a resolution of 0.1 °C. A liquid-in-glass thermometer with a mark every 1 °C has a resolution of 1 °C.</li>"
            "<li><b>Misreading a liquid-in-glass thermometer.</b> The reading depends on the angle you view it from (a parallax error), and the level of the liquid may be between two lines, so you have to judge it. An AQA mark scheme accepted these, and ignored \"harder to read\", \"lines are close together\" and \"human error\".</li>"
            "<li><b>Random error</b> makes repeat readings scatter. Name the thing that varies from one test to the next: the starting temperature of the water, how tightly the material is wrapped, the room temperature, how quickly the lid goes on. In an AQA experiment with ice cubes on metal blocks, the mark scheme accepted variation in the initial mass of the ice cube, the surface area of the ice cube touching the metal, melting of the ice while handling, variation in room temperature, and the initial temperature of the metal block.</li>"
            "<li><b>A calculation inside the practical.</b> The energy that leaves the water is $\\Delta E = m c \\Delta\\theta$. The specific heat capacity is given. If the energy is given in kJ, convert it to J first.</li></ul>",
        ),
        worked(
            "Layers of newspaper",
            "<p>A student wraps a can in layers of newspaper and measures the time for the hot water inside to cool by 20 °C.</p>" + RP_LAYERS +
            "<p>Describe what the results show, and explain the pattern. (3 marks)</p>",
            [
                "<b>Describe:</b> the more layers, the longer the time taken for the temperature to decrease by 20 °C (210 s with no layers, 610 s with four).",
                "<b>Describe the shape:</b> each extra layer adds less time than the one before it: 130 s, then 110 s, 90 s and 70 s. The time is not directly proportional to the number of layers.",
                "<b>Explain:</b> more layers make the insulation thicker, so the <b>rate of energy transfer</b> from the water to the surroundings is lower, and the same temperature decrease takes longer.",
            ],
        ),
        practice("Required practical 2", [
            group("aq-en-rp2-q1", "A student wraps the same thickness of different materials round a can of hot water and measures the time for the temperature of the water to decrease by 15 °C." + RP_MATERIALS, [
                choice("aq-en-rp2-q1a", "What is the independent variable in this investigation?",
                       ["The type of material", "The thickness of the material", "The time taken", "The temperature decrease"], 0,
                       "The student changes the type of material. The thickness is kept the same, so it is a control variable; the time is what is measured.", label="a"),
                choice("aq-en-rp2-q1b", "What is the dependent variable in this investigation?",
                       ["The time taken for the temperature to decrease by 15 °C", "The type of material", "The volume of water", "The starting temperature of the water"], 0,
                       "The dependent variable is the one that is measured for each change of the independent variable: here, the time.", label="b"),
                written("aq-en-rp2-q1c", "Give two variables the student should keep the same, other than the thickness of the material. (2)",
                        marks(["Any two: the <b>volume (or mass) of water</b>; the <b>starting temperature</b> of the water; the <b>same can</b> and the <b>lid on</b> each time; the room temperature."]), lines=2, label="c"),
                written("aq-en-rp2-q1d", "Explain how the results can be used to compare the thermal conductivity of newspaper and felt. (2)",
                        marks(["With the newspaper the <b>same temperature decrease</b> took a <b>shorter time</b> (380 s compared with 610 s), so the newspaper has the <b>higher thermal conductivity</b>…",
                               "…because the <b>rate of energy transfer</b> through it is <b>higher</b>."]), lines=3, label="d",
                        hint="Compare the two times, then link time to the rate of energy transfer."),
            ]),
            choice("aq-en-rp2-q2", "A liquid-in-glass thermometer has a mark every 2 °C and no marks between. What is the resolution of the thermometer?",
                   ["2 °C", "1 °C", "0.5 °C", "0.1 °C"], 0,
                   "The resolution is the smallest change the instrument can show: one division, 2 °C."),
            written("aq-en-rp2-q3", "A student can use a digital thermometer or a liquid-in-glass thermometer. Give one reason why the liquid-in-glass thermometer is more likely to be misread. (1)",
                    marks(["The reading depends on the <b>viewing angle</b> (a <b>parallax error</b>) <i>or</i> the level of the liquid may be <b>between two lines</b>, so its position has to be judged.",
                           "An AQA mark scheme ignored \"harder to read\" and \"human error\". Say what goes wrong."]), lines=2),
            numeric("aq-en-rp2-q4", "In one test the temperature of the water decreased from 85.0 °C to 70.0 °C. The energy transferred from the water was 12.6 kJ. (specific heat capacity of water = 4200 J/kg °C) Calculate the mass of water in the can.", sf(rp_m, 4), "kg",
                    r"Convert kJ to J, then $\Delta E = m c \Delta\theta$ rearranged for $m$.",
                    [r"<b>Convert:</b> $\Delta E = 12.6$ kJ $= 12\,600$ J, and $\Delta\theta = 85.0 - 70.0 = 15.0$ °C",
                     r"<b>Substitute:</b> $\Delta E = m c \Delta\theta$, so $12\,600 = m \times 4200 \times 15.0$",
                     r"<b>Rearrange:</b> $m = \dfrac{12\,600}{4200 \times 15.0}$",
                     r"<b>Answer:</b> $m = 0.20$ kg"]),
            group("aq-en-rp2-q5", "A student puts an ice cube on each of four plates. The plates are the same size but are made of different materials. After 2 minutes she measures the mass of ice that has melted on each plate." + RP_PLATES, [
                choice("aq-en-rp2-q5a", "Which material has the highest thermal conductivity?",
                       ["Aluminium", "Steel", "Glass", "Plastic"], 0,
                       "The greatest mass of ice melted on the aluminium plate in the same time, so energy was transferred through the aluminium at the highest rate.", label="a"),
                written("aq-en-rp2-q5b", "Give the reason for your answer to part (a). (1)",
                        marks(["The <b>greatest mass of ice melted</b> on the aluminium plate (4.6 g) in the same time, so energy was transferred through the aluminium at the highest rate.",
                               "In an AQA question like this the reason was given a mark only when the right material had been chosen."]), lines=2, label="b"),
                written("aq-en-rp2-q5c", "Suggest one source of random error in this investigation. (1)",
                        marks(["One of: variation in the <b>initial mass (or volume)</b> of the ice cubes; the <b>surface area of the ice cube touching the plate</b>; ice <b>melting while it is handled</b>; variation in <b>room temperature</b>; the <b>initial temperature of the plate</b>."]), lines=2, label="c"),
            ]),
            choice("aq-en-rp2-q6", "A student investigates how the number of layers of bubble wrap round a can affects the time for hot water to cool by 10 °C. Which of these is a control variable?",
                   ["The volume of water in the can", "The number of layers of bubble wrap", "The time taken for the water to cool by 10 °C", "The rate of energy transfer"], 0,
                   "The number of layers is changed (independent) and the time is measured (dependent). The volume of water must be the same in every test."),
            written("aq-en-rp2-q7", "With one layer of felt round a can, hot water takes 300 s to cool by 10 °C. With three layers it takes 520 s. Explain the difference. (2)",
                    marks(["Three layers make the insulation <b>thicker</b>, so the <b>rate of energy transfer</b> from the water (to the surroundings) is <b>lower</b>…",
                           "…so the <b>same temperature decrease takes a longer time</b>."]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "explain-dissipation"
SECTIONS.append(s)

FACTS += [
    fact("Required practical 2: what is measured for each insulating material?", "The time taken for the temperature of the hot water to decrease by a fixed amount (or, in some methods, the temperature decrease in a fixed time).", RP),
    fact("Required practical 2: different materials are tested. What is the independent variable, and what must be kept the same about the material?", "The type of material is the independent variable; its thickness is kept the same.", RP),
    fact("Hot water in a can cools by 20 °C in a shorter time with material X than with material Y. Which has the higher thermal conductivity?", "X: the same temperature decrease in a shorter time means a higher rate of energy transfer.", RP),
    fact("What is the resolution of a measuring instrument?", "The smallest change in the quantity that the instrument can show.", RP),
    fact("Give a reason why a liquid-in-glass thermometer may be misread.", "The reading depends on the viewing angle (parallax error), or the liquid level is between two lines.", RP),
    fact("How does the thickness of an insulator affect the rate of energy transfer through it?", "The thicker the insulation (the more layers), the lower the rate of energy transfer.", RP),
]
