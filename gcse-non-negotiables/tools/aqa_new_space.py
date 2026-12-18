"""AQA-only sections for aqa-space. Built into data/aqa-space.json by build_aqa.py.

The whole of 4.8 is Physics only, so every section carries P. None of the
five sections is on the Higher-only part of 4.8.1.3 (changing velocity at
unchanged speed; radius and speed of a stable orbit), so none carries H.

S1 aq-space-big-bang        (N) The Big Bang and the expanding universe
S4 aq-space-elements        (T) Where the elements come from
S5 aq-space-compare-stars   (T) Comparing the two life cycles; the temperature-luminosity diagram
S6 aq-space-orbit-calc      (T) Complete orbits in 24 hours, from a graph
S2 aq-space-not-understood  (T) What is not yet understood

Every number is computed here; the walkthroughs print the computed values.
"""

from math import cos, floor, log2, radians, sin

from revlib import (
    axis, choice, data, diagram, explain, fact, fmt, graph, group, line, mark,
    mark_scheme, marks, numeric, practice, section, sf, worked, written,
)
from le_diagrams import INK, INK2, LINE, ACCENT, dashed, ray, solid, text

PAGE = "aqa-space"

SECTIONS = []
FACTS = []
TYPES = []
REMOVE = []


def big(value):
    """A whole number with thin spaces between the thousands, for TeX."""
    whole = str(int(round(value)))
    groups = []
    while len(whole) > 3:
        groups.insert(0, whole[-3:])
        whole = whole[:-3]
    groups.insert(0, whole)
    return r"\,".join(groups)


# ---------------------------------------------------------------------
# Drawings
# ---------------------------------------------------------------------

SUN_LINES = [150, 232, 290, 398]


def spectra_svg(rows):
    """Dark lines in the spectrum of the Sun and of galaxies.

    rows: list of (label, shift in px towards the red end)."""
    top = 12
    bottom = top + 56 * (len(rows) - 1) + 36
    svg = text(120, bottom + 18, "blue end", 11, INK2, "start") + text(560, bottom + 18, "red end", 11, INK2, "end")
    for x in SUN_LINES:
        svg += dashed(x, top, x, bottom)
    y = top
    for label, shift in rows:
        svg += "<rect x='120' y='%s' width='440' height='36' style='fill:none;stroke:%s;stroke-width:1.5'/>" % (y, LINE)
        svg += text(110, y + 23, label, 12, INK, "end")
        for x in SUN_LINES:
            svg += solid(x + shift, y + 2, x + shift, y + 34, INK, 3)
        y += 56
    return svg


def spectra_height(rows):
    return 12 + 56 * (len(rows) - 1) + 36 + 28


def arrows_svg():
    """Galaxies round the Milky Way, each with a velocity arrow whose length
    grows with the galaxy's distance."""
    cx, cy = 300, 140
    svg = "<circle cx='%s' cy='%s' r='6' style='fill:%s'/>" % (cx, cy, ACCENT)
    svg += text(cx, cy + 22, "Milky Way", 11, INK)
    for angle, distance in [(15, 110), (70, 70), (135, 95), (195, 125), (250, 50), (300, 85), (340, 60)]:
        ux, uy = cos(radians(angle)), -sin(radians(angle))
        gx, gy = cx + distance * ux, cy + distance * uy
        length = 0.45 * distance
        svg += "<circle cx='%.1f' cy='%.1f' r='4' style='fill:%s'/>" % (gx, gy, INK)
        tx, ty = gx + length * ux, gy + length * uy
        svg += solid(gx, gy, tx, ty, ACCENT, 2)
        left = (tx - 8 * cos(radians(angle) - 0.45), ty + 8 * sin(radians(angle) - 0.45))
        right = (tx - 8 * cos(radians(angle) + 0.45), ty + 8 * sin(radians(angle) + 0.45))
        svg += "<polygon points='%.1f,%.1f %.1f,%.1f %.1f,%.1f' style='fill:%s'/>" % (tx, ty, left[0], left[1], right[0], right[1], ACCENT)
    return svg


def tl_x(temperature):
    return 90 + log2(40000 / temperature) / 4 * 470


def tl_y(exponent):
    return 280 - (exponent + 4) * 25


def tl_svg(points=None):
    """A temperature-luminosity diagram with four groups of stars.

    points: optional list of (label, surface temperature in K, power of ten
    of the relative luminosity) for stars the questions name."""
    blob = "fill:var(--accent);opacity:0.18;stroke:var(--accent);stroke-width:1.5"
    svg = ""
    # frame and axes
    svg += solid(90, 30, 90, 280, LINE, 1.5) + solid(90, 280, 560, 280, LINE, 1.5)
    for exponent, label in [(-4, "0.0001"), (-2, "0.01"), (0, "1"), (2, "100"), (4, "10 000"), (6, "1 000 000")]:
        y = tl_y(exponent)
        svg += solid(84, y, 90, y, LINE, 1.5) + text(80, y + 4, label, 10, INK2, "end")
    for temperature, label in [(40000, "40 000"), (20000, "20 000"), (10000, "10 000"), (5000, "5000"), (2500, "2500")]:
        x = tl_x(temperature)
        svg += solid(x, 280, x, 286, LINE, 1.5) + text(x, 299, label, 10, INK2)
    svg += text(325, 320, "surface temperature in K (decreasing to the right)", 11, INK)
    svg += ray(430, 334, 530, 334, INK2, True, 1.5)
    svg += "<text x='22' y='155' text-anchor='middle' transform='rotate(-90 22 155)' style='fill:%s;font-size:11px'>relative luminosity</text>" % INK
    # the four groups
    svg += "<ellipse cx='334' cy='161' rx='215' ry='22' transform='rotate(22.6 334 161)' style='%s'/>" % blob
    svg += "<text x='300' y='151' text-anchor='middle' transform='rotate(22.6 300 147)' style='fill:%s;font-size:11px'>main sequence</text>" % INK
    svg += "<ellipse cx='475' cy='125' rx='46' ry='28' style='%s'/>" % blob + text(475, 129, "red giants", 11, INK)
    svg += "<ellipse cx='400' cy='58' rx='130' ry='16' style='%s'/>" % blob + text(400, 62, "supergiants", 11, INK)
    svg += "<ellipse cx='240' cy='245' rx='62' ry='18' transform='rotate(12 240 245)' style='%s'/>" % blob + text(226, 249, "white dwarfs", 11, INK)
    # the Sun
    sx, sy = tl_x(5800), tl_y(0)
    svg += "<circle cx='%.1f' cy='%.1f' r='5' style='fill:%s'/>" % (sx, sy, INK) + text(sx + 9, sy - 6, "the Sun", 11, INK, "start", "bold")
    for label, temperature, exponent in points or []:
        px, py = tl_x(temperature), tl_y(exponent)
        svg += "<circle cx='%.1f' cy='%.1f' r='4' style='fill:%s'/>" % (px, py, INK) + text(px + 8, py + 4, label, 12, INK, "start", "bold")
    return svg


# ---------------------------------------------------------------------
# S1 · The Big Bang and the expanding universe
# ---------------------------------------------------------------------

BB = "aq-space-big-bang"

# speed (thousands of km/s) against distance (millions of light-years)
SPEED_PER_100 = 2          # thousand km/s for every 100 million light-years


def galaxy_speed(distance):
    """Speed in km/s of a galaxy on the line, distance in millions of light-years."""
    return SPEED_PER_100 * 1000 * distance / 100


x_distance = axis("distance from Earth in millions of light-years", 600, 100)
y_speed = axis("speed away from Earth in thousands of km/s", 12, 2)

bb_line_graph = graph(
    x_distance, y_speed,
    [data([[60, 1.3], [130, 2.4], [210, 4.4], [290, 5.6], [380, 7.8], [470, 9.2], [560, 11.4]]), line([[0, 0], [600, 12]])],
    "Speed of galaxies away from the Earth against their distance, points close to a straight line through the origin reaching 12 thousand km/s at 600 million light-years",
)

bb_scatter = graph(
    x_distance, y_speed,
    [data([[100, 2.2], [250, 4.8], [400, 8.3], [550, 10.9]])],
    "Four galaxies P, Q, R and S plotted as speed away from the Earth against distance, P the nearest and slowest, S the furthest and fastest",
    marks_list=[mark(100, 2.2, "P"), mark(250, 4.8, "Q"), mark(400, 8.3, "R"), mark(550, 10.9, "S")],
)

bb_near, bb_far = 300, 500
bb_near_speed = galaxy_speed(bb_near)
bb_far_speed = galaxy_speed(bb_far)

worked_rows = [("the Sun", 0), ("galaxy A", 44), ("galaxy B", 24)]
practice_rows = [("the Sun", 0), ("galaxy X", 20), ("galaxy Y", 46)]

section_bb = section(
    BB, "nn", "The Big Bang and the expanding universe", "4.8.2",
    equations=[r"\text{further away} \Rightarrow \text{faster}", r"\text{speed} \propto \text{distance}"],
    blurb="The Big Bang theory says the universe began from a very small region that was extremely hot and dense, and has been expanding ever since. The evidence is in the light from distant galaxies: the further away a galaxy is, the faster it is moving away from us.",
    tags=["P"],
    checklist=[
        "Describe how the Big Bang theory says the universe began",
        "Describe how the speed of a galaxy depends on its distance from us, from a graph or from spectra",
        "Explain how the change of each galaxy's speed with distance is evidence that the universe is expanding",
        "Explain how red-shift provides evidence for the Big Bang theory",
    ],
    parts=[
        explain(
            "What the theory says",
            "<p>The <b>Big Bang theory</b> is the accepted model of how the universe began. It says that the universe began from a <b>very small region</b> that was <b>extremely hot and dense</b>. Since then the universe, which means space itself, has been <b>expanding</b>.</p>"
            "<p>When a question asks how the theory describes the universe at its beginning, the words that matter are <b>hot and dense</b>. An AQA mark scheme gave the mark for \"(extremely) hot and dense\" and ignored \"very small\", so an answer that only says the universe was very small does not score. Write all three: very small, extremely hot, extremely dense.</p>"
            "<p>Our solar system is a small part of the <b>Milky Way galaxy</b>. A galaxy is a collection of billions of stars, and the universe contains billions of galaxies. The evidence for the Big Bang comes from the light of those other galaxies.</p>",
        ),
        explain(
            "The evidence, one link at a time",
            "<p><a href='#aqa-space/redshift'>Red-shift</a> has the first two links: the light from distant galaxies has an observed increase in wavelength, so those galaxies are moving away from us. This section carries the argument on to the Big Bang.</p>"
            "<table class='tbl'><tr><th>Link</th><th>What is observed or worked out</th><th>Words to use</th></tr>"
            "<tr><td>1</td><td>Light from distant galaxies shows red-shift.</td><td>there is an <b>observed increase in wavelength</b>, so the galaxies are <b>moving away</b> from us</td></tr>"
            "<tr><td>2</td><td>The further away the galaxy, the bigger the red-shift.</td><td>the <b>furthest galaxies are moving the fastest</b></td></tr>"
            "<tr><td>3</td><td>Every distant galaxy is moving away, and speed goes up in step with distance.</td><td>the <b>universe is expanding</b></td></tr>"
            "<tr><td>4</td><td>Run the expansion backwards in time.</td><td>at some time <b>all the galaxies (all matter) started at the same point</b>: the universe began from a very small region</td></tr></table>"
            "<p>AQA has asked how a graph of speed against distance supports the idea that the universe began from a very small region. The mark scheme gave one mark for \"the furthest galaxies are moving the fastest\" and one for saying that this suggests the universe is expanding. In another question the evidence was a diagram of galaxies with velocity arrows, and the marks were for \"the furthest galaxies are moving away the fastest\" and for saying that at some time all galaxies, or all matter, started at the same point.</p>"
            "<p><b>Reading the graph.</b> When the speed of galaxies is plotted against their distance, the points lie close to a <b>straight line through the origin</b>. That means the speed is <b>directly proportional</b> to the distance: a galaxy twice as far away is moving away twice as fast. An AQA mark scheme for describing this relationship gave the mark for \"(directly) proportional\" and ignored \"positive correlation\". Distances on these graphs are enormous, so the axis may be in light-years (the distance light travels in one year) or carry a power of ten in its label.</p>",
            graph=bb_line_graph,
        ),
        explain(
            "The same evidence as a diagram",
            diagram(arrows_svg(), 600, 280, "Galaxies moving away from the Milky Way. Each arrow is the velocity of a galaxy relative to the Milky Way: the further the galaxy, the longer the arrow.") +
            "<p>The arrows all point <b>away</b> from the Milky Way, and the galaxies that are <b>further away have longer arrows</b>, so they are moving away faster. It is the graph drawn as a picture, and the answer is the same two steps: the furthest galaxies are moving away the fastest, which suggests that at some time all the galaxies started at the same point.</p>"
            "<p>The Milky Way is in the middle of the diagram only because the measurements are made from here. The diagram shows that the galaxies are moving apart. It does not show that we are at the centre of the universe.</p>",
        ),
        explain(
            "Two galaxies' spectra against the Sun's",
            diagram(spectra_svg(worked_rows), 600, spectra_height(worked_rows), "The same pattern of dark lines in the visible spectrum of the Sun and of two distant galaxies. The dashed lines show where the Sun's lines are.") +
            "<p>The spectrum of the Sun and of every galaxy is crossed by <b>dark lines</b> with the same pattern. The Sun is not moving away from us, so its lines are the reference. In a galaxy's spectrum, look at <b>which way</b> the whole pattern has moved and <b>how far</b>.</p>"
            "<table class='tbl'><tr><th>What you see</th><th>What it tells you</th></tr>"
            "<tr><td>the lines have moved towards the <b>red end</b></td><td>the wavelength of the lines has <b>increased</b> (red-shift), so the galaxy is <b>moving away</b> from us</td></tr>"
            "<tr><td>the lines have moved <b>further</b> in one galaxy than in another</td><td>that galaxy has the <b>greater red-shift</b></td></tr>"
            "<tr><td>one galaxy has the greater red-shift</td><td>it is <b>travelling faster</b> (away from us)</td></tr>"
            "<tr><td>one galaxy is travelling faster than another</td><td>the faster galaxy is <b>further away</b> from us</td></tr></table>"
            "<p>AQA has set this for three marks in two ways. Asked what the spectra show about the <b>velocities</b> of two galaxies, the marks were for: both are moving away from us; A shows the greater red-shift; so A is travelling faster. Asked what <b>conclusions</b> can be made, they were for: A has the greater red-shift; so A is travelling faster; because A is further away. Either way, compare the two galaxies by name (\"A shows a greater red-shift than B\").</p>",
        ),
        worked(
            "Three marks from two spectra",
            "The figure above shows the dark lines in the visible spectra of the Sun, galaxy A and galaxy B. Explain what the spectra show about the velocities of galaxy A and galaxy B. (3 marks)",
            [
                "<b>Both galaxies:</b> in both spectra the dark lines have moved towards the red end. Both show <b>red-shift</b> (the wavelength of the lines has increased), so <b>both galaxies are moving away from us</b>.",
                "<b>Compare the shifts:</b> the lines of galaxy A have moved further than the lines of galaxy B, so <b>A shows a greater red-shift than B</b>.",
                "<b>What that means:</b> so <b>galaxy A is travelling away from us faster than galaxy B</b>. (If the question asks for conclusions and not only velocities, add that A is further away from us than B.)",
            ],
        ),
        explain(
            "Figure for the practice questions",
            diagram(spectra_svg(practice_rows), 600, spectra_height(practice_rows), "Dark lines in the visible spectra of the Sun, galaxy X and galaxy Y, for the practice questions.") +
            "<p>One of the practice questions uses this figure, and one uses the diagram of galaxies and velocity arrows further up.</p>",
        ),
        practice("The Big Bang and the expanding universe", [
            written("aq-sp-bb-q1", "Describe the universe at the moment it began, according to the Big Bang theory. (1)",
                    marks(["It was <b>extremely hot and dense</b> (and filled a very small region). An AQA mark scheme gave the mark for \"hot and dense\" and ignored \"very small\"."]), lines=2),
            choice("aq-sp-bb-q2", "The graph shows the speed of galaxies moving away from the Earth against their distance from the Earth. Which describes the relationship?",
                   ["The speed is directly proportional to the distance",
                    "The speed is inversely proportional to the distance",
                    "The speed increases with distance but is not proportional to it",
                    "The speed does not depend on the distance"], 0,
                   "The line of best fit is straight and passes through the origin, so the speed is directly proportional to the distance. An AQA mark scheme gave the mark for \"(directly) proportional\" and ignored \"positive correlation\".",
                   graph=bb_line_graph),
            numeric("aq-sp-bb-q3", "Use the line on the graph. A galaxy " + str(bb_near) + " million light-years from the Earth is moving away at " + fmt(bb_near_speed) + " km/s. Determine the speed of a galaxy " + str(bb_far) + " million light-years from the Earth.",
                    bb_far_speed, "km/s",
                    "Read the line at " + str(bb_far) + " million light-years. The scale is in thousands of km/s.",
                    ["At " + str(bb_far) + " million light-years the line is at " + fmt(bb_far_speed / 1000) + " on the speed axis.",
                     "The axis is in thousands of km/s, so the speed is $" + big(bb_far_speed) + "$ km/s.",
                     "Check with the proportion: $" + big(bb_near_speed) + r" \div " + str(bb_near) + " = " + fmt(bb_near_speed / bb_near) + "$ km/s for each million light-years, and $" + fmt(bb_near_speed / bb_near) + r" \times " + str(bb_far) + " = " + big(bb_far_speed) + "$ km/s."],
                    graph=bb_line_graph),
            group("aq-sp-bb-q4", "Astronomers measure the speed and the distance of four galaxies, P, Q, R and S. The graph shows their results.", [
                choice("aq-sp-bb-q4a", "Which galaxy's light shows the smallest observed increase in wavelength?",
                       ["P", "Q", "R", "S"], 0,
                       "P is the closest galaxy and is moving away the slowest, so its light has the smallest red-shift.", label="a"),
                written("aq-sp-bb-q4b", "Give a reason for your answer to part (a). (1)",
                        marks(["Galaxy P is <b>moving away from the Earth the slowest</b> (or: it is the <b>closest</b> to the Earth). AQA's mark scheme gave the reason mark only when the right galaxy had been chosen."]), lines=2, label="b"),
                written("aq-sp-bb-q4c", "Explain how the results support the idea that the universe began from a very small region. (2)",
                        marks(["The <b>furthest galaxies are moving the fastest</b> (S is the furthest and has the greatest speed).",
                               "This suggests that the <b>universe is expanding</b> (from a very small region)."]), lines=3, label="c"),
            ], graph=bb_scatter),
            written("aq-sp-bb-q5", "Look at the figure of the spectra of the Sun, galaxy X and galaxy Y. Explain what conclusions can be made about galaxy X and galaxy Y. (3)",
                    mark_scheme([
                        ("Compare the shifts", "<b>Galaxy Y has the greater red-shift</b>: its dark lines have moved further towards the red end than those of X."),
                        ("Speed", "So <b>Y is travelling away from us faster</b> than X."),
                        ("Distance", "Because <b>Y is further away</b> from us than X."),
                    ], extra=["If an answer had none of these, an AQA mark scheme allowed one mark for saying that both galaxies are moving away from us."]), lines=4),
            written("aq-sp-bb-q6", "Look at the diagram of galaxies and their velocity arrows. Explain how the diagram provides evidence for the Big Bang theory. (2)",
                    marks(["The <b>furthest galaxies are moving away</b> from the Milky Way <b>the fastest</b> (they have the longest arrows).",
                           "This suggests that at some time <b>all the galaxies (all matter) started at the same point</b>."]), lines=3),
            choice("aq-sp-bb-q7", "The light from almost every distant galaxy is red-shifted, and the further galaxies have the greater red-shift. What does this show about the universe?",
                   ["It is expanding", "It is contracting", "It is staying the same size", "It is rotating about the Earth"], 0,
                   "Every distant galaxy is moving away and the furthest are moving the fastest, which is what happens when space itself expands."),
            written("aq-sp-bb-q8", "Explain how red-shift provides evidence for the Big Bang theory. (4)",
                    mark_scheme([
                        ("Red-shift", "Light from distant galaxies has an <b>observed increase in wavelength</b>, so the galaxies are <b>moving away</b> from us."),
                        ("Distance", "The <b>further away</b> a galaxy is, the <b>greater its red-shift</b>, so the furthest galaxies are moving the <b>fastest</b>."),
                        ("Expanding", "This shows that the <b>universe is expanding</b>."),
                        ("Beginning", "So in the past everything was closer together: at some time all matter <b>started at the same point</b>, a very small region that was extremely hot and dense."),
                    ]), lines=6),
        ]),
    ],
)
section_bb["subtopic"] = ["s2"]
section_bb["after"] = "redshift"
SECTIONS.append(section_bb)

FACTS += [
    fact("How does the Big Bang theory say the universe began?", "From a very small region that was extremely hot and dense. An AQA mark scheme gave the mark for \"hot and dense\" and ignored \"very small\".", BB),
    fact("What has the universe been doing since it began?", "Expanding: space itself is getting bigger, so the galaxies move apart.", BB),
    fact("How does the speed of a galaxy depend on its distance from us?", "The speed is directly proportional to the distance: the furthest galaxies are moving the fastest.", BB),
    fact("What does a straight line through the origin on a speed–distance graph of galaxies show?", "Speed is directly proportional to distance. An AQA mark scheme ignored \"positive correlation\".", BB),
    fact("How does the speed–distance data for galaxies support the Big Bang theory?", "The furthest galaxies are moving the fastest, which suggests the universe is expanding from a very small region.", BB),
    fact("Two galaxies' dark lines are compared with the Sun's. A's lines have moved further towards the red end than B's. Give three conclusions.", "A has the greater red-shift; so A is travelling away from us faster; because A is further away.", BB),
    fact("Which galaxy is our solar system part of?", "The Milky Way galaxy.", BB),
    fact("A diagram shows galaxies with longer velocity arrows the further they are from the Milky Way. What does it suggest?", "The furthest galaxies are moving away the fastest, so at some time all galaxies (all matter) started at the same point.", BB),
]


# ---------------------------------------------------------------------
# S4 · Where the elements come from
# ---------------------------------------------------------------------

EL = "aq-space-elements"

section_el = section(
    EL, "tricky", "Where the elements come from", "4.8.1.2",
    equations=[r"\text{small nuclei} \rightarrow \text{larger nuclei}", r"\text{heavier than iron: supernova}"],
    blurb="The elements were made by fusion in stars: stars make the elements up to iron during their lives, and a supernova makes the elements heavier than iron and spreads them all through the universe.",
    tags=["P"],
    checklist=[
        "Explain how fusion processes in a star lead to the formation of new elements",
        "State where elements heavier than iron are produced",
        "Describe how the elements are distributed throughout the universe",
    ],
    parts=[
        explain(
            "Fusion makes new elements",
            "<p>In <b>nuclear fusion</b>, small (light) nuclei <b>join</b> to form a larger (heavier) nucleus, and energy is released. The larger nucleus has more protons, and the number of protons is what decides which element a nucleus is. So every fusion reaction makes a nucleus of a <b>different, heavier element</b>. That is how fusion processes lead to the formation of new elements. The life-cycle stages themselves are in <a href='#aqa-space/star-cycles'>The life cycles of stars</a>.</p>"
            "<table class='tbl'><tr><th>Where</th><th>What fusion makes there</th></tr>"
            "<tr><td><b>Main sequence star</b></td><td><b>hydrogen</b> nuclei fuse to form <b>helium</b> nuclei</td></tr>"
            "<tr><td><b>Red giant</b> or <b>red supergiant</b></td><td>helium nuclei fuse to form heavier elements; in the most massive stars fusion carries on, making heavier and heavier elements <b>up to iron</b></td></tr>"
            "<tr><td><b>Supernova</b></td><td>elements <b>heavier than iron</b> are produced in the explosion</td></tr></table>"
            "<p>Fusion in a stable star stops at iron. Elements heavier than iron, such as gold, lead and uranium, are produced only in a <b>supernova</b>.</p>"
            "<p><b>Spreading the elements.</b> The elements made inside a star stay there until the star's outer layers are thrown off. The explosion of a massive star, a supernova, <b>distributes the elements throughout the universe</b>. The gas and dust it throws out become part of new nebulae, and new stars and planets form from them.</p>"
            "<p><b>What follows for us.</b> The Earth and the Sun contain elements heavier than iron. Those elements can only have been produced in a supernova. So the nebula that formed the Sun and its planets contained material from a star that had already exploded.</p>"
            "<p>Three slips to avoid: write <b>fusion</b> (fission is the splitting of a large nucleus); write <b>nuclei</b>, not atoms or particles; and say that a supernova is where the elements <b>heavier than iron</b> are produced, not all of the elements.</p>",
        ),
        worked(
            "Where did the gold come from?",
            "A gold ring contains gold atoms. Gold is an element heavier than iron. Explain where the gold was produced and how it came to be on the Earth. (3 marks)",
            [
                "<b>Where:</b> elements heavier than iron are produced in a <b>supernova</b>, the explosion of a massive star (much more massive than the Sun) at the end of its life.",
                "<b>Spreading:</b> the supernova <b>distributed</b> the elements throughout the universe, as part of a cloud of gas and dust.",
                "<b>Here:</b> gravity pulled a cloud of gas and dust (a nebula) containing these elements together to form the Sun and the planets, so the gold became part of the Earth.",
            ],
        ),
        practice("Where the elements come from", [
            written("aq-sp-el-q1", "Explain how fusion processes in a star lead to the formation of new elements. (2)",
                    marks(["<b>Small (light) nuclei join</b> (fuse) to form a <b>larger (heavier) nucleus</b>, for example hydrogen nuclei fuse to form helium nuclei.",
                           "The larger nucleus has more protons, so it is a nucleus of a <b>different (heavier) element</b>."]), lines=3),
            choice("aq-sp-el-q2", "Where are elements heavier than iron produced?",
                   ["In a supernova", "In a main sequence star", "In a white dwarf", "In a nebula"], 0,
                   "Fusion in a star makes elements up to iron. The elements heavier than iron are produced in a supernova."),
            choice("aq-sp-el-q3", "Which element is formed by fusion in a main sequence star such as the Sun?",
                   ["Helium", "Iron", "Uranium", "Gold"], 0,
                   "In a main sequence star hydrogen nuclei fuse to form helium nuclei. Iron is made only late in the life of a star much more massive than the Sun, and uranium and gold only in a supernova."),
            written("aq-sp-el-q4", "Describe how the elements made in a massive star become spread throughout the universe. (1)",
                    marks(["The star explodes as a <b>supernova</b>, and the explosion <b>distributes the elements</b> throughout the universe."]), lines=2),
            written("aq-sp-el-q5", "The Sun contains small amounts of elements heavier than iron. The Sun is a main sequence star. Explain what this suggests about the nebula from which the Sun formed. (2)",
                    marks(["Elements heavier than iron are produced only in a <b>supernova</b>, and the Sun has not been through one (it is still fusing hydrogen into helium).",
                           "So the nebula contained material <b>distributed by the supernova of an earlier, massive star</b>."]), lines=3),
            choice("aq-sp-el-q6", "A star with the same mass as the Sun and a star with a much greater mass both reach the end of their lives. Which one distributes elements heavier than iron throughout the universe?",
                   ["Only the star with the much greater mass", "Only the star with the same mass as the Sun", "Both stars", "Neither star"], 0,
                   "Only a star much more massive than the Sun explodes as a supernova. A star like the Sun becomes a white dwarf and then a black dwarf, with no supernova."),
        ]),
    ],
)
section_el["subtopic"] = ["s1"]
section_el["after"] = "star-balance"
SECTIONS.append(section_el)

FACTS += [
    fact("Which process in stars produces all of the naturally occurring elements?", "Nuclear fusion.", EL),
    fact("How does fusion lead to the formation of a new element?", "Small nuclei join to form a larger nucleus, which has more protons, so it is a different, heavier element.", EL),
    fact("Up to which element does fusion in a star make new elements?", "Iron.", EL),
    fact("Where are elements heavier than iron produced?", "In a supernova (the explosion of a massive star).", EL),
    fact("What distributes the elements throughout the universe?", "The explosion of a massive star: a supernova.", EL),
    fact("The Earth contains elements heavier than iron. What does that say about the nebula the solar system formed from?", "It contained material from the supernova of an earlier star.", EL),
]


# ---------------------------------------------------------------------
# S5 · Comparing the two life cycles; the temperature-luminosity diagram
# ---------------------------------------------------------------------

CMP = "aq-space-compare-stars"

compare_points = [("X", 14000, -2.7), ("Y", 3600, 2.9), ("Z", 9000, 1.3)]

section_cmp = section(
    CMP, "tricky", "Comparing the two life cycles and reading a temperature–luminosity diagram", "4.8.1.2",
    equations=[r"\text{same start} \rightarrow \text{different ends}", r"\text{say what is the same, then pair the differences}"],
    blurb="Two longer questions on the life cycle of a star. One asks you to compare a star like the Sun with a much more massive star for six marks. The other gives a diagram of star groups and asks you to describe the Sun's future from it.",
    tags=["P"],
    checklist=[
        "Write a comparison that says what is the same for both stars and pairs each difference",
        "Use expand, collapse (contract), cool and explode for the right stages",
        "Read surface temperature and relative luminosity from a diagram of star groups",
        "Describe how a star's surface temperature and relative luminosity change as it moves from one group to another",
    ],
    parts=[
        explain(
            "What Compare asks for",
            "<p><b>Compare</b> means say how two things are <b>similar</b> and how they are <b>different</b>. Two separate descriptions, one of each star, leave the comparing to the reader. AQA's six-mark question compared the formation and life cycles of stars with a similar mass to the Sun and stars with a much greater mass. Six-mark questions are marked in levels. In that mark scheme the top level (4 to 6 marks) was for answers in which the ways the two are similar or different are <b>made clear</b>, and the lower level (1 to 3 marks) was for answers that identified relevant features and noted differences.</p>"
            "<p>So build the answer in two halves: first what is true of <b>all</b> stars, then each later stage as a <b>pair</b>, with a linking word such as \"whereas\" or \"but\".</p>"
            "<table class='tbl'><tr><th></th><th>Star about the same size as the Sun</th><th>Star much bigger than the Sun</th></tr>"
            "<tr><td><b>Same for both</b></td><td colspan='2'>forms in a cloud of gas and dust (a <b>nebula</b>, mostly hydrogen) pulled together by <b>gravity</b> → a <b>protostar</b> → <b>fusion begins</b>: small nuclei fuse into larger nuclei (hydrogen into helium) → a <b>main sequence star</b>, stable because the gravitational forces inwards balance the forces outwards from fusion</td></tr>"
            "<tr><td><b>Then</b></td><td><b>expands</b> to become a <b>red giant</b></td><td><b>expands</b> to become a <b>red supergiant</b></td></tr>"
            "<tr><td><b>Then</b></td><td><b>contracts</b> (collapses) to become a <b>white dwarf</b></td><td><b>explodes</b> in a <b>supernova</b></td></tr>"
            "<tr><td><b>Finally</b></td><td><b>cools</b> to become a <b>black dwarf</b></td><td>becomes a <b>neutron star</b> or a <b>black hole</b></td></tr></table>"
            "<p>The verbs carry marks. In an AQA three-mark question on what happens to a star the size of the Sun after the main sequence, the marks were for: it will <b>expand</b> to become a red giant, <b>collapse</b> to become a white dwarf, and <b>cool</b> to become a black dwarf. The stages had to be in the correct sequence to score all three marks. AQA prints the massive star's giant stage as \"red super giant\"; it is the same thing as a red supergiant.</p>",
        ),
        worked(
            "The six-mark comparison",
            "Compare the formation and the life cycle of a star with a similar mass to the Sun with those of a star with a much greater mass than the Sun. (6 marks)",
            [
                "<b>Same, formation:</b> both stars form in a cloud of gas and dust (a nebula), which is mostly hydrogen. Gravity pulls the cloud together and both become protostars.",
                "<b>Same, main sequence:</b> in both, fusion begins: hydrogen nuclei fuse to form helium nuclei. Both become main sequence stars, which are stable because the gravitational forces inwards balance the forces outwards due to fusion.",
                "<b>Pair 1:</b> after the main sequence both stars expand. The star like the Sun becomes a red giant, whereas the much more massive star becomes a red supergiant.",
                "<b>Pair 2:</b> the star like the Sun then contracts to become a white dwarf, but the much more massive star explodes in a supernova.",
                "<b>Pair 3:</b> the white dwarf cools to become a black dwarf, whereas the supernova leaves a neutron star or a black hole.",
                "<b>Check:</b> the answer names every stage in order, says what is the same, and sets each difference side by side. That is what lifts it into the top level.",
            ],
        ),
        explain(
            "The temperature–luminosity diagram",
            diagram(tl_svg(compare_points), 600, 345, "Four groups of stars. A star's surface temperature and relative luminosity decide which group it is in. X, Y and Z are stars used in the practice questions.") +
            "<p>Astronomers sort stars by two measurements. <b>Surface temperature</b> is on the horizontal axis. <b>Relative luminosity</b> is on the vertical axis: it compares the energy a star emits every second with the Sun's, so a star with a relative luminosity of 1 emits the same amount of energy every second as the Sun. You do not need to know this diagram. The question explains it, and the skill is reading it.</p>"
            "<p>Two things to check before writing anything:</p>"
            "<ul><li>The temperature axis usually runs <b>backwards</b>: the temperature <b>decreases to the right</b>. A star that moves to the right is getting cooler.</li>"
            "<li>The luminosity scale does not go up in equal steps. Each mark is 100 times the one below.</li></ul>"
            "<p><b>Describing a change.</b> A star moves from one group to another during its life. For each move, name the two groups in order, then say what happens to <b>each</b> quantity: surface temperature (increases or decreases) and relative luminosity (increases or decreases). AQA set this for four marks, marked in two levels. The top level (3 to 4 marks) was for facts given in detail to form an accurate account, so naming the groups without saying how the temperature and the luminosity change stays in the lower level.</p>",
        ),
        worked(
            "The Sun's future from the diagram",
            "The Sun is a main sequence star. Describe what will happen to the Sun between leaving the main sequence group and becoming a white dwarf. Use information from the diagram. (4 marks)",
            [
                "<b>The route:</b> the Sun goes from the main sequence to the red giants, and then from the red giants to the white dwarfs.",
                "<b>Main sequence → red giant:</b> the red giants are to the right of the Sun and above it. So the Sun's surface temperature <b>decreases</b> and its relative luminosity <b>increases</b>.",
                "<b>Red giant → white dwarf:</b> the white dwarfs are to the left of the red giants and far below them. So the surface temperature <b>increases</b> and the relative luminosity <b>decreases</b>.",
                "<b>Check:</b> two moves, and two changes for each move. That is the detailed, accurate account the top level asks for.",
            ],
        ),
        practice("Comparing life cycles and reading the diagram", [
            written("aq-sp-cmp-q1", "A student is asked to compare the life cycles of two stars and writes two separate paragraphs: \"A star like the Sun becomes a red giant, then a white dwarf, then a black dwarf. A star much bigger than the Sun becomes a red supergiant, then a supernova, then a neutron star or a black hole.\" The stages are correct, but the answer does not compare. Rewrite it as a comparison, and add what the student has left out about how both stars form and become stable. (6)",
                    "<p><b>6 marks, marked in levels.</b> The rewritten answer adds what is the same and sets each difference side by side:</p>" +
                    marks([
                        "<b>Added, same for both:</b> both form in a cloud of gas and dust (a nebula) pulled together by <b>gravity</b>, and both become <b>protostars</b>.",
                        "<b>Added, same for both:</b> in both, <b>fusion</b> begins (hydrogen nuclei into helium nuclei), and both are stable main sequence stars because the gravitational forces inwards balance the forces outwards from fusion.",
                        "<b>Paired:</b> both expand, but the star like the Sun becomes a <b>red giant</b> whereas the much bigger star becomes a <b>red supergiant</b>.",
                        "<b>Paired:</b> the star like the Sun then <b>contracts</b> to become a <b>white dwarf</b>, but the much bigger star <b>explodes</b> in a <b>supernova</b>.",
                        "<b>Paired:</b> the white dwarf <b>cools</b> to become a <b>black dwarf</b>, whereas the supernova leaves a <b>neutron star</b> or a <b>black hole</b>.",
                    ]), lines=10),
            written("aq-sp-cmp-q2", "Give two similarities between the life cycle of a star like the Sun and the life cycle of a star much more massive than the Sun. (2)",
                    marks(["Any two of: both form from a <b>nebula</b> (cloud of gas and dust) pulled together by <b>gravity</b>; both become a <b>protostar</b>; both become <b>main sequence</b> stars in which hydrogen fuses into helium; both <b>expand</b> when they leave the main sequence."]), lines=3),
            choice("aq-sp-cmp-q3", "A star the size of the Sun leaves the main sequence. Which gives its later stages in the correct order with the correct change for each?",
                   ["Expands to a red giant, collapses to a white dwarf, cools to a black dwarf",
                    "Collapses to a red giant, expands to a white dwarf, cools to a black dwarf",
                    "Expands to a red giant, cools to a white dwarf, collapses to a black dwarf",
                    "Expands to a white dwarf, collapses to a red giant, cools to a black dwarf"], 0,
                   "Expand → red giant, collapse (contract) → white dwarf, cool → black dwarf. In an AQA mark scheme the stages had to be in the correct sequence to score all three marks."),
            choice("aq-sp-cmp-q4", "Use the diagram of star groups. Star X is in the white dwarf group. How does star X compare with the Sun?",
                   ["Higher surface temperature and lower relative luminosity",
                    "Higher surface temperature and higher relative luminosity",
                    "Lower surface temperature and lower relative luminosity",
                    "Lower surface temperature and higher relative luminosity"], 0,
                   "X is to the left of the Sun, and temperature decreases to the right, so X is hotter. X is below the Sun, so its relative luminosity is lower."),
            choice("aq-sp-cmp-q5", "Use the diagram of star groups. Which group does star Y belong to?",
                   ["Red giants", "Main sequence", "White dwarfs", "Supergiants"], 0,
                   "Y has a surface temperature between 2500 K and 5000 K and a relative luminosity between 100 and 10 000, which puts it inside the red giant group."),
            choice("aq-sp-cmp-q6", "Use the diagram of star groups. Star Z is a main sequence star. How does the energy star Z emits every second compare with the Sun's?",
                   ["Z emits more energy every second than the Sun",
                    "Z emits less energy every second than the Sun",
                    "Z emits the same energy every second as the Sun",
                    "It cannot be told from the diagram"], 0,
                   "Relative luminosity compares the energy emitted every second with the Sun's. Z is above the Sun on the diagram, with a relative luminosity between 1 and 100, so it emits more energy every second."),
            written("aq-sp-cmp-q7", "Star Y is a red giant. It will become a white dwarf and then cool to become a black dwarf. Describe how the surface temperature and the relative luminosity of star Y will change. Use information from the diagram. (4)",
                    "<p><b>4 marks, marked in two levels.</b> A top-level answer has the moves in order with both changes for each:</p>" +
                    marks([
                        "Y goes from the <b>red giant</b> group to the <b>white dwarf</b> group.",
                        "In that change its surface temperature <b>increases</b> (the white dwarfs are to the left)…",
                        "…and its relative luminosity <b>decreases</b> (the white dwarfs are much lower on the diagram).",
                        "As the white dwarf <b>cools</b> to become a black dwarf, its surface temperature <b>decreases</b> and its relative luminosity decreases further, until it no longer emits light.",
                    ]), lines=6),
        ]),
    ],
)
section_cmp["subtopic"] = ["s1"]
section_cmp["after"] = EL
SECTIONS.append(section_cmp)

FACTS += [
    fact("What does \"Compare\" ask you to write?", "How the two things are similar and how they are different, with each difference set side by side (\"whereas\", \"but\").", CMP),
    fact("Which stages are the same for a star like the Sun and a much more massive star?", "Nebula (gas and dust pulled together by gravity), protostar, main sequence star.", CMP),
    fact("Pair the stages after the main sequence: Sun-sized star against much bigger star.", "Red giant / red supergiant; white dwarf / supernova; black dwarf / neutron star or black hole.", CMP),
    fact("Which verbs go with red giant, white dwarf and black dwarf?", "Expands to become a red giant; collapses (contracts) to become a white dwarf; cools to become a black dwarf.", CMP),
    fact("What does a relative luminosity of 1 mean?", "The star emits the same amount of energy every second as the Sun.", CMP),
    fact("On a temperature–luminosity diagram, the Sun moves from the main sequence to the red giants. What changes?", "Its surface temperature decreases and its relative luminosity increases.", CMP),
    fact("On a temperature–luminosity diagram, a red giant becomes a white dwarf. What changes?", "Its surface temperature increases and its relative luminosity decreases.", CMP),
]


# ---------------------------------------------------------------------
# S6 · Complete orbits in 24 hours
# ---------------------------------------------------------------------

ORB = "aq-space-orbit-calc"

DAY_S = 24 * 60 * 60          # 86 400 s
EARTH_ROUND = 40.0            # thousand km, at the surface
PER_KM = 2.5 / 400            # thousand km of orbit for each km of height


def orbit_length(height):
    """Length of one orbit in km for a height in km (the line on the graph)."""
    return (EARTH_ROUND + PER_KM * height) * 1000


def orbit_numbers(length_km, speed_km_s):
    """Time for one orbit (3 s.f., as shown), orbits in 24 h, complete orbits."""
    period = length_km / speed_km_s
    shown_period = sf(period, 3)
    count = DAY_S / period
    return shown_period, count, floor(count)


orbit_graph = graph(
    axis("height above the Earth's surface in km", 1600, 400, minor=4),
    axis("length of one orbit in km", 50000, 2500, mn=40000),
    [line([[0, orbit_length(0)], [1600, orbit_length(1600)]])],
    "Length of one orbit against height above the Earth's surface, a straight line rising from 40 000 km at the surface to 50 000 km at a height of 1600 km",
)

# worked example: 400 km
w_height, w_speed = 400, 7.67
w_length = orbit_length(w_height)
w_period, w_count, w_whole = orbit_numbers(w_length, w_speed)
assert w_count - w_whole > 0.5          # the rounding trap is in the worked example

# practice group: 1200 km
p_height, p_speed = 1200, 7.26
p_length = orbit_length(p_height)
p_period, p_count, p_whole = orbit_numbers(p_length, p_speed)

# km/h route: 600 km, orbit length given in the text
h_length, h_speed = 43800, 27200          # km, km/h
h_distance = h_speed * 24
h_count = h_distance / h_length
h_whole = floor(h_count)
assert h_count - h_whole > 0.5

# a satellite of the Moon, everything given in the text
m_length, m_speed = 11500, 1.63           # km, km/s
m_period, m_count, m_whole = orbit_numbers(m_length, m_speed)

# time for a number of orbits, the other way round
t_length, t_speed, t_orbits = 45000, 7.45, 5
t_period = t_length / t_speed
t_total_h = sf(t_orbits * t_period / 3600, 3)

section_orb = section(
    ORB, "tricky", "Orbit calculations from a graph: complete orbits in 24 hours", "4.8.1.3",
    equations=[r"s = v\,t", r"24 \text{ h} = 86\,400 \text{ s}"],
    blurb="A five-mark calculation that needs no new physics, only distance = speed × time used carefully: read the length of one orbit from a graph, find the time for one orbit, find how many fit into 24 hours, and round down.",
    tags=["P"],
    checklist=[
        "Read the length of one orbit from a graph",
        "Use distance travelled = speed × time to find the time for one orbit",
        "Make the time units match before dividing",
        "Give the number of complete orbits by rounding down",
    ],
    parts=[
        explain(
            "Four steps and one trap",
            "<p>The equation is $s = v\\,t$ (distance travelled = speed × time) from the equation sheet, with the length of one orbit as the distance. The speed of a satellite in a circular orbit is constant, so it applies to the whole orbit.</p>"
            "<table class='tbl'><tr><th>Step</th><th>What to do</th><th>Watch for</th></tr>"
            "<tr><td>1</td><td>Read the <b>length of one orbit</b> from the graph at the satellite's height.</td><td>the scale: work out what one small square is worth on each axis before reading</td></tr>"
            "<tr><td>2</td><td>Find the <b>time for one orbit</b>: $t = s \\div v$.</td><td>km with km/s gives seconds</td></tr>"
            "<tr><td>3</td><td>Put <b>24 hours</b> into the same unit: $24 \\times 60 \\times 60 = 86\\,400$ s.</td><td>dividing 24 by a time in seconds</td></tr>"
            "<tr><td>4</td><td><b>Divide</b>: number of orbits = time available ÷ time for one orbit. Then <b>round down</b>.</td><td>\"complete orbits\" means whole orbits finished</td></tr></table>"
            "<p><b>The trap is the last step.</b> If the division gives 15.6, the satellite has finished 15 orbits and is part of the way round its sixteenth. The number of <b>complete</b> orbits is <b>15</b>. Rounding 15.6 to 16 in the usual way counts an orbit that has not been finished. In AQA's five-mark question the last mark was for this: the mark scheme gave five marks for the rounded-down answer and four for the answer rounded up.</p>"
            "<p><b>Another route.</b> Find the total distance the satellite travels in 24 hours (speed × $86\\,400$ s), then divide by the length of one orbit. You can also work in km/h and hours throughout. AQA's mark scheme accepted these routes for full marks. Whichever you use, show each step: a slightly different graph reading was allowed as long as the working that followed was consistent with it.</p>",
            graph=orbit_graph,
        ),
        worked(
            "Complete orbits in 24 hours",
            "The graph shows how the length of one orbit depends on the height of a satellite above the Earth's surface. A satellite orbits " + str(w_height) + " km above the Earth's surface at a speed of " + str(w_speed) + " km/s. Calculate how many complete orbits of the Earth the satellite makes in 24 hours. (5 marks)",
            [
                "<b>Read the graph:</b> go up from a height of " + str(w_height) + " km to the line and across. The length of one orbit is $" + big(w_length) + "$ km.",
                r"<b>Substitute:</b> $s = v\,t$, so $" + big(w_length) + " = " + str(w_speed) + r" \times t$.",
                r"<b>Time for one orbit:</b> $t = " + big(w_length) + r" \div " + str(w_speed) + " = " + big(w_period) + "$ s (3 significant figures).",
                r"<b>24 hours in seconds:</b> $24 \times 60 \times 60 = " + big(DAY_S) + r"$ s, and $" + big(DAY_S) + r" \div " + big(w_period) + " = " + fmt(sf(w_count, 3)) + "$ orbits.",
                "<b>Complete orbits:</b> round down. Number of complete orbits $= " + str(w_whole) + "$.",
            ],
            graph=orbit_graph,
        ),
        practice("Orbit calculations", [
            group("aq-sp-orb-q1", "Use the graph. A satellite orbits " + str(p_height) + " km above the Earth's surface at a speed of " + str(p_speed) + " km/s.", [
                numeric("aq-sp-orb-q1a", "Determine the length of one orbit from the graph.", p_length, "km",
                        "Go up from " + str(p_height) + " km on the height axis to the line, then across to the length axis.",
                        ["Go up from a height of " + str(p_height) + " km to the line.",
                         "Go across to the length axis: the length of one orbit is $" + big(p_length) + "$ km."], label="a"),
                numeric("aq-sp-orb-q1b", "Calculate the time the satellite takes to complete one orbit. Give your answer in seconds.", p_period, "s",
                        "$s = v\\,t$ with the length of one orbit as the distance.",
                        [r"<b>Equation:</b> $s = v\,t$",
                         r"<b>Working:</b> $" + big(p_length) + " = " + str(p_speed) + r" \times t$, so $t = " + big(p_length) + r" \div " + str(p_speed) + "$",
                         r"<b>Answer:</b> $t = " + big(p_period) + "$ s (3 significant figures)"], label="b"),
                numeric("aq-sp-orb-q1c", "Calculate how many complete orbits the satellite makes in 24 hours.", p_whole, "",
                        "Change 24 hours to seconds, divide by the time for one orbit, then round down.",
                        [r"$24 \text{ hours} = 24 \times 60 \times 60 = " + big(DAY_S) + "$ s",
                         "$" + big(DAY_S) + r" \div " + big(p_period) + " = " + fmt(sf(p_count, 3)) + "$ orbits",
                         "Round down: " + str(p_whole) + " complete orbits."], label="c", tolerance=0.005),
            ], graph=orbit_graph),
            choice("aq-sp-orb-q2", "A calculation shows that a satellite makes 14.8 orbits of the Earth in 24 hours. How many complete orbits does it make in 24 hours?",
                   ["14", "15", "14.8", "16"], 0,
                   "After 24 hours the satellite has finished 14 orbits and is most of the way round its fifteenth. Only finished orbits are complete orbits, so round down."),
            choice("aq-sp-orb-q3", "A satellite's speed is given in km/s and the length of its orbit in km. Which time should 24 hours be changed to before finding the number of orbits?",
                   ["86 400 s", "1440 s", "3600 s", "24 s"], 0,
                   "A length in km divided by a speed in km/s gives a time in seconds, so 24 hours has to be in seconds too: $24 \\times 60 \\times 60 = 86\\,400$ s. 1440 is the number of minutes in 24 hours."),
            numeric("aq-sp-orb-q4", "A satellite travels at $" + big(h_speed) + "$ km/h in an orbit that is $" + big(h_length) + "$ km long. Calculate how many complete orbits it makes in 24 hours.",
                    h_whole, "",
                    "The speed is in km/h, so work in hours: find the distance travelled in 24 hours first.",
                    [r"<b>Distance in 24 hours:</b> $s = v\,t = " + big(h_speed) + r" \times 24 = " + big(h_distance) + "$ km",
                     r"<b>Number of orbits:</b> $" + big(h_distance) + r" \div " + big(h_length) + " = " + fmt(sf(h_count, 3)) + "$",
                     "<b>Complete orbits:</b> round down to " + str(h_whole) + "."], tolerance=0.005),
            numeric("aq-sp-orb-q5", "A spacecraft orbits the Moon at a speed of " + str(m_speed) + " km/s. The length of one orbit is $" + big(m_length) + "$ km. Calculate how many complete orbits of the Moon the spacecraft makes in 24 hours.",
                    m_whole, "",
                    "Time for one orbit first, then $86\\,400$ s divided by it.",
                    [r"<b>Time for one orbit:</b> $t = s \div v = " + big(m_length) + r" \div " + str(m_speed) + " = " + big(m_period) + "$ s (3 significant figures)",
                     r"<b>24 hours:</b> $" + big(DAY_S) + r"$ s, and $" + big(DAY_S) + r" \div " + big(m_period) + " = " + fmt(sf(m_count, 3)) + "$ orbits",
                     "<b>Complete orbits:</b> round down to " + str(m_whole) + "."], tolerance=0.005),
            numeric("aq-sp-orb-q6", "A satellite orbits at " + str(t_speed) + " km/s in an orbit $" + big(t_length) + "$ km long. Calculate the time it takes to complete " + str(t_orbits) + " orbits. Give your answer in hours.",
                    t_total_h, "h",
                    "Time for one orbit in seconds, times " + str(t_orbits) + ", then divide by 3600.",
                    [r"<b>One orbit:</b> $t = s \div v = " + big(t_length) + r" \div " + str(t_speed) + " = " + big(sf(t_period, 3)) + "$ s (3 significant figures)",
                     r"<b>" + str(t_orbits) + r" orbits:</b> $" + str(t_orbits) + r" \times " + big(sf(t_period, 3)) + " = " + big(sf(t_orbits * t_period, 3)) + "$ s",
                     r"<b>In hours:</b> $" + big(sf(t_orbits * t_period, 3)) + r" \div 3600 = " + fmt(t_total_h) + "$ h"]),
            written("aq-sp-orb-q7", "A student works out that a satellite makes 15.9 orbits in 24 hours and writes \"16 complete orbits\". Explain why the student's answer is wrong. (1)",
                    marks(["After 24 hours the satellite has <b>finished only 15 orbits</b>; the sixteenth is not complete, so the answer is 15 (round down)."]), lines=2),
        ]),
    ],
)
section_orb["subtopic"] = ["s1"]
section_orb["after"] = "orbit-explain"
SECTIONS.append(section_orb)

FACTS += [
    fact("How many seconds are there in 24 hours?", r"$24 \times 60 \times 60 = 86\,400$ s.", ORB),
    fact("How do you find the time for one orbit from its length and the satellite's speed?", r"$t = s \div v$: the length of one orbit divided by the speed.", ORB),
    fact("A calculation gives 15.6 orbits in 24 hours. How many complete orbits is that?", "15. Only finished orbits count, so round down.", ORB),
    fact("What are the four steps for \"how many complete orbits in 24 hours\" from a graph?", "Read the length of one orbit; find the time for one orbit; put 24 hours in the same unit; divide and round down.", ORB),
    fact("A satellite travels 660 000 km in 24 hours and one orbit is 42 500 km long. How do you find the number of orbits?", "Divide the distance travelled by the length of one orbit, then round down for complete orbits.", ORB),
]


# ---------------------------------------------------------------------
# S2 · What is not yet understood
# ---------------------------------------------------------------------

NU = "aq-space-not-understood"

section_nu = section(
    NU, "tricky", "What is not yet understood: faster expansion, dark matter and dark energy", "4.8.2",
    equations=[r"\text{new observations} \Rightarrow \text{theories change}"],
    blurb="The Big Bang theory explains the red-shift of galaxies, but it is not finished. Observations since 1998 suggest the expansion is getting faster, and most of what the universe contains has not been identified. Questions here are about how scientists use observations, and why theories change.",
    tags=["P"],
    checklist=[
        "State what observations of supernovae since 1998 suggest about the expansion of the universe",
        "Give dark matter (dark mass) and dark energy as examples of what is not yet understood",
        "Explain why scientists sometimes have to change a theory",
        "Describe how observations are used to arrive at a theory and to test it",
    ],
    parts=[
        explain(
            "Expanding ever faster",
            "<p><a href='#aqa-space/aq-space-big-bang'>The Big Bang and the expanding universe</a> gives the evidence that the universe is expanding. Gravity attracts every galaxy towards every other galaxy, so scientists expected gravity to <b>slow</b> the rate at which the galaxies move apart.</p>"
            "<p>Since <b>1998</b>, observations of <b>supernovae</b> in distant galaxies suggest the opposite: distant galaxies are <b>receding ever faster</b>. The conclusion to write is that the universe is <b>expanding at an ever greater rate</b>. An AQA mark scheme gave the mark for \"expanding at (an ever) greater rate\" and allowed \"expanding faster\". \"The universe is expanding\" on its own says nothing new, because that was already known.</p>"
            "<p>What is causing the expansion to get faster has not been explained. AQA's specification says that there is still much about the universe that is <b>not understood</b>, and names two examples: <b>dark mass</b> (usually called dark matter) and <b>dark energy</b>. You are not asked to explain either of them, only to give them as the examples.</p>",
        ),
        explain(
            "Why theories change, and how they are tested",
            "<p>A theory is kept while it explains the observations. Scientists have to <b>change a theory</b> when there are <b>new observations or evidence that do not fit</b> the current theory or model. An AQA mark scheme gave the mark for this and allowed a specific example, such as dark matter or dark energy. The faster expansion is such a case: the theory said gravity would slow the expansion, and the supernova observations did not fit.</p>"
            "<p>The Big Bang theory itself was arrived at this way. <b>Observation:</b> the light from distant galaxies is red-shifted, and more so the further away they are. <b>Theory:</b> the universe is expanding, so it began from a very small region. A theory then makes <b>predictions</b>, and new observations test them.</p>"
            "<table class='tbl'><tr><th>What a question may ask</th><th>What to write</th></tr>"
            "<tr><td>Why predicted values can be called accurate</td><td>the predicted values are <b>very close to the actual (measured) values</b></td></tr>"
            "<tr><td>Why a later discovery that matches a prediction is important</td><td>it <b>supports the prediction</b>, so it provides <b>evidence that the theory (or equation) is correct</b></td></tr>"
            "<tr><td>Why new observations and data should be peer reviewed</td><td>other scientists check the work, which <b>detects false claims</b>, <b>inaccurate data</b> (mistakes) or <b>bias</b></td></tr></table>"
            "<p>For the peer review mark, an AQA mark scheme ignored \"shows the data is accurate\" and \"proves a theory\". Peer review checks the work. It cannot prove a theory.</p>",
        ),
        worked(
            "Old prediction, new observation",
            "Scientists expected gravity to slow the rate at which distant galaxies move away from the Earth. Measurements of supernovae in distant galaxies show that these galaxies are moving away at an increasingly fast rate. (a) State what the measurements suggest is happening to the universe. (b) Explain why scientists had to change their ideas about the universe. (c) Give one thing about the universe that scientists do not yet understand. (3 marks)",
            [
                "<b>(a)</b> The universe is <b>expanding at an ever greater rate</b>.",
                "<b>(b)</b> The measurements are <b>new observations that do not fit the current theory</b>, which said that the expansion would slow down.",
                "<b>(c)</b> <b>Dark energy</b> or <b>dark matter</b> (dark mass).",
            ],
        ),
        practice("What is not yet understood", [
            written("aq-sp-nu-q1", "A student is asked what the observations of supernovae made since 1998 suggest about the universe. The student writes: \"The universe is expanding.\" Explain why this does not answer the question, and give a better answer. (2)",
                    marks(["That the universe is expanding was <b>already known</b> from the red-shift of distant galaxies; the supernova observations are about how the <b>rate</b> of expansion is changing.",
                           "Better: the universe is <b>expanding at an ever greater rate</b> (expanding faster)."]), lines=3),
            choice("aq-sp-nu-q2", "What did scientists expect gravity to do to the expansion of the universe?",
                   ["Slow it down", "Speed it up", "Leave it unchanged", "Reverse it at once"], 0,
                   "Gravity attracts the galaxies towards each other, so it was expected to slow the rate at which they move apart. The observations since 1998 suggest the rate is increasing."),
            choice("aq-sp-nu-q3", "Since 1998, observations of which objects have suggested that distant galaxies are receding ever faster?",
                   ["Supernovae", "Black dwarfs", "Planets", "Artificial satellites"], 0,
                   "Supernovae are bright enough to be seen in very distant galaxies. Observations of them since 1998 suggest that distant galaxies are receding ever faster."),
            written("aq-sp-nu-q4", "A theory predicts that a distant star should be getting dimmer. Measurements made with a new telescope show that the star is getting brighter. Explain what this means for the theory. (2)",
                    marks(["The measurements are <b>new observations (evidence) that do not fit</b> the current theory.",
                           "So scientists have to <b>change the theory</b> (or replace it) so that it explains the new observations."]), lines=3),
            written("aq-sp-nu-q5", "The Big Bang theory explains the red-shift of distant galaxies. Explain why it cannot be called a complete explanation of the universe. Give two examples in your answer. (2)",
                    marks(["There is still much about the universe that is <b>not understood</b>.",
                           "Examples: <b>dark matter</b> (dark mass) and <b>dark energy</b>."]), lines=3),
            choice("aq-sp-nu-q6", "Which pair are examples of things about the universe that scientists do not yet understand?",
                   ["Dark matter and dark energy", "Red giants and white dwarfs", "Planets and moons", "Nebulae and protostars"], 0,
                   "AQA's specification gives dark mass (dark matter) and dark energy as the examples of what is not yet understood. The other pairs are well understood."),
            group("aq-sp-nu-q7", "In 1846 two astronomers used the theory of gravity and the orbit of Uranus to predict where an undiscovered planet should be. An observatory then pointed a telescope at the predicted position and found the planet Neptune within one degree of it.", [
                written("aq-sp-nu-q7a", "The prediction can be considered accurate. Give the reason why. (1)",
                        marks(["The predicted position was <b>very close to the actual position</b> at which the planet was found."]), lines=2, label="a"),
                written("aq-sp-nu-q7b", "Explain why the discovery of Neptune was important for the theory of gravity. (2)",
                        marks(["The discovery <b>supported the prediction</b> (the planet was where the theory said it would be).",
                               "So it provides <b>evidence that the theory is correct</b>."]), lines=3, label="b"),
                written("aq-sp-nu-q7c", "Scientists publish new results so that other scientists can check them. This is called peer review. Give one reason why peer review is important. (1)",
                        marks(["Any one of: it <b>detects false claims</b>; it <b>detects inaccurate data</b> (mistakes); it <b>detects bias</b>; it <b>verifies new data</b> (checks validity). An AQA mark scheme ignored \"proves a theory\" and \"shows the data is accurate\"."]), lines=2, label="c"),
            ]),
        ]),
    ],
)
section_nu["subtopic"] = ["s2"]
SECTIONS.append(section_nu)

FACTS += [
    fact("What do observations of supernovae since 1998 suggest about distant galaxies?", "They are receding ever faster: the universe is expanding at an ever greater rate.", NU),
    fact("What did scientists expect gravity to do to the expansion of the universe?", "Slow it down.", NU),
    fact("Give two examples of things about the universe that are not yet understood.", "Dark matter (dark mass) and dark energy.", NU),
    fact("Why do scientists sometimes have to change a theory?", "New observations or evidence do not fit the current theory or model.", NU),
    fact("Give one reason why peer review is important.", "It detects false claims, mistakes (inaccurate data) or bias. It does not prove a theory.", NU),
]
