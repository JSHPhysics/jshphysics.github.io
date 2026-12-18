"""AQA-only sections for aqa-electricity. Built into data/aqa-electricity.json by build_aqa.py.

L1  aq-el-rp3               Required practical 3: what changes the resistance of a circuit
L2  aq-el-mains-situations  Mains situations: an earthed person, an open switch, a short circuit
L3  aq-el-fuse-led-diode    The fuse, diode and LED symbols, and the diode in required practical 4
L4  aq-el-sensor-calcs      Sensor circuits with numbers, and answers in the units asked for
L5  aq-el-sphere-field      The field of an isolated charged sphere (Physics only)

Every stored number is computed below, never typed. The evidence for each
section is in aqa_evidence/new_electricity.md.
"""

from math import cos, radians, sin, sqrt

from revlib import (
    axis, choice, curve, data, diagram, explain, fact, fmt, graph, group, line,
    mark, marks, numeric, practice, section, sf, worked, written,
)
from le_diagrams import ACCENT, INK, INK2, dashed, solid, text
from fe_diagrams import arrow
from el_diagrams import (
    W, battery, circle, diode, meter, rect, resistor, switch_open, thermistor,
    variable_resistor, wire, wires, lamp,
)
from se_diagrams import sign

PAGE = "aqa-electricity"


def dp(value, places):
    """A computed number shown to a fixed number of decimal places (3.0, 0.20)."""
    return "{:.{}f}".format(value, places)


# ---------------------------------------------------------------------
# Drawings
# ---------------------------------------------------------------------

def ring(cx, cy, r):
    """The circle AQA draws round a diode, an LED and an LDR."""
    return "<circle cx='%.1f' cy='%.1f' r='%s' style='fill:none;stroke:var(--ink);stroke-width:%s'/>" % (cx, cy, r, W)


def fuse(cx, cy):
    """AQA's fuse: a rectangle with the wire drawn straight through it."""
    return rect(cx - 16, cy - 7, 32, 14) + wire(cx - 24, cy, cx + 24, cy)


def diode_aqa(cx, cy):
    return ring(cx, cy, 15) + diode(cx, cy)


def led_plain(cx, cy):
    svg = diode(cx, cy)
    svg += arrow(cx + 3, cy - 13, cx + 13, cy - 24, INK, 1.4)
    svg += arrow(cx + 11, cy - 11, cx + 21, cy - 22, INK, 1.4)
    return svg


def led_aqa(cx, cy):
    svg = ring(cx, cy, 15) + diode(cx, cy)
    svg += arrow(cx + 8, cy - 15, cx + 19, cy - 27, INK, 1.4)
    svg += arrow(cx + 15, cy - 9, cx + 26, cy - 21, INK, 1.4)
    return svg


def ldr_aqa(cx, cy):
    svg = ring(cx, cy, 20) + resistor(cx, cy)
    svg += arrow(cx - 31, cy - 25, cx - 19, cy - 14, INK, 1.4)
    svg += arrow(cx - 24, cy - 32, cx - 12, cy - 21, INK, 1.4)
    return svg


def symbols_svg():
    items = [
        ("fuse", fuse), ("diode", diode_aqa), ("LED", led_aqa),
        ("LED, also allowed", led_plain), ("LDR", ldr_aqa), ("thermistor", thermistor),
    ]
    svg = ""
    for index, (name, draw) in enumerate(items):
        cx = 70 + (index % 3) * 190
        cy = 50 + (index // 3) * 100
        svg += draw(cx, cy)
        svg += text(cx, cy + 42, name, 11, INK2)
    return svg


def diode_circuit_svg():
    """Required practical 4 for the diode: a protective resistor and a milliammeter."""
    svg = wires([(60, 160), (60, 40), (110, 40)])
    svg += battery(134, 40)
    svg += wire(158, 40, 230, 40)
    svg += variable_resistor(254, 40)
    svg += wires([(278, 40), (420, 40), (420, 160), (364, 160)])
    svg += wire(316, 160, 364, 160) + circle(340, 160, 15) + text(340, 165, "mA", 12, INK, "middle", "600")
    svg += wire(316, 160, 264, 160)
    svg += resistor(240, 160)
    svg += wire(216, 160, 162, 160)
    svg += diode_aqa(140, 160)
    svg += wire(118, 160, 60, 160)
    svg += wire(100, 160, 100, 228) + wire(180, 160, 180, 228)
    svg += wire(100, 228, 116, 228) + wire(164, 228, 180, 228)
    svg += meter(140, 228, "V")
    svg += circle(100, 160, 2.8, None, "var(--ink)") + circle(180, 160, 2.8, None, "var(--ink)")
    svg += text(254, 72, "variable resistor", 11, INK2)
    svg += text(240, 190, "protective resistor", 11, INK2)
    svg += text(340, 196, "milliammeter", 11, INK2)
    svg += text(140, 262, "voltmeter across the diode", 11, INK2)
    svg += text(450, 80, "The protective resistor limits the", 11, INK, "start")
    svg += text(450, 96, "current so the diode is not damaged.", 11, INK, "start")
    svg += text(450, 128, "Reverse the connections to the", 11, INK, "start")
    svg += text(450, 144, "supply for the negative values:", 11, INK, "start")
    svg += text(450, 160, "the current then stays at zero.", 11, INK, "start")
    return svg


def wire_circuit_svg():
    """Required practical 3, first half: a wire on a metre rule."""
    svg = ""
    # metre rule under the test wire
    svg += "<rect x='110' y='158' width='440' height='14' style='fill:none;stroke:var(--ink-2);stroke-width:1.2'/>"
    for k in range(11):
        x = 120 + k * 42
        svg += solid(x, 158, x, 165, INK2, 1.2)
    svg += text(120, 186, "0", 10, INK2) + text(540, 186, "100 cm", 10, INK2)
    # the test wire
    svg += solid(110, 150, 550, 150, ACCENT, 3)
    # circuit
    svg += wires([(120, 150), (120, 100), (60, 100), (60, 40), (150, 40)])
    svg += battery(174, 40)
    svg += wire(198, 40, 276, 40)
    svg += meter(300, 40, "A")
    svg += wires([(324, 40), (372, 40), (372, 150)])
    svg += circle(120, 150, 3.5, None, "var(--ink)") + circle(372, 150, 3.5, None, "var(--ink)")
    # voltmeter across the length under test
    svg += wires([(120, 150), (120, 228), (222, 228)])
    svg += meter(246, 228, "V")
    svg += wires([(270, 228), (372, 228), (372, 150)])
    svg += dashed(124, 134, 368, 134)
    svg += text(246, 128, "length under test", 11, INK2)
    svg += text(380, 100, "crocodile clip, moved along", 11, INK, "start")
    svg += text(380, 116, "the wire to change the length", 11, INK, "start")
    svg += text(470, 140, "test wire", 11, INK2)
    return svg


def ohmmeter_svg():
    """Required practical 3, second half: an ohmmeter across resistors in parallel."""
    svg = ""
    for y in (40, 90, 140):
        svg += wire(110, y, 186, y) + resistor(210, y) + wire(234, y, 310, y)
    svg += wire(110, 40, 110, 205) + wire(310, 40, 310, 205)
    svg += wire(110, 205, 195, 205) + wire(225, 205, 310, 205)
    svg += circle(210, 205, 15) + text(210, 210, "Ω", 14, INK, "middle", "600")
    for jx in (110, 310):
        for jy in (90, 140):
            svg += circle(jx, jy, 2.8, None, "var(--ink)")
    svg += text(210, 242, "ohmmeter", 11, INK2)
    svg += text(350, 70, "No cell or power supply:", 11, INK, "start")
    svg += text(350, 86, "the ohmmeter is connected", 11, INK, "start")
    svg += text(350, 102, "straight across the combination", 11, INK, "start")
    svg += text(350, 118, "and reads its total resistance.", 11, INK, "start")
    return svg


def mains_svg():
    svg = ""
    # left: an open switch in the live wire
    svg += text(190, 22, "switch open: no current, but still live", 12, INK)
    svg += circle(40, 60, 4, None, "var(--ink)") + circle(40, 150, 4, None, "var(--ink)")
    svg += text(40, 44, "live", 11, INK2) + text(40, 172, "neutral", 11, INK2)
    svg += solid(40, 60, 148, 60, ACCENT, 3)
    svg += switch_open(170, 60)
    svg += wire(192, 60, 248, 60)
    svg += lamp(270, 60)
    svg += wires([(292, 60), (340, 60), (340, 150), (40, 150)])
    svg += text(96, 84, "at 230 V", 11, ACCENT)
    svg += text(270, 96, "lamp off", 11, INK2)
    svg += text(200, 140, "0 V", 11, INK2)
    # right: a switch that short-circuits a resistor
    svg += text(570, 22, "a switch in parallel: a short circuit", 12, INK)
    svg += wires([(450, 110), (450, 50), (490, 50)])
    svg += battery(514, 50)
    svg += wire(538, 50, 606, 50)
    svg += meter(630, 50, "A")
    svg += wires([(654, 50), (690, 50), (690, 110), (624, 110)])
    svg += variable_resistor(600, 110)
    svg += wire(576, 110, 564, 110)
    svg += resistor(540, 110)
    svg += wire(516, 110, 450, 110)
    svg += wires([(570, 110), (570, 165), (578, 165)])
    svg += switch_open(600, 165)
    svg += wires([(622, 165), (640, 165), (640, 110)])
    svg += circle(570, 110, 2.8, None, "var(--ink)") + circle(640, 110, 2.8, None, "var(--ink)")
    svg += text(540, 136, "fixed", 10, INK2)
    svg += text(600, 192, "when closed: almost zero resistance,", 11, INK2)
    svg += text(600, 206, "so the current goes this way", 11, INK2)
    return svg


def sphere_field_svg():
    svg = ""
    for cx, plus, title in ((170, True, "positively charged sphere"), (510, False, "negatively charged sphere")):
        cy = 135
        svg += text(cx, 22, title, 12, INK)
        for k in range(8):
            a = radians(k * 45)
            x1, y1 = cx + 30 * cos(a), cy + 30 * sin(a)
            x2, y2 = cx + 100 * cos(a), cy + 100 * sin(a)
            xm, ym = cx + 72 * cos(a), cy + 72 * sin(a)
            xn, yn = cx + 58 * cos(a), cy + 58 * sin(a)
            svg += solid(x1, y1, x2, y2, INK, 1.6)
            if plus:
                svg += arrow(xn, yn, xm, ym, INK, 1.6)
            else:
                svg += arrow(xm, ym, xn, yn, INK, 1.6)
        svg += "<circle cx='%s' cy='%s' r='30' style='fill:var(--bg);stroke:var(--ink);stroke-width:1.8'/>" % (cx, cy)
        svg += sign(cx, cy, plus, 12)
        svg += text(cx, 262, "arrows away from the sphere" if plus else "arrows towards the sphere", 11, INK2)
    svg += text(340, 284, "straight lines that start on the surface, evenly spaced; they spread out, so the field gets weaker", 11, INK2)
    return svg


SECTIONS = []
FACTS = []

# ---------------------------------------------------------------------
# L1 · Required practical 3
# ---------------------------------------------------------------------

RP3 = "aq-el-rp3"

# the wire: 6.0 ohms per metre
WIRE_PER_M = 6.0
# practice q3: a different wire from the graph's (5.0 Ω per metre)
wire_v, wire_i = 1.5, 0.60
wire_r_50 = sf(wire_v / wire_i, 2)                 # 2.5 Ω at 50 cm
wire_r_80 = sf(wire_r_50 * 80 / 50, 2)             # 4.0 Ω
assert wire_r_50 == 2.5 and wire_r_80 == 4.0
WIRE_GRAPH = graph(
    axis("length of wire in cm", 100, 20), axis("resistance in Ω", 6, 1),
    [line([[0, 0], [100, WIRE_PER_M]]), data([[20, 1.2], [40, 2.4], [60, 3.6], [80, 4.8], [100, 6.0]])],
    "Resistance against length for a wire: a straight line through the origin.",
)

# identical resistors in parallel: n × R = 90
R_ONE = 90
PAR_POINTS = [[n, R_ONE / n] for n in (1, 2, 3, 4, 5, 6)]
PAR_GRAPH = graph(
    axis("number of resistors in parallel", 6, 1), axis("mean total resistance in Ω", 90, 15),
    [curve([[round(1 + 5 * k / 10, 2), round(R_ONE / (1 + 5 * k / 10), 2)] for k in range(11)]), data(PAR_POINTS)],
    "Mean total resistance against number of identical resistors in parallel: a curve that falls, steeply at first.",
)

# worked example: 60 Ω resistors
W_ONE = 60
w_pairs = [(n, W_ONE / n) for n in (2, 3, 5)]
assert all(abs(n * r - W_ONE) < 1e-9 for n, r in w_pairs)

# missing reading from a mean
mean_r, read_1, read_2 = 22.4, 22.6, 22.1
read_3 = round(3 * mean_r - read_1 - read_2, 1)     # 22.5
assert read_3 == 22.5
fourth = 23.1

# series check
ser_a, ser_b = 15, 33
ser_total = ser_a + ser_b

s = section(
    RP3, "tricky", "Required practical 3: what changes the resistance of a circuit", "4.2.1.3 · RP 3",
    equations=[r"R = \dfrac{V}{I}", r"R_{total} = R_1 + R_2 \ \text{(series)}"],
    blurb="Two investigations under one heading: how the resistance of a wire depends on its length, and how the total resistance changes when resistors are joined in series and in parallel. The questions are mostly about handling the results: a mean, precision, and showing a proportion with numbers.",
    checklist=[
        "Describe how to find out how the resistance of a wire depends on its length, with the circuit",
        "Explain how the wire is kept at a constant temperature, and why",
        "Describe how to measure the total resistance of resistors in series and in parallel, with meters or with an ohmmeter",
        "Find a missing reading from a mean, and say whether a new reading improves the precision",
        "Use three pairs of values to show that two quantities are inversely proportional",
    ],
    parts=[
        explain(
            "Part one: the length of a wire",
            diagram(wire_circuit_svg(), 640, 250, "The wire is taped to a metre rule. One clip stays at 0 cm; the other is moved along.") +
            "<ol><li><b>Circuit:</b> a cell or low-voltage supply, an <b>ammeter in series</b> with the wire, a <b>voltmeter in parallel</b> with the length under test.</li>"
            "<li><b>Change</b> the length: move the crocodile clip. Use lengths from 10 cm to 100 cm in steps of 10 cm, read from the rule.</li>"
            "<li><b>Measure</b> the current and the potential difference at each length, and calculate $R = \\dfrac{V}{I}$.</li>"
            "<li><b>Constant temperature:</b> a current heats the wire, and a hotter wire has a higher resistance. Keep the current small and <b>switch off between readings</b>.</li>"
            "<li><b>Repeat</b> each length, leave out any anomalous result, and calculate a <b>mean</b>.</li>"
            "<li><b>Plot</b> resistance (y) against length (x).</li></ol>"
            "<p>The result is a <b>straight line through the origin</b>: the resistance of the wire is <b>directly proportional</b> to its length. Double the length and the resistance doubles. Control variables: the same wire (same material, same thickness) and the same temperature.</p>"
            "<p>If the line misses the origin by a little, look at the clips. A clip that does not sit exactly at 0 cm adds the same extra length to every reading, which is a <b>zero error</b>, and the contact between a clip and the wire has some resistance of its own.</p>",
            graph=WIRE_GRAPH,
        ),
        explain(
            "Part two: resistors in series and in parallel",
            diagram(ohmmeter_svg(), 640, 255, "Three identical resistors in parallel with an ohmmeter across them.") +
            "<p>There are two ways to measure the total resistance of a combination.</p>"
            "<ul><li><b>With an ammeter and a voltmeter:</b> connect the combination to a cell, with the ammeter in series with the whole combination and the voltmeter across the whole combination. Then $R_{total} = \\dfrac{V}{I}$.</li>"
            "<li><b>With an ohmmeter:</b> connect it straight across the combination, with no cell in the circuit, and read the total resistance.</li></ul>"
            "<table class='tbl'><tr><th>Combination</th><th>What you find</th></tr>"
            "<tr><td>resistors in <b>series</b></td><td>the total resistance is the <b>sum</b>: $R_{total} = R_1 + R_2$. Each resistor added increases the total.</td></tr>"
            "<tr><td>resistors in <b>parallel</b></td><td>the total resistance is <b>less than the smallest</b> resistor. Each resistor added decreases the total.</td></tr>"
            "<tr><td>$n$ <b>identical</b> resistors in parallel</td><td>the total resistance is inversely proportional to $n$: two give half the resistance of one, three give a third.</td></tr></table>"
            "<p>You are not asked to calculate the total resistance of resistors in parallel, only to say that it goes down and why. The rules themselves are in <a href='#aqa-electricity/circuits-nn'>Series and parallel circuits: the rules</a>.</p>",
            graph=PAR_GRAPH,
        ),
        explain(
            "Handling the results",
            "<table class='tbl'><tr><th>Asked for</th><th>What to do</th></tr>"
            "<tr><td>a <b>missing reading</b>, given the mean</td><td>mean $\\times$ number of readings = the sum of the readings. Subtract the readings you have.</td></tr>"
            "<tr><td>whether an extra reading improves the <b>precision</b></td><td>Precise results <b>show little variation</b>: they are close to each other and to the mean. Compare the new reading with the mean. A reading further from the mean than the others increases the range, so the results are less precise.</td></tr>"
            "<tr><td>show that two quantities are <b>inversely proportional</b></td><td>Multiply them together for <b>three pairs</b> of values from the graph. If the product is the same each time, say so: the product is constant, so they are inversely proportional.</td></tr>"
            "<tr><td>show that two quantities are <b>directly proportional</b></td><td>A straight line <b>through the origin</b>, or the same ratio $y \\div x$ for three pairs of values.</td></tr></table>"
            "<p>An AQA mark scheme for a question on this practical gave one mark for \"precise results show little variation\" and one for saying that the fourth result was further away from the mean than the other values. It allowed \"the range of values has increased\" and it ignored \"the 4th result was an anomaly\".</p>"
            "<p>The same scheme gave three marks for the inverse proportion: one for two pairs of values with the same product, one for a third pair, and one for the statement that the product is constant. Two statements such as \"when the number of resistors doubles, the resistance halves\" could earn two of the three marks; the numbers from the graph were needed for the third.</p>",
        ),
        worked(
            "Showing an inverse proportion",
            "A student connects identical resistors in parallel and measures the mean total resistance: 2 resistors give 30 Ω, 3 give 20 Ω and 5 give 12 Ω. The student concludes that the number of resistors is inversely proportional to the mean total resistance. Explain why the student is correct. (3 marks)",
            [
                "For an inverse proportion the <b>product</b> of the two quantities is constant. Test it with the data.",
                "First two pairs: $2 \\times 30 = " + fmt(2 * 30) + "$ and $3 \\times 20 = " + fmt(3 * 20) + "$.",
                "A third pair: $5 \\times 12 = " + fmt(5 * 12) + "$.",
                "Conclusion: number of resistors $\\times$ mean total resistance is the same (60 Ω) for all three pairs, so the product is constant and the student is correct.",
            ],
        ),
        practice("Required practical 3", [
            written(RP3 + "-q1", "Describe a method to investigate how the resistance of a wire depends on its length. You should include the circuit you would use. (6)",
                    "<p>AQA marks a six-mark method in levels: the method has to work and be in a sensible order. A full answer has these points.</p>" +
                    marks([
                        "<b>Circuit:</b> the wire in series with a cell (or low-voltage supply) and an <b>ammeter</b>; a <b>voltmeter in parallel</b> with the length of wire being tested.",
                        "<b>Change the length</b> with a crocodile clip moved along the wire; measure the length between the clips with a metre rule.",
                        "Use a <b>range</b> of lengths, such as 10 cm to 100 cm in steps of 10 cm.",
                        "At each length <b>measure the current and the potential difference</b> and calculate $R = \\dfrac{V}{I}$.",
                        "Keep the <b>temperature constant</b>: a small current, and switch off between readings.",
                        "<b>Repeat</b>, discard anomalies and calculate a <b>mean</b> resistance for each length; plot resistance against length.",
                    ]), lines=8),
            choice(RP3 + "-q2", "In the wire investigation the circuit is switched off between readings. What is this for?",
                   ["To keep the temperature of the wire constant", "To make the wire longer", "To stop the voltmeter reading zero", "To increase the current in the wire"], 0,
                   "A current heats the wire and a hotter wire has a higher resistance. Switching off between readings lets the wire stay at the same temperature, so only the length changes."),
            group(RP3 + "-q3", "A student tests a different wire. With the clips 50 cm apart the voltmeter reads 1.5 V and the ammeter reads 0.60 A.", [
                numeric(RP3 + "-q3a", "Calculate the resistance of the 50 cm length.", wire_r_50, "Ω", "$R = \\dfrac{V}{I}$",
                        [r"$R = \dfrac{V}{I} = \dfrac{1.5}{0.60} = " + dp(wire_r_50, 1) + "$ Ω."], label="a"),
                numeric(RP3 + "-q3b", "The resistance is directly proportional to the length. Calculate the resistance of 80 cm of the same wire.", wire_r_80, "Ω",
                        "Compare the two lengths.",
                        [r"$\dfrac{80}{50} = 1.6$, so the resistance is 1.6 times as big.", r"$R = 1.6 \times " + dp(wire_r_50, 1) + " = " + dp(wire_r_80, 1) + "$ Ω."], label="b"),
            ]),
            numeric(RP3 + "-q4", "A student measures the total resistance of four resistors in parallel three times. The first two readings are 22.6 Ω and 22.1 Ω. The mean of the three readings is 22.4 Ω. Calculate the third reading.", read_3, "Ω",
                    "Mean $\\times$ 3 = the sum of the three readings.",
                    [r"Sum of the three readings $= 3 \times 22.4 = " + fmt(round(3 * mean_r, 1)) + "$ Ω.",
                     r"Third reading $= " + fmt(round(3 * mean_r, 1)) + " - 22.6 - 22.1 = " + fmt(read_3) + "$ Ω."]),
            written(RP3 + "-q5", "A student measures a total resistance three times. The readings are 22.6 Ω, 22.1 Ω and 22.5 Ω, with a mean of 22.4 Ω. The student takes a fourth reading to improve the precision of the results. The fourth reading is 23.1 Ω. Explain why this does not improve the precision. (2)",
                    marks([
                        "Precise results <b>show little variation</b> (they are close together).",
                        "The fourth reading is <b>further from the mean</b> (22.4 Ω) than the other three, so the range of the readings has increased.",
                    ]), lines=3),
            written(RP3 + "-q6", "The graph shows the mean total resistance of identical resistors connected in parallel. Use three pairs of values from the graph to show that the number of resistors is inversely proportional to the mean total resistance. (3)",
                    marks([
                        "Two pairs with the same product, for example $2 \\times 45 = " + fmt(2 * 45) + "$ and $3 \\times 30 = " + fmt(3 * 30) + "$.",
                        "A third pair: $6 \\times 15 = " + fmt(6 * 15) + "$.",
                        "Number of resistors $\\times$ resistance is <b>constant</b> (90 Ω), so the two are inversely proportional.",
                    ]), lines=4, graph=PAR_GRAPH),
            numeric(RP3 + "-q7", "A 15 Ω resistor and a 33 Ω resistor are connected in series. An ohmmeter is connected across the pair. What should it read?", ser_total, "Ω",
                    "In series the total resistance is the sum.",
                    [r"$R_{total} = R_1 + R_2 = 15 + 33 = " + fmt(ser_total) + "$ Ω."]),
            choice(RP3 + "-q8", "An ohmmeter reads 40 Ω across one resistor. A second resistor is then connected in parallel with the first. The reading is now…",
                   ["less than 40 Ω", "exactly 40 Ω", "more than 40 Ω", "zero"], 0,
                   "A resistor added in parallel gives the charge another path, so the total current is greater for the same potential difference and the total resistance is lower. The total is always less than the smallest resistor."),
        ]),
    ],
)
s["subtopic"] = ["s1", "s2"]
s["after"] = "keywords-static"
SECTIONS.append(s)

FACTS += [
    fact("Required practical 3: how does the resistance of a wire depend on its length?", "It is directly proportional to the length: a straight line through the origin.", RP3),
    fact("Why is the current kept small and the circuit switched off between readings of a wire's resistance?", "To keep the wire at a constant temperature. A hotter wire has a higher resistance.", RP3),
    fact("How is an ohmmeter connected?", "Straight across the component or combination, with no cell or power supply in the circuit.", RP3),
    fact("What happens to the total resistance when another resistor is added in parallel?", "It decreases, and it is always less than the smallest resistor.", RP3),
    fact("What do precise results look like?", "They show little variation: the repeats are close to each other and to the mean.", RP3),
    fact("How do you show from data that two quantities are inversely proportional?", "Multiply them for three pairs of values. The product is the same each time (constant).", RP3),
]

# ---------------------------------------------------------------------
# L2 · Mains situations
# ---------------------------------------------------------------------

MS_ID = "aq-el-mains-situations"

# worked example: a lamp short-circuited by a switch
w_v, w_lamp, w_res = 6.0, 18, 12
w_before = sf(w_v / (w_lamp + w_res), 2)      # 0.20 A
w_after = sf(w_v / w_res, 2)                  # 0.50 A

# practice: a variable resistor short-circuited
p_v, p_fixed, p_var = 9.0, 30, 60
p_open = sf(p_v / (p_fixed + p_var), 2)       # 0.10 A
p_closed = sf(p_v / p_fixed, 2)               # 0.30 A

# a shock
shock_v, shock_r = 230, 46000
shock_ma = sf(shock_v / shock_r * 1000, 2)    # 5.0 mA

s = section(
    MS_ID, "nn", "Mains situations: an earthed person, an open switch and a short circuit", "4.2.3.2, 4.2.2",
    blurb="Three situations to explain with potential difference. A person is at earth potential, so a live wire puts about 230 V across them. A switch that is open stops the current but leaves one side of itself live. A connection with almost no resistance takes the current away from whatever it is connected across.",
    checklist=[
        "Explain why touching a live wire gives an earthed person an electric shock",
        "Explain why a live wire can be dangerous when a switch in the circuit is open",
        "Explain what a switch connected in parallel with a component does to the current in that component",
    ],
    parts=[
        explain(
            "The three situations",
            diagram(mains_svg(), 720, 215, "Left: with the switch open the wire from the supply to the switch is still at 230 V. Right: closing a switch connected across the variable resistor short-circuits it.") +
            "<table class='tbl'><tr><th>Situation</th><th>The explanation, link by link</th></tr>"
            "<tr><td><b>A person touches a live wire</b> (an electrician changing a switch with the mains still connected)</td><td>The wire is <b>live</b>, at about 230 V. The person is <b>earthed</b> (at earth potential, 0 V). So there is a <b>large potential difference</b> between the live wire and the person, which causes a current through the person: an electric shock.</td></tr>"
            "<tr><td><b>The switch is open</b> (the lamp is off)</td><td>The open switch breaks the circuit, so there is no current. The wire between the supply and the switch is still connected to the supply, so it is <b>still live</b>. Touching it puts about 230 V across you. Off at the switch does not mean disconnected from the mains.</td></tr>"
            "<tr><td><b>A switch in parallel with a component</b> is closed</td><td>The closed switch has (effectively) <b>zero resistance</b>, so the potential difference across the component is effectively zero and the current in the component is <b>(almost) zero</b>. The switch has made a <b>short circuit</b>. The rest of the circuit now has less resistance, so the current from the supply increases.</td></tr></table>"
            "<p>An AQA mark scheme gave three marks for the first chain: one wire in the switch is live; the electrician is earthed (or at earth potential); so there will be a large potential difference between the live wire and the electrician. It allowed \"one wire is at a potential of 230 V\" for the first mark.</p>"
            "<p>In the mains, a short circuit is a live wire touching the neutral wire or anything earthed. The resistance of that path is very low, so the current is very large and the wires get hot enough to start a fire. What the fuse and the earth wire then do is in <a href='#aqa-electricity/mains-safety'>Mains safety explained: the chains the marks are on</a>.</p>",
        ),
        worked(
            "A switch across a lamp",
            "A 6.0 V battery is connected to a 12 Ω resistor and an 18 Ω lamp in series. A switch is connected in parallel with the lamp. Explain what happens to the lamp when the switch is closed, and calculate the current in the resistor before and after. (5 marks)",
            [
                "<b>The lamp:</b> the closed switch has effectively zero resistance, so the potential difference across the lamp is effectively zero.",
                "So the current in the lamp is (almost) zero and the lamp goes out. The switch has short-circuited the lamp.",
                "<b>Before:</b> $R_{total} = 12 + 18 = " + fmt(w_lamp + w_res) + "$ Ω, so $I = \\dfrac{V}{R} = \\dfrac{6.0}{" + fmt(w_lamp + w_res) + "} = " + dp(w_before, 2) + "$ A.",
                "<b>After:</b> only the 12 Ω resistor is left in the path, so $I = \\dfrac{6.0}{12} = " + dp(w_after, 2) + "$ A.",
                "The current in the resistor has increased because the total resistance of the circuit has decreased.",
            ],
        ),
        practice("Mains situations", [
            written(MS_ID + "-q1", "A decorator unscrews the cover of a wall socket to paint behind it. The mains supply has not been disconnected. Explain why the decorator could get an electric shock. (3)",
                    marks([
                        "One of the wires in the socket is <b>live</b> (at about 230 V).",
                        "The decorator is <b>earthed</b> (at earth potential, 0 V).",
                        "So there is a <b>large potential difference</b> between the live wire and the decorator if they touch it, which causes a current through the decorator.",
                    ]), lines=4),
            choice(MS_ID + "-q2", "A ceiling lamp is switched off at the wall. The switch is in the live wire. Which part of the circuit is still at about 230 V?",
                   ["The wire between the supply and the switch", "The wire between the switch and the lamp", "The neutral wire", "The earth wire"], 0,
                   "The open switch disconnects the lamp from the live wire, so everything after the switch is no longer live. The wire that brings the supply to the switch is still connected to it, so it is still at about 230 V."),
            written(MS_ID + "-q3", "A homeowner turns a light off at the wall switch and then takes the switch apart to repair it. Explain why this is dangerous. (2)",
                    marks([
                        "The switch being open only stops the current; the wire from the supply to the switch is <b>still live</b> (about 230 V).",
                        "The homeowner is at earth potential, so touching that wire puts a <b>large potential difference</b> across them and they get an electric shock. The circuit must be disconnected from the mains supply first.",
                    ]), lines=3),
            group(MS_ID + "-q4", "A 9.0 V battery is connected in series with an ammeter, a 30 Ω fixed resistor and a variable resistor set to 60 Ω. A switch is connected in parallel with the variable resistor, as in the right-hand drawing above.", [
                numeric(MS_ID + "-q4a", "Calculate the ammeter reading with the switch open.", p_open, "A", "Add the resistances, then $I = \\dfrac{V}{R}$.",
                        [r"$R_{total} = 30 + 60 = " + fmt(p_fixed + p_var) + "$ Ω.", r"$I = \dfrac{V}{R} = \dfrac{9.0}{" + fmt(p_fixed + p_var) + "} = " + dp(p_open, 2) + "$ A."], label="a"),
                numeric(MS_ID + "-q4b", "Calculate the ammeter reading with the switch closed.", p_closed, "A", "What is the resistance of the closed switch?",
                        [r"The closed switch has effectively zero resistance, so the total resistance is 30 Ω.", r"$I = \dfrac{9.0}{30} = " + dp(p_closed, 2) + "$ A."], label="b"),
                written(MS_ID + "-q4c", "Explain how closing the switch affects the current in the variable resistor. (2)",
                        marks([
                            "The current in the variable resistor becomes <b>(almost) zero</b>.",
                            "Because the switch has (effectively) <b>zero resistance</b>, so the potential difference across the variable resistor is (effectively) zero. Saying that the switch creates a short circuit is also allowed by AQA.",
                        ]), lines=3, label="c"),
            ]),
            choice(MS_ID + "-q5", "The insulation inside an old cable wears away and the live wire touches the neutral wire. What happens to the current in the cable?",
                   ["It becomes very large", "It falls to zero", "It stays the same", "It reverses direction"], 0,
                   "The wires touching make a path of very low resistance from live to neutral: a short circuit. With about 230 V across a very low resistance the current is very large, which heats the cable."),
            numeric(MS_ID + "-q6", "A person touches a live wire. The potential difference across the person is 230 V and the resistance of the person is 46 kΩ. Calculate the current in the person. Give your answer in mA.", shock_ma, "mA",
                    "Convert kΩ to Ω first, and convert the answer from A to mA.",
                    [r"$R = 46\ \text{k}\Omega = 46\,000$ Ω.", r"$I = \dfrac{V}{R} = \dfrac{230}{46\,000} = " + dp(shock_v / shock_r, 4) + "$ A.", r"$" + dp(shock_v / shock_r, 4) + r"\ \text{A} = " + dp(shock_ma, 1) + "$ mA."]),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "mains"
SECTIONS.append(s)

FACTS += [
    fact("Why does an earthed person get a shock from a live wire?", "The wire is at about 230 V and the person is at earth potential (0 V), so there is a large potential difference across the person.", MS_ID),
    fact("A lamp is switched off at the wall. Is any wire still live?", "Yes. The wire between the supply and the switch is still at about 230 V.", MS_ID),
    fact("What is a short circuit?", "A connection of almost zero resistance across a component or across the supply. The current takes that path.", MS_ID),
    fact("A closed switch is connected in parallel with a resistor. What is the current in the resistor?", "(Almost) zero, because the potential difference across the resistor is effectively zero.", MS_ID),
    fact("What must be done before working on a mains switch or socket?", "Disconnect the circuit from the mains supply. Switching off at the switch is not enough.", MS_ID),
]

# ---------------------------------------------------------------------
# L3 · Fuse, diode and LED symbols; the diode in required practical 4
# ---------------------------------------------------------------------

FL = "aq-el-fuse-led-diode"

# LED with a protective resistor
led_supply, led_pd, led_ma = 6.0, 2.0, 20
led_res_pd = led_supply - led_pd                       # 4.0 V
led_res = sf(led_res_pd / (led_ma / 1000), 2)          # 200 Ω
# diode resistance at a point
d_v, d_ma = 0.80, 40
d_res = sf(d_v / (d_ma / 1000), 2)                     # 20 Ω
# worked
wk_v, wk_ma = 0.70, 14
wk_res = sf(wk_v / (wk_ma / 1000), 2)                  # 50 Ω

s = section(
    FL, "nn", "The fuse, diode and LED symbols, and the diode in required practical 4", "4.2.1.1, 4.2.1.4 · RP 4",
    blurb="AQA asks you to draw single symbols for one mark each, and the fuse and the LED are the two that get forgotten. The diode is also the third component of required practical 4, and its circuit needs two things the lamp's circuit does not.",
    checklist=[
        "Draw the symbols for a fuse, a diode and an LED as AQA draws them",
        "Describe how the circuit for the diode differs from the one for the resistor and the lamp",
        "Describe and explain the current in a diode when the connections to the supply are reversed",
        "Calculate the resistance of a diode at a point, with the current in mA",
    ],
    parts=[
        explain(
            "Drawing the symbols",
            diagram(symbols_svg(), 520, 200, "The symbols as AQA draws them. The LED without its circle was also allowed by an AQA mark scheme.") +
            "<table class='tbl'><tr><th>Symbol</th><th>How to draw it</th><th>The slip to avoid</th></tr>"
            "<tr><td><b>fuse</b></td><td>a rectangle with the wire drawn <b>straight through</b> it, end to end</td><td>stopping the wire at the ends of the rectangle: that is a resistor</td></tr>"
            "<tr><td><b>diode</b></td><td>a triangle on the wire pointing the way the current can pass, with a <b>bar</b> across its tip, inside a circle</td><td>leaving off the bar</td></tr>"
            "<tr><td><b>LED</b></td><td>the diode symbol with <b>two arrows pointing away</b> from it</td><td>arrows pointing in: arrows in mean light arriving, as on an LDR</td></tr>"
            "<tr><td><b>LDR</b></td><td>a resistor inside a circle with two arrows pointing <b>towards</b> it</td><td>arrows pointing away</td></tr></table>"
            "<p>The triangle of a diode or an LED points in the direction of the conventional current it allows, from the positive terminal of the supply round to the negative. The rest of the symbols are in <a href='#aqa-electricity/circuit-symbols'>Circuit diagrams, symbols and meters</a>.</p>",
        ),
        explain(
            "The diode in required practical 4",
            diagram(diode_circuit_svg(), 720, 275, "The circuit for the diode. The battery's positive terminal is on the left, so the current goes through the diode in the direction of its arrow.") +
            "<p>Required practical 4 is the current–potential difference graph for three components: a resistor at constant temperature, a filament lamp and a <b>diode</b>. The method for the first two is in <a href='#aqa-electricity/iv-practical'>Required practical: I–V characteristics of a resistor and a filament lamp</a>. For the diode the method is the same, with these changes.</p>"
            "<table class='tbl'><tr><th>Change</th><th>Why</th></tr>"
            "<tr><td>a <b>protective resistor</b> in series with the diode</td><td>once a diode conducts, its resistance is low and the current rises steeply; the resistor limits the current so the diode is not damaged</td></tr>"
            "<tr><td>a <b>milliammeter</b> in place of the ammeter</td><td>the currents are small, so they are read in mA</td></tr>"
            "<tr><td><b>small steps</b> of potential difference, such as 0.1 V</td><td>the current changes a lot over a small range of potential difference, so wide steps would miss the shape</td></tr>"
            "<tr><td><b>reverse the connections</b> to the supply and repeat</td><td>to show that the current stays at zero in the reverse direction</td></tr></table>"
            "<p><b>The result:</b> in the forward direction there is almost no current at first, then the current rises steeply. In the reverse direction the current is zero, because a diode has a <b>very high resistance in the reverse direction</b>. The current in a diode flows in one direction only. The graph is in <a href='#aqa-electricity/iv-characteristics'>I–V characteristics: resistor, filament lamp, diode</a>.</p>"
            "<p>An AQA mark scheme for a six-mark method for the filament lamp in this practical listed: ammeter in series, voltmeter in parallel, a variable resistor (or a variable power pack, or a variable number of cells) to vary the current and the potential difference, a stated range and interval of potential difference, reversing the connections to the power supply for the negative values, repeat readings with a mean, and discarding anomalies. For the top level it needed a circuit that would work, if one was drawn, and a way of getting the negative values. For the diode, add the protective resistor and use the smaller steps.</p>",
        ),
        worked(
            "Resistance from a diode's readings",
            "In the forward direction the potential difference across a diode is 0.70 V and the milliammeter reads 14 mA. The connections to the supply are then reversed and the milliammeter reads 0 mA. Calculate the resistance of the diode in the forward direction and say what the second reading shows. (4 marks)",
            [
                "Convert the current: $14\\ \\text{mA} = 0.014$ A.",
                "Substitute into $V = IR$: $0.70 = 0.014 \\times R$.",
                "Rearrange and calculate: $R = \\dfrac{0.70}{0.014} = " + fmt(wk_res) + "$ Ω.",
                "A reading of zero in the reverse direction shows that the diode has a very high resistance in that direction, so the current flows one way only.",
            ],
        ),
        practice("Symbols and the diode", [
            choice(FL + "-q1", "Which describes the circuit symbol for a fuse?",
                   ["A rectangle with the wire drawn straight through it", "A rectangle with the wire stopping at each end", "A rectangle with a diagonal arrow through it", "A circle with a cross inside it"], 0,
                   "The wire carries on through the rectangle. A rectangle with the wire stopping at each end is a resistor, the diagonal arrow makes a variable resistor, and the circle with a cross is a lamp."),
            written(FL + "-q2", "Describe how to draw the circuit symbol for an LED. (2)",
                    marks([
                        "The <b>diode</b> symbol: a triangle on the wire with a bar across its tip (AQA draws it inside a circle).",
                        "<b>Two arrows pointing away</b> from it, to show light leaving.",
                    ]), lines=2),
            choice(FL + "-q3", "A symbol is a resistor inside a circle, with two arrows pointing towards it. What is the component?",
                   ["A light-dependent resistor (LDR)", "A light-emitting diode (LED)", "A thermistor", "A fuse"], 0,
                   "Arrows pointing towards the symbol show light arriving, and the rectangle is a resistor: an LDR. The LED has a diode symbol and arrows pointing away."),
            choice(FL + "-q4", "In the diode circuit for required practical 4, what is the resistor in series with the diode for?",
                   ["To limit the current so the diode is not damaged", "To measure the current in the diode", "To make the current flow both ways", "To keep the potential difference of the supply constant"], 0,
                   "When a diode conducts its resistance is low, so without the resistor the current could become large enough to damage it."),
            written(FL + "-q5", "A student has recorded the forward readings for a diode and then reverses the connections to the power supply. Describe the milliammeter readings the student now gets as the potential difference is increased, and explain them. (2)",
                    marks([
                        "The readings stay at <b>zero</b> (there is no current).",
                        "Because a diode has a <b>very high resistance in the reverse direction</b>; the current in a diode flows in one direction only.",
                    ]), lines=3),
            numeric(FL + "-q6", "The potential difference across a diode is 0.80 V when the current in it is 40 mA. Calculate the resistance of the diode at this point.", d_res, "Ω",
                    "Convert mA to A, then $R = \\dfrac{V}{I}$.",
                    [r"$40\ \text{mA} = 0.040$ A.", r"$R = \dfrac{V}{I} = \dfrac{0.80}{0.040} = " + fmt(d_res) + "$ Ω."]),
            group(FL + "-q7", "An LED is connected in series with a protective resistor to a 6.0 V battery. The LED is lit. The potential difference across the LED is 2.0 V and the current in it is 20 mA.", [
                numeric(FL + "-q7a", "Calculate the potential difference across the resistor.", led_res_pd, "V", "In series the potential difference of the supply is shared.",
                        [r"$V = 6.0 - 2.0 = " + dp(led_res_pd, 1) + "$ V."], label="a"),
                numeric(FL + "-q7b", "Calculate the resistance of the resistor.", led_res, "Ω", "The current is the same in the resistor as in the LED. Convert it to A.",
                        [r"$20\ \text{mA} = 0.020$ A, the same in the resistor because they are in series.", r"$R = \dfrac{V}{I} = \dfrac{" + dp(led_res_pd, 1) + "}{0.020} = " + fmt(led_res) + "$ Ω."], label="b", tolerance=0.001),
                choice(FL + "-q7c", "The LED is taken out, turned round and put back. What does the LED do?",
                       ["It does not light", "It lights more brightly", "It lights as before", "It flashes on and off"], 0,
                       "An LED is a diode. Turned round, it is connected in the reverse direction, where its resistance is very high, so there is no current and no light.", label="c"),
            ]),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "iv-characteristics"
SECTIONS.append(s)

FACTS += [
    fact("How is the fuse symbol drawn?", "A rectangle with the wire drawn straight through it.", FL),
    fact("How does the LED symbol differ from the diode symbol?", "It has two arrows pointing away from it.", FL),
    fact("Which way do the arrows point on an LDR symbol?", "Towards the symbol (light arriving). AQA draws the resistor inside a circle.", FL),
    fact("Which three components are tested in required practical 4?", "A resistor at constant temperature, a filament lamp and a diode.", FL),
    fact("Why is a resistor put in series with the diode in required practical 4?", "To limit the current so the diode is not damaged.", FL),
    fact("What is the current in a diode connected in the reverse direction, and why?", "Zero, because the diode has a very high resistance in the reverse direction.", FL),
]

# ---------------------------------------------------------------------
# L4 · Sensor circuits with numbers; prefixes and standard form
# ---------------------------------------------------------------------

SC = "aq-el-sensor-calcs"

TH_POINTS = [[0, 500], [10, 310], [20, 200], [30, 140], [40, 100], [50, 76], [60, 60], [70, 48], [80, 40]]
TH = dict((t, r) for t, r in TH_POINTS)
TH_GRAPH = graph(
    axis("temperature in °C", 80, 20), axis("resistance in Ω", 500, 100),
    [curve(TH_POINTS)],
    "Resistance of a thermistor against temperature: 500 ohms at 0 degrees, falling to 40 ohms at 80 degrees.",
    marks_list=[mark(20, TH[20], "20 °C, 200 Ω", drop=True)],
)

# worked: thermistor at 20 °C with 600 Ω on 12 V
wk_supply, wk_fixed = 12, 600
wk_total = wk_fixed + TH[20]                       # 800
wk_i = sf(wk_supply / wk_total, 2)                 # 0.015
wk_vth = sf(wk_i * TH[20], 2)                      # 3.0
assert wk_vth == 3

# practice: thermistor at 40 °C with 500 Ω on 9.0 V
p1_supply, p1_fixed = 9.0, 500
p1_r = TH[40]                                      # 100
p1_total = p1_fixed + p1_r                         # 600
p1_i_ma = sf(p1_supply / p1_total * 1000, 2)       # 15 mA
p1_vth = sf(p1_supply / p1_total * p1_r, 2)        # 1.5 V

# LDR by proportion: 9.0 V, fixed 3000 Ω, 6.0 V across the LDR
l_supply, l_fixed, l_vldr = 9.0, 3000, 6.0
l_vfixed = l_supply - l_vldr                       # 3.0
l_rldr = sf(l_fixed * l_vldr / l_vfixed, 2)        # 6000
l_r2 = 4000
l_i_exact = l_supply / (l_fixed + l_r2)            # 1.2857e-3
l_i = sf(l_i_exact, 2)                             # 0.0013

# current against resistance at a fixed pd of 3.6 V
IR_PD = 3.6
IR_GRAPH = graph(
    axis("resistance in Ω", 60, 12), axis("current in A", 0.4, 0.1),
    [curve([[round(9 + 51 * k / 12, 2), round(IR_PD / (9 + 51 * k / 12), 4)] for k in range(13)]),
     data([[12, 0.30], [18, 0.20], [36, 0.10], [60, 0.06]])],
    "Current against resistance of a variable resistor: a falling curve through 0.30 amps at 12 ohms and 0.10 amps at 36 ohms.",
)
assert all(abs(r * i - IR_PD) < 1e-9 for r, i in ((12, 0.30), (18, 0.20), (36, 0.10), (60, 0.06)))

# prefixes
q3_pairs = [(10, 0.48), (16, 0.30), (24, 0.20), (40, 0.12)]
q3_const = sf(q3_pairs[0][0] * q3_pairs[0][1], 2)   # 4.8
assert all(abs(r * i - q3_const) < 1e-9 for r, i in q3_pairs)
q4_p_mw, q4_i = 180, 0.060
q4_v = sf(q4_p_mw / 1000 / q4_i, 2)                # 3.0 V
q5_q, q5_ms = 1.8, 300
q5_i = sf(q5_q / (q5_ms / 1000), 2)                # 6.0 A
q6_e, q6_uc = 0.36, 3.0
q6_v = q6_e / (q6_uc * 1e-6)                       # 120 000 V
q6_kv = sf(q6_v / 1000, 2)                         # 120 kV
q7_e, q7_v = 7.5e9, 230
q7_q_exact = q7_e / q7_v                           # 32 608 695.65
q7_q = sf(q7_q_exact, 3)                           # 32 600 000
q8_p_kw, q8_r = 1.2, 48
q8_i = sf(sqrt(q8_p_kw * 1000 / q8_r), 2)          # 5.0 A
assert q8_i == 5
# worked prefix example
wp_p_mw, wp_i = 450, 1.5
wp_r = sf(wp_p_mw / 1000 / wp_i ** 2, 2)           # 0.20 Ω

s = section(
    SC, "tricky", "Sensor circuits with numbers, and answers in the units asked for", "4.2.1.4, 4.2.2, 4.2.4",
    equations=[r"R_{total} = R_1 + R_2", r"V = IR", r"P = VI", r"P = I^2R", r"Q = It", r"E = QV"],
    blurb="A thermistor or LDR question with numbers has three stages: read the resistance from a graph, find the current in the series circuit, then find the potential difference across one component. The same papers give data in mW, ms, μC and kV and ask for answers in standard form or to a stated number of significant figures.",
    checklist=[
        "Read the resistance of a thermistor or LDR from a graph and use it in a series circuit",
        "Find the potential difference across one component, by current or by ratio",
        "Use three pairs of values from a graph to show that current is inversely proportional to resistance",
        "Convert mW, ms, μC, kV and kΩ before substituting",
        "Give an answer in standard form and to the number of significant figures asked for",
    ],
    parts=[
        explain(
            "Graph first, then two equations",
            "<p>When a question says <b>determine</b>, expect to take a value from a graph and then calculate with it. For a sensor in series with a fixed resistor:</p>"
            "<ol><li><b>Read</b> the resistance of the thermistor (or LDR) from the graph at the temperature (or light intensity) given. Draw the lines on the graph.</li>"
            "<li><b>Add</b> the two resistances: $R_{total} = R_1 + R_2$.</li>"
            "<li><b>Current:</b> use $V = IR$ with the potential difference of the <b>supply</b> and the <b>total</b> resistance.</li>"
            "<li><b>Potential difference across one component:</b> use $V = IR$ again with that current and the resistance of <b>that component</b>.</li></ol>"
            "<p><b>The ratio route.</b> Components in series share the potential difference of the supply in proportion to their resistances. A component with a quarter of the total resistance has a quarter of the supply's potential difference. Both routes give the same answer, and an AQA mark scheme for a five-mark question of this kind set out both.</p>"
            "<p>A value read from a graph is marked with a tolerance. The same scheme allowed a small range for the thermistor's resistance and for the final answer, and a student who misread the graph could still score the later marks for correct working.</p>",
            graph=TH_GRAPH,
        ),
        worked(
            "A thermistor in series",
            "The thermistor whose graph is shown above is connected in series with a 600 Ω resistor and a 12 V battery. Determine the potential difference across the thermistor when its temperature is 20 °C. (5 marks)",
            [
                "From the graph, at 20 °C the resistance of the thermistor is 200 Ω.",
                "$R_{total} = 600 + 200 = " + fmt(wk_total) + "$ Ω.",
                "Current: $12 = I \\times " + fmt(wk_total) + "$, so $I = \\dfrac{12}{" + fmt(wk_total) + "} = " + fmt(wk_i) + "$ A.",
                "Across the thermistor: $V = IR = " + fmt(wk_i) + " \\times 200$.",
                "$V = " + dp(wk_vth, 1) + "$ V.",
                "<b>Check by ratio:</b> the thermistor has $\\dfrac{200}{" + fmt(wk_total) + "} = \\dfrac{1}{4}$ of the total resistance, so it has $\\dfrac{1}{4} \\times 12 = " + dp(wk_vth, 1) + "$ V.",
            ],
        ),
        explain(
            "Showing an inverse proportion from a graph",
            "<p>The graph shows the current in a circuit as the resistance of a variable resistor is changed. To show that the current is <b>inversely proportional</b> to the resistance, multiply the two for three points on the curve:</p>"
            "<p>$12 \\times 0.30 = " + fmt(sf(12 * 0.30, 2)) + "$, $\\quad 18 \\times 0.20 = " + fmt(sf(18 * 0.20, 2)) + "$, $\\quad 36 \\times 0.10 = " + fmt(sf(36 * 0.10, 2)) + "$.</p>"
            "<p>The product of current and resistance is the same each time, so it is a constant and the current is inversely proportional to the resistance. Here the constant is the potential difference across the variable resistor, 3.6 V, because $V = IR$.</p>"
            "<p>An AQA mark scheme gave one mark for \"the product of current and resistance = a constant\" and one for calculating the constant using three or more pairs of values. A statement that doubling one quantity halves the other was allowed one mark only if no other mark had been scored.</p>",
            graph=IR_GRAPH,
        ),
        explain(
            "Prefixes, standard form and significant figures",
            "<table class='tbl'><tr><th>Given</th><th>Means</th><th>Example</th></tr>"
            "<tr><td>mW, mA, ms</td><td>milli, $\\times 10^{-3}$</td><td>$450\\ \\text{mW} = 0.45$ W; $300\\ \\text{ms} = 0.300$ s</td></tr>"
            "<tr><td>μC</td><td>micro, $\\times 10^{-6}$</td><td>$3.0\\ \\mu\\text{C} = 3.0 \\times 10^{-6}$ C</td></tr>"
            "<tr><td>kV, kΩ, kW, kJ</td><td>kilo, $\\times 10^{3}$</td><td>$2.5\\ \\text{kV} = 2500$ V</td></tr>"
            "<tr><td>MJ, MW</td><td>mega, $\\times 10^{6}$</td><td>$1.8\\ \\text{MJ} = 1\\,800\\,000$ J</td></tr></table>"
            "<p><b>Convert first</b>, on a line of its own, then substitute. In AQA mark schemes for four-mark calculations the conversion was the first mark, and the marks for substitution, rearrangement and the answer could still be given to a student who had not converted. So a forgotten prefix costs a mark, and the rest of the working still counts if it is written down.</p>"
            "<p><b>Standard form.</b> A very small or very large answer is written as a number between 1 and 10 multiplied by a power of ten: $0.0000020\\ \\text{C} = 2.0 \\times 10^{-6}$ C. On a calculator, enter $3.0 \\times 10^{-6}$ with the $\\times 10^x$ key and put the number in brackets when you divide by it.</p>"
            "<p><b>Significant figures.</b> When the question says \"give your answer to 2 significant figures\", the rounding is a mark of its own. Write the unrounded value from your calculator first, then the rounded one: $1.2857 \\times 10^{-3}$ A, then $1.3 \\times 10^{-3}$ A.</p>",
        ),
        worked(
            "A power in milliwatts",
            "The power dissipated in a metal contact is 450 mW when the current in it is 1.5 A. Calculate the resistance of the contact. (4 marks)",
            [
                "Convert: $450\\ \\text{mW} = 0.45$ W.",
                "Choose the equation with power, current and resistance, $P = I^2R$, and substitute: $0.45 = 1.5^2 \\times R$.",
                "Rearrange: $R = \\dfrac{0.45}{1.5^2}$.",
                "$R = " + dp(wp_r, 2) + "$ Ω.",
            ],
        ),
        practice("Sensor circuits and units", [
            group(SC + "-q1", "The thermistor whose graph is shown is connected in series with a 500 Ω resistor and a 9.0 V battery. The temperature of the thermistor is 40 °C.", [
                numeric(SC + "-q1a", "Determine the resistance of the thermistor at 40 °C.", p1_r, "Ω", "Go up from 40 °C to the curve and across to the resistance axis.",
                        ["From the graph, at 40 °C the resistance is " + fmt(p1_r) + " Ω."], label="a", tolerance=0.1),
                numeric(SC + "-q1b", "Calculate the current in the circuit. Give your answer in mA.", p1_i_ma, "mA", "Add the resistances, then use $V = IR$ with the 9.0 V of the battery.",
                        [r"$R_{total} = 500 + " + fmt(p1_r) + " = " + fmt(p1_total) + "$ Ω.",
                         r"$I = \dfrac{V}{R_{total}} = \dfrac{9.0}{" + fmt(p1_total) + "} = " + fmt(sf(p1_supply / p1_total, 2)) + "$ A.",
                         r"$" + fmt(sf(p1_supply / p1_total, 2)) + r"\ \text{A} = " + fmt(p1_i_ma) + "$ mA."], label="b", tolerance=0.03),
                numeric(SC + "-q1c", "Calculate the potential difference across the thermistor.", p1_vth, "V", "$V = IR$ with the current in A and the thermistor's resistance.",
                        [r"$V = IR = " + fmt(sf(p1_supply / p1_total, 2)) + r" \times " + fmt(p1_r) + " = " + fmt(p1_vth) + "$ V.",
                         r"By ratio: $\dfrac{" + fmt(p1_r) + "}{" + fmt(p1_total) + r"} \times 9.0 = " + fmt(p1_vth) + "$ V."], label="c", tolerance=0.1),
            ], graph=TH_GRAPH),
            group(SC + "-q2", "An LDR is connected in series with a 3000 Ω resistor and a 9.0 V battery.", [
                numeric(SC + "-q2a", "The potential difference across the LDR is 6.0 V. What is the resistance of the LDR?", l_rldr, "Ω",
                        "Find the potential difference across the fixed resistor, then compare the two.",
                        [r"The fixed resistor has $9.0 - 6.0 = " + dp(l_vfixed, 1) + "$ V across it.",
                         r"The LDR has twice the potential difference of the resistor, so it has twice the resistance: $2 \times 3000 = " + fmt(l_rldr) + "$ Ω."], label="a", tolerance=0.001),
                written(SC + "-q2b", "Give the reason for your answer to part (a). (1)",
                        marks(["The potential difference is <b>shared in proportion to the resistance</b> (the component with twice the potential difference has twice the resistance). A correct calculation of the current and then the resistance is also a reason."]), lines=2, label="b"),
                choice(SC + "-q2c", "The light intensity decreases. What happens to the potential difference across the LDR and to the current in it?",
                       ["The potential difference increases and the current decreases", "The potential difference increases and the current increases", "The potential difference decreases and the current decreases", "The potential difference decreases and the current increases"], 0,
                       "Less light means a higher LDR resistance. The total resistance is higher, so the current decreases. The LDR now has a bigger share of the total resistance, so it has a bigger share of the 9.0 V.", label="c"),
                numeric(SC + "-q2d", "Calculate the current in the LDR when its resistance is 4000 Ω. Give your answer to 2 significant figures.", l_i, "A",
                        "Use the total resistance. The answer is small: write it in standard form.",
                        [r"$R_{total} = 3000 + 4000 = " + fmt(l_fixed + l_r2) + "$ Ω.",
                         r"$I = \dfrac{V}{R_{total}} = \dfrac{9.0}{" + fmt(l_fixed + l_r2) + r"} = 1.2857 \times 10^{-3}$ A.",
                         r"To 2 significant figures: $I = 1.3 \times 10^{-3}$ A (0.0013 A)."], label="d"),
            ]),
            written(SC + "-q3", "A student records the current in a circuit for four settings of a variable resistor: " + "; ".join("%d Ω, %.2f A" % pair for pair in q3_pairs) + ". Explain how the results show that the current is inversely proportional to the resistance. (2)",
                    marks([
                        "The <b>product</b> of current and resistance is a <b>constant</b>.",
                        "Shown with three or more pairs: " + ", ".join("$%d \\times %.2f = %s$" % (r, i, fmt(q3_const)) for r, i in q3_pairs[:3]) + ".",
                    ]), lines=3),
            numeric(SC + "-q4", "A battery has a power output of 180 mW when the current in it is 0.060 A. Calculate the potential difference across the battery.", q4_v, "V",
                    "Convert mW to W, then use $P = VI$.",
                    [r"$180\ \text{mW} = 0.180$ W.", r"$P = VI$, so $0.180 = V \times 0.060$.", r"$V = \dfrac{0.180}{0.060} = " + dp(q4_v, 1) + "$ V."]),
            numeric(SC + "-q5", "A fuse wire melts when there is a charge flow of 1.8 C in 300 ms. Calculate the current in the fuse wire.", q5_i, "A",
                    "Convert ms to s, then use $Q = It$.",
                    [r"$300\ \text{ms} = 0.300$ s.", r"$Q = It$, so $1.8 = I \times 0.300$.", r"$I = \dfrac{1.8}{0.300} = " + dp(q5_i, 1) + "$ A."]),
            numeric(SC + "-q6", "In an X-ray tube, 0.36 J of energy is transferred when 3.0 μC of charge flows through the tube. Calculate the potential difference across the tube. Give your answer in kV.", q6_kv, "kV",
                    "Convert μC to C, use $E = QV$, then convert V to kV.",
                    [r"$3.0\ \mu\text{C} = 3.0 \times 10^{-6}$ C.", r"$E = QV$, so $0.36 = 3.0 \times 10^{-6} \times V$.",
                     r"$V = \dfrac{0.36}{3.0 \times 10^{-6}} = " + "{:,}".format(int(round(q6_v))).replace(",", r"\,") + "$ V.",
                     r"$" + "{:,}".format(int(round(q6_v))).replace(",", r"\,") + r"\ \text{V} = " + fmt(q6_kv) + "$ kV."], tolerance=0.001),
            numeric(SC + "-q7", "A power station transfers $7.5 \\times 10^{9}$ J of energy at a potential difference of 230 V. Calculate the charge flow. Give your answer to 3 significant figures.", q7_q, "C",
                    "Use $E = QV$. Write the calculator value first, then round it.",
                    [r"$E = QV$, so $7.5 \times 10^{9} = Q \times 230$.", r"$Q = \dfrac{7.5 \times 10^{9}}{230} = 32\,608\,696$ C.",
                     r"To 3 significant figures: $Q = 3.26 \times 10^{7}$ C."], tolerance=0.001),
            numeric(SC + "-q8", "A heater has a power of 1.2 kW and a resistance of 48 Ω. Calculate the current in the heater.", q8_i, "A",
                    "Convert kW to W and use $P = I^2R$. The last step is a square root.",
                    [r"$1.2\ \text{kW} = 1200$ W.", r"$P = I^2R$, so $1200 = I^2 \times 48$.", r"$I^2 = \dfrac{1200}{48} = " + fmt(sf(q8_p_kw * 1000 / q8_r, 2)) + "$.", r"$I = \sqrt{" + fmt(sf(q8_p_kw * 1000 / q8_r, 2)) + "} = " + dp(q8_i, 1) + "$ A."]),
            choice(SC + "-q9", "Which is 2.5 μC written in coulombs?",
                   [r"$2.5 \times 10^{-6}$ C", r"$2.5 \times 10^{-3}$ C", r"$2.5 \times 10^{3}$ C", r"$2.5 \times 10^{6}$ C"], 0,
                   r"Micro means one millionth, $\times 10^{-6}$. Milli is $\times 10^{-3}$."),
        ]),
    ],
)
s["subtopic"] = ["s1", "s2", "s4"]
s["after"] = "sensing-circuits"
SECTIONS.append(s)

FACTS += [
    fact("A thermistor is in series with a fixed resistor. How do you find the potential difference across the thermistor?", "Read its resistance from the graph, add the resistances, find the current from the supply's potential difference and the total resistance, then use $V = IR$ for the thermistor.", SC),
    fact("How is the potential difference of the supply shared between two components in series?", "In proportion to their resistances.", SC),
    fact("How do you show from a graph that current is inversely proportional to resistance?", "Current $\\times$ resistance gives the same value for three or more pairs of readings.", SC),
    fact("What does the prefix micro (μ) mean?", "$\\times 10^{-6}$. So 2.0 μC is $2.0 \\times 10^{-6}$ C.", SC),
    fact("How many seconds is 400 ms?", "0.400 s. Milli means $\\times 10^{-3}$.", SC),
    fact("A question says \"give your answer to 2 significant figures\". What do you write?", "The unrounded calculator value first, then the value rounded to 2 significant figures.", SC),
    fact("What does \"determine\" usually mean in a calculation question?", "Take a value from a graph (or other data given), then calculate with it.", SC),
]

# ---------------------------------------------------------------------
# L5 · The field of an isolated charged sphere (Physics only)
# ---------------------------------------------------------------------

SF = "aq-el-sphere-field"

s = section(
    SF, "nn", "The field of an isolated charged sphere", "4.2.5.2",
    blurb="The one field pattern AQA asks you to draw: straight lines out from a positively charged sphere, or in to a negatively charged one. The spreading of the lines is what tells you the field gets weaker with distance, and so does the force on a second charged object.",
    tags=["P"],
    checklist=[
        "Draw the electric field pattern for an isolated positively or negatively charged sphere",
        "State what an electric field is, in the words AQA uses",
        "Describe how the field strength, and the force on a second charged object, change with distance",
        "Use the field to explain why a charged object moves without being touched",
    ],
    parts=[
        explain(
            "Drawing the pattern",
            diagram(sphere_field_svg(), 680, 295, "The electric field of an isolated charged sphere. Isolated means there is no other charged object nearby to change the pattern.") +
            "<ol><li>Draw the sphere and mark its charge, + or −.</li>"
            "<li>Draw at least <b>eight straight lines</b> with a ruler. Each line <b>starts on the surface</b> of the sphere and points directly away from its centre, like the spokes of a wheel. No line goes inside the sphere.</li>"
            "<li>Space the lines <b>evenly</b> round the sphere.</li>"
            "<li>Put an <b>arrow</b> on each line: <b>away from</b> a positively charged sphere, <b>towards</b> a negatively charged one. The arrow is the direction of the force on a positive charge placed there.</li>"
            "<li>Check that no two lines touch or cross.</li></ol>"
            "<p>The lines are close together at the surface and further apart further out. That is how the drawing shows that the field is <b>strongest close to the sphere</b> and gets weaker with distance. You do not have to draw anything extra to show it.</p>",
        ),
        explain(
            "What the field does",
            "<p>A charged object creates an electric field around itself. AQA's wording for the field is <b>the region around a charged object where another charged object experiences a force</b>; an AQA mark scheme allowed \"space\" or \"area\" for \"region\".</p>"
            "<table class='tbl'><tr><th>Question</th><th>Answer</th></tr>"
            "<tr><td>How does the field strength change as the distance from the sphere increases?</td><td>It <b>decreases</b>.</td></tr>"
            "<tr><td>What happens to a second charged object placed in the field?</td><td>It <b>experiences a force</b> without being touched: a non-contact force.</td></tr>"
            "<tr><td>How does that force change as the objects get closer?</td><td>It gets <b>stronger</b> as the distance decreases.</td></tr>"
            "<tr><td>Which way is the force?</td><td>Along the field line for a positively charged object, against it for a negatively charged one. Like charges repel, unlike charges attract.</td></tr></table>"
            "<p>When the question asks what the object then does, finish the chain: like charges repel, so a force is exerted on the object away from the sphere, so the object accelerates away from the sphere.</p>"
            "<p>A strong enough field makes the air conduct and a spark jumps. That chain is in <a href='#aqa-electricity/sparks'>Sparks and shocks: from a build-up of charge to a flow through the air</a>. A spark can jump further when the potential difference is larger, or when the air has a lower electrical resistance.</p>",
        ),
        worked(
            "A charged ball near a dome",
            "The metal dome of a static electricity generator is negatively charged. A small, light ball with a negative charge hangs on a thread near the dome. Explain why the ball swings away from the dome, and why it swings less far when the thread is moved further from the dome. (4 marks)",
            [
                "The charged dome creates an <b>electric field</b> around itself, and the ball is in that field.",
                "The ball is charged, so it <b>experiences a force</b> in the field without touching the dome.",
                "The dome and the ball are both negatively charged and like charges repel, so the force on the ball is <b>away from the dome</b> and the ball accelerates away from the dome.",
                "Further from the dome the field is <b>weaker</b>, so the force on the ball is smaller and it swings less far.",
            ],
        ),
        practice("The field of a sphere", [
            written(SF + "-q1", "Describe how to draw the electric field pattern for an isolated, positively charged sphere. (3)",
                    marks([
                        "<b>Straight lines</b> that start on the surface of the sphere and point directly away from its centre (radial).",
                        "The lines are <b>evenly spaced</b> round the sphere and do not cross.",
                        "<b>Arrows pointing away</b> from the sphere.",
                    ]), lines=3),
            choice(SF + "-q2", "Which way do the arrows point on the field lines of an isolated negatively charged sphere?",
                   ["Towards the sphere", "Away from the sphere", "Round the sphere in circles", "From left to right across the sphere"], 0,
                   "A field line shows the direction of the force on a positive charge. A positive charge is attracted to a negatively charged sphere, so the arrows point towards it."),
            choice(SF + "-q3", "How does the electric field strength change as the distance from a charged sphere increases?",
                   ["It decreases", "It increases", "It stays the same", "It decreases and then increases"], 0,
                   "The field is strongest close to the charged object. The field lines spread out as they leave the sphere, which shows the field getting weaker."),
            choice(SF + "-q4", "A student draws the field of a charged sphere as parallel, equally spaced lines. What would a pattern like that show?",
                   ["A field with the same strength everywhere", "A field that gets weaker with distance", "A field that gets stronger with distance", "That there is no field"], 0,
                   "Equal spacing everywhere means equal strength everywhere. The field of a sphere gets weaker with distance, so its lines must spread out from the surface."),
            written(SF + "-q5", "A small positively charged ball is held near a large positively charged sphere and then released. Describe and explain what happens to the ball. (3)",
                    marks([
                        "The ball is in the <b>electric field</b> of the sphere, so it <b>experiences a force</b> (a non-contact force).",
                        "Both are positively charged and <b>like charges repel</b>, so the force on the ball is <b>away from the sphere</b> and the ball <b>accelerates away</b> from the sphere.",
                        "As the ball gets further away the field is weaker, so the force on it (and its acceleration) <b>decreases</b>.",
                    ]), lines=4),
            written(SF + "-q6", "A student stands on an insulating mat and touches the negatively charged dome of a static electricity generator. Explain why the student's hair stands on end. (3)",
                    marks([
                        "<b>Electrons are transferred</b> from the dome to the student.",
                        "So the student's hair becomes <b>negatively charged</b>: every hair has the same charge.",
                        "<b>Like charges repel</b>, so a force is exerted on each hair away from the other hairs (and from the head), so the hairs accelerate away from each other and stand on end.",
                    ]) + "<p>An AQA mark scheme did not accept an answer in which the student became positively charged.</p>", lines=4),
            choice(SF + "-q7", "A spark jumps between a charged dome and an earthed metal ball. The air between them is changed so that it has a lower electrical resistance. The potential difference is the same. The greatest distance the spark can jump…",
                   ["increases", "decreases", "stays the same", "falls to zero"], 0,
                   "Air with a lower electrical resistance becomes conducting more easily, so the same potential difference can drive a spark across a wider gap."),
        ]),
    ],
)
s["subtopic"] = ["s5"]
s["after"] = "electric-fields"
SECTIONS.append(s)

FACTS += [
    fact("Describe the field lines of an isolated positively charged sphere.", "Straight lines from the surface, evenly spaced, pointing directly away from the sphere, with arrows away from it.", SF),
    fact("Which way do the arrows point for a negatively charged sphere?", "Towards the sphere.", SF),
    fact("What is an electric field (AQA's wording)?", "The region around a charged object where another charged object experiences a force.", SF),
    fact("How does the electric field strength change with distance from a charged sphere?", "It decreases. The field is strongest close to the sphere.", SF),
    fact("How does the force between two charged objects change as they get closer?", "It gets stronger.", SF),
]

TYPES = []
REMOVE = []
