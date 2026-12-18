"""AQA-only sections for aqa-forces. Built into data/aqa-forces.json by build_aqa.py.

F1 Centre of mass, and measuring weight        F5 Required practical 7 with a stopwatch and a ruler
F2 Inertia (H)                                 F6 Resting on the bottom; connected tubes (H, P)
F3 Braking                                     F7 The 6-mark chained calculations (P; pressure chain H)
F4 Counting squares under a velocity–time graph (H)

The evidence for every section is in aqa_evidence/new_forces.md.
"""
from math import exp, pi, sin

from revlib import (
    axis, choice, curve, diagram, ewau, explain, fact, fmt, graph, group, line,
    mark_scheme, marks, numeric, practice, sample, section, sf, shade, worked,
    written,
)
from le_diagrams import ACCENT, INK, INK2, dashed, solid, text
from fe_diagrams import arrow, box, dot

PAGE = "aqa-forces"

SECTIONS = []
FACTS = []
TYPES = []
REMOVE = []

G = 9.8  # N/kg, the value AQA prints


def tex(value):
    """A number for a TeX string, with thin spaces in the thousands."""
    shown = fmt(value)
    whole, dot_, rest = shown.partition(".")
    if len(whole) > 4:
        groups = []
        while len(whole) > 3:
            groups.insert(0, whole[-3:])
            whole = whole[:-3]
        groups.insert(0, whole)
        whole = r"\,".join(groups)
    return whole + dot_ + rest


def plain(value):
    """The same number for ordinary text: a non-breaking space in the thousands."""
    return tex(value).replace("\\,", "\u00a0")


# =====================================================================
# F1 · Centre of mass, and measuring weight with a newtonmeter
# =====================================================================

COM = "aq-forces-centre-of-mass"

com_w_n, com_w_mass = 8, 0.36                      # worked: eight plums, 0.36 kg
com_w_each = com_w_mass / com_w_n
com_w_weight = sf(com_w_each * G)

com_q3_n, com_q3_grams = 6, 390                    # six eggs, 390 g
com_q3_each = com_q3_grams / 1000 / com_q3_n
com_q3_weight = sf(com_q3_each * G)

com_q4_kn = 28                                     # a load of 28 kN (g = 10 would give 2800)
com_q4_exact = com_q4_kn * 1000 / G
com_q4_mass = sf(com_q4_exact, 2)

com_q7_mass = 0.25                                 # a 250 g apple
com_q7_weight = sf(com_q7_mass * G)


def com_svg():
    svg = ""
    # left: a uniform ruler with its centre of mass
    svg += text(150, 22, "a uniform ruler", 12, INK, weight="bold")
    svg += box(40, 70, 220, 22, "var(--line)", 0.5)
    svg += dot(150, 81, 4, INK)
    svg += arrow(150, 81, 150, 150, ACCENT, 2.4)
    svg += text(160, 140, "weight", 11, ACCENT, anchor="start")
    svg += text(150, 60, "centre of mass: the middle", 10, INK2)
    # right: a hammer shape, centre of mass near the head
    svg += text(450, 22, "a hammer", 12, INK, weight="bold")
    svg += box(340, 76, 170, 10, "var(--line)", 0.5)
    svg += box(510, 58, 50, 46, "var(--line)", 0.8)
    svg += dot(505, 81, 4, INK)
    svg += arrow(505, 81, 505, 150, ACCENT, 2.4)
    svg += text(495, 140, "weight", 11, ACCENT, anchor="end")
    svg += text(450, 48, "centre of mass: near the heavy end", 10, INK2)
    return svg


s = section(
    COM, "nn", "Centre of mass, and measuring weight with a newtonmeter", "4.5.1.3",
    equations=[r"W = m\,g"],
    blurb="The weight of an object can be treated as one force acting at one point. A newtonmeter measures that force with a spring.",
    checklist=[
        "State what is meant by the centre of mass of an object",
        "Draw the weight of an object as one arrow from its centre of mass",
        "Describe how weight is measured, and explain why a spring suits a newtonmeter",
        "Use $W = mg$ with a reading in grams or kilonewtons and the value of $g$ given",
    ],
    parts=[
        explain(
            "One point for the whole weight",
            diagram(com_svg(), 600, 165, "The weight arrow starts at the centre of mass and points straight down.") +
            "<p>Gravity pulls on every part of an object. You do not draw thousands of small arrows. "
            "The <b>centre of mass</b> is <b>the point at which the weight of the object may be considered to act</b>, "
            "so the whole weight is drawn as <b>one arrow</b>, starting at that point and pointing straight down.</p>"
            "<p>An AQA mark scheme gave the mark for \"the point at which weight may be considered to act\" or for "
            "\"the point where the mass appears to be concentrated\". Either sentence is a full answer.</p>"
            "<table class='tbl'><tr><th>Object</th><th>Where its centre of mass is</th></tr>"
            "<tr><td>A uniform ruler, plank or beam</td><td>at the middle of its length</td></tr>"
            "<tr><td>A uniform disc, ball or cube</td><td>at its centre</td></tr>"
            "<tr><td>An object that is heavier at one end (a hammer, a loaded lorry)</td><td>nearer the heavy end</td></tr></table>"
            "<p>This is why the weight of a uniform beam acts at its mid-point in a moments question "
            "(see <a href='#aqa-forces/moments-hard'>Moments the hard way</a>).</p>",
        ),
        explain(
            "The newtonmeter",
            "<p>Weight is measured with a <b>calibrated spring-balance</b>, also called a <b>newtonmeter</b>. "
            "The object hangs from a spring (or sits on one), the spring stretches (or compresses), and a pointer reads the force on a scale marked in newtons.</p>"
            "<p>Two properties of the spring make this work. Each one is a statement with its reason:</p>"
            "<table class='tbl'><tr><th>Property of the spring</th><th>Why it matters</th></tr>"
            "<tr><td>It <b>deforms elastically</b></td><td>so it <b>returns to its original length</b> when the force is removed, and the pointer goes back to zero ready for the next reading</td></tr>"
            "<tr><td>Its extension (or compression) is <b>directly proportional to the force</b></td><td>so the instrument has a <b>linear scale</b>: equal steps of force are equal distances apart, which makes it easy to calibrate</td></tr></table>"
            "<p>Both are true only while the spring is not stretched past its limit of proportionality "
            "(<a href='#aqa-forces/hooke-nn'>Hooke's law</a>).</p>"
            "<p>A kitchen or laboratory balance gives a reading in grams or kilograms. To get the weight, change the reading to kilograms and use $W = mg$ with the value of $g$ in the question. "
            "A large force may be given in kilonewtons: $1 \\text{ kN} = 1000$ N.</p>",
        ),
        worked(
            "The mean weight of one object",
            "A balance reads " + fmt(com_w_mass) + " kg when " + str(com_w_n) + " plums are placed on it. "
            "Gravitational field strength = 9.8 N/kg. Calculate the mean weight of one plum. (3 marks)",
            [
                r"Mass of one plum $= \dfrac{" + fmt(com_w_mass) + "}{" + str(com_w_n) + "} = " + fmt(com_w_each) + "$ kg.",
                r"$W = m\,g = " + fmt(com_w_each) + r" \times 9.8$",
                r"$W = " + fmt(com_w_weight) + "$ N.",
                "You can also find the weight of all " + str(com_w_n) + " plums first and then divide by " + str(com_w_n) + ". The answer is the same.",
            ],
        ),
        practice("Centre of mass and weight", [
            written("aq-fo-com-q1", "What is meant by the centre of mass of an object? (1)",
                    marks(["The <b>point at which the weight</b> of the object <b>may be considered to act</b>. "
                           "(Also a full answer: the point where the mass of the object appears to be concentrated.)"]), lines=2),
            choice("aq-fo-com-q2", "A uniform metre rule is 100 cm long. Where is its centre of mass?",
                   ["At the 0 cm mark", "At the 25 cm mark", "At the 50 cm mark", "At the 100 cm mark"], 2,
                   "The rule is uniform, so its mass is spread evenly along its length and the centre of mass is at the middle."),
            numeric("aq-fo-com-q3", "A balance reads " + str(com_q3_grams) + " g when " + str(com_q3_n) + " eggs are placed on it. "
                    "Gravitational field strength = 9.8 N/kg. Calculate the mean weight of one egg.",
                    com_q3_weight, "N", "Change the reading to kilograms and share it between the eggs before you use $W = mg$.",
                    [r"$" + str(com_q3_grams) + r" \text{ g} = " + fmt(com_q3_grams / 1000) + "$ kg.",
                     r"Mass of one egg $= \dfrac{" + fmt(com_q3_grams / 1000) + "}{" + str(com_q3_n) + "} = " + fmt(com_q3_each) + "$ kg."]
                    + ewau(r"W = m\,g", "W = " + fmt(com_q3_each) + r" \times 9.8", fmt(com_q3_weight), "N")),
            numeric("aq-fo-com-q4", "A crane lifts a load. The force meter on the crane reads " + str(com_q4_kn) + " kN, which is the weight of the load. "
                    "Gravitational field strength = 9.8 N/kg. Calculate the mass of the load. Give your answer to 2 significant figures.",
                    com_q4_mass, "kg", "Kilonewtons to newtons first. Then rearrange $W = mg$.",
                    [r"$" + str(com_q4_kn) + r" \text{ kN} = " + tex(com_q4_kn * 1000) + "$ N.",
                     r"$" + tex(com_q4_kn * 1000) + r" = m \times 9.8$",
                     r"$m = \dfrac{" + tex(com_q4_kn * 1000) + "}{9.8} = " + tex(round(com_q4_exact, 1)) + "$ kg.",
                     r"To 2 significant figures: $m = " + tex(com_q4_mass) + "$ kg."],
                    tolerance=0.01),
            written("aq-fo-com-q5", "A newtonmeter contains a spring. Explain one property of the spring that makes it suitable for use in a newtonmeter. (2)",
                    "<p>Either of these pairs scores both marks.</p>" +
                    marks(["The spring <b>deforms elastically</b>, so it <b>returns to its original length</b> when the force is removed.",
                           "<b>Or:</b> the extension is <b>directly proportional to the force</b>, so the newtonmeter has a <b>linear scale</b> (it is easy to calibrate)."]), lines=3),
            choice("aq-fo-com-q6", "Which instrument measures the weight of an object directly?",
                   ["A metre rule", "A newtonmeter", "A measuring cylinder", "A stopwatch"], 1,
                   "A newtonmeter is a calibrated spring-balance. Its scale is in newtons, so it reads a force, and the force on a hanging object at rest is its weight."),
            numeric("aq-fo-com-q7", "An apple of mass 250 g hangs at rest from a newtonmeter. Gravitational field strength = 9.8 N/kg. Calculate the reading on the newtonmeter.",
                    com_q7_weight, "N", "The newtonmeter reads the weight. The mass must be in kilograms.",
                    [r"$250 \text{ g} = 0.25$ kg."] + ewau(r"W = m\,g", r"W = 0.25 \times 9.8", fmt(com_q7_weight), "N")),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "weight"
SECTIONS.append(s)

FACTS += [
    fact("What is meant by the centre of mass of an object?", "The point at which the weight of the object may be considered to act.", COM),
    fact("Where is the centre of mass of a uniform beam?", "At the middle of its length.", COM),
    fact("What is weight measured with?", "A calibrated spring-balance (a newtonmeter).", COM),
    fact("A newtonmeter spring deforms elastically. Why does that matter?", "It returns to its original length when the force is removed, so the pointer goes back to zero.", COM),
    fact("Why does a newtonmeter have a linear (evenly spaced) scale?", "The extension of its spring is directly proportional to the force on it.", COM),
    fact("A balance reads in grams. What must you do before using $W = mg$?", "Change the reading to kilograms (divide by 1000), and use the value of $g$ given in the question.", COM),
]


# =====================================================================
# F2 · Inertia (Higher tier)
# =====================================================================

INERTIA = "aq-forces-inertia"

in_force = 120
in_adult, in_child = 80, 40
in_a_adult = sf(in_force / in_adult)
in_a_child = sf(in_force / in_child)

s = section(
    INERTIA, "nn", "Inertia", "4.5.6.2.1",
    equations=[r"\text{inertia: the tendency to continue at rest or in uniform motion}"],
    blurb="Objects keep doing what they are already doing. That tendency has a name, and the definition is worth a mark.",
    tags=["H"],
    checklist=[
        "State what is meant by inertia",
        "Link inertia to Newton's first law",
        "Explain why an object with more mass is harder to start, stop or turn",
    ],
    parts=[
        explain(
            "What inertia is",
            "<p><b>Inertia</b> is <b>the tendency of an object to continue in its state of rest or of uniform motion</b>.</p>"
            "<p>\"Uniform motion\" means a constant velocity: the same speed in the same direction. "
            "So inertia is Newton's first law seen from the object's side. With no resultant force an object at rest stays at rest and a moving object keeps the same velocity "
            "(<a href='#aqa-forces/newton-first'>Newton's first law and resultant force</a>).</p>"
            "<p>An AQA mark scheme gave the mark for \"the tendency of an object to continue in its state of rest or motion\", and also allowed \"how difficult it is to change the velocity of an object\".</p>"
            "<table class='tbl'><tr><th>What you see</th><th>The inertia explanation</th></tr>"
            "<tr><td>A bus brakes and the standing passengers lurch forwards</td><td>the passengers tend to continue moving at the velocity they had; the braking force acts on the bus, and only friction from the floor acts on them</td></tr>"
            "<tr><td>A bus pulls away and the passengers seem to fall backwards</td><td>the passengers tend to stay at rest while the bus accelerates forwards under them</td></tr>"
            "<tr><td>A loaded trolley is harder to get moving than an empty one, and harder to stop</td><td>the loaded trolley has more mass, so it has more inertia</td></tr></table>"
            "<p><b>More mass means more inertia.</b> The same resultant force changes the velocity of a large mass more slowly than the velocity of a small mass. "
            "The measure of this is the <b>inertial mass</b>, which has its own section: "
            "<a href='#aqa-forces/inertial-mass'>Inertial mass</a>.</p>"
            "<p>Inertia is not a force. Do not write that \"the force of inertia pushes the passenger forwards\". Nothing pushes the passenger forwards: the passenger carries on, and the bus slows down.</p>",
        ),
        worked(
            "Two masses, one force",
            "A lorry has a mass of 12 000 kg and a car has a mass of 1200 kg. (a) What is inertia? (b) Explain which vehicle has more inertia. "
            "(c) The same resultant force acts on each vehicle. Compare their accelerations. (4 marks)",
            [
                "<b>(a)</b> Inertia is the tendency of an object to continue in its state of rest or of uniform motion.",
                "<b>(b)</b> The lorry. It has the greater mass, so it is more difficult to change its velocity.",
                r"<b>(c)</b> From $F = m\,a$, the acceleration is $a = \dfrac{F}{m}$. The force is the same and the lorry has 10 times the mass, so the lorry has <b>one tenth</b> of the car's acceleration.",
            ],
        ),
        practice("Inertia", [
            written("aq-fo-in-q1", "What is inertia? (1)",
                    marks(["The <b>tendency of an object to continue in its state of rest or of uniform motion</b>. "
                           "(Also a full answer: how difficult it is to change the velocity of an object.)"]), lines=2),
            choice("aq-fo-in-q2", "Which of these has the most inertia?",
                   ["A 60 kg cyclist moving at 10 m/s", "A 900 kg car parked at the kerb", "A 0.16 kg cricket ball moving at 40 m/s", "A 5 kg bowling ball rolling at 6 m/s"], 1,
                   "Inertia depends on mass, not on speed. The car has the greatest mass, so its velocity is the most difficult to change, even though it is at rest."),
            written("aq-fo-in-q3", "A passenger stands on a moving bus. The bus brakes suddenly and the passenger lurches forwards. Use the idea of inertia to explain why. (2)",
                    marks(["The passenger has inertia: she <b>tends to continue moving at the same velocity</b> she had before the bus braked.",
                           "The braking force acts on the <b>bus</b>, so the bus slows down. No force that size acts on the passenger, so she moves forwards relative to the bus."]), lines=3),
            group("aq-fo-in-q4", "An adult of mass " + str(in_adult) + " kg and a child of mass " + str(in_child) + " kg each sit on a sledge on level ice. Each is pushed in a straight line, and the resultant force on each is " + str(in_force) + " N. Ignore the mass of the sledges.", [
                numeric("aq-fo-in-q4a", "Calculate the acceleration of the adult.", in_a_adult, "m/s²", "Rearrange $F = ma$.",
                        ewau(r"a = \dfrac{F}{m}", r"a = \dfrac{" + str(in_force) + "}{" + str(in_adult) + "}", fmt(in_a_adult), "m/s²"), label="a"),
                numeric("aq-fo-in-q4b", "Calculate the acceleration of the child.", in_a_child, "m/s²", "The same force on half the mass.",
                        ewau(r"a = \dfrac{F}{m}", r"a = \dfrac{" + str(in_force) + "}{" + str(in_child) + "}", fmt(in_a_child), "m/s²"), label="b"),
                choice("aq-fo-in-q4c", "Which person has more inertia?",
                       ["The adult", "The child", "They have the same inertia", "Neither has any inertia until they move"], 0,
                       "The adult has twice the mass, and the same force gives the adult half the acceleration. The adult's velocity is harder to change, so the adult has more inertia.", label="c"),
            ]),
            choice("aq-fo-in-q5", "A space probe is far from any star or planet with its engines off. It is moving at 15 km/s. What happens to its motion?",
                   ["It gradually slows down and stops", "It carries on at 15 km/s in a straight line", "It speeds up", "It stops at once"], 1,
                   "There is no resultant force on the probe, so it continues in its state of uniform motion. That tendency is its inertia."),
            choice("aq-fo-in-q6", "A 1000 kg buggy is taken from the Earth to the Moon. What happens to its inertia?",
                   ["It falls to about one sixth", "It becomes zero", "It stays the same", "It becomes six times larger"], 2,
                   "Inertia depends on the mass, and the mass is the same on the Moon. The weight falls to about one sixth, but the buggy is just as hard to start and stop."),
        ]),
    ],
)
s["subtopic"] = ["s6"]
s["after"] = "newton-first"
SECTIONS.append(s)

FACTS += [
    fact("What is inertia? (Higher)", "The tendency of an object to continue in its state of rest or of uniform motion.", INERTIA),
    fact("Which has more inertia: a 2 kg mass at rest or a 1 kg mass moving fast? (Higher)", "The 2 kg mass. Inertia depends on mass, not on speed.", INERTIA),
    fact("Is inertia a force? (Higher)", "No. It is the tendency of an object to keep its velocity; a resultant force is needed to change that velocity.", INERTIA),
    fact("A bus brakes and a standing passenger lurches forwards. Why? (Higher)", "The passenger tends to continue at the velocity she had (inertia); the braking force acts on the bus, not on her.", INERTIA),
]


# =====================================================================
# F3 · Braking
# =====================================================================

BRAKING = "aq-forces-braking"

# worked example: a tram braking in two stages
br_w_mass = 40000
br_w_points = [[0, 24], [20, 12], [60, 0]]
br_w_d1 = sf((24 - 12) / 20)          # 0.6
br_w_d2 = sf((12 - 0) / 40)           # 0.3
br_w_f1 = sf(br_w_mass * br_w_d1)
br_w_f2 = sf(br_w_mass * br_w_d2)
graph_br_w = graph(
    axis("time in s", 60, 10), axis("velocity in m/s", 24, 4),
    [line(br_w_points)],
    "Velocity–time graph for a tram: a straight line from 24 m/s at 0 s down to 12 m/s at 20 s, then a less steep straight line down to zero at 60 s",
)

# practice: a lorry braking gently, then hard
br_q_mass = 12000
br_q_points = [[0, 30], [40, 20], [60, 0]]
br_q_d1 = sf((30 - 20) / 40)          # 0.25
br_q_d2 = sf((20 - 0) / 20)           # 1.0
br_q_force = sf(br_q_mass * br_q_d2)
graph_br_q = graph(
    axis("time in s", 60, 10), axis("velocity in m/s", 30, 5),
    [line(br_q_points)],
    "Velocity–time graph for a lorry: a straight line from 30 m/s at 0 s down to 20 m/s at 40 s, then a steeper straight line down to zero at 60 s",
)

# estimate (Higher): a car on a motorway
br_e_mass, br_e_speed, br_e_dist = 1500, 30, 75
br_e_ek = 0.5 * br_e_mass * br_e_speed ** 2
br_e_force = sf(br_e_ek / br_e_dist, 2)

# the two routes: a train
br_t_mass, br_t_speed, br_t_force = 180000, 40, 240000
br_t_a = br_t_force / br_t_mass
br_t_ek = 0.5 * br_t_mass * br_t_speed ** 2
br_t_s = sf(br_t_ek / br_t_force)
assert abs(br_t_speed ** 2 / (2 * br_t_a) - br_t_s) < 1e-6

s = section(
    BRAKING, "tricky", "Braking: work done, hot brakes and large decelerations", "4.5.6.3.4",
    equations=[r"W = F\,s", r"E_k = \tfrac{1}{2}\,m\,v^2", r"F = m\,a"],
    blurb="Three answers that are marked on particular words: why brakes get hot, what a velocity–time graph says about the braking force, and why braking very hard is dangerous.",
    checklist=[
        "Explain why the temperature of the brakes increases, starting from the work done",
        "Link the gradient of a velocity–time graph to the deceleration and then to the braking force",
        "Explain the dangers of large decelerations",
        "Calculate a braking distance or braking force by either route",
        "Higher tier: estimate the braking force on a road vehicle from typical values",
    ],
    parts=[
        explain(
            "Why the brakes get hot",
            "<p>When the driver presses the brake pedal, a friction force acts between the brakes and the wheel. "
            "<b>Work is done by this friction force.</b> The work done reduces the kinetic energy of the vehicle and <b>increases the internal (thermal) energy of the brakes</b>, so the <b>temperature of the brakes increases</b>.</p>"
            "<p>The answer has two marks and they are the two halves of that sentence. An AQA mark scheme gave one mark for \"work is done due to friction (in the brakes)\" and one for \"an increase in the internal / thermal energy (of the brakes)\". "
            "It ignored \"friction\" on its own, so the word friction needs the words <b>work is done</b> beside it.</p>"
            "<p>The link between this and the braking distance is in <a href='#aqa-forces/braking-v-squared'>Braking distance and speed squared</a>.</p>",
        ),
        explain(
            "Speed, braking force and deceleration",
            "<table class='tbl'><tr><th>Statement</th><th>Reason</th></tr>"
            "<tr><td>The greater the speed, the greater the braking force needed to stop in a certain distance</td>"
            "<td>there is more kinetic energy to remove, and work done $= F\\,s$; with $s$ fixed, $F$ must be larger</td></tr>"
            "<tr><td>The greater the braking force, the greater the deceleration</td>"
            "<td>$F = m\\,a$: for the same mass, a larger force gives a larger deceleration</td></tr>"
            "<tr><td>On a velocity–time graph, a steeper line means a larger braking force</td>"
            "<td>the gradient is the deceleration, and the braking force is proportional to it</td></tr></table>"
            "<p><b>Large decelerations are dangerous</b> for two reasons the specification names:</p>"
            "<ul><li>the <b>brakes may overheat</b>: a large braking force does work at a high rate, so the temperature of the brakes rises a long way and they stop working properly;</li>"
            "<li>the driver may <b>lose control</b> of the vehicle: the tyres cannot provide a friction force that large, so the wheels lock and the vehicle skids.</li></ul>"
            "<p>A large deceleration also means a large force on the people inside. That part of the story is in "
            "<a href='#aqa-forces/force-momentum'>Force = change in momentum ÷ time, and safety features</a> (Higher tier, Physics only).</p>"
            "<p><b>Two routes to a braking distance.</b> When a question gives the mass, the speed and a constant braking force, you can find the deceleration from $F = m\\,a$ and then use $v^2 - u^2 = 2\\,a\\,s$. "
            "Or you can find the kinetic energy and set it equal to the work done, $F\\,s$. Both give the same distance. An AQA mark scheme for a 6-mark question of this kind accepted either route.</p>",
        ),
        worked(
            "What the graph says about the braking force",
            "The graph shows the velocity of a tram of mass " + plain(br_w_mass) + " kg as it brakes. "
            "(a) Explain what happens to the braking force as the tram slows down. Use information from the graph. (3 marks) "
            "(b) Determine the maximum deceleration of the tram. (3 marks) (c) Calculate the braking force during the first 20 s.",
            [
                "<b>(a)</b> The <b>gradient is less after 20 s</b> (the line is less steep once the velocity has fallen to 12 m/s)…",
                "…so the <b>deceleration is smaller</b>…",
                "…so the <b>braking force is smaller</b>. Each link starts with \"so\": gradient, then deceleration, then force.",
                r"<b>(b)</b> The maximum deceleration is on the <b>steepest section</b>, from 0 s to 20 s. Gradient $= \dfrac{24 - 12}{20 - 0} = " + fmt(br_w_d1) + "$ m/s². "
                r"(After 20 s it is $\dfrac{12 - 0}{60 - 20} = " + fmt(br_w_d2) + "$ m/s².)",
                r"<b>(c)</b> $F = m\,a = " + tex(br_w_mass) + r" \times " + fmt(br_w_d1) + " = " + tex(br_w_f1) + "$ N. After 20 s the force is half of this, $" + tex(br_w_f2) + "$ N.",
            ],
            graph=graph_br_w,
        ),
        practice("Braking", [
            written("aq-fo-br-q1", "Explain why the temperature of a car's brakes increases as they are used. (2)",
                    mark_scheme([
                        ("Work", "<b>Work is done</b> by the friction force in the brakes. (\"Friction\" on its own does not say this.)"),
                        ("Energy", "This causes an <b>increase in the internal (thermal) energy</b> of the brakes, so their temperature increases."),
                    ]), lines=3),
            choice("aq-fo-br-q2", "A van is travelling faster than usual. The driver must stop in the same distance as usual. What must be true of the braking force?",
                   ["It must be greater", "It must be smaller", "It can be the same", "It must be zero"], 0,
                   "At a greater speed the van has more kinetic energy. The brakes must do more work over the same distance, and work done $= F\\,s$, so the braking force must be greater."),
            written("aq-fo-br-q3", "A driver brakes very hard on a motorway. Explain two dangers of the large deceleration. (2)",
                    marks(["The braking force is large, so the <b>brakes may overheat</b> (a lot of work is done by friction in a short time).",
                           "The driver may <b>lose control</b> of the car, for example the wheels lock and the car skids."]), lines=3),
            group("aq-fo-br-q4", "The graph shows the velocity of a lorry of mass " + plain(br_q_mass) + " kg as it brakes.", [
                choice("aq-fo-br-q4a", "During which part of the journey is the braking force larger?",
                       ["From 0 s to 40 s", "From 40 s to 60 s", "It is the same throughout", "It is zero throughout"], 1,
                       "The line is steeper from 40 s to 60 s, so the deceleration is larger there, so the braking force is larger.", label="a"),
                numeric("aq-fo-br-q4b", "Determine the maximum deceleration of the lorry.", br_q_d2, "m/s²",
                        "Use the steepest section of the line.",
                        ["The steepest section is from 40 s to 60 s.",
                         r"Gradient $= \dfrac{20 - 0}{60 - 40} = \dfrac{20}{20}$",
                         r"Deceleration $= " + fmt(br_q_d2) + "$ m/s². (From 0 s to 40 s it is only $" + fmt(br_q_d1) + "$ m/s².)"], label="b"),
                numeric("aq-fo-br-q4c", "Calculate the braking force on the lorry during this part of the journey.", br_q_force, "N",
                        "Force = mass × deceleration.",
                        ewau(r"F = m\,a", "F = " + tex(br_q_mass) + r" \times " + fmt(br_q_d2), tex(br_q_force), "N"), label="c"),
                written("aq-fo-br-q4d", "Explain what happens to the braking force at 40 s. Use information from the graph. (3)",
                        mark_scheme([
                            ("Gradient", "The <b>gradient is greater after 40 s</b> (the line is steeper)."),
                            ("Deceleration", "So the <b>deceleration is greater</b>."),
                            ("Force", "So the <b>braking force is greater</b>."),
                        ]), lines=3, label="d"),
            ], graph=graph_br_q),
            numeric("aq-fo-br-q5", "A train of mass " + plain(br_t_mass) + " kg travels at " + str(br_t_speed) + " m/s. A constant braking force of " + plain(br_t_force) + " N stops the train. "
                    "Calculate the distance the train travels while the braking force is applied.",
                    br_t_s, "m", "Either find the deceleration and use $v^2 - u^2 = 2as$, or set the kinetic energy equal to the work done.",
                    [r"<b>Route 1.</b> $F = m\,a$: $" + tex(br_t_force) + " = " + tex(br_t_mass) + r" \times a$, so $a = " + fmt(sf(br_t_a)) + "$ m/s² (to 3 s.f.; keep the unrounded value).",
                     r"$v^2 - u^2 = 2\,a\,s$: $0^2 - " + str(br_t_speed) + r"^2 = 2 \times (-" + fmt(sf(br_t_a, 4)) + r") \times s$, so $s = \dfrac{" + tex(br_t_speed ** 2) + r"}{2 \times " + fmt(sf(br_t_a, 4)) + "} = " + fmt(br_t_s) + "$ m.",
                     r"<b>Route 2.</b> $E_k = \tfrac{1}{2}\,m\,v^2 = \tfrac{1}{2} \times " + tex(br_t_mass) + r" \times " + str(br_t_speed) + "^2 = " + tex(int(br_t_ek)) + "$ J.",
                     r"Work done by the brakes $= E_k$: $" + tex(int(br_t_ek)) + " = " + tex(br_t_force) + r" \times s$, so $s = " + fmt(br_t_s) + "$ m. The two routes agree."]),
            numeric("aq-fo-br-q6", "Estimate the braking force needed to stop a family car travelling at motorway speed in a distance of " + str(br_e_dist) + " m. "
                    "Use these typical values: mass of the car " + str(br_e_mass) + " kg, motorway speed " + str(br_e_speed) + " m/s.",
                    br_e_force, "N", "The work done by the brakes is equal to the kinetic energy of the car.",
                    [r"$E_k = \tfrac{1}{2}\,m\,v^2 = \tfrac{1}{2} \times " + str(br_e_mass) + r" \times " + str(br_e_speed) + "^2 = " + tex(int(br_e_ek)) + "$ J.",
                     r"Work done $= F\,s$: $" + tex(int(br_e_ek)) + r" = F \times " + str(br_e_dist) + "$",
                     r"$F = \dfrac{" + tex(int(br_e_ek)) + "}{" + str(br_e_dist) + "} = " + tex(br_e_force) + "$ N.",
                     "That is more than half the weight of the car, which is about 15 000 N. An estimate is given to 1 or 2 significant figures."],
                    tags=["H"]),
            choice("aq-fo-br-q7", "A car skids when the driver brakes too hard. Which statement explains this danger of a large deceleration?",
                   ["The driver may lose control of the car", "The mass of the car increases", "The thinking distance increases", "The kinetic energy of the car increases"], 0,
                   "A large deceleration needs a large braking force. If the tyres cannot grip the road with a force that large, the wheels lock, the car skids and the driver cannot steer it. The other danger is that the brakes overheat."),
        ]),
    ],
)
s["subtopic"] = ["s6"]
s["after"] = "braking-v-squared"
SECTIONS.append(s)

FACTS += [
    fact("Why does the temperature of the brakes increase when a car brakes?", "Work is done by the friction force in the brakes, which increases the internal (thermal) energy of the brakes.", BRAKING),
    fact("\"The brakes get hot because of friction.\" What is missing?", "That work is done by the friction force. Friction on its own does not explain the energy transfer.", BRAKING),
    fact("Name two dangers of a large deceleration.", "The brakes may overheat, and the driver may lose control of the vehicle (it skids).", BRAKING),
    fact("On a velocity–time graph the line gets less steep while a train brakes. What has happened to the braking force?", "It is smaller: a smaller gradient means a smaller deceleration, so a smaller braking force.", BRAKING),
    fact("A vehicle goes faster. What happens to the braking force needed to stop it in the same distance?", "It is greater: there is more kinetic energy to remove and work done $= F\\,s$.", BRAKING),
    fact("Which two routes give a braking distance from mass, speed and braking force?", "$F = m\\,a$ then $v^2 - u^2 = 2\\,a\\,s$; or kinetic energy = work done, $\\tfrac{1}{2}\\,m\\,v^2 = F\\,s$.", BRAKING),
]


# =====================================================================
# F4 · Counting squares under a velocity–time graph (Higher tier)
# =====================================================================

SQUARES = "aq-forces-vt-squares"


def count_squares(fn, x_max, x_step, y_max, y_step):
    """Count the grid squares under a curve the way a student does:
    a square counts when at least half of it is under the line.
    Returns (count by that rule, exact area in squares)."""
    slices = 400
    counted = 0
    exact = 0.0
    columns = int(round(x_max / x_step))
    rows = int(round(y_max / y_step))
    for column in range(columns):
        for row in range(rows):
            y_low = row * y_step
            filled = 0.0
            for index in range(slices):
                x = (column + (index + 0.5) / slices) * x_step
                filled += min(max(fn(x) - y_low, 0.0), y_step) / y_step
            fraction = filled / slices
            exact += fraction
            if fraction >= 0.5:
                counted += 1
    return counted, exact


# worked: a train leaving a station
def sq_w_fn(t):
    return 25 * (1 - exp(-t / 15))


sq_w_count, sq_w_exact = count_squares(sq_w_fn, 60, 10, 30, 5)
sq_w_value = 10 * 5
sq_w_distance = sq_w_count * sq_w_value
graph_sq_w = graph(
    axis("time in s", 60, 10, minor=1), axis("velocity in m/s", 30, 5, minor=1),
    [curve(sample(sq_w_fn, 0, 60, 16))],
    "Velocity–time graph for a train: a curve rising from zero, steep at first and levelling off near 25 m/s by 60 s, on a grid of squares 10 s wide and 5 m/s tall",
    shade_list=[shade(0, 0, 60)],
)


# practice 1: a tram slowing down
def sq_a_fn(t):
    return 20 * exp(-t / 12)


sq_a_count, sq_a_exact = count_squares(sq_a_fn, 40, 5, 20, 2)
sq_a_value = 5 * 2
sq_a_distance = sq_a_count * sq_a_value
graph_sq_a = graph(
    axis("time in s", 40, 5, minor=1), axis("velocity in m/s", 20, 2, minor=1),
    [curve(sample(sq_a_fn, 0, 40, 17))],
    "Velocity–time graph for a tram: a curve falling from 20 m/s at 0 s, steep at first and flattening to under 1 m/s by 40 s, on a grid of squares 5 s wide and 2 m/s tall",
    shade_list=[shade(0, 0, 40)],
)


# practice 2: a cyclist who speeds up and slows down again
def sq_b_fn(t):
    return 9 * sin(pi * t / 20)


sq_b_count, sq_b_exact = count_squares(sq_b_fn, 20, 2, 10, 2)
sq_b_value = 2 * 2
sq_b_distance = sq_b_count * sq_b_value
graph_sq_b = graph(
    axis("time in s", 20, 2, minor=1), axis("velocity in m/s", 10, 2, minor=1),
    [curve(sample(sq_b_fn, 0, 20, 17))],
    "Velocity–time graph for a cyclist: a smooth hump rising from zero to 9 m/s at 10 s and falling back to zero at 20 s, on a grid of squares 2 s wide and 2 m/s tall",
    shade_list=[shade(0, 0, 20)],
)

# the counts must be close to the true areas, or the question is unfair
for counted_, exact_ in [(sq_w_count, sq_w_exact), (sq_a_count, sq_a_exact), (sq_b_count, sq_b_exact)]:
    assert abs(counted_ - exact_) <= 1.0, (counted_, exact_)

s = section(
    SQUARES, "tricky", "Distance from a curved velocity–time graph: counting squares", "4.5.6.1.5",
    equations=[r"\text{distance} = \text{number of squares} \times \text{value of one square}"],
    blurb="When the line on a velocity–time graph is a curve, the area under it has no simple shape. You count the squares, and the question says \"Estimate\".",
    tags=["H"],
    checklist=[
        "Work out the distance that one square of a velocity–time graph represents",
        "Count the squares under a curved line, dealing sensibly with part squares",
        "Estimate a distance as number of squares × value of one square, and show each step",
    ],
    parts=[
        explain(
            "Three steps, each worth a mark",
            "<p>The distance travelled is the area under a velocity–time graph "
            "(<a href='#aqa-forces/vt-graphs'>Velocity–time graphs</a>). Under a straight line you split the area into rectangles and triangles. "
            "Under a <b>curve</b> you count squares.</p>"
            "<table class='tbl'><tr><th>Step</th><th>What to do</th><th>What to write</th></tr>"
            "<tr><td>1</td><td>Find what <b>one square</b> is worth: its width in seconds × its height in m/s. Read both from the axis scales.</td><td>\"each square represents $10 \\times 5 = 50$ m\"</td></tr>"
            "<tr><td>2</td><td><b>Count the squares</b> under the line. Count every whole square. Count a part square if half or more of it is under the line, and leave it out if less than half is.</td><td>\"number of squares below the line = 23\"</td></tr>"
            "<tr><td>3</td><td><b>Multiply</b> the two.</td><td>\"distance $= 23 \\times 50 = 1150$ m\"</td></tr></table>"
            "<p>Write all three lines. An AQA mark scheme for a 3-mark question of this kind gave one mark for the number of squares, one for the value of each square and one for the distance. "
            "It accepted a count one square either side of its own, because part squares are judged by eye. On the graphs in this section a count two either side is still marked correct.</p>"
            "<p>Two things go wrong. The first is forgetting step 1 and giving the number of squares as the distance. "
            "The second is counting the squares above the line as well as below. A pencil dot in each square as you count it stops you counting one twice.</p>"
            "<p>The answer is an <b>estimate</b> because the part squares do not fit the curve exactly. Smaller squares give a better estimate, since less of the area is in part squares.</p>",
        ),
        worked(
            "A train leaving a station",
            "The graph shows how the velocity of a train changes during the first 60 s of its journey. Estimate the distance the train travels in the 60 s. Show how you work out your answer. (3 marks)",
            [
                r"<b>One square:</b> each square is 10 s wide and 5 m/s tall, so it represents $10 \times 5 = " + str(sq_w_value) + "$ m.",
                "<b>Count:</b> go along the columns from the left, counting whole squares and the part squares that are half or more under the line. "
                "Number of squares below the line = <b>" + str(sq_w_count) + "</b>. (A count one or two either side of this is a fair reading of the graph.)",
                r"<b>Distance:</b> $" + str(sq_w_count) + r" \times " + str(sq_w_value) + " = " + tex(sq_w_distance) + "$ m.",
            ],
            graph=graph_sq_w,
        ),
        practice("Counting squares", [
            choice("aq-fo-sq-q1", "On a velocity–time graph each square is 4 s wide and 5 m/s tall. What does the area of one square represent?",
                   ["A distance of 20 m", "A distance of 9 m", "An acceleration of 1.25 m/s²", "A distance of 0.8 m"], 0,
                   "Area under a velocity–time graph is distance: $4 \\times 5 = 20$ m for each square. Dividing 5 by 4 would give a gradient, which is an acceleration."),
            group("aq-fo-sq-q2", "The graph shows the velocity of a tram as it slows down over 40 s.", [
                numeric("aq-fo-sq-q2a", "Calculate the distance that one square of the grid represents.", sq_a_value, "m",
                        "Width of a square in seconds × height of a square in m/s.",
                        [r"Each square is 5 s wide and 2 m/s tall.", r"$5 \times 2 = " + str(sq_a_value) + "$ m."], label="a"),
                numeric("aq-fo-sq-q2b", "Estimate the distance the tram travels in the 40 s.", sq_a_distance, "m",
                        "Count the squares under the curve, then multiply by your answer to part (a).",
                        ["Number of squares below the line = " + str(sq_a_count) + " (a count one or two either side is a fair reading).",
                         r"Distance $= " + str(sq_a_count) + r" \times " + str(sq_a_value) + " = " + str(sq_a_distance) + "$ m."],
                        tolerance=0.1, label="b"),
            ], graph=graph_sq_a),
            group("aq-fo-sq-q3", "The graph shows the velocity of a cyclist who sets off from one set of traffic lights and stops at the next.", [
                numeric("aq-fo-sq-q3a", "Estimate the distance between the two sets of traffic lights.", sq_b_distance, "m",
                        "Find what one square is worth first.",
                        [r"One square represents $2 \times 2 = " + str(sq_b_value) + "$ m.",
                         "Number of squares below the line = " + str(sq_b_count) + " (a count one or two either side is a fair reading).",
                         r"Distance $= " + str(sq_b_count) + r" \times " + str(sq_b_value) + " = " + str(sq_b_distance) + "$ m."],
                        tolerance=0.1, label="a"),
                written("aq-fo-sq-q3b", "Explain why your answer is an estimate. (1)",
                        marks(["The line is a curve, so some squares are only <b>partly under the line</b> and have to be <b>judged by eye</b>."]), lines=2, label="b"),
                choice("aq-fo-sq-q3c", "The same graph is redrawn on a grid with squares 1 s wide and 1 m/s tall. How does this change the estimate?",
                       ["It is likely to be closer to the true distance", "It is likely to be further from the true distance", "It makes the true distance four times larger", "It makes no difference at all"], 0,
                       "With smaller squares, less of the area lies in part squares, so less of it has to be judged by eye. Each small square represents 1 m, and there are about four times as many to count.", label="c"),
            ], graph=graph_sq_b),
            written("aq-fo-sq-q4", "The velocity–time graph for a car is a curve. Describe how to use the graph to estimate the distance the car travels. (3)",
                    mark_scheme([
                        ("Count", "<b>Count the squares</b> under the line (counting a part square if half or more of it is under the line)."),
                        ("One square", "Work out the <b>distance one square represents</b>: its width in seconds × its height in m/s."),
                        ("Multiply", "Distance = <b>number of squares × value of one square</b>."),
                    ]), lines=4),
            choice("aq-fo-sq-q5", "A student counts 18 squares under a velocity–time curve. Each square is 20 s wide and 5 m/s tall. What is the student's estimate of the distance?",
                   ["18 m", "450 m", "1800 m", "72 m"], 2,
                   "One square represents $20 \\times 5 = 100$ m, so 18 squares represent $18 \\times 100 = 1800$ m. The number of squares on its own is not a distance."),
        ]),
    ],
)
s["subtopic"] = ["s6"]
s["after"] = "curved-graphs"
SECTIONS.append(s)

FACTS += [
    fact("How do you find a distance from a curved velocity–time graph? (Higher)", "Count the squares under the line, then multiply by the distance one square represents.", SQUARES),
    fact("How do you find what one square of a velocity–time graph represents? (Higher)", "Its width in seconds × its height in m/s. The answer is a distance in metres.", SQUARES),
    fact("When counting squares, what do you do with a part square? (Higher)", "Count it if half or more of it is under the line; leave it out if less than half is.", SQUARES),
    fact("A question on a curved velocity–time graph says \"Estimate the distance\". What method does it want? (Higher)", "Counting squares under the line, with the working shown: number of squares, value of one square, distance.", SQUARES),
]


# =====================================================================
# F5 · Required practical 7 with a stopwatch and a ruler
# =====================================================================

RP7 = "aq-forces-rp7-stopwatch"

rp_w_s, rp_w_t = 1.20, 1.5
rp_w_mean = rp_w_s / rp_w_t
rp_w_max = 2 * rp_w_mean
rp_w_a = sf(rp_w_max / rp_w_t)

rp_w_vals = [2.14, 2.22, 2.18]
rp_w_range = round(max(rp_w_vals) - min(rp_w_vals), 2)
rp_w_unc = round(rp_w_range / 2, 2)

rp_q_s, rp_q_t = 0.90, 1.2
rp_q_mean = sf(rp_q_s / rp_q_t)
rp_q_max = sf(2 * rp_q_s / rp_q_t)
rp_q_a = sf(2 * rp_q_s / rp_q_t / rp_q_t)

rp_u_vals = [1.52, 1.48, 1.58]
rp_u_range = round(max(rp_u_vals) - min(rp_u_vals), 2)
rp_u_unc = round(rp_u_range / 2, 2)
rp_u_mean = sf(sum(rp_u_vals) / 3)

s = section(
    RP7, "tricky", "Required practical 7 with a stopwatch and a ruler", "4.5.6.2.2 · RP 7",
    equations=[r"\text{mean velocity} = \dfrac{s}{t}", r"\text{final velocity} = 2 \times \text{mean velocity}", r"a = \dfrac{\Delta v}{t}", r"\text{uncertainty} = \pm\tfrac{1}{2} \times \text{range}"],
    blurb="The same trolley and hanging masses, but timed by hand over a measured distance. The questions are short: name the force, find the acceleration, give the uncertainty, and say what tilting the runway does.",
    checklist=[
        "Name the force that acts through the string, and a control variable",
        "Describe how to calculate the acceleration from the distance travelled and the time taken",
        "Calculate the uncertainty in repeated values as half the range",
        "Higher tier: explain how raising one end of the runway changes the acceleration",
    ],
    parts=[
        explain(
            "The force, and what is kept the same",
            "<p>The method with light gates is in <a href='#aqa-forces/trolley-practical'>Required practical: force, mass and acceleration</a>. "
            "This section is the version with a <b>stopwatch</b> and a <b>metre rule</b>, and the short questions that go with it.</p>"
            "<table class='tbl'><tr><th>Question</th><th>Answer</th></tr>"
            "<tr><td>What name is given to the force that acts through the string?</td><td><b>Tension</b></td></tr>"
            "<tr><td>The force is changed. Give one control variable.</td><td>The <b>(combined) mass of the trolley and the mass hanger</b>. An AQA mark scheme also allowed the mass or the weight of the trolley.</td></tr>"
            "<tr><td>The mass is changed. Give one control variable.</td><td>The force through the string (the weight on the hanger)</td></tr></table>",
        ),
        explain(
            "Acceleration from a distance and a time",
            "<p>The trolley is held still, then released. It moves with a constant acceleration. You measure the <b>distance</b> $s$ it travels along the runway and the <b>time</b> $t$ it takes. Three steps turn these into an acceleration:</p>"
            "<table class='tbl'><tr><th>Step</th><th>In words</th><th>In symbols</th></tr>"
            "<tr><td>1</td><td><b>Divide the distance travelled by the time taken</b> to give the <b>mean velocity</b></td><td>mean velocity $= \\dfrac{s}{t}$</td></tr>"
            "<tr><td>2</td><td><b>Double the mean velocity</b> to give the <b>maximum (final) velocity</b></td><td>$v = 2 \\times \\dfrac{s}{t}$</td></tr>"
            "<tr><td>3</td><td><b>Divide the change in velocity by the time taken</b> to give the acceleration</td><td>$a = \\dfrac{\\Delta v}{t} = \\dfrac{v - 0}{t}$</td></tr></table>"
            "<p><b>Why double?</b> The trolley starts from rest and gains velocity at a steady rate, so its mean velocity is half way between zero and its final velocity. The final velocity is twice the mean.</p>"
            "<p>The mistake to avoid is stopping after step 1 and dividing the mean velocity by the time. That gives half the real acceleration.</p>"
            "<p>An AQA mark scheme gave one mark for each of the three steps. It allowed \"speed\" for \"velocity\" throughout.</p>",
        ),
        explain(
            "Uncertainty, and tilting the runway",
            "<p><b>Uncertainty.</b> The trolley is released several times with the same force, and the values of acceleration differ a little. The uncertainty is <b>half the range</b>:</p>"
            "$$\\text{uncertainty} = \\pm\\,\\dfrac{\\text{largest value} - \\text{smallest value}}{2}$$"
            "<p>The answer line reads \"Uncertainty = ± … m/s²\". It has the same unit as the readings.</p>"
            "<p><b>Raising one end of the runway (Higher tier).</b> Suppose the end the trolley starts from is raised, and the force through the string stays the same. "
            "The runway now slopes down towards the pulley. A <b>component of the weight of the trolley acts parallel to the runway</b>, down the slope. "
            "This adds to the tension, so the <b>resultant force increases</b> and the <b>acceleration increases</b>.</p>"
            "<p>An AQA mark scheme also allowed the same answer told with energy: work is done in raising the trolley, so it gains gravitational potential energy, and this is transferred to kinetic energy as the trolley runs down, increasing its final velocity and its acceleration.</p>"
            "<p>A small tilt is sometimes used on purpose to compensate for friction. That is in "
            "<a href='#aqa-forces/trolley-practical-analysis'>Required practical: the analysis</a>.</p>",
        ),
        worked(
            "From a ruler and a stopwatch to an acceleration",
            "A trolley is released from rest. It travels " + "%.2f" % rp_w_s + " m along the runway in " + fmt(rp_w_t) + " s with a constant acceleration. "
            "(a) Calculate the acceleration. (b) The student repeats the run and calculates three values of acceleration with a larger force: "
            + ", ".join("%.2f" % v for v in rp_w_vals) + " m/s². Calculate the uncertainty in these values.",
            [
                r"<b>(a)</b> Mean velocity $= \dfrac{s}{t} = \dfrac{" + "%.2f" % rp_w_s + "}{" + fmt(rp_w_t) + "} = " + "%.2f" % rp_w_mean + "$ m/s.",
                r"Final velocity $= 2 \times " + "%.2f" % rp_w_mean + " = " + "%.2f" % rp_w_max + "$ m/s.",
                r"$a = \dfrac{\Delta v}{t} = \dfrac{" + "%.2f" % rp_w_max + " - 0}{" + fmt(rp_w_t) + "} = " + fmt(rp_w_a) + "$ m/s² (to 3 s.f.).",
                r"<b>(b)</b> Range $= " + "%.2f" % max(rp_w_vals) + " - " + "%.2f" % min(rp_w_vals) + " = " + "%.2f" % rp_w_range + "$ m/s².",
                r"Uncertainty $= \pm\,\dfrac{" + "%.2f" % rp_w_range + r"}{2} = \pm " + "%.2f" % rp_w_unc + "$ m/s².",
            ],
        ),
        practice("The practical with a stopwatch", [
            choice("aq-fo-rp-q1", "A string joins the trolley to the mass hanger. What name is given to the force that acts through the string?",
                   ["Tension", "Upthrust", "Normal contact force", "Air resistance"], 0,
                   "The force in a stretched string, rope or cable is called tension."),
            choice("aq-fo-rp-q2", "A student investigates how the acceleration of the trolley varies with the resultant force. Which of these should be a control variable?",
                   ["The combined mass of the trolley and the mass hanger", "The acceleration of the trolley", "The force through the string", "The time taken by the trolley"], 0,
                   "The force is the independent variable and the acceleration is the dependent variable. The mass being accelerated must stay the same, which is why masses are moved from the trolley to the hanger."),
            group("aq-fo-rp-q3", "A trolley is released from rest and travels " + "%.2f" % rp_q_s + " m along a runway in " + fmt(rp_q_t) + " s with a constant acceleration.", [
                numeric("aq-fo-rp-q3a", "Calculate the mean velocity of the trolley.", rp_q_mean, "m/s", "Distance travelled ÷ time taken.",
                        [r"Mean velocity $= \dfrac{s}{t} = \dfrac{" + "%.2f" % rp_q_s + "}{" + fmt(rp_q_t) + "} = " + fmt(rp_q_mean) + "$ m/s."], label="a"),
                numeric("aq-fo-rp-q3b", "Calculate the velocity of the trolley at the end of the " + "%.2f" % rp_q_s + " m.", rp_q_max, "m/s", "How does the mean velocity compare with the final velocity when the trolley starts from rest?",
                        [r"Final velocity $= 2 \times " + fmt(rp_q_mean) + " = " + fmt(rp_q_max) + "$ m/s."], label="b"),
                numeric("aq-fo-rp-q3c", "Calculate the acceleration of the trolley.", rp_q_a, "m/s²", "Change in velocity ÷ time taken.",
                        ewau(r"a = \dfrac{\Delta v}{t}", r"a = \dfrac{" + fmt(rp_q_max) + " - 0}{" + fmt(rp_q_t) + "}", fmt(rp_q_a), "m/s²"), label="c"),
            ]),
            written("aq-fo-rp-q4", "A student releases a trolley from rest and records the time it takes to travel a measured distance along the runway. "
                    "The acceleration is constant. Describe how the acceleration can be calculated from the time taken and the distance travelled. (3)",
                    mark_scheme([
                        ("Mean velocity", "<b>Divide the distance travelled by the time taken</b> to give the mean velocity."),
                        ("Final velocity", "<b>Double the mean velocity</b> to give the maximum (final) velocity."),
                        ("Acceleration", "<b>Divide the change in velocity by the time taken</b> to give the acceleration."),
                    ]), lines=4),
            group("aq-fo-rp-q5", "With one force on the hanger, a student releases the trolley three times and calculates these values of acceleration: "
                  + ", ".join("%.2f" % v for v in rp_u_vals) + " m/s².", [
                numeric("aq-fo-rp-q5a", "Calculate the uncertainty in the values of acceleration. Give the size of the uncertainty, without the ± sign.", rp_u_unc, "m/s²",
                        "Half the range.",
                        [r"Range $= " + "%.2f" % max(rp_u_vals) + " - " + "%.2f" % min(rp_u_vals) + " = " + "%.2f" % rp_u_range + "$ m/s².",
                         r"Uncertainty $= \pm\,\dfrac{" + "%.2f" % rp_u_range + r"}{2} = \pm " + "%.2f" % rp_u_unc + "$ m/s²."], label="a"),
                numeric("aq-fo-rp-q5b", "Calculate the mean acceleration. Give your answer to 3 significant figures.", rp_u_mean, "m/s²",
                        "Add the three values and divide by 3.",
                        [r"Mean $= \dfrac{" + " + ".join("%.2f" % v for v in rp_u_vals) + "}{3} = \\dfrac{" + "%.2f" % sum(rp_u_vals) + "}{3}$",
                         r"Mean $= " + fmt(rp_u_mean) + "$ m/s² (to 3 s.f.)."], label="b"),
            ]),
            written("aq-fo-rp-q6", "The end of the runway that the trolley starts from is raised. The force through the string stays the same. Explain how the acceleration of the trolley is affected. (2)",
                    mark_scheme([
                        ("Component", "A <b>component of the weight of the trolley</b> now acts <b>parallel to the runway</b> (down the slope)."),
                        ("Result", "So the <b>resultant force increases</b>, so the <b>acceleration increases</b>."),
                    ], extra=["The same two marks can be told with energy: work is done in raising the trolley, so it gains gravitational potential energy; this is transferred to kinetic energy, increasing the final velocity and the acceleration."]),
                    lines=3, tags=["H"]),
            choice("aq-fo-rp-q7", "A trolley starts from rest with a constant acceleration. Its mean velocity over the run is 0.60 m/s. What is its velocity at the end of the run?",
                   ["0.30 m/s", "0.60 m/s", "1.2 m/s", "0.36 m/s"], 2,
                   "Starting from rest with a constant acceleration, the mean velocity is half the final velocity, so the final velocity is $2 \\times 0.60 = 1.2$ m/s."),
        ]),
    ],
)
s["subtopic"] = ["s6"]
s["after"] = "planning-trolley"
SECTIONS.append(s)

FACTS += [
    fact("In the trolley practical, what name is given to the force that acts through the string?", "Tension.", RP7),
    fact("Trolley practical, force is varied: name a control variable.", "The combined mass of the trolley and the mass hanger.", RP7),
    fact("A trolley starts from rest. How do you get its acceleration from the distance and the time?", "Distance ÷ time gives the mean velocity; double it for the final velocity; divide that change in velocity by the time.", RP7),
    fact("Why is the final velocity twice the mean velocity for a trolley released from rest?", "With a constant acceleration from rest, the mean velocity is half way between zero and the final velocity.", RP7),
    fact("How do you calculate the uncertainty in a set of repeated values?", "Half the range: (largest − smallest) ÷ 2, written with a ± sign and the unit.", RP7),
    fact("The starting end of the runway is raised. Why does the trolley's acceleration increase? (Higher)", "A component of the trolley's weight acts parallel to the runway, so the resultant force increases.", RP7),
]


# =====================================================================
# F6 · Resting on the bottom of a liquid; connected tubes (H, P)
# =====================================================================

BOTTOM = "aq-forces-resting-on-bottom"

bt_w_weight, bt_w_up = 180, 75
bt_w_normal = bt_w_weight - bt_w_up

bt_q2_weight, bt_q2_up = 54, 21
bt_q2_normal = bt_q2_weight - bt_q2_up

bt_q3_mass, bt_q3_normal = 4.0, 24.5
bt_q3_weight = sf(bt_q3_mass * G)
bt_q3_up = sf(bt_q3_mass * G - bt_q3_normal)


def bottom_svg():
    svg = ""
    x0, y0, w, h = 40, 30, 280, 190
    svg += "<rect x='%d' y='%d' width='%d' height='%d' style='fill:%s;fill-opacity:0.15'/>" % (x0, y0 + 14, w, h - 14, ACCENT)
    svg += solid(x0, y0, x0, y0 + h, INK, 2.4)
    svg += solid(x0, y0 + h, x0 + w, y0 + h, INK, 2.4)
    svg += solid(x0 + w, y0 + h, x0 + w, y0, INK, 2.4)
    svg += text(x0 + 46, y0 + 34, "liquid", 11, INK2)
    bx, by, bw, bh = 140, 170, 80, 50
    svg += box(bx, by, bw, bh, "var(--line)", 0.7)
    svg += text(180, 250, "the object rests on the bottom", 11, INK2)
    # right: the three forces
    svg += text(480, 24, "forces on the object", 12, INK, weight="bold")
    svg += box(440, 110, 80, 50, "var(--line)", 0.7)
    svg += arrow(462, 110, 462, 62, ACCENT, 2.6)
    svg += text(454, 80, "upthrust", 11, ACCENT, anchor="end")
    svg += arrow(498, 110, 498, 76, INK2, 2.6)
    svg += text(506, 80, "normal contact", 11, INK2, anchor="start")
    svg += text(506, 94, "force", 11, INK2, anchor="start")
    svg += arrow(480, 160, 480, 242, INK, 2.6)
    svg += text(490, 226, "weight", 11, INK, anchor="start")
    svg += text(480, 264, "weight = upthrust + normal contact force", 11, INK2)
    return svg


def tubes_svg():
    svg = ""
    level, base_top, base_bottom = 100, 190, 222
    water = "fill:%s;fill-opacity:0.18" % ACCENT
    wall = "fill:none;stroke:%s;stroke-width:2.2;stroke-linejoin:round" % INK
    # the base trough
    svg += "<rect x='50' y='%d' width='500' height='%d' style='%s'/>" % (base_top, base_bottom - base_top, water)
    svg += solid(50, base_top, 50, base_bottom, INK, 2.2) + solid(50, base_bottom, 550, base_bottom, INK, 2.2) + solid(550, base_bottom, 550, base_top, INK, 2.2)
    top = 36
    # tube 1: narrow and straight
    svg += "<rect x='80' y='%d' width='24' height='%d' style='%s'/>" % (level, base_top - level, water)
    svg += "<polyline points='80,%d 80,%d' style='%s'/><polyline points='104,%d 104,%d' style='%s'/>" % (top, base_top, wall, top, base_top, wall)
    # tube 2: wide and straight
    svg += "<rect x='170' y='%d' width='80' height='%d' style='%s'/>" % (level, base_top - level, water)
    svg += "<polyline points='170,%d 170,%d' style='%s'/><polyline points='250,%d 250,%d' style='%s'/>" % (top, base_top, wall, top, base_top, wall)
    # tube 3: leaning (walls from (310,190)-(370,40) and (340,190)-(400,40))
    def lean(xb, y):
        return xb + (base_top - y) * 60.0 / (base_top - top)
    svg += "<polygon points='310,%d 340,%d %.1f,%d %.1f,%d' style='%s'/>" % (base_top, base_top, lean(340, level), level, lean(310, level), level, water)
    svg += "<polyline points='310,%d 370,%d' style='%s'/><polyline points='340,%d 400,%d' style='%s'/>" % (base_top, top, wall, base_top, top, wall)
    # tube 4: a funnel, narrow at the bottom and wide at the top
    def funnel(side, y):
        return 480 + side * (10 + (base_top - y) * 40.0 / (base_top - top))
    svg += "<polygon points='470,%d 490,%d %.1f,%d %.1f,%d' style='%s'/>" % (base_top, base_top, funnel(1, level), level, funnel(-1, level), level, water)
    svg += "<polyline points='470,%d 430,%d' style='%s'/><polyline points='490,%d 530,%d' style='%s'/>" % (base_top, top, wall, base_top, top, wall)
    # close the top of the trough between the tubes
    for a, b in [(50, 80), (104, 170), (250, 310), (340, 470), (490, 550)]:
        svg += solid(a, base_top, b, base_top, INK, 2.2)
    svg += dashed(40, level, 560, level, INK2)
    svg += text(566, level + 4, "same level", 11, INK2, anchor="start")
    for x, name in [(92, "1"), (210, "2"), (340, "3"), (480, "4")]:
        svg += text(x, 244, "tube " + name, 11, INK2)
    return svg


s = section(
    BOTTOM, "tricky", "Resting on the bottom of a liquid, and the same level in connected tubes", "4.5.5.1.2",
    equations=[r"\text{weight} = \text{upthrust} + \text{normal contact force}", r"p = h\,\rho\,g"],
    blurb="Two short ideas that follow from pressure in a liquid: the three forces on a sunken object that has come to rest, and why a liquid stands at the same height in every tube it can flow between.",
    tags=["H", "P"],
    checklist=[
        "Name the three forces on an object resting on the bottom of a liquid, with their directions",
        "Explain why the object is stationary: weight = upthrust + normal contact force",
        "Calculate one of the three forces from the other two",
        "Draw the level of a liquid in connected tubes of different shapes, and explain it",
    ],
    parts=[
        explain(
            "Three forces, not two",
            diagram(bottom_svg(), 660, 276, "An object at rest on the bottom of a tank: upthrust and normal contact force act upwards, weight acts downwards.") +
            "<p>An object that is denser than the liquid sinks, because its weight is greater than the upthrust "
            "(<a href='#aqa-forces/floating-words'>Floating and sinking: by forces and by density</a>). The story does not end there. When the object reaches the bottom it stops, so the forces on it must balance.</p>"
            "<table class='tbl'><tr><th>Force on the object</th><th>Direction</th><th>From</th></tr>"
            "<tr><td><b>Weight</b></td><td>downwards</td><td>the Earth's gravity</td></tr>"
            "<tr><td><b>Upthrust</b></td><td>upwards</td><td>the liquid: it is still there, because the object is still in the liquid</td></tr>"
            "<tr><td><b>Normal contact force</b></td><td>upwards</td><td>the bottom of the container pushing on the object</td></tr></table>"
            "<p>The object is stationary, so the resultant force is zero:</p>"
            "$$\\text{weight} = \\text{upthrust} + \\text{normal contact force}$$"
            "<p>The usual slip is to leave out the upthrust once the object has sunk, and to say the weight is balanced by the normal contact force alone. "
            "The upthrust alone is too small to hold the object up (that is why it sank), and the normal contact force makes up the difference.</p>"
            "<p>An AQA mark scheme for a 3-mark question on this gave one mark for \"upthrust acts (upwards)\", one for \"normal contact force acts upwards\" and one for \"weight is equal to upthrust plus normal contact force\". "
            "It allowed \"resultant force is equal to zero\" for the third mark only if all three forces had been given.</p>",
        ),
        explain(
            "The same level in connected tubes",
            diagram(tubes_svg(), 660, 256, "Four tubes of different shape joined at the bottom: the liquid stands at the same height in each.") +
            "<p>Pour a liquid into a container made of several tubes joined at the bottom. Whatever the tubes look like (wide, narrow, leaning or funnel-shaped), "
            "the liquid settles at the <b>same height in every tube</b>.</p>"
            "<p><b>Why.</b> The pressure in a liquid at rest depends only on the <b>depth</b> below the surface, the density and $g$: $p = h\\,\\rho\\,g$. The width and shape of the tube are not in the equation. "
            "At the bottom, where the tubes join, the pressure from each tube must be the same. If one tube were filled higher, the pressure under it would be greater and liquid would flow away from it until the heights were equal.</p>"
            "<p>In a \"complete the diagram\" question, draw the surface in each tube as a horizontal line at the height of the level you are given. In a leaning tube the surface is still horizontal.</p>",
        ),
        worked(
            "A block on the floor of a tank",
            "A concrete block of weight " + str(bt_w_weight) + " N rests on the bottom of a tank of water. The upthrust on the block is " + str(bt_w_up) + " N. "
            "(a) Explain why the forces on the block cause it to be stationary. (3 marks) (b) Calculate the normal contact force on the block.",
            [
                "<b>(a)</b> <b>Upthrust</b> acts upwards on the block.",
                "The <b>normal contact force</b> from the bottom of the tank also acts upwards on the block.",
                "The <b>weight</b> (downwards) <b>is equal to the upthrust plus the normal contact force</b>, so the resultant force is zero and the block stays at rest.",
                r"<b>(b)</b> Normal contact force = weight − upthrust $= " + str(bt_w_weight) + " - " + str(bt_w_up) + " = " + str(bt_w_normal) + "$ N.",
            ],
        ),
        practice("Resting on the bottom, and connected tubes", [
            written("aq-fo-bt-q1", "An anchor rests on the sea bed. Explain why the forces on the anchor cause it to be stationary. (3)",
                    mark_scheme([
                        ("Upthrust", "<b>Upthrust</b> acts upwards on the anchor."),
                        ("Contact", "The <b>normal contact force</b> (from the sea bed) acts upwards on the anchor."),
                        ("Balance", "The <b>weight is equal to the upthrust plus the normal contact force</b> (so the resultant force is zero)."),
                    ]), lines=4),
            numeric("aq-fo-bt-q2", "A metal weight rests on the bottom of a swimming pool. Its weight is " + str(bt_q2_weight) + " N and the upthrust on it is " + str(bt_q2_up) + " N. Calculate the normal contact force on the metal weight.",
                    bt_q2_normal, "N", "The two upward forces add up to the weight.",
                    ["Weight = upthrust + normal contact force.",
                     r"Normal contact force $= " + str(bt_q2_weight) + " - " + str(bt_q2_up) + " = " + str(bt_q2_normal) + "$ N."]),
            numeric("aq-fo-bt-q3", "A stone of mass " + fmt(bt_q3_mass) + " kg rests on the bottom of a pond. The normal contact force on the stone is " + fmt(bt_q3_normal) + " N. "
                    "Gravitational field strength = 9.8 N/kg. Calculate the upthrust on the stone.",
                    bt_q3_up, "N", "Find the weight first, then use the balance of the three forces.",
                    [r"$W = m\,g = " + fmt(bt_q3_mass) + r" \times 9.8 = " + fmt(bt_q3_weight) + "$ N.",
                     "Weight = upthrust + normal contact force.",
                     r"Upthrust $= " + fmt(bt_q3_weight) + " - " + fmt(bt_q3_normal) + " = " + fmt(bt_q3_up) + "$ N."]),
            choice("aq-fo-bt-q4", "A brick sinks through water and then rests on the bottom. Which force acts on the brick when it is resting on the bottom but did not act while it was sinking?",
                   ["Weight", "Upthrust", "Normal contact force", "Air resistance"], 2,
                   "Weight and upthrust act on the brick all the time it is in the water. The normal contact force appears only when the brick touches the bottom."),
            choice("aq-fo-bt-q5", "A brick rests on the bottom of a pool. What is the resultant force on the brick?",
                   ["Zero", "Equal to its weight, downwards", "Equal to the upthrust, upwards", "Equal to its weight minus the upthrust, downwards"], 0,
                   "The brick is stationary, so the forces on it are balanced. The weight downwards is equal to the upthrust plus the normal contact force upwards."),
            choice("aq-fo-bt-q6", "A container has a narrow tube, a wide tube and a leaning tube, all joined at the bottom. Water is poured in until it is 12 cm deep in the narrow tube. How deep is the water in the other two tubes?",
                   ["12 cm in both", "Less than 12 cm in the wide tube, 12 cm in the leaning tube", "More than 12 cm in the wide tube, less in the leaning tube", "Less than 12 cm in both"], 0,
                   "The pressure at the bottom depends on the depth of the water, not on the width or shape of the tube, so the water stands at the same height in all three."),
            written("aq-fo-bt-q7", "Two tubes of different width are joined at the bottom and contain water. Explain why the water is at the same height in both tubes. (2)",
                    marks(["The pressure in the water depends on the <b>depth</b> (and on the density and $g$), <b>not on the width</b> of the tube: $p = h\\,\\rho\\,g$.",
                           "Where the tubes join, the pressure from each side must be <b>equal</b>, or water would flow, so the depths (heights) are equal."]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s5"]
s["after"] = "floating-words"
SECTIONS.append(s)

FACTS += [
    fact("Name the three forces on an object resting on the bottom of a liquid. (Higher, Physics only)", "Weight downwards; upthrust and the normal contact force upwards.", BOTTOM),
    fact("How are the three forces on an object resting on the bottom of a liquid related? (Higher, Physics only)", "Weight = upthrust + normal contact force, so the resultant force is zero.", BOTTOM),
    fact("Does upthrust still act on an object that has sunk to the bottom? (Higher, Physics only)", "Yes. The object is still in the liquid; the upthrust is just smaller than its weight.", BOTTOM),
    fact("A liquid is poured into tubes of different shapes joined at the bottom. Where does it settle? (Higher, Physics only)", "At the same height in every tube.", BOTTOM),
    fact("Why is a liquid at the same level in connected tubes of different width? (Higher, Physics only)", "The pressure depends on the depth ($p = h\\,\\rho\\,g$), not on the width, and the pressures where the tubes join must be equal.", BOTTOM),
]


# =====================================================================
# F7 · The 6-mark chained calculations (Physics only; pressure chain Higher)
# =====================================================================

CHAIN = "aq-forces-chained-calculations"

# worked: a garage door held by a spring
ch_w_moment, ch_w_d, ch_w_e = 540, 0.20, 0.150
ch_w_force = sf(ch_w_moment / ch_w_d)
ch_w_k = sf(ch_w_force / ch_w_e)
ch_w_energy = sf(0.5 * ch_w_k * ch_w_e ** 2, 4)

# q1: a loading hatch
ch_1_moment, ch_1_d, ch_1_e = 360, 0.12, 0.080
ch_1_force = sf(ch_1_moment / ch_1_d)
ch_1_k = sf(ch_1_force / ch_1_e)
ch_1_energy = sf(0.5 * ch_1_k * ch_1_e ** 2)

# q2: the whole chain in one
ch_2_moment, ch_2_d, ch_2_e = 450, 0.25, 0.20
ch_2_force = sf(ch_2_moment / ch_2_d)
ch_2_k = sf(ch_2_force / ch_2_e)
ch_2_energy = sf(0.5 * ch_2_k * ch_2_e ** 2)

# q3: a plate on the floor of an oil tank (find the density)
ch_3_l, ch_3_w, ch_3_h, ch_3_rho = 0.30, 0.20, 1.5, 800
ch_3_area = round(ch_3_l * ch_3_w, 4)
ch_3_p = round(ch_3_h * ch_3_rho * G, 2)
ch_3_force = round(ch_3_p * ch_3_area, 2)          # the force printed in the question
ch_3_p_back = sf(ch_3_force / ch_3_area, 5)
ch_3_rho_back = sf(ch_3_p_back / (ch_3_h * G))

# q4: a hatch on a submarine (find the depth)
ch_4_l, ch_4_w, ch_4_h, ch_4_rho = 0.50, 0.40, 12, 1025
ch_4_area = round(ch_4_l * ch_4_w, 4)
ch_4_p = round(ch_4_h * ch_4_rho * G, 2)
ch_4_force = round(ch_4_p * ch_4_area, 2)
ch_4_h_back = sf(ch_4_force / ch_4_area / (ch_4_rho * G))

# q5: scaling the force with depth, to 3 significant figures
ch_5_f1, ch_5_h1, ch_5_h2 = 470, 2.0, 9.0
ch_5_exact = ch_5_f1 * ch_5_h2 / ch_5_h1
ch_5_f2 = sf(ch_5_exact, 3)

s = section(
    CHAIN, "tricky", "The 6-mark chained calculations", "4.5.3, 4.5.4, 4.5.5",
    equations=[r"M = F\,d", r"F = k\,e", r"E_e = \tfrac{1}{2}\,k\,e^2", r"p = \dfrac{F}{A}", r"p = h\,\rho\,g"],
    blurb="A 6-mark calculation is two or three ordinary calculations in a row. The answer to one is the starting value of the next, and the question does not tell you where the joins are.",
    tags=["P"],
    checklist=[
        "Plan a chain: list what is given, what is wanted, and the equation that joins each pair",
        "Go from a moment to a force, to a spring constant, to the elastic potential energy",
        "Higher tier: go from a force and an area to a pressure, and from the pressure to a density or a depth",
        "Set out one line for each substitution, rearrangement and answer",
    ],
    parts=[
        explain(
            "How a chain is built, and how it is marked",
            "<p>The question gives several numbers and asks for a quantity that no single equation on the sheet links to them. "
            "Work backwards from what is wanted: which equation has it in? What else does that equation need? Which equation gives you that?</p>"
            "<table class='tbl'><tr><th>Chain</th><th>Given</th><th>Step 1</th><th>Step 2</th><th>Step 3</th></tr>"
            "<tr><td><b>Moment to energy</b></td><td>a moment, a distance from the pivot, an extension</td>"
            "<td>$M = F\\,d$ gives the force on the spring</td><td>$F = k\\,e$ gives the spring constant</td><td>$E_e = \\tfrac{1}{2}\\,k\\,e^2$ gives the energy stored</td></tr>"
            "<tr><td><b>Force to density</b> (Higher tier)</td><td>a force on a surface, its length and width, its depth, $g$</td>"
            "<td>area = length × width</td><td>$p = \\dfrac{F}{A}$ gives the pressure</td><td>$p = h\\,\\rho\\,g$ gives the density (or the depth)</td></tr></table>"
            "<p><b>Marking.</b> AQA's mark schemes for two questions like these gave one mark for each line: a substitution, a rearrangement or an evaluated answer, six in all. "
            "A value that was calculated wrongly in one line could still be used correctly in the next line for that line's mark. In one of them the correct final answer on its own scored all six. "
            "So write each line down. If you slip early on, the later lines can still score.</p>"
            "<p><b>Units.</b> Distances and extensions in metres, areas in m², pressures in pascals. When a question says \"Give the unit\" for a pressure, write <b>Pa</b> with a capital P; "
            "an AQA mark scheme accepted Pa, pascals or N/m² and did not accept \"pa\".</p>"
            "<p>The single steps are in <a href='#aqa-forces/moment-nn'>Moment of a force: the turning effect</a>, "
            "<a href='#aqa-forces/hooke-nn'>Hooke's law</a>, "
            "<a href='#aqa-forces/energy-stored'>The energy stored in a stretched spring</a>, "
            "<a href='#aqa-forces/pressure-nn'>Pressure: force per unit area</a> and "
            "<a href='#aqa-forces/liquid-pressure'>The liquid-column equation</a>.</p>",
        ),
        worked(
            "Moment → force → spring constant → energy",
            "A garage door is held open in a balanced horizontal position by a spring. The moment caused by the weight of the door about the hinge is " + str(ch_w_moment) + " N m. "
            "The spring pulls on the door at a perpendicular distance of " + "%.2f" % ch_w_d + " m from the hinge, and is stretched by " + "%.3f" % ch_w_e + " m. "
            "Calculate the elastic potential energy stored in the spring. (6 marks)",
            [
                "<b>Plan.</b> The door is balanced, so the moment of the spring's force about the hinge equals the moment of the weight, " + str(ch_w_moment) + " N m. That gives the force. The force and the extension give $k$. Then $k$ and the extension give $E_e$.",
                r"$M = F\,d$: $" + str(ch_w_moment) + r" = F \times " + "%.2f" % ch_w_d + "$",
                r"$F = \dfrac{" + str(ch_w_moment) + "}{" + "%.2f" % ch_w_d + "} = " + tex(ch_w_force) + "$ N",
                r"$F = k\,e$: $" + tex(ch_w_force) + r" = k \times " + "%.3f" % ch_w_e + "$",
                r"$k = \dfrac{" + tex(ch_w_force) + "}{" + "%.3f" % ch_w_e + "} = " + tex(ch_w_k) + "$ N/m",
                r"$E_e = \tfrac{1}{2}\,k\,e^2 = \tfrac{1}{2} \times " + tex(ch_w_k) + r" \times " + "%.3f" % ch_w_e + "^2$",
                r"$E_e = " + fmt(ch_w_energy) + "$ J",
            ],
        ),
        practice("Chained calculations", [
            choice("aq-fo-ch-q1", "A question gives a moment, a distance from the pivot and the extension of a spring, and asks for the elastic potential energy. Which equation do you use first?",
                   [r"$M = F\,d$", r"$F = k\,e$", r"$E_e = \tfrac{1}{2}\,k\,e^2$", r"$W = F\,s$"], 0,
                   "The energy equation needs $k$, and $F = k\\,e$ needs the force. The only given values that lead to a force are the moment and the distance, so $M = F\\,d$ comes first.", tags=["P"]),
            group("aq-fo-ch-q2", "A loading hatch on a lorry is held in a balanced horizontal position by a spring. The moment caused by the weight of the hatch about its hinge is " + str(ch_1_moment) + " N m. "
                  "The spring acts at a perpendicular distance of " + "%.2f" % ch_1_d + " m from the hinge and is stretched by " + "%.3f" % ch_1_e + " m.", [
                numeric("aq-fo-ch-q2a", "Calculate the force exerted by the spring on the hatch.", ch_1_force, "N", "The spring's moment about the hinge equals the moment of the weight.",
                        [r"$M = F\,d$: $" + str(ch_1_moment) + r" = F \times " + "%.2f" % ch_1_d + "$",
                         r"$F = \dfrac{" + str(ch_1_moment) + "}{" + "%.2f" % ch_1_d + "} = " + tex(ch_1_force) + "$ N"], label="a"),
                numeric("aq-fo-ch-q2b", "Calculate the spring constant of the spring.", ch_1_k, "N/m", "Use your force from part (a) and the extension.",
                        [r"$F = k\,e$: $" + tex(ch_1_force) + r" = k \times " + "%.3f" % ch_1_e + "$",
                         r"$k = \dfrac{" + tex(ch_1_force) + "}{" + "%.3f" % ch_1_e + "} = " + tex(ch_1_k) + "$ N/m"], label="b"),
                numeric("aq-fo-ch-q2c", "Calculate the elastic potential energy stored in the spring.", ch_1_energy, "J", "Square the extension only.",
                        [r"$E_e = \tfrac{1}{2}\,k\,e^2 = \tfrac{1}{2} \times " + tex(ch_1_k) + r" \times " + "%.3f" % ch_1_e + "^2$",
                         r"$E_e = " + fmt(ch_1_energy) + "$ J"], label="c"),
            ], tags=["P"]),
            numeric("aq-fo-ch-q3", "A drawbridge is held in a balanced horizontal position by a spring. The moment caused by the weight of the drawbridge about its hinge is " + str(ch_2_moment) + " N m. "
                    "The spring acts at a perpendicular distance of " + "%.2f" % ch_2_d + " m from the hinge and is stretched by " + "%.2f" % ch_2_e + " m. Calculate the elastic potential energy stored in the spring.",
                    ch_2_energy, "J", "Moment → force → spring constant → energy.",
                    [r"$M = F\,d$: $" + str(ch_2_moment) + r" = F \times " + "%.2f" % ch_2_d + "$, so $F = " + tex(ch_2_force) + "$ N.",
                     r"$F = k\,e$: $" + tex(ch_2_force) + r" = k \times " + "%.2f" % ch_2_e + "$, so $k = " + tex(ch_2_k) + "$ N/m.",
                     r"$E_e = \tfrac{1}{2}\,k\,e^2 = \tfrac{1}{2} \times " + tex(ch_2_k) + r" \times " + "%.2f" % ch_2_e + "^2 = " + fmt(ch_2_energy) + "$ J."],
                    tags=["P"]),
            numeric("aq-fo-ch-q4", "A flat steel plate lies on the bottom of a tank of oil. The top surface of the plate is " + "%.2f" % ch_3_l + " m long and " + "%.2f" % ch_3_w + " m wide, and is " + fmt(ch_3_h) + " m below the surface of the oil. "
                    "The force on the top surface of the plate due to the weight of the oil is " + fmt(ch_3_force) + " N. Gravitational field strength = 9.8 N/kg. Calculate the density of the oil.",
                    ch_3_rho_back, "kg/m³", "Area → pressure → density.",
                    [r"$A = " + "%.2f" % ch_3_l + r" \times " + "%.2f" % ch_3_w + " = " + fmt(ch_3_area) + "$ m²",
                     r"$p = \dfrac{F}{A} = \dfrac{" + fmt(ch_3_force) + "}{" + fmt(ch_3_area) + "}$",
                     r"$p = " + tex(ch_3_p_back) + "$ Pa",
                     r"$p = h\,\rho\,g$: $" + tex(ch_3_p_back) + " = " + fmt(ch_3_h) + r" \times \rho \times 9.8$",
                     r"$\rho = \dfrac{" + tex(ch_3_p_back) + "}{" + fmt(ch_3_h) + r" \times 9.8}$",
                     r"$\rho = " + fmt(ch_3_rho_back) + "$ kg/m³"],
                    tolerance=0.01, tags=["H", "P"]),
            numeric("aq-fo-ch-q5", "A hatch on the top of a submarine is " + "%.2f" % ch_4_l + " m long and " + "%.2f" % ch_4_w + " m wide. The force on the hatch due to the weight of the sea water above it is " + plain(ch_4_force) + " N. "
                    "Density of sea water = " + str(ch_4_rho) + " kg/m³. Gravitational field strength = 9.8 N/kg. Calculate the depth of the hatch below the surface of the sea.",
                    ch_4_h_back, "m", "Area → pressure → depth.",
                    [r"$A = " + "%.2f" % ch_4_l + r" \times " + "%.2f" % ch_4_w + " = " + fmt(ch_4_area) + "$ m²",
                     r"$p = \dfrac{F}{A} = \dfrac{" + tex(ch_4_force) + "}{" + fmt(ch_4_area) + "} = " + tex(ch_4_p) + "$ Pa",
                     r"$p = h\,\rho\,g$: $" + tex(ch_4_p) + r" = h \times " + str(ch_4_rho) + r" \times 9.8$",
                     r"$h = \dfrac{" + tex(ch_4_p) + "}{" + str(ch_4_rho) + r" \times 9.8} = " + fmt(ch_4_h_back) + "$ m"],
                    tolerance=0.01, tags=["H", "P"]),
            numeric("aq-fo-ch-q6", "A diving brick lies with its top surface " + fmt(ch_5_h1) + " m below the surface of a pool. The force on its top surface due to the weight of the water is " + str(ch_5_f1) + " N. "
                    "The brick is moved to a deeper part of the same pool, where its top surface is " + fmt(ch_5_h2) + " m below the surface. "
                    "Determine the force on the top surface of the brick due to the weight of the water at the new depth. Give your answer to 3 significant figures.",
                    ch_5_f2, "N", "What stays the same when the brick is moved? What does that leave the force depending on?",
                    [r"$F = p\,A$ and $p = h\,\rho\,g$, so $F = h\,\rho\,g\,A$. With $\rho$, $g$ and $A$ unchanged, $F$ is directly proportional to $h$.",
                     r"$F = " + str(ch_5_f1) + r" \times \dfrac{" + fmt(ch_5_h2) + "}{" + fmt(ch_5_h1) + "} = " + tex(ch_5_exact) + "$ N",
                     r"To 3 significant figures: $F = " + tex(ch_5_f2) + "$ N. (The long way round is to find the density from the first depth and use it at the second. It gives the same answer.)"],
                    tags=["H", "P"]),
        ]),
    ],
)
s["subtopic"] = ["s4", "s5"]
s["after"] = BOTTOM
SECTIONS.append(s)

FACTS += [
    fact("A question gives a moment, a distance and a spring's extension and asks for the energy stored. What is the chain? (Physics only)", "$M = F\\,d$ for the force, $F = k\\,e$ for the spring constant, then $E_e = \\tfrac{1}{2}\\,k\\,e^2$.", CHAIN),
    fact("A question gives the force on a surface in a liquid, the surface's size and its depth, and asks for the density. What is the chain? (Higher, Physics only)", "Area = length × width, $p = \\dfrac{F}{A}$ for the pressure, then $p = h\\,\\rho\\,g$ rearranged for the density.", CHAIN),
    fact("Why write every line of a 6-mark calculation? (Physics only)", "Each substitution, rearrangement and answer is marked on its own line, and a wrong value used correctly in the next line can still score.", CHAIN),
    fact("How do you write the unit of pressure? (Physics only)", "Pa, with a capital P (or pascals, or N/m²).", CHAIN),
    fact("The same surface is moved deeper in the same liquid. How does the force on it from the liquid change? (Higher, Physics only)", "It is directly proportional to the depth: three times the depth gives three times the force.", CHAIN),
]
