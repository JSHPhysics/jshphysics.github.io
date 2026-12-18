"""AQA-only sections for aqa-particle-model. Built into data/aqa-particle-model.json by build_aqa.py.

M1 (N)    aq-internal-energy          internal energy and how it changes
M2 (T)    aq-density-measurements     required practical 5: the quality of the measurements
M3 (T)    aq-heating-graphs-compare   comparing parts of a heating graph; a latent-heat
                                      experiment whose value is too high or too low;
                                      a burner's power from E = mL
M4 (T, H P) aq-more-gas                 more gas pumped in at constant volume and temperature

Evidence: tools/aqa_evidence/new_particle.md
"""
from math import cos, radians, sin

from revlib import (
    axis, choice, diagram, ewau, explain, fact, fmt, graph, group, line, mark,
    marks, numeric, practice, section, sf, worked, written,
)
import pm_diagrams as dg
from le_diagrams import ACCENT, INK, INK2, text
from fe_diagrams import arrow

PAGE = "aqa-particle-model"

SECTIONS = []


def tex(value):
    """A number for TeX: thin spaces in thousands, no trailing .0."""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    if isinstance(value, int):
        return "{:,}".format(value).replace(",", r"\,")
    return str(value)


# ---------------------------------------------------------------------
# M1 · Internal energy
# ---------------------------------------------------------------------

IE = "aq-internal-energy"

s = section(
    IE, "nn", "Internal energy: what it is and how to explain a change", "4.3.2.1",
    equations=[r"\text{internal energy} = \text{total kinetic energy} + \text{total potential energy of the particles}"],
    blurb="Internal energy is the total kinetic energy and potential energy of all the particles in a system. Heating increases it. If the temperature rises, the gain is in the kinetic energy of the particles; if the state changes, the gain is in their potential energy. A question that says \"explain how the internal energy changes\" wants the particles named and the right one of those two.",
    checklist=[
        "State what internal energy is: the total kinetic energy and potential energy of all the particles in a system",
        "Explain a change in internal energy when the temperature changes, naming the kinetic energy of the particles",
        "Explain a change in internal energy during a change of state, naming the potential energy of the particles",
        "Compare the internal energy of two samples from their temperature, state and mass",
    ],
    parts=[
        explain(
            "Two stores inside the system",
            "<p>The particles of a substance are moving, so they have <b>kinetic energy</b>. They also attract each other, so energy is stored in the way they are arranged: their <b>potential energy</b>. Add both together for <b>every</b> particle in the system and you have its <b>internal energy</b>.</p>"
            "<table class='tbl'><tr><th>What happens</th><th>Kinetic energy of the particles</th><th>Potential energy of the particles</th><th>Temperature</th><th>Internal energy</th></tr>"
            "<tr><td>Heated, no change of state</td><td><b>increases</b> (they move faster)</td><td>about the same</td><td>rises</td><td><b>increases</b></td></tr>"
            "<tr><td>Melting or boiling</td><td>no change</td><td><b>increases</b> (they are pulled out of their fixed positions, or apart)</td><td>constant</td><td><b>increases</b></td></tr>"
            "<tr><td>Cooled, no change of state</td><td><b>decreases</b> (they move more slowly)</td><td>about the same</td><td>falls</td><td><b>decreases</b></td></tr>"
            "<tr><td>Condensing or freezing</td><td>no change</td><td><b>decreases</b> (they come back together, or settle into fixed positions)</td><td>constant</td><td><b>decreases</b></td></tr></table>"
            "<p>Temperature follows the <b>mean kinetic energy</b> of the particles. So two samples at the same temperature have particles with the same mean kinetic energy, whatever their state. Steam at 100 °C and water at 100 °C differ in the <b>potential energy</b> of their particles: the particles of the gas are much further apart and have more of it.</p>"
            "<p>Internal energy is a <b>total</b>, so it also depends on how many particles there are. A swimming pool at 25 °C has far more internal energy than a cup of tea at 80 °C. The two things heating can do, and the quantities that measure them, are in <a href='#aqa-particle-model/shc-slh-defined'>Heating a system: temperature rise or change of state</a>.</p>",
        ),
        explain(
            "Writing the explanation",
            "<p>A two-mark explanation has two links: what happens to the particles, then what that does to the internal energy.</p>"
            "<ol class='list'><li>Say which energy <b>of the particles</b> changes: \"the mean kinetic energy of the particles increases\" for a temperature rise, \"the potential energy of the particles increases\" for melting or boiling.</li>"
            "<li>Finish on the quantity asked about: \"so the internal energy of the water increases\".</li></ol>"
            "<p>In an AQA question about water being warmed by a few degrees, the mark scheme gave one mark for \"the (mean) kinetic energy of the particles increases\" and allowed \"the (mean) speed of the particles increases\". It said that \"kinetic energy increases\" by itself was insufficient. That phrase does not say what has the kinetic energy. It did not accept an answer about particles vibrating. The particles of a liquid move around; only in a solid do they vibrate about fixed positions. The second mark was for saying that this increases the internal energy of the water. A description of evaporation was ignored.</p>"
            "<p>Doing work on a gas also increases its internal energy. That is Higher tier and Physics only: see <a href='#aqa-particle-model/work-on-gas'>Doing work on a gas</a>.</p>",
            tone="warn",
        ),
        worked(
            "Oil in a pan",
            "Cooking oil in a pan is heated from 20 °C to 150 °C. The oil stays liquid. Explain how the internal energy of the oil changes. (2 marks)",
            [
                "Decide which case this is. The temperature rises and there is no change of state, so the change is in the <b>kinetic</b> energy of the particles.",
                "First mark: the <b>mean kinetic energy of the particles</b> of the oil <b>increases</b> (the particles move faster).",
                "Second mark: so the <b>internal energy</b> of the oil <b>increases</b>.",
            ],
        ),
        practice("Internal energy", [
            written("aq-pm-ie-q1", "A pan of soup is heated on a cooker from 18 °C to 70 °C. Explain how the internal energy of the soup changes. (2)",
                    marks(["The <b>mean kinetic energy of the particles</b> in the soup increases (or: the mean speed of the particles increases).",
                           "So the <b>internal energy</b> of the soup <b>increases</b>."]),
                    lines=2, hint="Which energy of the particles changes when the temperature rises?"),
            choice("aq-pm-ie-q2", "A block of ice at 0 °C melts to water at 0 °C. What happens to the energy of its particles?",
                   ["Kinetic energy increases; potential energy stays the same",
                    "Kinetic energy stays the same; potential energy increases",
                    "Kinetic energy and potential energy both stay the same",
                    "Kinetic energy decreases; potential energy increases"], 1,
                   "The temperature does not change, so the mean kinetic energy of the particles does not change. The energy supplied moves the particles out of their fixed positions, which increases their potential energy, so the internal energy increases."),
            choice("aq-pm-ie-q3", "1 kg of steam at 100 °C is compared with 1 kg of water at 100 °C. Which statement is correct?",
                   ["The particles of the steam have more potential energy",
                    "The particles of the steam have more kinetic energy",
                    "The particles of the steam have less potential energy",
                    "The two have the same internal energy"], 0,
                   "Same temperature, so the same mean kinetic energy. The particles of the gas are much further apart, so they have more potential energy, and the steam has the greater internal energy. This is also why a gas is far less dense than the liquid."),
            written("aq-pm-ie-q4", "Steam at 100 °C touches a cold window and condenses to water at 100 °C. Explain how the internal energy of this water changes as it condenses. (2)",
                    marks(["The <b>potential energy of the particles decreases</b> as they move closer together; their kinetic energy does not change, because the temperature is constant.",
                           "So the <b>internal energy decreases</b> (energy is transferred to the window)."]),
                    lines=2, hint="A change of state at a constant temperature."),
            choice("aq-pm-ie-q5", "Water at 20 °C is heated to 60 °C. Which statement describes its particles at 60 °C?",
                   ["They move around faster, on average",
                    "They vibrate more about fixed positions",
                    "They are larger",
                    "They move around at the same mean speed"], 0,
                   "The particles of a liquid move around; only the particles of a solid vibrate about fixed positions. A higher temperature means a higher mean speed and a higher mean kinetic energy. Particles do not change size."),
            choice("aq-pm-ie-q6", "Which has the greater internal energy: a bath holding 150 kg of water at 40 °C, or a mug holding 0.25 kg of water at 90 °C?",
                   ["The bath", "The mug", "They are equal", "It cannot be decided without the room temperature"], 0,
                   "Internal energy is the total for all the particles. The particles in the mug have a higher mean kinetic energy, but the bath has 600 times as many particles, so its total is far larger."),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "changes-of-state"
SECTIONS.append(s)


# ---------------------------------------------------------------------
# M2 · Required practical 5 through measurement quality
# ---------------------------------------------------------------------

RP = "aq-density-measurements"

zero_a_reading, zero_a_error = 63.9, 0.4
zero_a = round(zero_a_reading - zero_a_error, 1)            # 63.5 g
zero_b_reading, zero_b_error = 7.36, -0.02
zero_b = round(zero_b_reading - zero_b_error, 2)            # 7.38 g
can_reading, can_zero, can_volume = 85.3, 0.3, 34
can_mass = round(can_reading - can_zero, 1)                 # 85.0 g
can_density = sf(can_mass / can_volume, 2)                  # 2.5 g/cm3
worked_reading, worked_zero = 4.71, 0.03
worked_mass = round(worked_reading - worked_zero, 2)        # 4.68 g

s = section(
    RP, "tricky", "Required practical 5: how good are the measurements?", "4.3.1.1 · RP 5",
    equations=[r"\text{corrected reading} = \text{reading} - \text{zero error}", r"\rho = \dfrac{m}{V}"],
    blurb="Questions on the density practical often leave the method alone and ask about the measurements: the resolution of the instrument, a balance that does not read zero, where your eye was, the string holding the object, and what repeat readings are for. Each has a short answer with one or two words that carry the mark.",
    checklist=[
        "Compare two instruments by their resolution and say what that does to the accuracy of a measurement",
        "Correct readings for a zero error after they have been taken",
        "Name the type of error caused by eye position and give the reason",
        "Say what repeat readings are for, and why one reading cannot show that a method is precise",
    ],
    parts=[
        explain(
            "Five things that are asked",
            "<table class='tbl'><tr><th>Asked about</th><th>What to write</th></tr>"
            "<tr><td><b>Resolution</b>: the smallest change an instrument can show</td><td>Name the instrument and compare: \"the ruler has a <b>lower resolution</b> (1 mm) than the micrometer (0.01 mm), so the measurement is <b>less accurate</b>\". For a measuring cylinder that cannot measure a small object: \"the <b>resolution</b> of the measuring cylinder is 1 cm³\", with the value read from its scale.</td></tr>"
            "<tr><td><b>Zero error</b>: the balance shows a reading with nothing on it</td><td>\"<b>Record the reading</b> with nothing on the balance, then <b>subtract</b> it from each measurement.\" If the empty reading is negative, add its size.</td></tr>"
            "<tr><td><b>Eye position</b> when reading a water level</td><td>\"A <b>random error</b>, because the eye would <b>not be in the same position each time</b>.\" Reading with your eye level with the bottom of the meniscus avoids it.</td></tr>"
            "<tr><td><b>String</b> used to lower the object</td><td>\"<b>Thin</b> string <b>displaces less water</b>, so it affects the volume measurement less.\"</td></tr>"
            "<tr><td><b>Precision and repeats</b></td><td>Precise readings are <b>close together</b>, so you need <b>repeat readings</b> to show it. Repeats also let you <b>calculate a mean</b>, <b>reduce the effect of random errors</b> and <b>spot anomalies</b>.</td></tr></table>"
            "<p>The method itself is in <a href='#aqa-particle-model/density-practical'>the density required practical</a>, and the words accuracy, precision, resolution, random error and systematic error are defined on the Skills page under <a href='#aqa-skills/keywords-ws'>Key words: the definitions that score</a>.</p>",
        ),
        explain(
            "What AQA's mark schemes said",
            "<ul><li><b>Resolution.</b> When students compared a metre rule with a micrometer, an AQA mark scheme gave one mark for \"metre rule has a lower resolution\" and one for \"so is less accurate\". It said that \"fewer decimal places\" was insufficient. For a measuring cylinder that could not measure a very small volume, a scheme wanted the resolution stated as a value, or that the cylinder could not measure to 2 decimal places, and ignored \"the resolution is too low\".</li>"
            "<li><b>Zero error.</b> When the readings had already been taken, an AQA mark scheme gave the mark for subtracting the zero reading from the measured value and ignored \"zero the balance\". Zeroing the balance is good practice before you start. It cannot correct a reading you have already written down.</li>"
            "<li><b>Eye position.</b> An AQA mark scheme gave one mark for \"random error\", allowed \"a parallax error\", and said \"human error\" was insufficient. The second mark was for the reason: the eye position would not be the same each time. Systematic error was allowed only where the answer made clear that the student always looked from above (or always from below).</li>"
            "<li><b>String.</b> An AQA mark scheme allowed \"thin string would displace less water\" and ignored answers about the string absorbing water.</li>"
            "<li><b>Repeats.</b> Asked for two reasons for taking repeat readings, an AQA mark scheme listed \"calculate a mean\", \"reduces the effect of random errors\" and \"identify / remove anomalies\". It said \"reduces human error\" was insufficient.</li></ul>",
            tone="warn",
        ),
        worked(
            "A steel nut",
            "A student finds the density of a small steel nut. With nothing on it the balance reads " + fmt(worked_zero) + " g. With the nut on it the balance reads " + fmt(worked_reading) + " g. The student lowers the nut into a measuring cylinder with a scale marked every 1 cm³. The true volume of the nut is 0.6 cm³. (a) Determine the correct mass of the nut. (b) Give one reason why the measuring cylinder cannot give an accurate value for the volume of the nut. (2 marks)",
            [
                "(a) The balance has a zero error of " + fmt(worked_zero) + " g, so every reading is " + fmt(worked_zero) + " g too large. Subtract it: $" + fmt(worked_reading) + " - " + fmt(worked_zero) + " = " + fmt(worked_mass) + "$ g.",
                "(b) Look at the scale: the <b>resolution</b> of the measuring cylinder is 1 cm³. A volume of 0.6 cm³ is smaller than one division, so the cylinder cannot measure it accurately.",
                "A way round it, if the question asks for an improvement: lower in ten identical nuts together and divide the rise in volume by ten, or use a measuring cylinder with a higher resolution.",
            ],
        ),
        practice("Measurement quality", [
            group("aq-pm-rp5-q1", "A student measures the mass of a pebble. Before the pebble is put on, the balance reads " + fmt(zero_a_error) + " g. With the pebble on, it reads " + fmt(zero_a_reading) + " g.", [
                choice("aq-pm-rp5-q1a", "What type of error does this balance have?",
                       ["Zero error", "Random error", "Parallax error", "Anomalous result"], 0,
                       "The balance does not read zero with nothing on it. A zero error is a systematic error: every reading is wrong by the same amount in the same direction.", label="a"),
                numeric("aq-pm-rp5-q1b", "Determine the correct mass of the pebble.", zero_a, "g",
                        "Every reading is too large by the zero error.",
                        ["The zero error is " + fmt(zero_a_error) + " g.", "<b>Working:</b> $" + fmt(zero_a_reading) + " - " + fmt(zero_a_error) + "$", "<b>Answer:</b> $= " + fmt(zero_a) + "$", "<b>Units:</b> g"], label="b"),
            ]),
            numeric("aq-pm-rp5-q2", "With nothing on it, a balance reads −0.02 g. With a ring on it, the balance reads " + fmt(zero_b_reading) + " g. Determine the correct mass of the ring.", zero_b, "g",
                    "Every reading is 0.02 g too small.",
                    ["The balance reads 0.02 g too low, so add 0.02 g.", "<b>Working:</b> $" + fmt(zero_b_reading) + " + 0.02$", "<b>Answer:</b> $= " + fmt(zero_b) + "$", "<b>Units:</b> g"]),
            written("aq-pm-rp5-q3", "A student measures the width of a metal cube with a ruler marked in millimetres. A second student uses vernier callipers with a resolution of 0.1 mm. Explain how using the callipers affects the accuracy of the measurement of width. (2)",
                    marks(["The callipers have a <b>higher resolution</b> than the ruler (0.1 mm against 1 mm).",
                           "So the measurement of the width is <b>more accurate</b>."]),
                    lines=2, hint="Name the property of the instrument, then say what it does to the accuracy."),
            group("aq-pm-rp5-q4", "A student reads the level of the water in a measuring cylinder several times. Sometimes her eye is above the level of the water and sometimes below it.", [
                choice("aq-pm-rp5-q4a", "Which type of error does this cause?",
                       ["Random error", "Systematic error", "Zero error"], 0,
                       "Her eye is in a different place each time, so some readings are too high and some too low by different amounts. That is a random error (it is also called a parallax error).", label="a"),
                written("aq-pm-rp5-q4b", "Give the reason for your answer to part (a). (1)",
                        marks(["Her <b>eye position is not the same each time</b> (relative to the water level), so the readings are spread unpredictably above and below the true value."]),
                        lines=1, label="b"),
            ]),
            written("aq-pm-rp5-q5", "A student ties thick cord round a stone and lowers the stone into a measuring cylinder of water to find its volume. Suggest one reason why thin thread would be better than thick cord. (1)",
                    marks(["Thin thread <b>displaces less water</b> than thick cord, so it <b>affects the volume measurement less</b>."]),
                    lines=1, hint="The cord goes under the water too."),
            group("aq-pm-rp5-q6", "A student uses a displacement can to measure the volume of each of four keys. He measures each volume once.", [
                written("aq-pm-rp5-q6a", "Give the reason why his measurements cannot show that the method gives precise readings. (1)",
                        marks(["Precise readings are <b>close together</b>, so <b>repeat readings</b> of each volume are needed to show it."]),
                        lines=1, label="a"),
                written("aq-pm-rp5-q6b", "Give two reasons why taking repeat readings could give more accurate data. (2)",
                        marks(["Any two of:", "a <b>mean</b> can be calculated;", "the effect of <b>random errors</b> is reduced;", "<b>anomalies</b> can be identified and left out."]),
                        lines=2, label="b"),
            ]),
            written("aq-pm-rp5-q7", "A measuring cylinder has a scale marked every 2 cm³. Give one reason why it cannot give an accurate value for the volume of an earring of volume 0.35 cm³. (1)",
                    marks(["The <b>resolution</b> of the measuring cylinder is 2 cm³, which is larger than the volume of the earring (or: it cannot measure to 0.01 cm³)."]),
                    lines=1, hint="State the resolution as a value."),
            numeric("aq-pm-rp5-q8", "A student puts a glass stopper on a balance that reads " + fmt(can_zero) + " g when empty. The reading is " + fmt(can_reading) + " g. She lowers the stopper into a full displacement can and collects " + str(can_volume) + " cm³ of water. Calculate the density of the glass in g/cm³.", can_density, "g/cm³",
                    "Correct the mass for the zero error first.",
                    ["Correct mass: $" + fmt(can_reading) + " - " + fmt(can_zero) + " = " + fmt(can_mass) + "$ g. The volume of the stopper is the volume of water collected, " + str(can_volume) + " cm³."]
                    + ewau(r"\rho = \dfrac{m}{V}", r"\rho = \dfrac{" + fmt(can_mass) + "}{" + str(can_volume) + "}", fmt(can_density), "g/cm³")),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "density-plan"
SECTIONS.append(s)


# ---------------------------------------------------------------------
# M3 · Heating graphs compared; latent-heat experiments; a burner's power
# ---------------------------------------------------------------------

HG = "aq-heating-graphs-compare"

# Worked graph: substance Y (time in min, temperature in °C)
Y_POINTS = [[0, 20], [2, 80], [4, 80], [10, 140], [18, 140]]
y_grad_solid = (80 - 20) / (2 - 0)        # 30 °C per min
y_grad_liquid = (140 - 80) / (10 - 4)      # 10 °C per min
y_melt = 4 - 2                            # 2 min
y_boil = 18 - 10                           # 8 min
graph_y = graph(
    axis("time in min", 18, 2), axis("temperature in °C", 160, 20),
    [line(Y_POINTS)],
    "Heating graph for substance Y with a heater of constant power: temperature rises from 20 to 80 degrees in the first 2 minutes, stays at 80 degrees from 2 to 4 minutes, rises to 140 degrees at 10 minutes, then stays at 140 degrees until 18 minutes.",
    marks_list=[mark(3, 80, "melting", dy=-10), mark(14, 140, "boiling", dy=-10)],
)

# Practice graph: substance Z
Z_POINTS = [[0, 20], [2, 60], [6, 60], [14, 140], [26, 140]]
z_grad_solid = (60 - 20) / (2 - 0)        # 20 °C per min
z_grad_liquid = (140 - 60) / (14 - 6)     # 10 °C per min
z_melt = 6 - 2                            # 3 min
z_boil = 26 - 14                          # 12 min
z_c_solid = 900
z_c_liquid = sf(z_c_solid * z_grad_solid / z_grad_liquid, 2)     # 1800 J/kg °C
z_ratio = sf(z_boil / z_melt, 2)                                  # 3
graph_z = graph(
    axis("time in min", 26, 2), axis("temperature in °C", 160, 20),
    [line(Z_POINTS)],
    "Heating graph for substance Z with a heater of constant power: temperature rises from 20 to 60 degrees in the first 2 minutes, stays at 60 degrees from 2 to 6 minutes, rises to 140 degrees at 14 minutes, then stays at 140 degrees until 26 minutes.",
)

# Latent heat from a change in mass, energy in kJ
lh_before, lh_after, lh_energy_kj = 0.264, 0.249, 34.5
lh_dm = round(lh_before - lh_after, 3)                      # 0.015 kg
lh_energy = round(lh_energy_kj * 1000)                      # 34 500 J
lh_L = sf(lh_energy / lh_dm, 2)                             # 2 300 000 J/kg

# Burner power: worked and practice
L_VAP = 2260000
bw_m, bw_min = 0.045, 4.0
bw_t = round(bw_min * 60)                                   # 240 s
bw_E = round(bw_m * L_VAP)                                  # 101 700 J
bw_P_raw = bw_E / bw_t                                      # 423.75 W
bw_P = sf(bw_P_raw, 2)                                      # 420 W
bp_m, bp_min = 0.024, 3.0
bp_t = round(bp_min * 60)                                   # 180 s
bp_E = round(bp_m * L_VAP)                                  # 54 240 J
bp_P_raw = bp_E / bp_t                                      # 301.3 W
bp_P = sf(bp_P_raw, 2)                                      # 300 W

# Mass melted, latent heat in kJ/kg
sol_E, sol_L_kj = 17.1, 57
sol_L = sol_L_kj * 1000                                     # 57 000 J/kg
sol_m = sf(sol_E / sol_L, 2)                                # 0.0003 kg

s = section(
    HG, "tricky", "Heating graphs and latent-heat experiments: comparing sections, and a value that is too high or too low", "4.3.2.2, 4.3.2.3",
    equations=[r"\Delta E = m c \Delta\theta", r"E = m L", r"P = \dfrac{E}{t}"],
    blurb="With a heater of constant power, time on a heating graph stands for energy. A steeper slope means less energy for each degree; a longer flat part means more energy to change the state. The same reasoning runs a latent-heat experiment, where you may be asked whether the value of $L$ comes out too high or too low, and it lets you estimate the power of a burner from the mass of water it boils away.",
    checklist=[
        "Compare two specific heat capacities from the gradients of a heating graph, and two specific latent heats from the lengths of its flat parts",
        "Describe how a heating graph changes when more energy is transferred to the surroundings",
        "Calculate a specific latent heat from a change in mass and an energy, converting kJ to J",
        "Explain, in two linked steps, why an experimental value of $L$ is too high or too low",
        "Explain how to estimate the power of a burner using $E = m L$ and $P = E \\div t$",
    ],
    parts=[
        explain(
            "Reading the graph as energy",
            "<p>The heater has a constant power, so it transfers the same energy every second ($E = P t$). Twice the time means twice the energy. For one sample (the same mass all the way through), that turns the graph into two comparisons.</p>"
            "<table class='tbl'><tr><th>Compare</th><th>What you see</th><th>What it means</th></tr>"
            "<tr><td>Two <b>sloping</b> parts</td><td>one has a <b>steeper gradient</b>: the temperature rises faster</td><td><b>less energy</b> is needed to raise the temperature by each degree, so that state has the <b>smaller specific heat capacity</b></td></tr>"
            "<tr><td>Two <b>flat</b> parts</td><td>one is <b>shorter</b>: the change of state takes less time</td><td><b>less energy</b> is needed to change the state, so that change has the <b>smaller specific latent heat</b></td></tr></table>"
            "<p>Each answer has two steps: what the graph shows, then what that says about energy. An AQA mark scheme for a graph of this kind gave one mark for the observation (\"the gradient for ice is steeper than the gradient for water\", or the temperature of the ice increased faster) and one for the meaning (\"less energy is needed to increase the temperature by a fixed amount\"). For the flat parts it gave one mark for \"water took more time to vaporise than the ice took to melt\" and one for less energy being needed to change the state from solid to liquid.</p>"
            "<p><b>If more energy is transferred to the surroundings</b>, less of the heater's energy reaches the substance each second. The sloping parts are <b>less steep</b> (the temperature takes more time to rise), the flat parts are <b>longer</b> (each change of state takes more time), and the sloping parts are <b>no longer straight</b>, because a hotter substance transfers energy to the surroundings faster. An AQA mark scheme asked for any two of these.</p>"
            "<p>What a flat part is, and how to get $L$ from its length, is in <a href='#aqa-particle-model/heating-cooling-graphs'>Heating and cooling graphs</a>.</p>",
        ),
        worked(
            "Substance Y",
            "The graph shows the temperature of a sample of substance Y, heated from solid by a heater of constant power. All of Y has become a gas after 18 minutes. (a) Explain how the graph shows that solid Y has a smaller specific heat capacity than liquid Y. (2 marks) (b) Explain how the graph shows that the specific latent heat of fusion of Y is less than its specific latent heat of vaporisation. (2 marks)",
            [
                "(a) What the graph shows: the gradient for the solid (" + fmt(y_grad_solid) + " °C per minute) is <b>steeper</b> than the gradient for the liquid (" + fmt(y_grad_liquid) + " °C per minute).",
                "(a) What it means: <b>less energy is needed to raise the temperature</b> of the solid by each degree, so the solid has the smaller specific heat capacity.",
                "(b) What the graph shows: Y took <b>more time to boil</b> (" + str(y_boil) + " minutes) than to melt (" + str(y_melt) + " minutes).",
                "(b) What it means: <b>less energy is needed to change the state</b> from solid to liquid than from liquid to gas, so the specific latent heat of fusion is the smaller one.",
            ],
            graph=graph_y,
        ),
        explain(
            "A latent-heat experiment: too high or too low?",
            "<p>To measure the specific latent heat of vaporisation of water, stand a beaker of water on a balance, boil the water with an electric heater for a measured time, and record the mass before and after. The mass of water that changed state is the <b>change in mass</b>, the energy $E$ comes from a joulemeter (or from the power of the heater and the time, $E = P t$), and $L = E \\div m$. Calculations of this kind may give the energy in kJ: convert it to J first.</p>"
            "<p>An \"explain how this affected the value\" question is answered in two linked steps. Say which <b>measured quantity</b> is wrong and in which direction, then follow it through $L = E \\div m$.</p>"
            "<table class='tbl'><tr><th>What went wrong</th><th>Step 1: the measurement</th><th>Step 2: the value of $L$</th></tr>"
            "<tr><td>Some energy was transferred to the surroundings</td><td><b>less energy</b> was transferred to the water than the value used for $E$</td><td>$E$ in the calculation is too large, so $L$ is <b>too high</b></td></tr>"
            "<tr><td>Some water evaporated before it reached 100 °C, or splashed out of the beaker</td><td>the <b>measured change in mass is too high</b> for the energy supplied (a smaller mass actually changed state at the boiling point)</td><td>$m$ in the calculation is too large, so $L$ is <b>too low</b></td></tr></table>"
            "<p>In an AQA question on this experiment, each explanation had two marks and the mark scheme made the second mark (too high, or too low) conditional on the first. A direction without the reason scored nothing.</p>"
            "<p>A related question asks about <b>time</b>. If some energy goes to the surroundings while something is melting, the time taken to melt <b>increases</b>, because <b>more energy has to be transferred in total</b>. An AQA mark scheme gave the second mark only when the first was right.</p>"
            "<p>A <b>hazard</b> is the thing that could cause harm. Here it is the boiling water (or the hot heater). A burn is the injury and heatproof gloves are a precaution; neither is a hazard.</p>",
        ),
        worked(
            "The power of a camping stove",
            "A student boils water on a camping stove. While the water is boiling, " + fmt(bw_m) + " kg of water turns to steam in " + fmt(bw_min) + " minutes. Specific latent heat of vaporisation of water = 2 260 000 J/kg. Estimate the power output of the stove. (4 marks)",
            [
                "The water is already boiling, so all the energy it receives changes its state. Energy given to the water: $E = m L$, where $m$ is the mass of water turned to steam and $L$ is the specific latent heat of vaporisation.",
                "$E = " + fmt(bw_m) + r" \times " + tex(L_VAP) + " = " + tex(bw_E) + "$ J.",
                "Convert the time to seconds: $t = " + fmt(bw_min) + r" \times 60 = " + str(bw_t) + "$ s.",
                r"Power is energy transferred ÷ time: $P = \dfrac{E}{t} = \dfrac{" + tex(bw_E) + "}{" + str(bw_t) + "} = " + fmt(round(bw_P_raw, 2)) + "$ W, which is about $" + str(bw_P) + "$ W.",
                "It is an estimate because some of the stove's energy goes to the surroundings and to the pan. The stove's real power output is higher than this.",
            ],
        ),
        practice("Graphs, experiments and estimates", [
            group("aq-pm-hg-q1", "The graph shows the temperature of a sample of substance Z, heated from solid by a heater of constant power. All of Z has become a gas after 26 minutes.", [
                written("aq-pm-hg-q1a", "Explain how the graph shows that the specific heat capacity of solid Z is less than the specific heat capacity of liquid Z. (2)",
                        marks(["The <b>gradient for the solid is steeper</b> than the gradient for the liquid (or: the temperature of the solid increased faster).",
                               "So <b>less energy is needed to increase the temperature</b> of the solid by a fixed amount."]),
                        lines=2, label="a"),
                written("aq-pm-hg-q1b", "Explain how the graph shows that the specific latent heat of fusion of Z is less than its specific latent heat of vaporisation. (2)",
                        marks(["Z took <b>more time to boil</b> (" + str(z_boil) + " min) than to melt (" + str(z_melt) + " min).",
                               "So <b>less energy is needed to change the state</b> from solid to liquid than from liquid to gas."]),
                        lines=2, label="b"),
                numeric("aq-pm-hg-q1c", "The specific heat capacity of solid Z is " + str(z_c_solid) + " J/kg °C. Use the gradients of the graph to determine the specific heat capacity of liquid Z.", z_c_liquid, "J/kg °C",
                        "The heater gives the same energy each minute. Compare how many degrees each state rises in a minute.",
                        ["Gradient for the solid: $(60 - 20) \\div 2 = " + fmt(z_grad_solid) + "$ °C per minute.",
                         "Gradient for the liquid: $(140 - 60) \\div 8 = " + fmt(z_grad_liquid) + "$ °C per minute.",
                         "The liquid's temperature rises at half the rate for the same energy each minute, so it needs twice the energy for each degree.",
                         "<b>Working:</b> $" + str(z_c_solid) + r" \times \dfrac{" + fmt(z_grad_solid) + "}{" + fmt(z_grad_liquid) + "}$",
                         "<b>Answer:</b> $= " + tex(z_c_liquid) + "$",
                         "<b>Units:</b> J/kg °C"], label="c"),
                numeric("aq-pm-hg-q1d", "How many times larger is the specific latent heat of vaporisation of Z than its specific latent heat of fusion?", z_ratio, "",
                        "Compare the lengths of the two flat parts.",
                        ["Boiling takes $26 - 14 = " + str(z_boil) + "$ min; melting takes $6 - 2 = " + str(z_melt) + "$ min.",
                         "Constant power and the same mass, so the energies (and the specific latent heats) are in the same ratio as the times.",
                         "<b>Working:</b> $" + str(z_boil) + r" \div " + str(z_melt) + "$",
                         "<b>Answer:</b> $= " + fmt(z_ratio) + "$ times"], label="d"),
                written("aq-pm-hg-q1e", "The experiment is repeated with the same heater, but more thermal energy is transferred to the surroundings. Describe two ways the graph would be different. (2)",
                        marks(["Any two of:", "the sloping parts would be <b>less steep</b> (Z takes more time to increase in temperature);", "the flat parts would be <b>longer</b> (Z takes more time to change state);", "the sloping parts would <b>not be straight lines</b>."]),
                        lines=2, label="e"),
            ], graph=graph_z),
            numeric("aq-pm-hg-q2", "A beaker of boiling water stands on a balance. The mass of the beaker and water falls from " + fmt(lh_before) + " kg to " + fmt(lh_after) + " kg while a heater transfers " + fmt(lh_energy_kj) + " kJ to the water. Calculate the specific latent heat of vaporisation of water given by these results.", lh_L, "J/kg",
                    "Two things to do before substituting: the change in mass, and kJ to J.",
                    ["Change in mass: $" + fmt(lh_before) + " - " + fmt(lh_after) + " = " + fmt(lh_dm) + "$ kg.",
                     "Energy: $" + fmt(lh_energy_kj) + "$ kJ $= " + tex(lh_energy) + "$ J."]
                    + ewau(r"E = m L", tex(lh_energy) + " = " + fmt(lh_dm) + r" \times L \quad\Rightarrow\quad L = \dfrac{" + tex(lh_energy) + "}{" + fmt(lh_dm) + "}", tex(lh_L), "J/kg")),
            written("aq-pm-hg-q3", "In the experiment in the question above, some thermal energy was transferred from the heater to the surroundings. Explain how this affected the value of the specific latent heat of vaporisation. (2)",
                    marks(["<b>Less energy</b> was transferred to the water than the " + fmt(lh_energy_kj) + " kJ used in the calculation.",
                           "So the value of $L$ is <b>too high</b>."]),
                    lines=2, hint="Which number in the calculation is wrong, and which way?"),
            written("aq-pm-hg-q4", "In the same experiment, some of the boiling water splashed out of the beaker. Explain how this affected the value of the specific latent heat of vaporisation. (2)",
                    marks(["The <b>measured change in mass is too high</b> for the energy supplied: less water than this actually turned to steam.",
                           "So the value of $L$ is <b>too low</b>."]),
                    lines=2, hint="Which number in the calculation is wrong, and which way?"),
            choice("aq-pm-hg-q5", "A lump of wax at its melting point is melted by a heater of constant power. Some of the heater's energy is transferred to the surroundings. How does this affect the time taken for the wax to melt?",
                   ["The time increases", "The time decreases", "The time stays the same"], 0,
                   "The wax still needs the same energy to melt ($E = m L$). With some energy going to the surroundings, more energy has to be transferred in total, and at constant power that takes more time."),
            numeric("aq-pm-hg-q6", "A spirit burner keeps a can of water boiling. In " + fmt(bp_min) + " minutes, " + fmt(bp_m) + " kg of water turns to steam. Specific latent heat of vaporisation of water = 2 260 000 J/kg. Estimate the power output of the burner. Give your answer to 2 significant figures.", bp_P, "W",
                    "Energy from the mass and the latent heat; time in seconds.",
                    ["Energy given to the water: $E = m L = " + fmt(bp_m) + r" \times " + tex(L_VAP) + " = " + tex(bp_E) + "$ J.",
                     "Time: $" + fmt(bp_min) + r" \times 60 = " + str(bp_t) + "$ s."]
                    + ewau(r"P = \dfrac{E}{t}", r"P = \dfrac{" + tex(bp_E) + "}{" + str(bp_t) + "} = " + fmt(round(bp_P_raw, 1)), str(bp_P) + r"\text{ (2 significant figures)}", "W")),
            written("aq-pm-hg-q7", "A student measures the mass of boiling water that a gas ring turns to steam in ten minutes. Explain how the student could use this to estimate the power output of the gas ring in watts. (4)",
                    marks(["Find the energy given to the water with $E = m L$, where $m$ is the <b>mass of water turned to steam</b> and $L$ is the <b>specific latent heat of vaporisation</b> of water.",
                           "Power output = <b>energy transferred ÷ time</b> ($P = E \\div t$).",
                           "So power = mass turned to steam × specific latent heat ÷ time ($P = m L \\div t$).",
                           "The time must be <b>in seconds</b>: 600 s."]),
                    lines=4, hint="Two equations from the sheet, joined by the energy. Say what each letter stands for."),
            numeric("aq-pm-hg-q8", "A piece of solder at its melting point needs " + fmt(sol_E) + " J to melt completely. Specific latent heat of fusion of solder = " + str(sol_L_kj) + " kJ/kg. Calculate the mass of the solder in kg.", sol_m, "kg",
                    "Convert kJ/kg to J/kg first.",
                    ["$L = " + str(sol_L_kj) + "$ kJ/kg $= " + tex(sol_L) + "$ J/kg."]
                    + ewau(r"E = m L", fmt(sol_E) + r" = m \times " + tex(sol_L) + r" \quad\Rightarrow\quad m = \dfrac{" + fmt(sol_E) + "}{" + tex(sol_L) + "}", fmt(sol_m), "kg")),
            choice("aq-pm-hg-q9", "A student melts wax in a boiling tube that stands in a beaker of very hot water. She writes a risk assessment. Which of these is a hazard in her experiment?",
                   ["The hot water", "A scalded hand", "Holding the tube with tongs", "Wearing eye protection"], 0,
                   "A hazard is the thing that could cause harm. A scalded hand is the injury it could cause; tongs and eye protection are precautions."),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "heating-cooling-graphs"
SECTIONS.append(s)


# ---------------------------------------------------------------------
# M4 · More gas at constant volume and temperature (Higher, Physics only)
# ---------------------------------------------------------------------

GAS = "aq-more-gas"


def more_gas_svg():
    few = [(-60, 40, 200), (20, 30, 40), (70, 80, 150), (-40, 120, 80), (30, 140, 320), (-10, 85, 260)]
    extra = [(-75, 85, 20), (60, 35, 110), (75, 135, 230), (-15, 45, 300), (-70, 145, 340), (10, 115, 170)]
    svg = ""
    for cx, title, points, note in (
        (170, "before", few, "fewer particles: fewer collisions with the walls each second"),
        (500, "after pumping in more gas", few + extra, "more particles, same speed: more collisions each second"),
    ):
        svg += text(cx, 22, title, 12, INK)
        svg += "<rect x='%d' y='40' width='220' height='170' rx='4' style='fill:none;stroke:%s;stroke-width:2'/>" % (cx - 110, INK)
        for dx, dy, angle in points:
            x = cx + dx
            y = 40 + dy
            svg += dg.particle(x, y, 7)
            svg += dg.motion_arrow(x + 7 * cos(radians(angle)), y + 7 * sin(radians(angle)), angle, 18)
        svg += text(cx, 236, note, 11, INK2)
    svg += arrow(282, 125, 300, 125, ACCENT, 2.0)
    svg += arrow(612, 125, 648, 125, ACCENT, 2.8)
    svg += text(296, 112, "force", 10, ACCENT)
    svg += text(634, 112, "greater force", 10, ACCENT)
    svg += text(335, 262, "same volume, same temperature: the arrows on the particles are the same length in both", 11, INK2)
    return svg


s = section(
    GAS, "tricky", "Pumping in more gas: more particles in the same volume at the same temperature", "4.3.3.1, 4.3.3.3",
    equations=[r"\text{more particles} \Rightarrow \text{more collisions with the walls each second} \Rightarrow \text{greater pressure}"],
    blurb="There is a third way to raise the pressure of a gas: put more gas in. If the volume and the temperature stay the same, the particles are no faster and each collision is no harder. There are simply more particles, so the walls are hit more often. The explanation is short, and mentioning speed or kinetic energy spoils it.",
    tags=["H", "P"],
    checklist=[
        "Explain why adding gas to a container of fixed volume at constant temperature increases the pressure",
        "Explain why letting gas out reduces the pressure",
        "Tell the three chains apart: more particles, a higher temperature, a smaller volume",
    ],
    parts=[
        explain(
            "The third chain",
            diagram(more_gas_svg(), 670, 275, "A rigid tank before and after more gas is pumped in at the same temperature. The particles move no faster; there are more of them to hit the walls.")
            + "<p>Pump more air into a rigid tank and let it settle at the same temperature:</p>"
            "<ol class='list'><li>there are <b>more particles</b> in the tank;</li>"
            "<li>so there are <b>more collisions with the walls each second</b> (the collisions are more frequent);</li>"
            "<li>so the total force on the walls is greater, on the <b>same area</b>, and the <b>pressure increases</b>.</li></ol>"
            "<p>The temperature has not changed, so the mean kinetic energy and the mean speed of the particles have not changed, and the force in each collision is the same as before. Let some gas out and the chain runs backwards: fewer particles, fewer collisions with the walls each second, a lower pressure.</p>"
            "<p>In an AQA question about pumping more air into a tyre at constant volume and temperature (2 marks), the mark scheme gave one mark for \"more (air) particles (in the tyre)\" and one for a \"greater number of collisions with tyre (walls) per second\", allowing \"more frequent\" collisions or a greater rate of collisions. The second mark was not credited if the answer linked it to a higher temperature or to a greater speed or kinetic energy of the particles. \"Greater force per m²\" was ignored. It only restates that the pressure is greater.</p>",
        ),
        explain(
            "Three chains, one changed link each",
            "<table class='tbl'><tr><th>Change</th><th>Held constant</th><th>Number of particles</th><th>Speed of the particles</th><th>Collisions with the walls each second</th><th>Force in each collision</th></tr>"
            "<tr><td><b>More gas pumped in</b></td><td>volume, temperature</td><td><b>more</b></td><td>same</td><td><b>more</b></td><td>same</td></tr>"
            "<tr><td><b>Temperature raised</b></td><td>volume, mass of gas</td><td>same</td><td><b>greater</b></td><td><b>more</b></td><td><b>greater</b></td></tr>"
            "<tr><td><b>Volume reduced</b></td><td>temperature, mass of gas</td><td>same (closer together)</td><td>same</td><td><b>more</b></td><td>same</td></tr></table>"
            "<p>Read the question for what is held constant before you write. If it says the temperature does not change, leave speed and kinetic energy out of the answer. The temperature and volume chains are set out in full in <a href='#aqa-particle-model/explaining-pressure'>Explaining gas pressure</a>.</p>",
            tone="warn",
        ),
        worked(
            "Filling a tank",
            "A compressor pumps more air into a rigid steel tank. The temperature of the air in the tank does not change. Explain why the pressure in the tank increases. (2 marks)",
            [
                "What is held constant? The tank is rigid, so the volume is fixed, and the temperature is constant. So the speed of the particles does not change. Only the number of particles changes.",
                "First mark: there are <b>more air particles</b> in the tank.",
                "Second mark: so there are <b>more collisions with the walls of the tank each second</b>, and the pressure increases.",
            ],
        ),
        practice("More gas, less gas", [
            written("aq-pm-gas-q1", "A diver's steel air cylinder is refilled slowly, so the temperature of the air inside it stays the same. Explain why the pressure in the cylinder increases as more air is pumped in. (2)",
                    marks(["There are <b>more air particles</b> in the cylinder.",
                           "So there are <b>more collisions with the walls of the cylinder each second</b> (collisions with the walls are more frequent)."]),
                    lines=2, hint="The temperature is constant, so nothing about speed."),
            choice("aq-pm-gas-q2", "More gas is pumped into a rigid container and the temperature stays the same. Which quantity increases?",
                   ["The number of collisions with the walls each second",
                    "The mean speed of the particles",
                    "The mean kinetic energy of the particles",
                    "The force in each collision with the walls"], 0,
                   "Constant temperature means the same mean kinetic energy and the same mean speed, so each collision exerts the same force as before. More particles means more collisions with the walls each second."),
            written("aq-pm-gas-q3", "The valve on a rigid gas cylinder is opened a little and gas leaks out slowly. The temperature of the gas in the cylinder does not change. Explain why the pressure in the cylinder decreases. (2)",
                    marks(["There are <b>fewer gas particles</b> in the cylinder.",
                           "So there are <b>fewer collisions with the walls each second</b> (collisions with the walls are less frequent), giving a smaller total force on the same area."]),
                    lines=2),
            choice("aq-pm-gas-q4", "In which of these changes does the force in each collision with the walls increase?",
                   ["A sealed can of gas is heated",
                    "More gas is pumped into a rigid tank at constant temperature",
                    "A gas is squeezed slowly into a smaller volume at constant temperature",
                    "Gas is let out of a rigid tank at constant temperature"], 0,
                   "The force in a collision depends on how fast the particle is moving, and the speed rises only when the temperature rises. In the other three changes the temperature is constant, so only the number of collisions each second changes."),
            choice("aq-pm-gas-q5", "A rigid tank holds gas at a constant temperature. The pressure in the tank rises. Which change explains this?",
                   ["More particles are in the tank", "The particles are moving faster", "The particles are larger", "The particles have more mass"], 0,
                   "Fixed volume and constant temperature leave only the number of particles. Adding gas does not change the mass of each particle."),
            written("aq-pm-gas-q6", "Two identical rigid tanks are at the same temperature. Tank A holds twice the mass of nitrogen that tank B holds. Compare the pressures in the two tanks and explain the difference. (3)",
                    marks(["The pressure in tank A is <b>greater</b>.",
                           "Tank A contains <b>more particles</b>; the particles in both tanks have the same mean speed, because the temperature is the same.",
                           "So in tank A there are <b>more collisions with the walls each second</b>, on the same area of wall."]),
                    lines=3),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "explaining-pressure"
SECTIONS.append(s)


# ---------------------------------------------------------------------
# Flashcards
# ---------------------------------------------------------------------

FACTS = [
    # M1
    fact("What is internal energy?", "The total kinetic energy and potential energy of all the particles in a system.", IE),
    fact("Water is warmed with no change of state. How does its internal energy change, and why?", "It increases, because the mean kinetic energy of its particles increases.", IE),
    fact("Ice melts at 0 °C. Which energy of the particles changes?", "Their potential energy increases. Their kinetic energy does not change, because the temperature is constant.", IE),
    fact("Steam and water, both at 100 °C: what is the same and what differs?", "The mean kinetic energy of the particles is the same. The particles of the steam have more potential energy.", IE),
    fact("Why is \"kinetic energy increases\" not enough in an internal-energy answer?", "It does not say what has the kinetic energy. Write \"the mean kinetic energy of the particles increases\".", IE),
    # M2
    fact("Resolution?", "The smallest change in a quantity that an instrument can show. A higher resolution gives a more accurate measurement.", RP),
    fact("A balance reads 0.3 g with nothing on it. How do you correct readings already taken?", "Subtract 0.3 g from each one.", RP),
    fact("Your eye is not level with the water in a measuring cylinder. What type of error, and why?", "A random error, because your eye is not in the same position each time.", RP),
    fact("Why lower the object on thin string?", "Thin string displaces less water, so it affects the volume measurement less.", RP),
    fact("Why can one reading not show that a method is precise?", "Precise readings are close together, so repeat readings are needed.", RP),
    fact("Three things repeat readings let you do?", "Calculate a mean, reduce the effect of random errors, and identify anomalies.", RP),
    # M3
    fact("Constant power heater: one slope on the heating graph is steeper. What does that show?", "Less energy is needed for each degree of temperature rise, so that state has the smaller specific heat capacity.", HG),
    fact("Constant power heater: one flat part is longer. What does that show?", "More energy is needed for that change of state, so it has the larger specific latent heat.", HG),
    fact("More energy goes to the surroundings. How does the heating graph change?", "The slopes are less steep, the flat parts are longer, and the slopes are no longer straight.", HG),
    fact("Latent-heat experiment: energy is transferred to the surroundings. Is $L$ too high or too low?", "Too high: less energy reached the water than the value used in $L = E \\div m$.", HG),
    fact("Latent-heat experiment: water evaporates before it boils. Is $L$ too high or too low?", "Too low: the measured change in mass is too high for the energy supplied.", HG),
    fact("How do you estimate a burner's power from the mass of water it boils away?", "$E = m L$ for the energy given to the water, then $P = E \\div t$ with the time in seconds.", HG),
    fact("Hazard, injury or precaution: boiling water, a scald, heatproof gloves?", "Boiling water is the hazard, a scald is the injury, gloves are the precaution.", HG),
    # M4
    fact("More gas is pumped into a rigid container at constant temperature. Why does the pressure rise?", "More particles, so more collisions with the walls each second.", GAS),
    fact("More gas at constant temperature: what must the answer leave out?", "Speed and kinetic energy. They do not change when the temperature is constant.", GAS),
    fact("Gas leaks from a rigid cylinder at constant temperature. Why does the pressure fall?", "Fewer particles, so fewer collisions with the walls each second.", GAS),
    fact("Which change makes each collision with the walls harder: more gas, a smaller volume or a higher temperature?", "Only a higher temperature. The other two change how many collisions there are each second.", GAS),
]

TYPES = []
REMOVE = []
