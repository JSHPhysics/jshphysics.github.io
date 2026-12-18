"""AQA-only sections for aqa-magnetism. Built into data/aqa-magnetism.json by build_aqa.py.

G1  aq-mag-devices        reading a diagram of an electromagnetic device (lock, relay, bell)
G2  aq-mag-two-equations  the two-equation chains [H; the transformer questions H, P]
G3  aq-mag-speaker-six    the loudspeaker 6-mark question in AQA's form [H, P]
    (takes the place of the borrowed section mic-vs-speaker)

Evidence: tools/aqa_evidence/new_magnetism.md.
"""
from math import pi, sin

from revlib import (
    choice, diagram, explain, fact, fmt, group, marks, numeric, practice,
    section, sf, worked, written,
)
from le_diagrams import ACCENT, INK, INK2, LINE, dashed, solid, text
from fe_diagrams import arrow, box, dot
from mg_diagrams import path, wire_end
from ei_diagrams import coil_side
from el_diagrams import battery, cell, motor, switch_open, wire, wires
from mg_nn import chain_list
from ei_nn import SPEAKER_CHAIN   # the author's standard loudspeaker chain: never retype it

PAGE = "aqa-magnetism"


# ---------------------------------------------------------------------
# Drawings
# ---------------------------------------------------------------------

def zigzag(x1, y, x2, amp=7, turns=6, colour=INK):
    """A spring drawn as a zigzag from (x1, y) to (x2, y)."""
    step = (x2 - x1) / (turns * 2)
    d = "M %.1f %.1f" % (x1, y)
    for i in range(1, turns * 2):
        d += " L %.1f %.1f" % (x1 + i * step, y + (amp if i % 2 else -amp))
    d += " L %.1f %.1f" % (x2, y)
    return path(d, colour, 1.8)


def lock_svg():
    """The solenoid door lock: a spring holds an iron bolt in the door frame."""
    svg = ""
    # the door frame, with the slot the bolt sits in
    svg += box(520, 40, 80, 70, "var(--line)", 0.25)
    svg += box(520, 140, 80, 70, "var(--line)", 0.25)
    svg += box(560, 110, 40, 30, "var(--line)", 0.25)
    svg += text(560, 228, "door frame", 12, INK2)
    # the tube of the solenoid and the coil on it
    svg += solid(170, 110, 300, 110, INK2, 1.4) + solid(170, 140, 300, 140, INK2, 1.4)
    svg += coil_side(190, 125, 8, 7, 26, INK, 13)
    svg += text(235, 172, "solenoid", 12, INK2)
    # the bolt, its collar and the spring
    svg += box(272, 116, 280, 18, "var(--accent)", 0.35)
    svg += text(470, 104, "iron bolt", 12, INK)
    svg += box(400, 104, 10, 42, "var(--line)", 0.6)
    svg += solid(308, 100, 308, 150, INK, 3)
    svg += zigzag(310, 125, 400, 9, 6)
    svg += text(355, 166, "spring", 12, INK2)
    # the circuit
    svg += wires([(190, 151), (190, 215), (60, 215), (60, 60), (88, 60)])
    svg += switch_open(110, 60)
    svg += wire(132, 60, 176, 60)
    svg += battery(200, 60)
    svg += wires([(224, 60), (281, 60), (281, 99)])
    svg += text(110, 36, "switch", 12, INK2)
    svg += text(200, 36, "battery", 12, INK2)
    return svg


def relay_svg():
    """A relay: a small current in circuit 1 closes the contacts in circuit 2."""
    svg = ""
    # circuit 1
    svg += wires([(94, 205), (40, 205), (40, 60), (70, 60)])
    svg += cell(90, 60)
    svg += wire(110, 60, 138, 60)
    svg += switch_open(160, 60)
    svg += wires([(182, 60), (184, 60), (184, 205), (176, 205)])
    svg += text(125, 30, "circuit 1 (small current)", 12, INK)
    # the electromagnet
    svg += box(80, 196, 146, 18, "var(--line)", 0.5)
    svg += coil_side(100, 205, 6, 6, 20, INK, 14)
    svg += text(135, 246, "coil on an iron core", 12, INK2)
    # the iron armature, its pivot and the spring that holds it back
    svg += box(238, 84, 10, 146, "var(--accent)", 0.4)
    svg += dot(243, 150, 4, INK)
    svg += text(254, 154, "pivot", 11, INK2, "start")
    svg += text(256, 222, "iron armature", 12, INK, "start")
    svg += solid(196, 86, 196, 112, INK, 3)
    svg += zigzag(198, 99, 238, 6, 4)
    svg += text(217, 82, "spring", 11, INK2)
    # the contacts
    svg += solid(262, 60, 262, 128, INK, 2.6) + solid(276, 60, 276, 128, INK, 2.6)
    svg += box(254, 50, 30, 12, "var(--line)", 0.6)
    svg += text(292, 100, "contacts", 12, INK2, "start")
    # circuit 2
    svg += wires([(262, 50), (262, 28), (600, 28), (600, 170), (542, 170)])
    svg += motor(520, 170)
    svg += wire(498, 170, 424, 170)
    svg += battery(400, 170)
    svg += wires([(376, 170), (320, 170), (320, 44), (276, 44), (276, 50)])
    svg += text(460, 60, "circuit 2 (large current)", 12, INK)
    svg += text(400, 200, "power supply", 12, INK2)
    svg += text(520, 200, "motor", 12, INK2)
    return svg


def bell_svg():
    """An electric bell: the armature breaks its own circuit each time it is pulled across."""
    svg = ""
    # the springy strip, fixed at the top, with the armature and the hammer
    svg += box(318, 28, 24, 14, "var(--line)", 0.6)
    svg += solid(330, 42, 330, 216, INK, 2.6)
    svg += box(333, 110, 16, 50, "var(--accent)", 0.4)
    svg += dot(330, 222, 7, INK)
    svg += text(322, 180, "springy metal strip", 12, INK2, "end")
    svg += text(322, 228, "hammer", 12, INK2, "end")
    svg += text(322, 139, "iron armature", 12, INK, "end")
    # the gong
    svg += "<circle cx='375' cy='222' r='16' style='fill:none;stroke:%s;stroke-width:2.4'/>" % INK
    svg += text(398, 227, "gong", 12, INK2, "start")
    # the contact screw
    svg += box(262, 78, 20, 24, "var(--line)", 0.6)
    svg += solid(282, 90, 328, 90, INK, 3.2)
    svg += text(272, 70, "contact screw", 12, INK2)
    # the electromagnet
    svg += box(360, 126, 126, 18, "var(--line)", 0.5)
    svg += coil_side(380, 135, 6, 6, 20, INK, 14)
    svg += text(440, 178, "electromagnet", 12, INK2)
    # the circuit: battery, switch, contact screw, strip, coil, battery
    svg += wires([(262, 90), (40, 90), (40, 255), (116, 255)])
    svg += battery(140, 255)
    svg += wire(164, 255, 208, 255)
    svg += switch_open(230, 255)
    svg += wires([(252, 255), (500, 255), (500, 135), (456, 135)])
    svg += wires([(342, 36), (374, 36), (374, 115)])
    svg += text(140, 234, "battery", 12, INK2)
    svg += text(230, 234, "switch", 12, INK2)
    return svg


def rails_svg():
    """A rod on two rails seen from above, the field into the page."""
    svg = ""
    svg += "<rect x='180' y='40' width='250' height='150' style='fill:none;stroke:%s;stroke-width:1.2;stroke-dasharray:5 4'/>" % INK2
    for gx in range(205, 430, 45):
        for gy in (58, 120, 178):
            if gy == 120 and gx < 380:
                continue   # keep the labels on the rod clear
            svg += text(gx, gy + 5, "×", 15, INK2)
    svg += text(305, 30, "magnetic field into the page", 12, INK2)
    svg += solid(60, 80, 500, 80, INK, 3) + solid(60, 160, 500, 160, INK, 3)
    svg += text(52, 85, "+", 15, INK, "end") + text(52, 165, "−", 15, INK, "end")
    svg += text(500, 72, "rail", 12, INK2, "end") + text(500, 180, "rail", 12, INK2, "end")
    svg += solid(250, 62, 250, 178, INK, 6)
    svg += text(250, 208, "rod", 12, INK)
    svg += arrow(236, 100, 236, 142, INK, 1.8)
    svg += text(228, 125, "current", 12, INK, "end")
    svg += arrow(256, 120, 340, 120, ACCENT, 2.6)
    svg += text(346, 112, "force", 12, INK, "start")
    return svg


def balance_svg():
    """A current balance: the moment of a small weight balances the moment of the force on the wire."""
    svg = ""
    svg += box(430, 78, 60, 64, "var(--accent)", 0.15)
    svg += text(460, 68, "magnetic field", 12, INK2)
    svg += solid(80, 110, 448, 110, INK, 3)
    svg += "<polygon points='280,112 266,140 294,140' style='fill:none;stroke:%s;stroke-width:1.8'/>" % INK
    svg += text(280, 156, "pivot", 12, INK2)
    svg += wire_end(460, 110, True, 10)
    svg += arrow(460, 124, 460, 178, ACCENT, 2.6)
    svg += text(460, 196, "force on the wire", 12, INK)
    svg += box(172, 94, 16, 14, "var(--line)", 0.7)
    svg += arrow(180, 114, 180, 168, ACCENT, 2.6)
    svg += text(180, 186, "weight", 12, INK)
    svg += dashed(180, 40, 180, 90) + dashed(280, 40, 280, 106) + dashed(460, 40, 460, 56)
    svg += arrow(230, 48, 184, 48, INK2, 1.2) + arrow(230, 48, 276, 48, INK2, 1.2)
    svg += arrow(370, 48, 284, 48, INK2, 1.2) + arrow(370, 48, 456, 48, INK2, 1.2)
    svg += text(230, 38, "weight to pivot", 11, INK2)
    svg += text(370, 38, "pivot to wire", 11, INK2)
    return svg


def sound_svg():
    """A cone and the layers of air in front of it, bunched and spread."""
    svg = ""
    svg += box(34, 84, 22, 32, "var(--line)", 0.5)
    svg += text(45, 136, "coil", 11, INK2)
    svg += solid(56, 88, 108, 44, INK, 2.4) + solid(56, 112, 108, 156, INK, 2.4)
    svg += text(82, 176, "cone", 12, INK2)
    svg += arrow(70, 100, 96, 100, ACCENT, 2) + arrow(70, 100, 60, 100, ACCENT, 2)
    wavelength = 160.0
    u = 0.0
    while u <= 480:
        x = 130 + u + 14 * sin(2 * pi * u / wavelength)
        svg += solid(x, 50, x, 150, INK2, 1.2)
        u += 6
    for centre in (80, 240, 400):
        svg += text(130 + centre, 36, "compression", 11, INK)
    for centre in (160, 320):
        svg += text(130 + centre, 172, "rarefaction", 11, INK)
    svg += arrow(470, 190, 600, 190, INK2, 1.4)
    svg += text(460, 194, "the sound wave travels this way", 11, INK2, "end")
    return svg


SECTIONS = []
FACTS = []

# ---------------------------------------------------------------------
# G1 · Reading a diagram of an electromagnetic device
# ---------------------------------------------------------------------

DEV = "aq-mag-devices"

DEVICE_CHAIN = [
    "There is a <b>current in the solenoid</b> (the circuit is complete).",
    "The current <b>creates a magnetic field</b>: the solenoid, and any iron core in it, is magnetised.",
    "The magnetic field <b>attracts the iron part</b> (a bolt, an armature), so there is a force on the iron part towards the solenoid.",
    "The iron part <b>moves</b>, and its movement does the job: it frees a door, pushes two contacts together, or swings a hammer.",
]

s = section(
    DEV, "tricky", "Reading a diagram of an electromagnetic device: the lock, the relay and the bell", "4.7.2.1",
    equations=[r"\text{current in the coil} \rightarrow \text{magnetic field} \rightarrow \text{iron part attracted} \rightarrow \text{it moves}"],
    tags=["P"],
    blurb="AQA gives you a diagram of a device you may never have seen and asks you to explain how it works. Every one of them is a coil that attracts a piece of iron when there is a current in it, and a spring that pulls the iron back when the current stops. Find those parts on the diagram, then write the steps in order.",
    checklist=[
        "Find the coil, the iron part, the spring and the job on a diagram of a device",
        "Explain in three steps why the iron part moves when the switch is closed",
        "Explain why the iron part moves back when the switch is opened",
        "Explain how a relay switches a second circuit and why an electric bell keeps ringing",
        "Give ways to increase the force on the iron part",
    ],
    parts=[
        explain(
            "Four things to find on the diagram",
            "<table class='tbl'><tr><th>Find</th><th>What it does</th></tr>"
            "<tr><td>the <b>coil</b> (solenoid) and the circuit it is in</td><td>with a current in it, it has a magnetic field; with an iron core it is an electromagnet (see <a href='#aqa-magnetism/solenoid'>The solenoid</a>)</td></tr>"
            "<tr><td>the <b>iron part that can move</b> (a bolt, an armature)</td><td>iron is a magnetic material, so the coil's field attracts it; it stops being attracted when the current stops</td></tr>"
            "<tr><td>the <b>spring</b> (or a springy strip)</td><td>holds the iron part in place with no current, and returns it afterwards</td></tr>"
            "<tr><td>the <b>job</b> the movement does</td><td>pulls a bolt out of a door frame, pushes two contacts together, makes a hammer hit a gong</td></tr></table>"
            "<p>The explanation is then the same four steps for every device:</p>"
            + chain_list(DEVICE_CHAIN) +
            "<p>AQA set this for a door lock worked by a solenoid, for three marks. The mark scheme gave one mark for a current in the solenoid or circuit, one for the current creating a magnetic field (it allowed \"the solenoid is magnetised\"), and one for the field attracting the bolt. Start with the current. \"The switch is closed\" is in the question, so it is not yet an answer.</p>"
            "<p><b>Switched off</b>, run the steps backwards: no current, so no magnetic field (iron loses its magnetism quickly), so no force from the solenoid on the iron part, so the spring pushes it back.</p>"
            "<p>The moving part is <b>iron</b> because iron is a magnetic material that is magnetised easily and loses its magnetism easily. Copper, brass and aluminium are not magnetic, so the coil would not attract them. An iron part is attracted whichever way round the battery is connected: reversing the current swaps the poles of the solenoid, and the iron is attracted to either pole.</p>",
        ),
        explain(
            "The three devices",
            diagram(lock_svg(), 640, 240, "A door lock. The spring holds the iron bolt in the door frame. With the switch closed, the solenoid pulls the bolt out of the frame.")
            + "<p><b>The lock.</b> With the switch open, the spring holds the bolt in the slot in the door frame and the door is locked. With the switch closed, the solenoid attracts the bolt. When the force from the solenoid is larger than the force from the spring, there is a resultant force on the bolt towards the solenoid, and the bolt slides out of the frame.</p>"
            + diagram(relay_svg(), 640, 260, "A relay. The armature turns on its pivot: the electromagnet pulls its lower end in, so its upper end pushes the contacts together.")
            + "<p><b>The relay</b> is a switch worked by an electromagnet. Closing the switch in circuit 1 gives a current in the coil, the iron core is magnetised and attracts the lower end of the iron armature. The armature turns on its pivot, its upper end pushes the two contacts together, and circuit 2 is complete. A small current in circuit 1 switches on a large current in circuit 2, so the switch a person touches, and the wires to it, carry only the small current.</p>"
            + diagram(bell_svg(), 640, 275, "An electric bell. The current reaches the coil through the contact screw and the springy strip, so the circuit is broken each time the armature is pulled across.")
            + "<p><b>The bell</b> has one more idea: the armature is part of its own circuit. Follow the current from the battery: through the contact screw, into the springy strip, along the strip to the coil and back to the battery.</p>"
            "<ol class='steps'><li>The switch is pressed, so there is a current in the coil and the electromagnet attracts the iron armature.</li>"
            "<li>The armature moves towards the electromagnet and the hammer hits the gong.</li>"
            "<li>The strip has moved away from the contact screw, so the circuit is broken and the current stops.</li>"
            "<li>The electromagnet loses its magnetic field, and the springy strip pulls the armature back.</li>"
            "<li>The strip touches the contact screw again, the circuit is complete, and the steps repeat for as long as the switch is held.</li></ol>",
        ),
        worked(
            "The lock in three marks, then two more",
            "The diagram of the door lock above shows the switch open. (a) Explain why the door unlocks when the switch is closed. (3 marks) (b) Explain why the door locks again when the switch is opened. (2 marks)",
            [
                "(a) There is a <b>current in the solenoid</b>.",
                "The current <b>creates a magnetic field</b> around the solenoid.",
                "The field <b>attracts the iron bolt</b>, so the bolt is pulled out of the door frame (the force from the solenoid is larger than the force from the spring).",
                "(b) There is <b>no current</b> in the solenoid, so there is <b>no magnetic field</b> and no force attracting the bolt.",
                "The <b>spring pushes the bolt back</b> into the door frame.",
            ],
        ),
        practice("Explaining devices", [
            choice("aq-mag-dev-q1", "The armature of a relay must be attracted by the electromagnet when there is a current in the coil, and released when the current stops. Which material should the armature be made from?",
                   ["Iron", "Copper", "Aluminium", "Brass"], 0,
                   "Iron is a magnetic material, so the electromagnet attracts it, and it loses its magnetism quickly when the current stops. Copper, aluminium and brass are not magnetic.",
                   hint="Which of these is a magnetic material?"),
            written("aq-mag-dev-q2", "Look at the diagram of the relay. Explain why the motor in circuit 2 starts when the switch in circuit 1 is closed. (4)",
                    marks([
                        "There is a <b>current in the coil</b> (circuit 1 is complete).",
                        "The current <b>creates a magnetic field</b>: the iron core is magnetised.",
                        "The electromagnet <b>attracts the (lower end of the) iron armature</b>, so the armature turns on its pivot.",
                        "The upper end of the armature <b>pushes the contacts together</b>, so circuit 2 is complete and there is a current in the motor.",
                    ]), lines=5, hint="Current, field, attraction, then what the movement does."),
            written("aq-mag-dev-q3", "The switch in circuit 1 of the relay is opened. Explain why the motor stops. (3)",
                    marks([
                        "There is <b>no current in the coil</b>, so the electromagnet has <b>no magnetic field</b> (the iron core loses its magnetism).",
                        "The armature is no longer attracted, so the <b>spring pulls it back</b>.",
                        "The <b>contacts separate</b>, so circuit 2 is broken and there is no current in the motor.",
                    ]), lines=4),
            written("aq-mag-dev-q4", "Look at the diagram of the electric bell. Explain why the hammer hits the gong again and again while the switch is held closed. (5)",
                    marks([
                        "There is a current in the coil, so the electromagnet has a magnetic field and <b>attracts the iron armature</b>.",
                        "The armature moves towards the electromagnet and the <b>hammer hits the gong</b>.",
                        "The springy strip moves away from the contact screw, so the <b>circuit is broken</b> and the current stops.",
                        "The electromagnet <b>loses its magnetic field</b>, so the springy strip <b>pulls the armature back</b>.",
                        "The strip touches the contact screw, the <b>circuit is complete again</b>, and the process repeats.",
                    ]), lines=6, hint="Follow the current: what breaks the circuit, and what makes it again?"),
            written("aq-mag-dev-q5", "In the door lock, the solenoid has to pull the bolt against the force of the spring. A new, heavier door needs a larger resultant force on the bolt towards the solenoid. Give two ways the resultant force on the bolt could be increased. (2)",
                    marks([
                        "<b>Increase the current</b> in the solenoid, for example with a larger potential difference across it or lower-resistance wire in the solenoid.",
                        "<b>Add more turns</b> to the solenoid.",
                        "Or use a <b>spring with a lower spring constant</b> (a weaker spring): the force from the spring on the bolt, away from the solenoid, is smaller, so the resultant force is larger.",
                    ]) + "<p>Any two. When AQA asked this about a door lock, the mark scheme gave these three answers. It did not allow \"increase the number of coils\": write <b>turns</b>.</p>", lines=3),
            written("aq-mag-dev-q6", "Two iron nails lie side by side inside a solenoid, both pointing along it. When the current is switched on, the nails move apart. Explain why. (2)",
                    marks([
                        "The nails <b>become induced magnets</b> (they are magnetised by the field of the solenoid).",
                        "They are magnetised the same way round, so they have the <b>same polarity at each end</b>: like poles are side by side, so there is a force of repulsion on each nail, away from the other.",
                    ]) + "<p>For a question like this, AQA's mark scheme ignored \"they repel\" on its own, because that only repeats that the nails move apart, and it did not accept \"they become charged\".</p>", lines=3,
                    hint="What does the field of the solenoid do to each piece of iron?"),
            choice("aq-mag-dev-q7", "The battery in the door lock is turned round, so the current in the solenoid is in the opposite direction. The switch is closed. What happens to the iron bolt?",
                   ["It is pulled out of the door frame, as before", "It is pushed further into the door frame", "It does not move", "It moves in and out again and again"], 0,
                   "Reversing the current swaps the poles of the solenoid. Iron is not a permanent magnet: it becomes an induced magnet and is attracted to either pole, so the bolt is still pulled towards the solenoid.",
                   hint="What kind of magnet does the iron bolt become?"),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "electromagnet-practical"
SECTIONS.append(s)

FACTS += [
    fact("Explain why the iron bolt of a solenoid lock moves when the switch is closed (3 steps).", "There is a current in the solenoid. The current creates a magnetic field. The field attracts the iron bolt.", DEV),
    fact("Why does the iron part of an electromagnetic device move back when the switch is opened?", "No current, so no magnetic field, so nothing attracts the iron part; the spring returns it.", DEV),
    fact("Why is the moving part of a lock, relay or bell made of iron?", "Iron is a magnetic material that is easily magnetised and loses its magnetism quickly when the current stops.", DEV),
    fact("What does a relay do?", "A small current in the coil of one circuit attracts an iron armature, which pushes contacts together and switches on a second circuit (often one with a large current).", DEV),
    fact("Why does an electric bell keep ringing while the switch is held?", "When the armature is attracted it moves away from the contact screw and breaks its own circuit; the electromagnet switches off, the strip springs back, remakes the circuit, and it repeats.", DEV),
    fact("Give three ways to increase the resultant force on the bolt of a solenoid lock.", "Increase the current in the solenoid; add more turns (say turns, not coils); use a spring with a lower spring constant.", DEV),
    fact("Two iron rods inside a solenoid move apart when the current is switched on. Why?", "Both become induced magnets with the same polarity at each end, so like poles are side by side and each rod is pushed away from the other.", DEV),
]

# ---------------------------------------------------------------------
# G2 · The two-equation chains [H]
# ---------------------------------------------------------------------

CH = "aq-mag-two-equations"

# worked example: a rod on rails
w_B, w_I, w_l, w_m_g, w_t = 0.25, 2.4, 0.060, 6.0, 0.20
w_F = sf(w_B * w_I * w_l, 3)
w_m = w_m_g / 1000
w_a = sf(w_F / w_m, 3)
w_v = sf(w_a * w_t, 3)

# q1: the scaffolded rod
a_B, a_I, a_l, a_m_g, a_t = 0.40, 1.5, 0.080, 12.0, 0.25
a_F = sf(a_B * a_I * a_l, 3)
a_m = a_m_g / 1000
a_a = sf(a_F / a_m, 3)
a_v = sf(a_a * a_t, 3)

# q2: the unscaffolded rod, with mA, cm and g
b_B, b_I_mA, b_l_cm, b_m_g, b_t = 0.15, 800, 5.0, 2.5, 0.12
b_I = b_I_mA / 1000
b_l = b_l_cm / 100
b_m = b_m_g / 1000
b_F = sf(b_B * b_I * b_l, 3)
b_a = sf(b_F / b_m, 3)
b_v = sf(b_a * b_t, 3)

# q3: the current balance
c_M, c_d_cm, c_l_cm, c_I = 6.0e-4, 12.0, 4.0, 2.5
c_d = c_d_cm / 100
c_l = c_l_cm / 100
c_F = sf(c_M / c_d, 3)
c_B = sf(c_F / (c_I * c_l), 3)

# q6: turns ratio, then power, for the secondary current
d_np, d_ns, d_Vp, d_P = 1500, 60, 230, 18.4
d_Vs = sf(d_Vp * d_ns / d_np, 3)
d_Is = sf(d_P / d_Vs, 3)

# q7: power, turns ratio, power again, for the primary current
e_np, e_ns, e_Is, e_P = 600, 5, 150, 300
e_Vs = sf(e_P / e_Is, 3)
e_Vp = sf(e_Vs * e_np / e_ns, 3)
e_Ip = sf(e_P / e_Vp, 3)

HP = ["H", "P"]

s = section(
    CH, "tricky", "Two equations in one question: F = BIl with F = ma or a moment, and the transformer pair", "4.7.2.2, 4.7.3.4, 4.5.4, 4.5.6.2",
    equations=[r"F = B I l \rightarrow a = \dfrac{F}{m} \rightarrow \Delta v = a t", r"M = F d \rightarrow B = \dfrac{F}{I l}", r"\dfrac{V_p}{V_s} = \dfrac{n_p}{n_s} \rightarrow V_s I_s = V_p I_p"],
    blurb=r"AQA's longest calculations in this topic are worth 5 or 6 marks and need two or three equations from the Physics Equations Sheet, one after the other. The force from $F = BIl$ goes into $F = ma$, or it comes out of a moment first. A transformer question finds a potential difference from the turns and then a current from the power. Each line of working has its own mark. In AQA's rod-on-rails question a wrong number on one line did not lose the marks for the working on the later lines, so write every line.",
    tags=["H"],
    checklist=[
        r"Use $F = BIl$, then $F = ma$, then $\Delta v = at$ to find a speed",
        r"Use a moment to find a force, then $F = BIl$ to find the magnetic flux density, and give its unit (Physics only)",
        "State an assumption made when the force on a wire is calculated",
        "Use the turns ratio and then the power equation in one transformer question (Physics only)",
        "Convert g, cm and mA before substituting, and write every line of working",
    ],
    parts=[
        explain(
            "The three chains",
            "<table class='tbl'><tr><th>The question gives</th><th>First</th><th>Then</th></tr>"
            r"<tr><td>$B$, $I$, $l$, a <b>mass</b> and a <b>time</b>; asks for a velocity</td><td>$F = BIl$ for the force on the wire</td><td>$a = F \div m$ (mass in kg), then $\Delta v = a t$</td></tr>"
            r"<tr><td>a <b>moment</b> and a distance from a pivot, with $I$ and $l$; asks for $B$ (Physics only)</td><td>$M = F d$, so $F = M \div d$ for the force on the wire</td><td>$B = F \div (I l)$, unit T</td></tr>"
            r"<tr><td><b>turns</b> on both coils, one potential difference and a <b>power</b>; asks for a current (Physics only)</td><td>$\dfrac{V_p}{V_s} = \dfrac{n_p}{n_s}$ for the missing potential difference</td><td>$V_s I_s = V_p I_p$, where each side is a power</td></tr></table>"
            "<p>The quantity that links the two equations is the one you are not asked for: the force in the first two chains, a potential difference in the third. Work it out, write it down with its unit, and carry it into the next equation.</p>"
            + diagram(rails_svg(), 560, 220, "A metal rod resting on two rails, seen from above. The current in the rod is at right angles to the magnetic field, so there is a force on the rod along the rails.")
            + r"<p><b>How the marks fall.</b> AQA set a rod on rails for 6 marks: the substitution into $F = BIl$, the force, the mass in kg, the substitution into $F = ma$, the acceleration, and the velocity each had a mark. The mark scheme said the $F = ma$ marks could still be given when the mass was not converted or the force was wrong. So a slip on line 2 costs one mark if lines 3 to 6 are written out, and all of them if only a final answer is written. The scheme's answer was the unrounded value, with the value to 2 or 3 significant figures allowed.</p>"
            + diagram(balance_svg(), 560, 210, "A current balance. The force on the wire in the magnetic field turns the bar one way; a small weight on the other side turns it back until it balances.")
            + r"<p><b>The current balance (Physics only).</b> When the bar balances, the moment of the weight about the pivot equals the moment of the force on the wire. If the question gives that moment, divide it by the distance from the pivot to <b>the wire</b> to get the force on the wire. In AQA's question (6 marks) the last mark was for the unit: the mark scheme accepted tesla or T and did not accept a lower-case t.</p>"
            r"<p><b>The assumption.</b> $F = BIl$ is for a conductor at right angles to the field. Asked to state one assumption in a calculation with it, write that <b>the wire is at right angles to the magnetic field</b>. An AQA mark scheme also allowed: the field is uniform, the current is constant, the wire is straight.</p>"
            r"<p><b>The transformer pair</b> is taught, with a worked example, in <a href='#aqa-magnetism/transformer-hard'>Transformer calculations the hard way</a>. The Physics Equations Sheet writes the turns as $n_p$ and $n_s$ (this page also uses $N_p$ and $N_s$; they mean the same) and the power equation as $V_s I_s = V_p I_p$. AQA's 5-mark questions state that the transformer is 100% efficient, which is what lets you write power output = power input. The mark schemes accepted either route: the potential difference from the turns and then the current from the power, or a current from the power first.</p>",
        ),
        worked(
            "Force, then acceleration, then velocity",
            "A brass rod rests across two horizontal rails in a magnetic field, as in the diagram. When the switch is closed the current in the rod is " + fmt(w_I) + " A and the rod accelerates uniformly from rest for " + "%.2f" % w_t + " s before it leaves the field. Mass of rod = " + ("%.1f" % w_m_g) + " g; length of rod in the field = " + "%.3f" % w_l + " m; magnetic flux density = " + fmt(w_B) + " T. Calculate the maximum possible velocity of the rod as it leaves the field. (6 marks)",
            [
                r"Force on the rod: $F = B I l = " + fmt(w_B) + r" \times " + fmt(w_I) + r" \times " + "%.3f" % w_l + "$.",
                r"$F = " + fmt(w_F) + "$ N.",
                r"Convert the mass: $" + ("%.1f" % w_m_g) + r"$ g $= " + "%.4f" % w_m + "$ kg.",
                r"Resultant force $= $ mass $\times$ acceleration: $" + fmt(w_F) + " = " + "%.4f" % w_m + r" \times a$.",
                r"$a = " + fmt(w_F) + r" \div " + "%.4f" % w_m + " = " + ("%.1f" % w_a) + "$ m/s².",
                r"From rest, $\Delta v = a t = " + ("%.1f" % w_a) + r" \times " + "%.2f" % w_t + " = " + fmt(w_v) + "$ m/s. It is the maximum possible because friction on the rails would make the resultant force smaller than the force from the field.",
            ],
        ),
        practice("Chains of two and three equations", [
            group("aq-mag-chain-q1", "A copper rod rests across two horizontal rails in a magnetic field of flux density " + "%.2f" % a_B + " T. The length of rod in the field is " + "%.3f" % a_l + " m and its mass is " + fmt(a_m_g) + " g. The current in the rod is " + fmt(a_I) + " A.", [
                numeric("aq-mag-chain-q1a", "Calculate the force on the rod.", a_F, "N",
                        r"$F = BIl$; every value is already in its SI unit.",
                        [r"$F = B I l = " + "%.2f" % a_B + r" \times " + fmt(a_I) + r" \times " + "%.3f" % a_l + "$", r"$F = " + fmt(a_F) + "$ N"], label="a"),
                numeric("aq-mag-chain-q1b", "Calculate the acceleration of the rod. Take the force from part (a) as the resultant force.", a_a, "m/s²",
                        "Convert the mass to kg first.",
                        [r"$" + fmt(a_m_g) + r"$ g $= " + "%.3f" % a_m + "$ kg", r"$a = F \div m = " + fmt(a_F) + r" \div " + "%.3f" % a_m + "$", r"$a = " + ("%.1f" % a_a) + "$ m/s²"], label="b"),
                numeric("aq-mag-chain-q1c", "The rod starts from rest and stays in the field for " + "%.2f" % a_t + " s. Calculate its velocity as it leaves the field.", a_v, "m/s",
                        r"$\Delta v = at$.",
                        [r"$\Delta v = a t = " + ("%.1f" % a_a) + r" \times " + "%.2f" % a_t + "$", r"$v = " + ("%.1f" % a_v) + "$ m/s"], label="c"),
            ]),
            numeric("aq-mag-chain-q2", "A light aluminium rod of mass " + fmt(b_m_g) + " g lies across two rails. A " + ("%.1f" % b_l_cm) + " cm length of the rod is in a magnetic field of flux density " + "%.2f" % b_B + " T, at right angles to it. A current of " + str(b_I_mA) + " mA is switched on and the rod accelerates uniformly from rest for " + "%.2f" % b_t + " s. Calculate the maximum possible velocity of the rod. (6 marks)",
                    b_v, "m/s",
                    "Three conversions, then force, acceleration, velocity.",
                    [
                        r"Convert: $" + str(b_I_mA) + r"$ mA $= " + "%.2f" % b_I + r"$ A; $" + ("%.1f" % b_l_cm) + r"$ cm $= " + "%.3f" % b_l + r"$ m; $" + fmt(b_m_g) + r"$ g $= " + "%.4f" % b_m + "$ kg",
                        r"$F = B I l = " + "%.2f" % b_B + r" \times " + "%.2f" % b_I + r" \times " + "%.3f" % b_l + " = " + "%.4f" % b_F + "$ N",
                        r"$a = F \div m = " + "%.4f" % b_F + r" \div " + "%.4f" % b_m + " = " + fmt(b_a) + "$ m/s²",
                        r"$\Delta v = a t = " + fmt(b_a) + r" \times " + "%.2f" % b_t + " = " + fmt(b_v) + "$ m/s (0.29 m/s to 2 significant figures)",
                    ]),
            numeric("aq-mag-chain-q3", "In a current balance like the one in the diagram, a wire " + ("%.1f" % c_l_cm) + " cm long sits in a magnetic field, " + fmt(c_d_cm) + " cm from the pivot, and carries a current of " + fmt(c_I) + r" A. The bar balances when a small weight on the other side gives a moment of $6.0 \times 10^{-4}$ N m about the pivot. Calculate the magnetic flux density at the wire. (5 marks)",
                    c_B, "T",
                    r"The moment of the force on the wire equals the moment of the weight: $M = Fd$ gives $F$, then $F = BIl$.",
                    [
                        r"Convert: $" + fmt(c_d_cm) + r"$ cm $= " + "%.2f" % c_d + r"$ m; $" + ("%.1f" % c_l_cm) + r"$ cm $= " + "%.3f" % c_l + "$ m",
                        r"$M = F d$: $6.0 \times 10^{-4} = F \times " + "%.2f" % c_d + "$",
                        r"$F = 6.0 \times 10^{-4} \div " + "%.2f" % c_d + " = " + "%.4f" % c_F + "$ N",
                        r"$F = B I l$: $" + "%.4f" % c_F + r" = B \times " + fmt(c_I) + r" \times " + "%.3f" % c_l + "$",
                        r"$B = " + "%.4f" % c_F + r" \div (" + fmt(c_I) + r" \times " + "%.3f" % c_l + ") = " + ("%.3f" % c_B) + "$ T",
                    ], tags=HP),
            choice("aq-mag-chain-q4", "Which is the correct symbol for the unit of magnetic flux density?",
                   ["T", "t", "N m", "N/kg"], 0,
                   "The unit is the tesla, symbol T (a capital). When AQA asked for the unit, the mark scheme accepted \"tesla\" or T and did not accept a lower-case t. N m is the unit of a moment and N/kg is the unit of gravitational field strength."),
            written("aq-mag-chain-q5", r"A student calculates the force on a power cable in the Earth's magnetic field using $F = BIl$. State one assumption the student has made. (1)",
                    marks([
                        "The cable is <b>at right angles to the magnetic field</b>.",
                    ]) + "<p>An AQA mark scheme also allowed: the field is uniform; the current is constant; the cable is straight.</p>", lines=2),
            numeric("aq-mag-chain-q6", "A transformer is connected to the " + str(d_Vp) + " V mains supply. It has " + str(d_np) + " turns on its primary coil and " + str(d_ns) + " turns on its secondary coil. The power output of the transformer is " + fmt(d_P) + " W. The transformer is 100% efficient. Calculate the current in the secondary coil. (5 marks)",
                    d_Is, "A",
                    "The turns give the potential difference across the secondary coil; then power output = potential difference × current.",
                    [
                        r"$\dfrac{V_p}{V_s} = \dfrac{n_p}{n_s}$: $\dfrac{" + str(d_Vp) + r"}{V_s} = \dfrac{" + str(d_np) + "}{" + str(d_ns) + "}$",
                        r"$V_s = " + str(d_Vp) + r" \times \dfrac{" + str(d_ns) + "}{" + str(d_np) + "} = " + fmt(d_Vs) + "$ V",
                        r"Power output $= V_s I_s$: $" + fmt(d_P) + " = " + fmt(d_Vs) + r" \times I_s$",
                        r"$I_s = " + fmt(d_P) + r" \div " + fmt(d_Vs) + " = " + ("%.1f" % d_Is) + "$ A",
                        r"The other route: $I_p = " + fmt(d_P) + r" \div " + str(d_Vp) + " = " + fmt(sf(d_P / d_Vp, 3)) + r"$ A, then $V_s I_s = V_p I_p$ with $V_s = " + fmt(d_Vs) + "$ V gives the same $I_s$.",
                    ], tags=HP),
            numeric("aq-mag-chain-q7", "A hot-wire cutter uses a transformer to give a large current in a short wire. The transformer has " + str(e_np) + " turns on its primary coil and " + str(e_ns) + " turns on its secondary coil. The current in the secondary coil is " + str(e_Is) + " A when the power output is " + str(e_P) + " W. The transformer is 100% efficient. Calculate the current in the primary coil. (5 marks)",
                    e_Ip, "A",
                    "Find the potential difference across the secondary coil from the power, then the primary potential difference from the turns, then use the power again.",
                    [
                        r"Power output $= V_s I_s$: $" + str(e_P) + r" = V_s \times " + str(e_Is) + r"$, so $V_s = " + ("%.1f" % e_Vs) + "$ V",
                        r"$\dfrac{V_p}{V_s} = \dfrac{n_p}{n_s}$: $\dfrac{V_p}{" + ("%.1f" % e_Vs) + r"} = \dfrac{" + str(e_np) + "}{" + str(e_ns) + "}$",
                        r"$V_p = " + ("%.1f" % e_Vs) + r" \times " + str(e_np) + r" \div " + str(e_ns) + " = " + fmt(e_Vp) + "$ V",
                        r"100% efficient, so $V_p I_p = " + str(e_P) + r"$ W: $" + fmt(e_Vp) + r" \times I_p = " + str(e_P) + "$",
                        r"$I_p = " + str(e_P) + r" \div " + fmt(e_Vp) + " = " + fmt(e_Ip) + "$ A",
                    ], tags=HP),
        ], intro="The current-balance and transformer questions are Physics only. Every equation here is on the Physics Equations Sheet."),
    ],
)
s["subtopic"] = ["s2", "s3"]
s["after"] = "motor-force-hard"
SECTIONS.append(s)

FACTS += [
    fact("A question gives $B$, $I$, $l$, a mass and a time and asks for a velocity. Which equations, in which order?", r"$F = BIl$ for the force, $a = F \div m$ for the acceleration (mass in kg), then $\Delta v = at$.", CH),
    fact("(Physics only) A current balance question gives a moment. How do you get the magnetic flux density?", r"$F = M \div d$ with the distance from the pivot to the wire, then $B = F \div (Il)$.", CH),
    fact("What is the unit of magnetic flux density, and how is its symbol written?", "The tesla, T: a capital letter. An AQA mark scheme did not accept a lower-case t.", CH),
    fact("State one assumption made when $F = BIl$ is used.", "The wire is at right angles to the magnetic field. (Also allowed by an AQA mark scheme: the field is uniform, the current is constant, the wire is straight.)", CH),
    fact("In a 6-mark chain calculation, why write every line?", "Each substitution and each value has its own mark, and an AQA mark scheme still gave the later marks when an earlier value was wrong or a mass was not converted.", CH),
    fact("(Physics only) A transformer question gives the turns, one potential difference and a power, and asks for a current. Which equations?", r"$V_p / V_s = n_p / n_s$ for the missing potential difference, then $V_s I_s = V_p I_p$ (each side is the power, if the transformer is 100% efficient).", CH),
]

# ---------------------------------------------------------------------
# G3 · The loudspeaker 6-mark question [H, P]
# ---------------------------------------------------------------------

SPK = "aq-mag-speaker-six"

AIR_CHAIN = [
    "The varying current makes the coil <b>vibrate</b>.",
    "The coil is fixed to the cone, so the vibrating coil makes the <b>cone vibrate</b>.",
    "The vibrating cone makes the <b>air molecules move</b>.",
    "The movement of the air molecules produces the <b>pressure variations</b> in the air that are the sound wave.",
    "The air molecules bunch together to form <b>compressions</b> and spread apart to form <b>rarefactions</b>.",
]

# AQA's own credited points go on lines of their own, before and after the
# author's chain; the chain itself is always the seven steps, in full.
AQA_BEFORE = "The current in the circuit is <b>varying</b>, and it passes through the coil."
AQA_AFTER = "Reversing the current reverses the force, and a larger current gives a larger force."
AIR_PLAIN = [
    "So the varying current makes the coil vibrate, and the coil makes the cone vibrate.",
    "The vibrating cone makes the air molecules move, which produces the pressure variations of a sound wave.",
    "The air molecules bunch together to form compressions and spread apart to form rarefactions.",
]
SIX_POINTS = [AQA_BEFORE] + list(SPEAKER_CHAIN) + [AQA_AFTER] + AIR_PLAIN

s = section(
    SPK, "tricky", "The loudspeaker 6-mark question: from a varying current to a sound wave", "4.7.2.4",
    equations=[r"\text{varying current} \rightarrow \text{varying force on the coil} \rightarrow \text{coil and cone vibrate} \rightarrow \text{pressure variations in the air}"],
    blurb="AQA's 6-mark question on this part of the course asked how a loudspeaker converts the current in a circuit to a sound wave. The answer has two halves: the motor effect chain that ends with a force on the coil, and the chain from the vibrating coil to compressions and rarefactions in the air. The top level needs both halves, in order, with each change in the current linked to a change in the sound.",
    tags=HP,
    checklist=[
        "Write the motor effect chain for the loudspeaker, ending with the force on the coil",
        "Carry the explanation on from the coil to the cone, the air molecules and the pressure variations",
        "Link the size and the frequency of the current to the loudness and the pitch of the sound",
        "Explain how headphones work in the same way",
    ],
    parts=[
        explain(
            "What the top level needs",
            "<p>Six-mark questions are marked in three levels. For this question AQA's mark scheme described them like this:</p>"
            "<table class='tbl'><tr><th>Level</th><th>Marks</th><th>What the answer is like</th></tr>"
            "<tr><td>3</td><td>5 to 6</td><td>a <b>detailed</b> explanation <b>linking variations in current to the pressure variations of a sound wave</b>, in a <b>logical sequence</b></td></tr>"
            "<tr><td>2</td><td>3 to 4</td><td>a number of relevant points, but not made precisely; a link between the loudspeaker and a sound wave is made</td></tr>"
            "<tr><td>1</td><td>1 to 2</td><td>some relevant points, but fragmented, with no logical structure</td></tr></table>"
            "<p>So an answer that stops at \"the cone moves and makes a sound\" has not reached the sound wave, and an answer that only describes sound has not explained the loudspeaker. Write both halves.</p>"
            "<p><b>First half: current to force.</b> This is the standard explanation (the figure is in <a href='#aqa-magnetism/speaker-microphone'>Loudspeaker and microphone</a>):</p>"
            + chain_list(SPEAKER_CHAIN) +
            "<p><b>Second half: coil to sound wave.</b></p>"
            + chain_list(AIR_CHAIN)
            + diagram(sound_svg(), 640, 205, "The cone pushes the air in front of it. Where the molecules are bunched together the pressure is higher (a compression); where they are spread apart it is lower (a rarefaction).")
            + "<p><b>The links.</b> \"Variations\" is the word to notice in the question. Say what each change in the current does:</p>"
            "<table class='tbl'><tr><th>The current…</th><th>so the force on the coil…</th><th>so the sound wave…</th></tr>"
            "<tr><td>reverses direction</td><td>reverses direction: the coil moves out, then in</td><td>has a compression, then a rarefaction</td></tr>"
            "<tr><td>is larger</td><td>is larger: the coil and cone move further</td><td>has larger pressure variations (a louder sound)</td></tr>"
            "<tr><td>varies more times each second (a higher frequency)</td><td>changes direction more often: the cone vibrates at the frequency of the current</td><td>has the same, higher frequency (a higher pitch)</td></tr></table>"
            "<p><b>Headphones</b> are small moving-coil loudspeakers held close to the ear. The specification names them, and the explanation is the same one.</p>",
        ),
        worked(
            "A Level 3 answer",
            "A radio sends a varying current to its moving-coil loudspeaker. The coil of the loudspeaker sits in the gap between the poles of a permanent magnet and is fixed to a paper cone. Explain how the loudspeaker converts the current in the circuit to a sound wave. (6 marks)",
            SIX_POINTS,
        ),
        practice("From current to sound", [
            written("aq-mag-spk-q1", "Each earpiece of a pair of headphones is a small moving-coil loudspeaker. A phone sends a varying current to the earpiece. The listener turns the volume up, so the current is larger, and then plays a note of higher frequency. Explain how each change in the current changes the sound wave from the earpiece. (4)",
                    marks([
                        "A larger current gives a <b>larger force on the coil</b>.",
                        "So the coil and cone move further, and the <b>pressure variations</b> in the air are <b>larger</b>: the sound is louder.",
                        "At a higher frequency the current reverses more times each second, so the <b>force on the coil reverses more times each second</b> (the force alternates at the same frequency as the current).",
                        "So the cone vibrates at the higher frequency, and the compressions and rarefactions leave it more often: the sound wave has the <b>same, higher frequency</b> (a higher pitch).",
                    ]), lines=6,
                    hint="Take the size of the current first, then its frequency. For each: the force, the cone, the air."),
            written("aq-mag-spk-q2", "A student writes: \"There is a current in the coil, so the coil vibrates and makes a sound.\" Write the steps that are missing between the current in the coil and the coil vibrating. (3)",
                    "<p>The missing steps are steps 2 to 7 of the standard explanation. Any three of them, in this order, answer the question:</p>"
                    + marks(SPEAKER_CHAIN[1:]), lines=6),
            written("aq-mag-spk-q3", "Describe how the vibrating cone of a loudspeaker produces a sound wave in the air. (3)",
                    marks([
                        "The vibrating cone makes the <b>air molecules</b> next to it <b>move</b>.",
                        "The movement of the air molecules produces <b>pressure variations</b> in the air.",
                        "The molecules bunch together to form <b>compressions</b> and spread apart to form <b>rarefactions</b>, which travel away from the cone as the sound wave.",
                    ]), lines=4),
            choice("aq-mag-spk-q4", "The current in the coil of a loudspeaker is made larger. Its frequency stays the same. How does the sound change?",
                   ["It is louder, with the same pitch", "It is louder, with a higher pitch", "It has a higher pitch, with the same loudness", "It does not change"], 0,
                   "The size of the current affects the size of the force on the coil. A larger force moves the coil and cone further, so the pressure variations are larger and the sound is louder. The cone still vibrates at the frequency of the current, so the pitch is the same."),
            choice("aq-mag-spk-q5", "The frequency of the current in the coil of a loudspeaker is doubled. The size of the current stays the same. What happens to the frequency of the sound wave?",
                   ["It doubles", "It halves", "It stays the same", "It becomes four times as large"], 0,
                   "The force on the coil alternates at the same frequency as the current, so the coil and cone vibrate at that frequency and the pressure variations in the air have that frequency too."),
            written("aq-mag-spk-q6", "A steady direct current is passed through the coil of a loudspeaker. The cone moves once and then stays still, and no continuous sound is heard. Explain why. (3)",
                    marks([
                        "A steady current gives a <b>constant force</b> on the coil, in <b>one direction</b>.",
                        "So the coil and cone move one way and stay there: the cone does <b>not vibrate</b>.",
                        "With no vibration there are <b>no pressure variations</b> in the air (no compressions and rarefactions), so there is no sound wave.",
                    ]), lines=4, hint="What must the force keep doing for the cone to vibrate?"),
            choice("aq-mag-spk-q7", "Which list is in the order in which things happen in a loudspeaker?",
                   [
                       "varying current in the coil → varying force on the coil → cone vibrates → air molecules move → pressure variations",
                       "varying current in the coil → cone vibrates → varying force on the coil → pressure variations → air molecules move",
                       "pressure variations → air molecules move → cone vibrates → varying force on the coil → varying current in the coil",
                       "varying force on the coil → varying current in the coil → air molecules move → cone vibrates → pressure variations",
                   ], 0,
                   "The current comes first and causes the force. The force makes the coil and cone vibrate, the cone moves the air molecules, and their movement is the pressure variation. The list that starts with pressure variations has the loudspeaker's steps backwards."),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "dc-motor"
SECTIONS.append(s)

FACTS += [
    fact("What must a top-level answer to the 6-mark loudspeaker question do?", "Give a detailed explanation, in a logical sequence, that links the variations in the current to the pressure variations of the sound wave.", SPK),
    fact("In a loudspeaker, what happens to the force on the coil when the current reverses, and when it gets larger?", "Reversing the current reverses the force. A larger current gives a larger force.", SPK),
    fact("Give the steps from the vibrating coil of a loudspeaker to the sound wave.", "The coil makes the cone vibrate; the cone makes the air molecules move; their movement produces pressure variations: compressions where they bunch together, rarefactions where they spread apart.", SPK),
    fact("What sets the frequency of the sound from a loudspeaker?", "The frequency of the current: the force on the coil alternates at the same frequency as the current, so the cone vibrates at that frequency.", SPK),
    fact("Why does a steady direct current in a loudspeaker give no continuous sound?", "The force on the coil is constant and in one direction, so the cone does not vibrate and there are no pressure variations.", SPK),
    fact("How do headphones produce sound?", "In the same way as a moving-coil loudspeaker: the motor effect converts variations in current to pressure variations in the air.", SPK),
]

TYPES = []
REMOVE = ["mic-vs-speaker"]
