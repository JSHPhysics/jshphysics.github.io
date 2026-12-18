"""AQA-only sections for aqa-atomic-structure. Built into data/aqa-atomic-structure.json by build_aqa.py.

R1  aq-atomic-decay-grid        N      Decay equations in boxes and on a mass number / atomic number grid
R6  aq-atomic-timeline          N      The discovery timeline: electron, nucleus, proton, neutron
R3  aq-atomic-dose              N, P   Radiation dose in millisieverts
R2  aq-atomic-net-decline       T, H   Net decline as a ratio
R4  aq-atomic-half-life-hazard  T, P   Half-life and hazard
R7  aq-atomic-tangent           T, H   Activity from a tangent to a number of nuclei against time graph
R7  aq-atomic-chain-reaction    T, P   Drawing a chain reaction

The borrowed section `decays` stays on the page: it teaches the rules for
each decay and embeds the calculation types. R1 stands beside it.
"""

from math import exp

from revlib import (
    axis, choice, curve, dashed, data, diagram, explain, fact, fmt, graph,
    group, mark, mark_scheme, marks, numeric, practice, sample, section, sf,
    tangent, worked, written,
)
from le_diagrams import ACCENT, INK, INK2, LINE, ray, solid, text

PAGE = "aqa-atomic-structure"

SECTIONS = []
FACTS = []
TYPES = []
REMOVE = []


def tex(value):
    """A number as TeX, in standard form when it is very large or very small."""
    if value != 0 and (abs(value) >= 1e5 or abs(value) < 1e-3):
        mantissa, power = ("%.2e" % value).split("e")
        mantissa = fmt(float(mantissa))
        return mantissa + r" \times 10^{" + str(int(power)) + "}"
    return fmt(value)


def std(value):
    """A number as TeX, always in standard form."""
    mantissa, power = ("%.1e" % value).split("e")
    return mantissa + r" \times 10^{" + str(int(power)) + "}"


def nuclide(mass, atomic, symbol):
    return "{}^{" + str(mass) + "}_{" + str(atomic) + r"}\mathrm{" + symbol + "}"


# Whole-number counts: the default 2% would accept the uncorrected number (219 for 215).
EXACT = 0.001

ALPHA = r"{}^{4}_{2}\mathrm{He}"
BETA = r"{}^{\;0}_{-1}\mathrm{e}"


# ---------------------------------------------------------------------
# R1 · Decay equations in boxes and on a grid
# ---------------------------------------------------------------------


def grid_svg():
    """Thorium-232 -> alpha -> beta -> beta on a mass number / atomic number grid."""

    def px(atomic):
        return 110 + (atomic - 87) * 85

    def py(mass):
        return 236 - (mass - 226) * 22

    svg = ""
    for atomic in range(87, 92):
        svg += solid(px(atomic), py(226), px(atomic), py(234), LINE, 0.6)
        svg += text(px(atomic), py(226) + 18, str(atomic), 11, INK2)
    for mass in range(226, 235):
        svg += solid(px(87), py(mass), px(91), py(mass), LINE, 0.6)
        if mass % 2 == 0:
            svg += text(px(87) - 10, py(mass) + 4, str(mass), 11, INK2, "end")
    svg += text((px(87) + px(91)) / 2, py(226) + 38, "atomic number", 12, INK)
    svg += "<text x='22' y='%s' text-anchor='middle' transform='rotate(-90 22 %s)' style='fill:var(--ink);font-size:12px'>mass number</text>" % (py(230), py(230))
    # the three decays
    svg += ray(px(90), py(232), px(88), py(228), ACCENT, True, 2)
    svg += ray(px(88), py(228), px(89), py(228), INK, True, 2)
    svg += ray(px(89), py(228), px(90), py(228), INK, True, 2)
    for atomic, mass, name, dx, dy, anchor in (
        (90, 232, "W", 10, -8, "start"), (88, 228, "X", -10, 16, "end"),
        (89, 228, "Y", 0, 22, "middle"), (90, 228, "Z", 10, 16, "start"),
    ):
        svg += "<circle cx='%s' cy='%s' r='5' style='fill:var(--ink)'/>" % (px(atomic), py(mass))
        svg += text(px(atomic) + dx, py(mass) + dy, name, 13, INK, anchor, "bold")
    svg += text(px(89) - 18, py(230) - 10, "alpha: 2 to the left, 4 down", 11, ACCENT, "end")
    svg += text(px(89), py(228) - 12, "beta: 1 to the right, same height", 11, INK)
    return svg


GRID_PRACTICE = graph(
    axis("atomic number", 94, 1, mn=86, minor=1),
    axis("mass number", 242, 4, mn=222, minor=4),
    [data([[92, 238], [90, 234], [91, 234], [92, 234], [90, 230], [88, 226]])],
    "Six nuclei plotted on a grid of mass number against atomic number: A at 92 and 238, B at 90 and 234, C at 91 and 234, D at 92 and 234, E at 90 and 230, F at 88 and 226",
    marks_list=[
        mark(92, 238, "A", dx=10, dy=-8), mark(90, 234, "B", dx=-10, dy=-8), mark(91, 234, "C", dx=0, dy=-10),
        mark(92, 234, "D", dx=10, dy=-8), mark(90, 230, "E", dx=-10, dy=-8), mark(88, 226, "F", dx=-10, dy=-8),
    ],
)

GRID_NEUTRONS = 238 - 92
BOX_ALPHA = 219 - 4
BOX_BETA = 55 + 1
CHAIN_ATOMIC = 88 - 2 * 2 + 1
CHAIN_MASS = 228 - 2 * 4

s = section(
    "aq-atomic-decay-grid", "nn", "Decay equations the AQA way: boxes and the grid", "4.4.2.2",
    equations=[
        r"\text{alpha: mass number} - 4,\ \text{atomic number} - 2",
        r"\text{beta: mass number the same},\ \text{atomic number} + 1",
    ],
    blurb="AQA sets decay equations in two forms. In one the equation is printed with empty boxes for you to fill. In the other the nuclei are points on a grid of mass number against atomic number and you draw or follow the arrow for a decay.",
    checklist=[
        "Fill the boxes in an alpha or beta decay equation so that the mass numbers and the atomic numbers balance",
        "Find the number of neutrons in a nucleus plotted on a grid of mass number against atomic number",
        "Draw or follow the arrow for an alpha decay and for a beta decay on the grid",
        "Explain why alpha and beta decays in the ratio one to two give a nucleus of the same element",
    ],
    parts=[
        explain(
            "Boxes",
            r"<p>The rules for each decay are in <a href='#aqa-atomic-structure/decays'>Decay equations: what each decay does to A and Z</a>. This section is about the two ways AQA asks you to use them, and it needs alpha and beta decay only.</p>"
            r"<p>AQA prints the element symbols for you and writes the particles as $" + ALPHA + r"$ for alpha and $" + BETA + r"$ for beta. Your job is the missing numbers. Add up the top numbers on the right and they must equal the top number on the left. Do the same for the bottom numbers.</p>"
            r"<p>$$" + nuclide(226, 88, "Ra") + r" \rightarrow " + nuclide("\\,?\\,", 86, "Rn") + " + " + ALPHA + r"$$</p>"
            r"<p>Top: $226 = \,? + 4$, so the box is 222. Bottom, as a check: $88 = 86 + 2$.</p>"
            r"<p>$$" + nuclide(131, 53, "I") + r" \rightarrow " + nuclide(131, "\\,?\\,", "Xe") + " + " + BETA + r"$$</p>"
            r"<p>Bottom: $53 = \,? + (-1)$, so the box is 54. The $-1$ on the beta particle is what makes the atomic number go up.</p>"
            r"<p>Put each number in its own box. An AQA mark scheme for a beta decay with two boxes gave one mark for each number and accepted them in that order only, so the right two numbers in the wrong boxes scored nothing.</p>",
        ),
        explain(
            "The grid",
            diagram(grid_svg(), 520, 290, "Nucleus W decays by alpha emission to X. X decays by beta emission to Y, and Y by beta emission to Z.")
            + r"<p>On a grid with <b>atomic number</b> along the bottom and <b>mass number</b> up the side, every nucleus is one point.</p>"
            r"<table class='tbl'><tr><th>You are asked for</th><th>What to do on the grid</th></tr>"
            r"<tr><td>the number of neutrons</td><td>read both numbers for the point, then mass number − atomic number</td></tr>"
            r"<tr><td>two nuclei of the same element</td><td>find two points with the <b>same atomic number</b> (one directly above the other)</td></tr>"
            r"<tr><td>an alpha decay</td><td>the arrow ends <b>2 to the left and 4 down</b></td></tr>"
            r"<tr><td>a beta decay</td><td>the arrow ends <b>1 to the right, at the same height</b></td></tr></table>"
            r"<p>Read the scale on the mass number axis before you count squares: the gridlines are often 2 or 4 apart. When you draw an arrow, work out the two numbers for where it ends first. An AQA mark scheme for drawing an alpha decay arrow gave one mark for a line ending at the correct atomic number and one for the same line ending at the correct mass number.</p>",
        ),
        worked(
            "Back to the same element",
            r"In the figure above, nucleus W emits an alpha particle, and then two beta particles are emitted one after the other. Explain why nucleus Z is the same element as nucleus W. (3 marks)",
            [
                r"<b>The alpha decay:</b> one alpha decay <b>decreases the atomic number by 2</b> (90 to 88).",
                r"<b>The beta decays:</b> each beta decay increases the atomic number by 1, so two beta decays <b>increase the atomic number by 2</b> (88 to 90).",
                r"<b>So:</b> the atomic number of Z is the <b>same as the atomic number of W</b>, and the atomic number decides the element. (The mass number has fallen by 4, so Z is a different isotope of that element.)",
                r"AQA's mark scheme for an explanation like this gave the last mark only when the first two had been scored. The conclusion needs both changes written down first.",
            ],
        ),
        practice("Boxes and the grid", [
            group("aq-atom-grid-q1", "The graph shows six nuclei, A to F, plotted by mass number and atomic number.", [
                numeric("aq-atom-grid-q1a", "How many neutrons are there in nucleus A?", GRID_NEUTRONS, "",
                        "Read the mass number and the atomic number of A, then subtract.",
                        [r"A is at atomic number 92 and mass number 238.", r"Neutrons $= 238 - 92 = " + str(GRID_NEUTRONS) + "$"], label="a", tolerance=EXACT),
                choice("aq-atom-grid-q1b", "Which nucleus is the same element as nucleus B?", ["C", "D", "E", "F"], 2,
                       "B and E both have atomic number 90. Nuclei with the same atomic number have the same number of protons, so they are the same element.", label="b"),
                choice("aq-atom-grid-q1c", "Nucleus E decays by emitting an alpha particle. Which nucleus is formed?", ["B", "C", "D", "F"], 3,
                       "Alpha decay takes 2 off the atomic number (90 to 88) and 4 off the mass number (230 to 226). That point is F.", label="c"),
                choice("aq-atom-grid-q1d", "Nucleus B decays by emitting a beta particle. Which nucleus is formed?", ["A", "C", "D", "E"], 1,
                       "Beta decay adds 1 to the atomic number (90 to 91) and leaves the mass number at 234. That point is C.", label="d"),
                written("aq-atom-grid-q1e", "Nucleus A decays by emitting an alpha particle. Describe the arrow you would draw on the graph to show this decay. (2)",
                        marks(["The arrow starts at A and ends at <b>atomic number 90</b>.", "The same arrow ends at <b>mass number 234</b> (so it ends on B)."]), lines=2, label="e"),
            ], graph=GRID_PRACTICE),
            numeric("aq-atom-grid-q2", r"What number goes in the box? $" + nuclide(219, 86, "Rn") + r" \rightarrow " + nuclide("\\,?\\,", 84, "Po") + " + " + ALPHA + "$",
                    BOX_ALPHA, "", "The top numbers on the right must add up to the top number on the left.",
                    [r"Top numbers: $219 = \,? + 4$", r"$? = 219 - 4 = " + str(BOX_ALPHA) + "$", r"Check the bottom numbers: $86 = 84 + 2$"], tolerance=EXACT),
            numeric("aq-atom-grid-q3", r"What number goes in the box? $" + nuclide(137, 55, "Cs") + r" \rightarrow " + nuclide(137, "\\,?\\,", "Ba") + " + " + BETA + "$",
                    BOX_BETA, "", "The bottom numbers on the right must add up to 55. The beta particle counts as −1.",
                    [r"Bottom numbers: $55 = \,? + (-1)$", r"$? = 55 + 1 = " + str(BOX_BETA) + "$", r"Check the top numbers: $137 = 137 + 0$"], tolerance=EXACT),
            group("aq-atom-grid-q4", r"A nucleus has atomic number 88 and mass number 228. It decays three times: it emits a beta particle, then an alpha particle, then another alpha particle.", [
                numeric("aq-atom-grid-q4a", "What is the atomic number of the final nucleus?", CHAIN_ATOMIC, "",
                        "Beta adds 1 to the atomic number. Each alpha takes 2 off.",
                        [r"Beta: $88 + 1 = 89$", r"Two alphas: $89 - 2 - 2 = " + str(CHAIN_ATOMIC) + "$"], label="a", tolerance=EXACT),
                numeric("aq-atom-grid-q4b", "What is the mass number of the final nucleus?", CHAIN_MASS, "",
                        "Only the alpha decays change the mass number.",
                        [r"Beta: no change, 228", r"Two alphas: $228 - 4 - 4 = " + str(CHAIN_MASS) + "$"], label="b", tolerance=EXACT),
            ]),
            written("aq-atom-grid-q5", "A nucleus emits two alpha particles and then four beta particles. Explain why the final nucleus is the same element as the first nucleus. (3)",
                    marks([
                        "Two alpha decays <b>decrease the atomic number by 4</b> (2 each).",
                        "Four beta decays <b>increase the atomic number by 4</b> (1 each).",
                        "So the atomic number of the final nucleus is the <b>same as the atomic number of the first nucleus</b> (same number of protons, same element).",
                    ]), lines=4),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "decays"
SECTIONS.append(s)

FACTS += [
    fact("How does AQA write an alpha particle and a beta particle in an equation?", r"Alpha: $" + ALPHA + r"$. Beta: $" + BETA + r"$.", "aq-atomic-decay-grid"),
    fact("A box is missing from a decay equation. What is the check?", "The mass numbers (top) add up to the same on both sides, and so do the atomic numbers (bottom).", "aq-atomic-decay-grid"),
    fact("Alpha decay on a grid of mass number against atomic number?", "The arrow ends 2 to the left and 4 down.", "aq-atomic-decay-grid"),
    fact("Beta decay on a grid of mass number against atomic number?", "The arrow ends 1 to the right at the same height.", "aq-atomic-decay-grid"),
    fact("Neutrons in a nucleus plotted on the grid?", "Mass number − atomic number.", "aq-atomic-decay-grid"),
    fact("Why does one alpha decay and then two beta decays give the same element?", "The alpha decay decreases the atomic number by 2 and the two beta decays increase it by 2, so the atomic number ends where it started.", "aq-atomic-decay-grid"),
]


# ---------------------------------------------------------------------
# R6 · The discovery timeline
# ---------------------------------------------------------------------


def timeline_svg():
    svg = solid(40, 70, 600, 70, LINE, 2)
    steps = [
        (90, "1897", "electron", "plum pudding model"),
        (240, "1911", "nucleus", "nuclear model"),
        (400, "1920", "proton", "the charge of the nucleus"),
        (545, "1932", "neutron", "neutrons in the nucleus"),
    ]
    for x, year, name, model in steps:
        svg += solid(x, 60, x, 80, INK, 2)
        svg += text(x, 48, year, 13, INK, "middle", "bold")
        svg += text(x, 100, name, 13, ACCENT, "middle", "bold")
        svg += text(x, 118, model, 10.5, INK2)
    svg += text(40, 22, "before: atoms as tiny spheres that could not be divided", 11, INK2, "start")
    svg += text(320, 142, "Bohr adapts the nuclear model soon after the nucleus: electrons orbit at specific distances", 10.5, INK2)
    return svg


YEARS = ["1897", "1911", "1920", "1932"]

s = section(
    "aq-atomic-timeline", "nn", "The discovery timeline: electron, nucleus, proton, neutron", "4.4.1.3",
    equations=[r"\text{electron} \rightarrow \text{nucleus} \rightarrow \text{proton} \rightarrow \text{neutron}"],
    blurb="AQA asks for the order in which the parts of the atom were discovered and what each discovery did to the model. The order is the electron, then the nucleus, then the proton, then the neutron.",
    checklist=[
        "Put the electron, nucleus, proton and neutron in the order they were discovered",
        "Say what atoms were thought to be before the electron was discovered",
        "Link each discovery to the change it made to the model of the atom",
        "Give the difference between the plum pudding model and the nuclear model, and between the nuclear model and the Bohr model",
    ],
    parts=[
        explain(
            "Four discoveries in order",
            diagram(timeline_svg(), 640, 155, "The order of the four discoveries, with the model each one led to.")
            + r"<table class='tbl'><tr><th>Step</th><th>What was found</th><th>What it did to the model</th></tr>"
            r"<tr><td>Before</td><td>nothing smaller than an atom was known</td><td>atoms were thought to be <b>tiny spheres that could not be divided</b></td></tr>"
            r"<tr><td><b>Electron</b> (1897)</td><td>a negative particle much smaller than an atom</td><td>the atom can be divided, so the <b>plum pudding model</b>: a ball of positive charge with negative electrons embedded in it</td></tr>"
            r"<tr><td><b>Nucleus</b> (1911)</td><td>the results of the alpha particle scattering experiment</td><td>the <b>nuclear model</b> replaced the plum pudding model: the mass of the atom is concentrated at the centre, in a nucleus that is charged</td></tr>"
            r"<tr><td>Bohr</td><td>calculations that agreed with experimental observations</td><td>the nuclear model was adapted: electrons orbit the nucleus <b>at specific distances</b></td></tr>"
            r"<tr><td><b>Proton</b> (1920)</td><td>the positive charge of any nucleus is a whole number of smaller particles, each with the same positive charge</td><td>those particles were named <b>protons</b></td></tr>"
            r"<tr><td><b>Neutron</b> (1932)</td><td>James Chadwick's experimental work gave the evidence for neutrons in the nucleus</td><td>the nucleus contains protons and neutrons. This was about <b>20 years after</b> the nucleus became an accepted idea</td></tr></table>"
            r"<p>You are not asked for the details of Bohr's or Chadwick's experimental work. The evidence from the scattering experiment is in <a href='#aqa-atomic-structure/atomic-model'>How and why the model of the atom changed</a>.</p>"
            r"<p>An AQA question gave the four particles and the four years and asked for a line from each particle to its year. The mark scheme gave 2 marks for four correct lines and 1 mark for two or three, and a second line drawn from a particle lost the mark for that particle.</p>",
        ),
        explain(
            "One sentence for each change of model",
            r"<table class='tbl'><tr><th>Asked for the difference between…</th><th>Write</th></tr>"
            r"<tr><td>the plum pudding model and the nuclear model</td><td>In the plum pudding model the positive charge is <b>spread through the whole atom</b>, with the electrons embedded in it. In the nuclear model the positive charge and most of the mass are <b>concentrated in a nucleus at the centre</b>, with the electrons orbiting it, so most of the atom is empty space.</td></tr>"
            r"<tr><td>the nuclear model and the Bohr model</td><td>In the Bohr model the electrons orbit the nucleus <b>at specific distances</b>. (In the nuclear model they could orbit at any distance.)</td></tr></table>"
            r"<p>AQA's mark scheme for the second of these gave the mark for electrons orbiting at specific distances, and allowed &quot;energy levels&quot; or &quot;shells&quot; in place of &quot;specific distances&quot;.</p>"
            r"<p>The general point, which can be asked about any of these steps: <b>new experimental evidence may lead to a scientific model being changed or replaced</b>. The old model could not explain the new evidence and the new model could.</p>",
        ),
        worked(
            "Putting discoveries in order",
            "A student writes: \"The plum pudding model has protons and electrons mixed together in a ball.\" Use the order of the discoveries to explain why the student is wrong, and describe the plum pudding model correctly. (3 marks)",
            [
                "<b>The order:</b> the plum pudding model came after the discovery of the <b>electron</b> and before the discovery of the nucleus. The <b>proton</b> was not discovered until after the nucleus, so the model cannot contain protons.",
                "<b>The positive part:</b> in the plum pudding model the atom is a <b>ball of positive charge</b>. The positive charge is spread through the whole ball; it is not made of separate particles.",
                "<b>The negative part:</b> the negative <b>electrons are embedded</b> in the ball.",
            ],
        ),
        practice("The timeline", [
            group("aq-atom-time-q1", "Choose the year in which each was discovered.", [
                choice("aq-atom-time-q1a", "The nucleus", YEARS, 1, "The nuclear model came from the alpha particle scattering experiment. It is second in the order, after the electron.", label="a"),
                choice("aq-atom-time-q1b", "The neutron", YEARS, 3, "The neutron was last, about 20 years after the nucleus became an accepted idea.", label="b"),
                choice("aq-atom-time-q1c", "The electron", YEARS, 0, "The electron was first. Its discovery showed that atoms could be divided and led to the plum pudding model.", label="c"),
                choice("aq-atom-time-q1d", "The proton", YEARS, 2, "The proton was named after the nucleus was discovered, once the charge of a nucleus was found to be a whole number of equal positive charges.", label="d"),
            ]),
            choice("aq-atom-time-q2", "Which discovery led to the plum pudding model of the atom?",
                   ["the electron", "the nucleus", "the proton", "the neutron"], 0,
                   "Before the electron was discovered, atoms were thought to be tiny spheres that could not be divided. Finding a negative particle smaller than an atom meant the atom had parts, and the plum pudding model was the first model with electrons in it."),
            written("aq-atom-time-q3", "What were atoms thought to be before the electron was discovered? (1)",
                    marks(["<b>Tiny spheres that could not be divided.</b>"]), lines=1),
            written("aq-atom-time-q4", "Describe the difference between the plum pudding model of the atom and the nuclear model of the atom. (2)",
                    marks([
                        "Plum pudding model: the atom is a <b>ball of positive charge</b> with electrons embedded in it (the positive charge and the mass are spread through the whole atom).",
                        "Nuclear model: the positive charge and (most of) the mass are <b>concentrated in a nucleus at the centre</b>, with electrons orbiting it (and most of the atom is empty space).",
                    ]), lines=3),
            written("aq-atom-time-q5", "How is the Bohr model of the atom different from the nuclear model of the atom? (1)",
                    marks(["In the Bohr model the electrons orbit the nucleus <b>at specific distances</b> (energy levels or shells). In the nuclear model they could orbit at any distance."]), lines=2),
            choice("aq-atom-time-q6", "James Chadwick's experimental work provided the evidence for which particle?",
                   ["the electron", "the alpha particle", "the proton", "the neutron"], 3,
                   "Chadwick's work showed that neutrons exist within the nucleus, about 20 years after the nucleus became an accepted scientific idea."),
            written("aq-atom-time-q7", "The nuclear model replaced the plum pudding model. Explain why scientists replace one model with another. (2)",
                    marks([
                        "<b>New experimental evidence</b> is found (here, the results of the alpha particle scattering experiment)…",
                        "…which the old model <b>cannot explain</b> and the new model can, so the model is changed or replaced.",
                    ]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "electrons-ions"
SECTIONS.append(s)

FACTS += [
    fact("Order of discovery of the four parts of the atom?", "Electron, nucleus, proton, neutron.", "aq-atomic-timeline"),
    fact("Years of discovery: electron, nucleus, proton, neutron?", "1897, 1911, 1920, 1932.", "aq-atomic-timeline"),
    fact("What were atoms thought to be before the electron was discovered?", "Tiny spheres that could not be divided.", "aq-atomic-timeline"),
    fact("Which discovery led to the plum pudding model?", "The electron.", "aq-atomic-timeline"),
    fact("What did Bohr change in the nuclear model?", "Electrons orbit the nucleus at specific distances.", "aq-atomic-timeline"),
    fact("Whose work gave the evidence for the neutron, and when?", "James Chadwick's, about 20 years after the nucleus became an accepted idea.", "aq-atomic-timeline"),
    fact("Why is a scientific model changed or replaced?", "New experimental evidence is found that the old model cannot explain.", "aq-atomic-timeline"),
]


# ---------------------------------------------------------------------
# R3 · Radiation dose
# ---------------------------------------------------------------------

W_FLIGHT_RATE, W_FLIGHT_HOURS, W_DAY_DOSE = 0.0050, 12, 0.0040
W_FLIGHT_DOSE = sf(W_FLIGHT_RATE * W_FLIGHT_HOURS, 2)
W_DAYS = sf(W_FLIGHT_DOSE / W_DAY_DOSE, 2)

D1_RATE, D1_HOURS = 0.0025, 8
D1 = sf(D1_RATE * D1_HOURS, 2)
D2_MSV = 2.7
D2 = sf(D2_MSV / 1000, 2)
D3_RATE, D3_HOURS, D3_DAY = 0.0045, 6, 0.0060
D3_SHIFT = sf(D3_RATE * D3_HOURS, 2)
D3 = sf(D3_SHIFT / D3_DAY, 2)
D4_SCAN, D4_YEAR = 5.4, 2.7
D4 = sf(D4_SCAN / D4_YEAR, 2)
D5_YEAR, D5_DAYS = 7.3, 365
D5 = sf(D5_YEAR / D5_DAYS, 2)

s = section(
    "aq-atomic-dose", "nn", "Radiation dose in millisieverts", "4.4.3.1",
    equations=[r"1000\ \text{mSv} = 1\ \text{Sv}", r"\text{dose} = \text{dose each hour} \times \text{number of hours}"],
    blurb="Radiation dose is a measure of the risk of harm from the radiation a person's body absorbs. It is measured in sieverts, and the doses in questions are in millisieverts. The unit is given in the question; the work is multiplying and comparing.",
    tags=["P"],
    checklist=[
        "Convert between millisieverts and sieverts",
        "Calculate a total dose from a dose each hour (or each day) and a time",
        "Find how long one person takes to receive the same dose as another",
        "Explain why the dose a person receives depends on their occupation and on where they live",
    ],
    parts=[
        explain(
            "Dose, occupation and location",
            r"<p><b>Radiation dose</b> is measured in <b>sieverts (Sv)</b>. A sievert is a very large dose, so questions use millisieverts: $1000$ mSv $= 1$ Sv. You are given the unit and do not need to learn it.</p>"
            r"<p>Everyone receives a dose from <a href='#aqa-atomic-structure/background'>background radiation</a> all the time. How big it is depends on two things.</p>"
            r"<table class='tbl'><tr><th></th><th>Higher dose</th><th>Why</th></tr>"
            r"<tr><td><b>Occupation</b></td><td>pilots and cabin crew</td><td>cosmic rays come from space; high in the air there is less atmosphere above the aircraft to absorb them</td></tr>"
            r"<tr><td></td><td>workers in nuclear power stations, people who work with X-rays or radioactive sources in hospitals</td><td>they work near sources of nuclear radiation or X-rays</td></tr>"
            r"<tr><td><b>Location</b></td><td>people living where the rocks are more radioactive (granite, for example)</td><td>rocks are a natural source of background radiation</td></tr>"
            r"<tr><td></td><td>people living at high altitude, or near the site of a nuclear accident or weapons test</td><td>more cosmic rays; fallout is a man-made source</td></tr></table>"
            r"<p><b>The calculation</b> is always the same idea: total dose = dose in each hour (or day, or year) × number of hours (or days, or years). To compare two people, work out one person's total dose first, then divide it by the other person's dose each day.</p>"
            r"<p>Watch the time units. One person's dose is often given for each hour and the other's for each day.</p>",
        ),
        worked(
            "Days for the same dose",
            r"A member of cabin crew receives a dose of $" + fmt(W_FLIGHT_RATE) + r"$ mSv from cosmic rays in each hour of flying. A hospital worker receives a dose of $" + fmt(W_DAY_DOSE) + r"$ mSv from her work each day. Calculate the number of days it takes the hospital worker to receive the same dose as the cabin crew member receives on a " + str(W_FLIGHT_HOURS) + "-hour flight. (3 marks)",
            [
                r"<b>Total dose on the flight:</b> $" + fmt(W_FLIGHT_RATE) + r" \times " + str(W_FLIGHT_HOURS) + " = " + fmt(W_FLIGHT_DOSE) + r"$ mSv",
                r"<b>Divide by the dose each day:</b> $\dfrac{" + fmt(W_FLIGHT_DOSE) + "}{" + fmt(W_DAY_DOSE) + "}$",
                r"<b>Answer:</b> $= " + fmt(W_DAYS) + r"$ days",
                r"There is more than one route. An AQA mark scheme for a question like this gave the first mark for the total dose in the stated time, and also accepted finding the worker's dose each hour first, or dividing one person's dose each hour by the other person's dose each day and multiplying by the number of hours.",
            ],
        ),
        practice("Dose", [
            numeric("aq-atom-dose-q1", r"A pilot receives a dose of $" + fmt(D1_RATE) + r"$ mSv from cosmic rays in each hour of flying. Calculate the dose the pilot receives on a flight lasting " + str(D1_HOURS) + " hours.",
                    D1, "mSv", "Total dose = dose each hour × number of hours.",
                    [r"<b>Working:</b> $" + fmt(D1_RATE) + r" \times " + str(D1_HOURS) + "$", r"<b>Answer:</b> $= " + fmt(D1) + r"$ mSv"]),
            numeric("aq-atom-dose-q2", r"In one town the average dose from background radiation is $" + fmt(D2_MSV) + r"$ mSv each year. Give this dose in sieverts.",
                    D2, "Sv", "1000 mSv = 1 Sv, so divide by 1000.",
                    [r"<b>Working:</b> $\dfrac{" + fmt(D2_MSV) + r"}{1000}$", r"<b>Answer:</b> $= " + fmt(D2) + r"$ Sv"]),
            numeric("aq-atom-dose-q3", r"A guide in a cave receives a dose of $" + fmt(D3_RATE) + r"$ mSv in each hour underground. An office worker receives a dose of $" + fmt(D3_DAY) + r"$ mSv from background radiation each day. Calculate the number of days it takes the office worker to receive the same dose as the guide receives in a " + str(D3_HOURS) + "-hour shift.",
                    D3, "days", "Find the guide's total dose for the shift first. Then divide by the office worker's dose each day.",
                    [r"<b>Guide's dose in the shift:</b> $" + fmt(D3_RATE) + r" \times " + str(D3_HOURS) + " = " + fmt(D3_SHIFT) + r"$ mSv",
                     r"<b>Divide by the dose each day:</b> $\dfrac{" + fmt(D3_SHIFT) + "}{" + fmt(D3_DAY) + "}$",
                     r"<b>Answer:</b> $= " + fmt(D3) + r"$ days"]),
            numeric("aq-atom-dose-q4", r"A medical scan gives a patient a dose of $" + fmt(D4_SCAN) + r"$ mSv. The average dose from background radiation where the patient lives is $" + fmt(D4_YEAR) + r"$ mSv each year. Calculate the number of years of background radiation that gives the same dose as the scan.",
                    D4, "years", "Divide the dose from the scan by the dose each year.",
                    [r"<b>Working:</b> $\dfrac{" + fmt(D4_SCAN) + "}{" + fmt(D4_YEAR) + "}$", r"<b>Answer:</b> $= " + fmt(D4) + r"$ years"]),
            numeric("aq-atom-dose-q5", r"A person living in an area with granite rocks receives a dose of $" + fmt(D5_YEAR) + r"$ mSv from background radiation in one year (" + str(D5_DAYS) + " days). Calculate the average dose each day.",
                    D5, "mSv", "Dose each day = dose in the year ÷ number of days.",
                    [r"<b>Working:</b> $\dfrac{" + fmt(D5_YEAR) + "}{" + str(D5_DAYS) + "}$", r"<b>Answer:</b> $= " + fmt(D5) + r"$ mSv"]),
            choice("aq-atom-dose-q6", "Which person is likely to receive the largest dose from cosmic rays in a year?",
                   ["an airline pilot", "a coal miner", "a deep-sea diver", "a shop worker"], 0,
                   "Cosmic rays come from space. A pilot spends many hours high in the atmosphere, where there is less air above to absorb them. The miner and the diver are shielded by rock and water."),
            written("aq-atom-dose-q7", "Two people of the same age receive different doses of radiation in a year. Give two reasons why this could be. (2)",
                    marks([
                        "Their <b>occupations</b> differ: one may work with radioactive sources or X-rays, in a nuclear power station, or as aircrew.",
                        "They live in different <b>locations</b>: the rocks in one place may be more radioactive, or one may live at a higher altitude or nearer the site of a nuclear accident.",
                    ]), lines=3),
            written("aq-atom-dose-q8", "Explain why cabin crew receive a larger dose of radiation in a year than people who work on the ground at the airport. (2)",
                    marks([
                        "Cabin crew are exposed to (more) <b>cosmic rays from space</b>.",
                        "High in the air there is <b>less atmosphere above them to absorb</b> the cosmic rays (and they spend many hours there).",
                    ]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "background"
SECTIONS.append(s)

FACTS += [
    fact("Unit of radiation dose?", "The sievert (Sv). Questions use millisieverts and give the unit.", "aq-atomic-dose"),
    fact("Millisieverts in a sievert?", r"$1000$ mSv $= 1$ Sv.", "aq-atomic-dose"),
    fact("Two things that change the dose a person receives from background radiation?", "Their occupation and their location.", "aq-atomic-dose"),
    fact("Why do pilots receive a higher dose?", "Cosmic rays from space: high up there is less atmosphere above to absorb them.", "aq-atomic-dose"),
    fact("How do you find the days for one person to receive the same dose as another?", "Work out the first person's total dose, then divide by the second person's dose each day.", "aq-atomic-dose"),
]


# ---------------------------------------------------------------------
# R2 · Net decline as a ratio (Higher)
# ---------------------------------------------------------------------

N1_HALF_LIVES = 4
N1 = 2 ** N1_HALF_LIVES
N2_HALF, N2_FACTOR = 4.17, 8
N2_COUNT = 3
N2 = sf(N2_HALF * N2_COUNT, 4)
N3_MASS, N3_HALF, N3_TIME = 2.4e-5, 8.0, 32
N3_COUNT = int(N3_TIME / N3_HALF)
N3 = sf(N3_MASS * 2 ** N3_COUNT, 3)
N4_START, N4_END, N4_TIME = 960, 30, 310
N4_FACTOR = N4_START // N4_END
N4_COUNT = 5
assert 2 ** N4_COUNT == N4_FACTOR
N4 = sf(N4_TIME / N4_COUNT, 2)
N5_HALF, N5_TIME = 21.5, 86
N5_COUNT = int(N5_TIME / N5_HALF)
assert N5_COUNT * N5_HALF == N5_TIME
N5_RATIO = 2 ** N5_COUNT
N5_START = 7200
N5_END = sf(N5_START / N5_RATIO, 3)
WN_MASS, WN_HALF, WN_TIME = 3.5e-6, 26.0, 78
WN_COUNT = int(WN_TIME / WN_HALF)
WN = sf(WN_MASS * 2 ** WN_COUNT, 2)

s = section(
    "aq-atomic-net-decline", "tricky", "Net decline as a ratio", "4.4.2.3",
    equations=[r"\text{after } n \text{ half-lives: } \dfrac{\text{amount left}}{\text{amount at the start}} = \dfrac{1}{2^{n}}"],
    blurb="The Higher papers ask how far an emission has fallen after a number of half-lives, as a ratio. Count the half-lives, halve that many times, and write what is left compared with the start. The numbers are often awkward: half-lives with decimals and masses in standard form.",
    tags=["H"],
    checklist=[
        "Find the number of half-lives from a time and a half-life",
        "Express the net decline after a number of half-lives as a ratio or a fraction",
        "Work back from an amount now to the amount at the start by doubling",
        "Do both with decimal half-lives and data in standard form",
    ],
    parts=[
        explain(
            "What the ratio is",
            r"<p>The <b>net decline</b> is how far the activity, the count rate, the number of nuclei or the mass of the isotope has fallen overall. As a ratio it compares what is left with what there was at the start.</p>"
            r"<table class='tbl'><tr><th>Half-lives</th><th>Left : start</th><th>As a fraction</th></tr>"
            r"<tr><td>1</td><td>1 : 2</td><td>$\tfrac{1}{2}$</td></tr><tr><td>2</td><td>1 : 4</td><td>$\tfrac{1}{4}$</td></tr>"
            r"<tr><td>3</td><td>1 : 8</td><td>$\tfrac{1}{8}$</td></tr><tr><td>4</td><td>1 : 16</td><td>$\tfrac{1}{16}$</td></tr>"
            r"<tr><td>5</td><td>1 : 32</td><td>$\tfrac{1}{32}$</td></tr></table>"
            r"<p><b>Three steps, and each one is worth writing down.</b></p>"
            r"<ol class='list'><li><b>Number of half-lives</b> = time ÷ half-life. Write it as a line of working.</li>"
            r"<li><b>Halve</b> that many times to go forwards in time, or <b>double</b> that many times to go back to the start. Show the halving or doubling, for example $\times 2 \times 2 \times 2$.</li>"
            r"<li><b>Answer</b>, as the ratio, the fraction or the amount the question asks for.</li></ol>"
            r"<p>An AQA mark scheme for a 3-mark question that worked back to a starting mass gave one mark for the number of half-lives, one for the doubling written out and one for the answer, and accepted the answer in standard form or as a decimal. A correct answer on its own scored all three marks, but an answer that is wrong with no working scores none.</p>"
            r"<p>The same halving with fractions and percentages is in <a href='#aqa-atomic-structure/half-life-hard'>Half-life the hard way</a>.</p>",
        ),
        worked(
            "Back to the start, in standard form",
            r"An isotope has a half-life of " + fmt(WN_HALF) + r" days. A sample now contains $" + tex(WN_MASS) + r"$ g of the isotope. Calculate the mass of the isotope in the sample " + str(WN_TIME) + " days ago, and give the net decline in the mass over that time as a ratio. (4 marks)",
            [
                r"<b>Number of half-lives:</b> $\dfrac{" + str(WN_TIME) + "}{" + fmt(WN_HALF) + "} = " + str(WN_COUNT) + "$",
                r"<b>Going back, so double " + str(WN_COUNT) + r" times:</b> $" + tex(WN_MASS) + r" \times 2 \times 2 \times 2$",
                r"<b>Mass at the start:</b> $= " + tex(WN) + r"$ g",
                r"<b>Net decline:</b> the mass left is $\tfrac{1}{" + str(2 ** WN_COUNT) + r"}$ of the mass at the start, a ratio of 1 : " + str(2 ** WN_COUNT) + ".",
            ],
        ),
        practice("Net decline", [
            numeric("aq-atom-decl-q1", "The count rate from a sample is measured, and measured again " + str(N1_HALF_LIVES) + r" half-lives later. The net decline in the count rate is the ratio 1 : $x$. What is $x$?",
                    N1, "", "Halve once for each half-life: 1 : 2, 1 : 4, …",
                    [r"<b>Halve " + str(N1_HALF_LIVES) + r" times:</b> $2 \times 2 \times 2 \times 2 = " + str(N1) + "$", r"The count rate falls to $\tfrac{1}{" + str(N1) + r"}$ of its value at the start, so the ratio is 1 : " + str(N1) + "."]),
            choice("aq-atom-decl-q2", "The activity of a source is measured now and again three half-lives later. What is the ratio of the activity then to the activity now?",
                   ["1 : 3", "1 : 6", "1 : 8", "1 : 9"], 2,
                   r"Three half-lives means halving three times: $\tfrac{1}{2} \times \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{8}$. The number of half-lives is not the number you divide by."),
            numeric("aq-atom-decl-q3", "An isotope has a half-life of " + fmt(N2_HALF) + r" s. Calculate the time taken for the activity of a sample to fall to $\tfrac{1}{" + str(N2_FACTOR) + "}$ of its starting value.",
                    N2, "s", "How many times do you halve to reach one eighth? Multiply the half-life by that number.",
                    [r"<b>Number of half-lives:</b> $\tfrac{1}{2} \rightarrow \tfrac{1}{4} \rightarrow \tfrac{1}{8}$ is " + str(N2_COUNT) + " half-lives",
                     r"<b>Working:</b> $" + str(N2_COUNT) + r" \times " + fmt(N2_HALF) + "$", r"<b>Answer:</b> $= " + fmt(N2) + r"$ s"]),
            numeric("aq-atom-decl-q4", "An isotope has a half-life of " + fmt(N3_HALF) + r" days. A sample contains $" + tex(N3_MASS) + r"$ g of the isotope. Calculate the mass of the isotope that was in the sample " + str(N3_TIME) + " days earlier.",
                    N3, "g", "Find the number of half-lives. You are going back in time, so double that many times.",
                    [r"<b>Number of half-lives:</b> $\dfrac{" + str(N3_TIME) + "}{" + fmt(N3_HALF) + "} = " + str(N3_COUNT) + "$",
                     r"<b>Double " + str(N3_COUNT) + r" times:</b> $" + tex(N3_MASS) + r" \times 2 \times 2 \times 2 \times 2$",
                     r"<b>Answer:</b> $= " + tex(N3) + r"$ g (or " + ("%.6f" % N3).rstrip("0") + " g)"]),
            numeric("aq-atom-decl-q5", "The count rate from a source falls from " + str(N4_START) + " counts per second to " + str(N4_END) + " counts per second in " + str(N4_TIME) + " s. Calculate the half-life of the source.",
                    N4, "s", "Find the ratio of the two count rates, then how many halvings give that ratio.",
                    [r"<b>Net decline:</b> $\dfrac{" + str(N4_END) + "}{" + str(N4_START) + r"} = \dfrac{1}{" + str(N4_FACTOR) + "}$",
                     r"<b>Number of half-lives:</b> $" + str(N4_FACTOR) + " = 2^{" + str(N4_COUNT) + "}$, so " + str(N4_COUNT) + " half-lives",
                     r"<b>Half-life:</b> $\dfrac{" + str(N4_TIME) + "}{" + str(N4_COUNT) + "} = " + fmt(N4) + r"$ s"]),
            group("aq-atom-decl-q6", "An isotope has a half-life of " + fmt(N5_HALF) + " s. The activity of a sample is " + str(N5_START) + " Bq.", [
                numeric("aq-atom-decl-q6a", "The net decline in the activity after " + str(N5_TIME) + r" s is the ratio 1 : $x$. What is $x$?",
                        N5_RATIO, "", "Number of half-lives first: time ÷ half-life.",
                        [r"<b>Number of half-lives:</b> $\dfrac{" + str(N5_TIME) + "}{" + fmt(N5_HALF) + "} = " + str(N5_COUNT) + "$",
                         r"<b>Halve " + str(N5_COUNT) + r" times:</b> $2^{" + str(N5_COUNT) + "} = " + str(N5_RATIO) + "$, so the ratio is 1 : " + str(N5_RATIO) + "."], label="a"),
                numeric("aq-atom-decl-q6b", "Calculate the activity of the sample after " + str(N5_TIME) + " s.",
                        N5_END, "Bq", "Divide the starting activity by the number from part (a).",
                        [r"<b>Working:</b> $\dfrac{" + str(N5_START) + "}{" + str(N5_RATIO) + "}$", r"<b>Answer:</b> $= " + fmt(N5_END) + r"$ Bq"], label="b"),
            ]),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "half-life-hard"
SECTIONS.append(s)

FACTS += [
    fact("What is the net decline after a number of half-lives, as a ratio?", r"What is left compared with the start: 1 : $2^{n}$ after $n$ half-lives.", "aq-atomic-net-decline"),
    fact("Net decline after 3 half-lives? After 5?", "1 : 8. 1 : 32.", "aq-atomic-net-decline"),
    fact("First line of working in any net decline question?", "Number of half-lives = time ÷ half-life.", "aq-atomic-net-decline"),
    fact("You know the mass now and need the mass three half-lives ago. What do you do?", r"Double three times: $\times 2 \times 2 \times 2$.", "aq-atomic-net-decline"),
]


# ---------------------------------------------------------------------
# R4 · Half-life and hazard (Physics only)
# ---------------------------------------------------------------------


def decay(start, half_life):
    return lambda t: start * 0.5 ** (t / half_life)


H_START, H_HALF, H_TRIGGER = 160, 4, 40
H_YEARS = 2 * H_HALF
assert decay(H_START, H_HALF)(H_YEARS) == H_TRIGGER
HAZARD_WORKED = graph(
    axis("time in years", 16, 2),
    axis("count rate in counts per second", 160, 40),
    [curve(sample(decay(H_START, H_HALF), 0, 16, 17)), dashed([[0, H_TRIGGER], [16, H_TRIGGER]])],
    "Count rate at the detector falling from 160 counts per second, halving every 4 years, with a dashed line at 40 counts per second",
    labels=[{"x": 12.5, "y": 50, "text": "alarm sounds below this", "anchor": "middle"}],
)

G_START, G_HALF, G_LIMIT = 240, 3, 60
G_YEARS = 2 * G_HALF
assert decay(G_START, G_HALF)(G_YEARS) == G_LIMIT
G_LATER = 9
G_RATE_LATER = sf(decay(G_START, G_HALF)(G_LATER), 2)
HAZARD_PRACTICE = graph(
    axis("time in years", 12, 1),
    axis("count rate in counts per second", 240, 60, minor=6),
    [curve(sample(decay(G_START, G_HALF), 0, 12, 13)), dashed([[0, G_LIMIT], [12, G_LIMIT]])],
    "Count rate at the detector with an empty carton falling from 240 counts per second, halving every 3 years, with a dashed line at 60 counts per second",
    labels=[{"x": 9.5, "y": 72, "text": "carton counted as full below this", "anchor": "middle"}],
)

ISOTOPES = [("P", 7.1e2), ("Q", 4.5e9), ("R", 2.6e-1), ("S", 1.9e5)]
ISOTOPE_TABLE = "<table class='tbl'><tr><th>Isotope</th><th>Half-life in s</th></tr>" + "".join(
    "<tr><td>" + name + "</td><td>$" + std(value) + "$</td></tr>" for name, value in ISOTOPES) + "</table>"
SHORTEST = min(range(len(ISOTOPES)), key=lambda i: ISOTOPES[i][1])
LONGEST = max(range(len(ISOTOPES)), key=lambda i: ISOTOPES[i][1])

s = section(
    "aq-atomic-half-life-hazard", "tricky", "Half-life and hazard: activity, then dose", "4.4.3.2",
    equations=[r"\text{shorter half-life} \rightarrow \text{greater activity} \rightarrow \text{greater dose each second}",
               r"\text{shorter half-life} \rightarrow \text{activity decreases quickly} \rightarrow \text{risk of harm decreases quickly}"],
    blurb="Half-lives run from a fraction of a second to billions of years. A question on the hazard is answered through the activity: say what the half-life does to the activity, then what the activity does to the dose or the risk. Restating the half-life scores nothing.",
    tags=["P"],
    checklist=[
        "Pick out the shortest and longest half-life from data in standard form",
        "Explain why the isotope with the shortest half-life is the biggest risk now, using activity and dose",
        "Explain why material with a short half-life is a hazard for less time, using activity and risk of harm",
        "Use a count rate graph and a trigger level to explain why a device needs a source with a long half-life",
    ],
    parts=[
        explain(
            "Two chains",
            r"<p>Take two samples with the same number of unstable nuclei. In the one with the <b>shorter half-life</b>, half of the nuclei decay in a shorter time, so more nuclei decay each second: it has the <b>greater activity</b>.</p>"
            r"<table class='tbl'><tr><th>Question</th><th>Chain to write</th></tr>"
            r"<tr><td>Which is the biggest risk to a person nearby <b>now</b>?</td><td>name the isotope with the shortest half-life → it has the <b>greatest activity</b> (emits the most radiation each second) → so the person absorbs the <b>greatest dose</b> of radiation each second</td></tr>"
            r"<tr><td>Why is waste with a shorter half-life less of a problem <b>later</b>?</td><td>its <b>activity decreases quickly</b> → so the <b>risk of harm decreases quickly</b> (it does not need to be stored or monitored for as long)</td></tr>"
            r"<tr><td>Why must waste with a long half-life be stored for so long?</td><td>its activity decreases slowly → it stays a risk of harm for a very long time</td></tr></table>"
            r"<p>The word that earns the marks is <b>activity</b>. An AQA mark scheme for a question on which isotope is the biggest risk gave the first mark for naming the isotope, and the marks for &quot;greatest activity&quot; and &quot;greatest dose of radiation absorbed&quot; only if the right isotope had been named. It ignored &quot;shortest half-life&quot; as a reason. Saying so only repeats the table. Another AQA mark scheme ignored &quot;the waste is radioactive for less time&quot;.</p>"
            r"<p><b>Standard form.</b> The half-lives are often given as a table in standard form. Compare the powers of ten first: $4.0 \times 10^{-3}$ s is far shorter than $1.5 \times 10^{1}$ s. Only compare the numbers in front when the powers are equal.</p>"
            r"<p>How the half-life is matched to a job is in <a href='#aqa-atomic-structure/choosing-source'>Choosing a source: type and half-life, with reasons</a>.</p>",
        ),
        explain(
            "A device with a trigger level",
            r"<p>Some devices watch the count rate from a source and act when it falls below a set level. A smoke alarm sounds when smoke absorbs the alpha radiation and the count rate at its detector drops.</p>"
            r"<p>If the source had a short half-life, the count rate would fall by itself. Once it was below the trigger level the alarm would sound all the time. So the answer to &quot;why a long half-life?&quot; has two parts:</p>"
            r"<ol class='list'><li>a long half-life means the <b>count rate stays (approximately) constant</b>;</li>"
            r"<li>use the graph: say <b>when</b> the count rate of a short half-life source would fall below the trigger level, and that <b>after that the device would be triggered all the time</b>.</li></ol>"
            r"<p>An AQA mark scheme for a smoke alarm question of this kind said that &quot;so you don't have to replace the source&quot; was insufficient. The marks were for the constant count rate and for using the trigger level from the graph.</p>",
            tone="warn",
        ),
        worked(
            "Why the alarm needs a long half-life",
            "A smoke alarm sounds when the count rate at its detector is below " + str(H_TRIGGER) + " counts per second. The graph shows how the count rate at the detector would change, with no smoke, if the alarm were built with a source that has a half-life of " + str(H_HALF) + " years. Real smoke alarms use a source with a half-life of hundreds of years. Explain why. (2 marks)",
            [
                "<b>Long half-life:</b> with a half-life of hundreds of years the <b>count rate stays approximately constant</b> for the whole life of the alarm.",
                "<b>Use the graph:</b> with the " + str(H_HALF) + "-year source the count rate falls to " + str(H_TRIGGER) + " counts per second after <b>" + str(H_YEARS) + " years</b> (two half-lives). After that it is below the trigger level, so the <b>alarm would sound all the time</b>, with or without smoke.",
            ],
            graph=HAZARD_WORKED,
        ),
        practice("Half-life and hazard", [
            group("aq-atom-haz-q1", "The table gives the half-lives of four isotopes. A sample of each contains the same number of unstable nuclei, and all four emit beta radiation." + ISOTOPE_TABLE, [
                choice("aq-atom-haz-q1a", "Which isotope has the greatest activity?", [name for name, _ in ISOTOPES], SHORTEST,
                       r"R has the shortest half-life ($" + std(ISOTOPES[SHORTEST][1]) + r"$ s: the only negative power of ten), so its nuclei decay at the greatest rate.", label="a"),
                written("aq-atom-haz-q1b", "Explain which isotope would be the biggest risk to the health of a person standing near the samples, based only on the half-lives. (3)",
                        marks([
                            "Isotope <b>" + ISOTOPES[SHORTEST][0] + "</b>.",
                            "It has the <b>greatest activity</b> (it emits the most radiation each second).",
                            "So the person absorbs the <b>greatest dose</b> of radiation (each second).",
                        ]) + "<p>Writing only that it has the shortest half-life repeats the table and is not a reason.</p>", lines=4, label="b"),
                choice("aq-atom-haz-q1c", "The four samples are sealed in a store. Which one will stay a risk of harm for the longest time?", [name for name, _ in ISOTOPES], LONGEST,
                       r"Q has the longest half-life ($" + std(ISOTOPES[LONGEST][1]) + r"$ s, more than a hundred years), so its activity decreases the most slowly.", label="c"),
            ]),
            written("aq-atom-haz-q2", "The radioactive waste from one process has a much shorter half-life than the waste from another. Explain one advantage of the waste with the shorter half-life. (2)",
                    marks([
                        "Its <b>activity decreases quickly</b> (the nuclei decay at a greater rate).",
                        "So the <b>risk of harm decreases quickly</b> (it does not need to be stored, buried or monitored for as long).",
                    ]), lines=3),
            group("aq-atom-haz-q3", "A machine checks that cartons are full. A source is on one side of each carton and a detector on the other. The machine counts a carton as full when the count rate is below " + str(G_LIMIT) + " counts per second. The graph shows how the count rate with an <b>empty</b> carton would change over the years if the source had a half-life of " + str(G_HALF) + " years.", [
                numeric("aq-atom-haz-q3a", "After how many years would the machine count every carton as full, even an empty one?", G_YEARS, "years",
                        "Find where the curve meets the dashed line.",
                        ["The curve falls to " + str(G_LIMIT) + " counts per second at " + str(G_YEARS) + " years (two half-lives).", "After <b>" + str(G_YEARS) + " years</b> an empty carton gives a count rate below the level, so it is counted as full."], label="a"),
                numeric("aq-atom-haz-q3b", "What is the count rate with an empty carton after " + str(G_LATER) + " years?", G_RATE_LATER, "counts per second",
                        "Read the curve at 9 years, or halve 240 three times.",
                        [r"" + str(G_LATER) + " years is three half-lives.", r"$240 \rightarrow 120 \rightarrow 60 \rightarrow " + fmt(G_RATE_LATER) + r"$ counts per second"], label="b"),
                written("aq-atom-haz-q3c", "The machine is built with a source that has a half-life of 30 years. Explain why. (2)",
                        marks([
                            "A long half-life means the <b>count rate stays approximately constant</b> (over the years the machine is used).",
                            "With the " + str(G_HALF) + "-year source the count rate with an empty carton would be below " + str(G_LIMIT) + " counts per second after <b>" + str(G_YEARS) + " years</b>, so <b>every carton would be counted as full</b>.",
                        ]), lines=3, label="c"),
            ], graph=HAZARD_PRACTICE),
            choice("aq-atom-haz-q4", r"Which of these half-lives is the shortest?",
                   [r"$3.1 \times 10^{4}$ s", r"$8.9 \times 10^{-2}$ s", r"$1.2 \times 10^{-1}$ s", r"$9.9 \times 10^{0}$ s"], 1,
                   r"Compare the powers of ten first. $10^{-2}$ is the smallest power, so $8.9 \times 10^{-2}$ s (0.089 s) is the shortest, even though 8.9 is bigger than 1.2."),
            written("aq-atom-haz-q5", "A hospital has to store a spilled radioactive liquid until it is safe to dispose of. The isotope in it has a half-life of 6 hours. Explain why the liquid needs storing for only a few days. (2)",
                    marks([
                        "The half-life is short, so the <b>activity decreases quickly</b>.",
                        "So the <b>risk of harm decreases quickly</b>: after a few days (many half-lives) the activity is very low.",
                    ]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "choosing-source"
SECTIONS.append(s)

FACTS += [
    fact("Same number of nuclei, shorter half-life. What about the activity?", "It is greater: more nuclei decay each second.", "aq-atomic-half-life-hazard"),
    fact("Why is the isotope with the shortest half-life the biggest risk now?", "It has the greatest activity, so a person nearby absorbs the greatest dose of radiation each second.", "aq-atomic-half-life-hazard"),
    fact("Advantage of waste with a shorter half-life?", "Its activity decreases quickly, so the risk of harm decreases quickly.", "aq-atomic-half-life-hazard"),
    fact("Why does a smoke alarm need a source with a long half-life?", "The count rate stays approximately constant. With a short half-life it would fall below the trigger level and the alarm would sound all the time.", "aq-atomic-half-life-hazard"),
    fact("Comparing half-lives in standard form: what do you look at first?", "The power of ten.", "aq-atomic-half-life-hazard"),
]


# ---------------------------------------------------------------------
# R7 · Activity from a tangent; drawing a chain reaction
# ---------------------------------------------------------------------

# Number of nuclei (in millions) = 4e · exp(−t/200): the tangent at 200 s
# runs from (0, 8) to (400, 0), both on gridline intersections.
TW_TAU, TW_AT = 200, 200
TW_N_AT = 4
TW_TOP, TW_END = 2 * TW_N_AT, TW_AT + TW_TAU
TW_ACTIVITY = sf(TW_TOP * 1e6 / TW_END, 2)
TANGENT_WORKED = graph(
    axis("time in s", 600, 100),
    axis("number of nuclei in millions", 12, 2),
    [curve(sample(lambda t: TW_N_AT * exp(1 - t / TW_TAU), 0, 600, 19)), tangent([[0, TW_TOP], [TW_END, 0]])],
    "Number of undecayed nuclei in millions falling along a decay curve from about 10.9 million, with the tangent at 200 s drawn from 8 million at 0 s to zero at 400 s",
    marks_list=[mark(TW_AT, TW_N_AT, "200 s", dx=28, dy=-8)],
)

# Number of nuclei (in billions) = 3e · exp(−t/300): tangent at 300 s from (0, 6) to (600, 0).
TP_TAU, TP_AT = 300, 300
TP_N_AT = 3
TP_TOP, TP_END = 2 * TP_N_AT, TP_AT + TP_TAU
TP_ACTIVITY = sf(TP_TOP * 1e9 / TP_END, 2)
TANGENT_PRACTICE = graph(
    axis("time in s", 900, 100),
    axis("number of nuclei in billions", 10, 2),
    [curve(sample(lambda t: TP_N_AT * exp(1 - t / TP_TAU), 0, 900, 19)), tangent([[0, TP_TOP], [TP_END, 0]])],
    "Number of undecayed nuclei in billions falling along a decay curve from about 8.2 billion, with the tangent at 300 s drawn from 6 billion at 0 s to zero at 600 s",
    marks_list=[mark(TP_AT, TP_N_AT, "300 s", dx=28, dy=-8)],
)

# Reactor power (MW) = 1000 · exp((t − 10)/5): tangent at 10 min from (5, 0) to (15, 2000).
RP_TAU, RP_AT, RP_POWER = 5, 10, 1000
RP_X1, RP_X2, RP_Y2 = RP_AT - RP_TAU, 15, 2000
RP_RATE = sf((RP_Y2 - 0) / (RP_X2 - RP_X1), 2)
assert RP_POWER / RP_TAU == RP_RATE
POWER_GRAPH = graph(
    axis("time in minutes", 15, 5),
    axis("power output in MW", 3000, 500),
    [curve(sample(lambda t: RP_POWER * exp((t - RP_AT) / RP_TAU), 0, 15, 16)), tangent([[RP_X1, 0], [RP_X2, RP_Y2]])],
    "Power output of a reactor rising along a steepening curve to about 2700 MW at 15 minutes, with the tangent at 10 minutes drawn from zero at 5 minutes to 2000 MW at 15 minutes",
    marks_list=[mark(RP_AT, RP_POWER, "10 min", dx=-30, dy=-8)],
)


def chain_marks_svg():
    """A chain reaction drawn with the three things the drawing needs numbered."""

    def nucleus(x, y, size=15):
        return "<circle cx='%s' cy='%s' r='%s' style='fill:var(--accent);opacity:0.25;stroke:var(--accent);stroke-width:1.5'/>" % (x, y, size)

    def neutron(x, y):
        return "<circle cx='%s' cy='%s' r='4' style='fill:var(--ink)'/>" % (x, y)

    def badge(x, y, number):
        return ("<circle cx='%s' cy='%s' r='9' style='fill:none;stroke:var(--ink);stroke-width:1.2'/>" % (x, y)
                + text(x, y + 4, str(number), 11, INK, "middle", "bold"))

    svg = neutron(24, 120) + ray(30, 120, 78, 120, INK2, True, 1.2) + nucleus(96, 120)
    svg += text(96, 152, "large nucleus", 10, INK2)
    # first fission: two fragments and three neutrons
    svg += ray(110, 112, 158, 78, ACCENT, False, 1) + nucleus(166, 72, 9)
    svg += ray(110, 128, 158, 162, ACCENT, False, 1) + nucleus(166, 168, 9)
    svg += text(166, 196, "two fragments", 10, INK2)
    for ex, ey in ((250, 50), (262, 120), (250, 190)):
        svg += ray(112, 120, ex, ey, INK2, True, 1.2) + neutron(ex, ey)
    svg += badge(200, 30, 1)
    # one neutron goes on to a second large nucleus
    svg += ray(266, 120, 330, 120, INK2, True, 1.2) + nucleus(348, 120)
    svg += badge(300, 100, 2)
    svg += ray(362, 112, 404, 80, ACCENT, False, 1) + nucleus(412, 74, 9)
    svg += ray(362, 128, 404, 160, ACCENT, False, 1) + nucleus(412, 166, 9)
    for ex, ey in ((490, 80), (490, 160)):
        svg += ray(364, 120, ex, ey, INK2, True, 1.2) + neutron(ex, ey)
    svg += badge(500, 120, 3)
    svg += text(24, 104, "neutron", 10, INK2, "start")
    return svg


s = section(
    "aq-atomic-tangent", "tricky", "Activity from a tangent to a graph of number of nuclei against time", "4.4.2.3",
    equations=[r"\text{activity} = \text{gradient of the tangent to a graph of number of nuclei against time}"],
    blurb="A Higher question gives a curve of the number of nuclei against time and asks for the activity at one moment, with its unit. It is answered with a ruler and a pencil: a tangent, its gradient, and Bq.",
    tags=["H"],
    checklist=[
        "Draw a tangent to a curve at a given time and find its gradient from a large triangle",
        "Determine the activity of a sample from a graph of number of nuclei against time, and give the unit",
        "Find a rate of change of power from a tangent to a power against time graph",
    ],
    parts=[
        explain(
            "Activity is a gradient",
            r"<p><b>Activity is the rate at which a source of unstable nuclei decays.</b> On a graph of the number of undecayed nuclei against time, the rate at which that number falls is the <b>gradient</b>. The graph is a curve, so the gradient at one moment is the gradient of the <b>tangent</b> there.</p>"
            r"<ol class='list'><li><b>Draw the tangent</b> at the time asked for. Use a ruler. It touches the curve at that one point and does <b>not cross</b> the curve. Make it long: run it to both axes if you can.</li>"
            r"<li><b>Gradient</b> = change in number of nuclei ÷ change in time, read from the ends of your tangent.</li>"
            r"<li><b>Put the power of ten back.</b> If the axis says &quot;in millions&quot; or &quot;× $10^{20}$&quot;, the change in the number of nuclei needs that factor.</li>"
            r"<li><b>Give the unit: Bq</b> (becquerel). The graph slopes downwards; the activity is the size of the gradient, without the minus sign.</li></ol>"
            r"<p>An AQA mark scheme for a 4-mark question like this gave one mark for the tangent at the right time (it did not allow a line that crosses the graph line), one for an attempt at its gradient, one for an activity inside an allowed range, and one for the unit. The unit mark was for becquerel or Bq, and &quot;decays/second&quot; was ignored. Because tangents drawn by hand differ a little, a range of answers is accepted.</p>",
        ),
        worked(
            "Activity at 200 s",
            "The graph shows how the number of undecayed nuclei in a sample changes with time. The tangent to the curve at 200 s has been drawn. Determine the activity of the sample at 200 s. Give the unit. (4 marks)",
            [
                r"<b>Tangent:</b> it touches the curve at 200 s and meets the axes at 8 million nuclei (at 0 s) and at 400 s.",
                r"<b>Change in number of nuclei:</b> 8 million $= " + tex(TW_TOP * 1e6) + r"$. <b>Change in time:</b> 400 s.",
                r"<b>Gradient:</b> $\dfrac{" + tex(TW_TOP * 1e6) + "}{" + str(TW_END) + "} = " + tex(TW_ACTIVITY) + "$",
                r"<b>Activity:</b> $" + tex(TW_ACTIVITY) + r"$ <b>Bq</b> (" + str(int(TW_ACTIVITY)) + " nuclei decay each second).",
            ],
            graph=TANGENT_WORKED,
        ),
        practice("Tangents", [
            numeric("aq-atom-tan-q1", "The graph shows how the number of undecayed nuclei in a sample changes with time. The tangent to the curve at 300 s has been drawn. Determine the activity of the sample at 300 s, in Bq.",
                    TP_ACTIVITY, "Bq", r"Read the two ends of the tangent. The vertical axis is in billions (× $10^{9}$).",
                    [r"<b>Ends of the tangent:</b> 6 billion nuclei at 0 s, and zero at 600 s.",
                     r"<b>Gradient:</b> $\dfrac{" + tex(TP_TOP * 1e9) + "}{" + str(TP_END) + "}$",
                     r"<b>Answer:</b> $= " + tex(TP_ACTIVITY) + r"$ Bq"],
                    graph=TANGENT_PRACTICE),
            choice("aq-atom-tan-q2", "A question asks for the activity of a sample and says \"Give the unit\". Which unit should be written?",
                   ["Bq", "Sv", "counts", "s"], 0,
                   "Activity is measured in becquerels, Bq. The sievert is the unit of radiation dose, and a count is one reading on a detector."),
            written("aq-atom-tan-q3", "A student is asked to find the activity of a sample at 50 s from a curve of number of nuclei against time. The student draws a straight line from the point on the curve at 0 s to the point on the curve at 100 s and finds its gradient. Explain what the student should have drawn. (2)",
                    marks([
                        "A <b>tangent</b> to the curve <b>at 50 s</b>: a straight line that touches the curve at that point…",
                        "…and <b>does not cross</b> the curve. (The student's line cuts the curve twice, so its gradient is an average over 100 s.)",
                    ]), lines=3),
            choice("aq-atom-tan-q4", "The activity of a sample is found from tangents to its graph of number of nuclei against time, first at 100 s and then at 500 s. How do the two values compare?",
                   ["the activity at 500 s is smaller", "the activity at 500 s is larger", "the two activities are equal", "the activity at 500 s is zero"], 0,
                   "The curve gets less steep as time goes on, so the gradient of the tangent is smaller later. There are fewer undecayed nuclei left, so fewer decay each second."),
            numeric("aq-atom-tan-q5", "The graph shows how the power output of a nuclear reactor changes as it is started up. The tangent to the curve at 10 minutes has been drawn. Determine the rate of increase of the power output at 10 minutes, in MW per minute.",
                    RP_RATE, "MW/min", "Gradient of the tangent = change in power ÷ change in time, from the two ends of the tangent.",
                    [r"<b>Ends of the tangent:</b> 0 MW at " + str(RP_X1) + " minutes and " + str(RP_Y2) + " MW at " + str(RP_X2) + " minutes.",
                     r"<b>Gradient:</b> $\dfrac{" + str(RP_Y2) + " - 0}{" + str(RP_X2) + " - " + str(RP_X1) + "}$",
                     r"<b>Answer:</b> $= " + fmt(RP_RATE) + r"$ MW per minute"],
                    graph=POWER_GRAPH, tags=["P"]),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "aq-atomic-net-decline"
SECTIONS.append(s)

FACTS += [
    fact("How do you find activity from a graph of number of nuclei against time?", "Draw the tangent at that time and find its gradient.", "aq-atomic-tangent"),
    fact("What must a tangent not do?", "Cross the curve. It touches it at one point.", "aq-atomic-tangent"),
    fact("\"Determine the activity. Give the unit.\" Which unit?", "Bq (becquerel).", "aq-atomic-tangent"),
    fact("The axis says \"number of nuclei in millions\". What must the gradient include?", r"The factor of $10^{6}$.", "aq-atomic-tangent"),
]

s = section(
    "aq-atomic-chain-reaction", "tricky", "Drawing a chain reaction", "4.4.4.1",
    equations=[r"\text{fission} \rightarrow \text{2 or 3 neutrons} \rightarrow \text{another fission} \rightarrow \text{2 or 3 more neutrons}"],
    blurb="You can be asked to draw, complete or read a diagram of a chain reaction. A drawing that stops after the first fission shows fission; the chain needs a second fission caused by a neutron from the first.",
    tags=["P"],
    checklist=[
        "Draw a diagram of a chain reaction with the three things it needs",
        "Say what each shape and arrow in a diagram of a chain reaction shows",
    ],
    parts=[
        explain(
            "Drawing a chain reaction",
            diagram(chain_marks_svg(), 520, 210, "A chain reaction with the three things a drawing needs: (1) a large nucleus splitting into two fragments and releasing two or three neutrons; (2) one of those neutrons absorbed by another large nucleus; (3) that nucleus splitting and releasing two or three more neutrons.")
            + r"<p>You can be given the first neutron and the first large nucleus and asked to complete the diagram to show a chain reaction. What fission is and how the chain is controlled are in <a href='#aqa-atomic-structure/fission-reactor'>Fission, the chain reaction and the reactor</a>. A drawing needs three things, and an AQA mark scheme gave one mark for each:</p>"
            r"<ol class='list'><li>the nucleus <b>splitting into two fragments</b> and releasing <b>two or three neutrons</b>;</li>"
            r"<li><b>at least one</b> of those neutrons shown being <b>absorbed by another large nucleus</b>, which then splits;</li>"
            r"<li><b>two or three more neutrons</b> released from that second fission.</li></ol>"
            r"<p>Draw the fragments smaller than the nucleus they came from and roughly equal in size, draw the neutrons as small dots with arrows, and label what each shape is. A drawing that stops after the first fission shows fission but not a chain.</p>",
        ),
        worked(
            "Completing the diagram",
            "A diagram shows a neutron moving towards a large plutonium nucleus. Describe, in the order you would draw them, what to add so that the diagram shows a chain reaction. (3 marks)",
            [
                "<b>The first fission:</b> draw the nucleus <b>split into two fragments</b>, smaller than the nucleus and roughly equal in size, with <b>two or three neutrons</b> leaving as small dots with arrows.",
                "<b>The link:</b> draw <b>another large nucleus</b> in the path of one of those neutrons, with the arrow ending on it to show the neutron being <b>absorbed</b>, and show that nucleus splitting into two fragments.",
                "<b>The next generation:</b> draw <b>two or three more neutrons</b> leaving the second fission.",
                "Label one neutron, one large nucleus and one fragment so the diagram can be read.",
            ],
        ),
        practice("Chain reactions", [
            written("aq-atom-tan-q6", "A diagram shows one neutron about to be absorbed by a large uranium nucleus. Describe what you would add to the diagram to show a chain reaction. (3)",
                    marks([
                        "The nucleus <b>splitting into two fragments</b> (smaller nuclei) and releasing <b>two or three neutrons</b>.",
                        "<b>At least one</b> of these neutrons being <b>absorbed by another large nucleus</b>, which splits.",
                        "<b>Two or three more neutrons</b> released from this second fission.",
                    ]), lines=4),
            choice("aq-atom-tan-q7", "A student's diagram shows a neutron being absorbed by a large nucleus, and the nucleus splitting into two fragments and three neutrons. What must be added for the diagram to show a chain reaction?",
                   ["one of the neutrons splitting another large nucleus",
                    "gamma rays leaving each of the two fragments",
                    "the two fragments joining together again",
                    "control rods absorbing all three of the neutrons"], 0,
                   "A chain needs a second link: a neutron from the first fission causes another fission, and that fission releases neutrons of its own. Gamma rays are emitted in fission, but they do not carry the chain on."),
            choice("aq-atom-chain-q1", "In a diagram of a chain reaction, how many neutrons should be drawn leaving each nucleus that splits?",
                   ["two or three", "exactly one", "none", "five or six"], 0,
                   "Each fission releases two or three neutrons. With only one drawn, the diagram cannot show the number of fissions growing."),
            written("aq-atom-chain-q2", "A diagram of a chain reaction shows a small dot with an arrow pointing at a large circle. Two smaller circles and three small dots with arrows lead away from the large circle. One of these arrows ends on a second large circle. Describe what this diagram shows so far. (3)",
                    marks([
                        "A <b>neutron is absorbed by a large nucleus</b> (the first dot and the large circle).",
                        "The nucleus <b>splits into two smaller nuclei</b> (fragments) and releases <b>three neutrons</b>.",
                        "<b>One of the neutrons is absorbed by another large nucleus</b> (which will split in turn, carrying the chain on).",
                    ]), lines=4),
        ]),
    ],
)
s["subtopic"] = ["s4"]
s["after"] = "fission-reactor"
SECTIONS.append(s)

FACTS += [
    fact("Three things a drawing of a chain reaction needs?", "A nucleus splitting into two fragments with two or three neutrons; one of those neutrons absorbed by another large nucleus; two or three more neutrons from that fission.", "aq-atomic-chain-reaction"),
    fact("A drawing shows one nucleus splitting and three neutrons leaving. Why is it not a chain reaction yet?", "No neutron is shown being absorbed by another large nucleus and splitting it.", "aq-atomic-chain-reaction"),
    fact("How many neutrons leave each fission in a drawing of a chain reaction?", "Two or three.", "aq-atomic-chain-reaction"),
    fact("How should the two fragments be drawn?", "Smaller than the nucleus they came from and roughly equal in size.", "aq-atomic-chain-reaction"),
]
