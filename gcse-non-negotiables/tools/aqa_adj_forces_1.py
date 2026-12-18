# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Forces page, sub-topics 4.5.1 (forces and their interactions), 4.5.2 (work),
# 4.5.3 (elasticity), 4.5.4 (moments, levers and gears) and 4.5.5 (pressure).
# Sub-topics 4.5.6 and 4.5.7 are in aqa_adj_forces_2.py.
# What each change rests on is in tools/aqa_notes.md.

HT = ["H"]
HT_PHYS = ["H", "P"]

G_GIVEN = r"use the value the question gives; AQA papers print 9.8 N/kg"

# AQA's word is deformation (4.5.3), never distortion
DEFORMATION = (r"distortion", r"deformation")
DEFORMED = (r"distorted", r"deformed")

# 4.5.5.2: "Air molecules colliding with a surface create atmospheric pressure."
ATMOSPHERIC_DEFINITION = (
    r"The pressure exerted by the <b>weight of the air above</b> a surface; about 100 kPa at sea level, decreasing with height.",
    r"The pressure created by <b>air molecules colliding with a surface</b>; about 100 kPa at sea level, decreasing with height because there are fewer molecules (a smaller weight of air) above.",
)

ADJ = {
    "aqa-forces": {

        # ---- 4.5.1 Forces and their interactions ---------------------

        "weight": {
            "replace": [
                (r"On Earth $g = 10$ N/kg. (The same number as the acceleration of free fall, 10 m/s² — not a coincidence.)",
                 r"Use the value of $g$ the question gives: AQA papers print 9.8 N/kg, and the questions here use 10 N/kg. (It is the same number as the acceleration of free fall in m/s², which is not a coincidence.)"),
                (r"(10 N/kg on Earth)", r"(" + G_GIVEN + r")"),
            ],
        },

        "weight-elsewhere-nn": {
            "replace": [
                (r"keeps it in orbit (N4).", r"keeps it in orbit."),
            ],
        },

        "weight-hard": {
            "replace": [
                (r"Weight on Earth → mass ($m = W \div 10$) → weight elsewhere",
                 r"Weight on Earth → mass ($m = W \div g$, with the value of $g$ the question gives for the Earth) → weight elsewhere"),
                (r"Mass first ($m = W \div 10$), then $W = m \times 1.6$. Or use the ratio: Moon weight = Earth weight × 1.6/10.",
                 r"Mass first ($m = W \div g$, with the Earth's $g$ as the question gives it), then $W = m \times g$ with the Moon's $g$. Or use the ratio: Moon weight = Earth weight × $\dfrac{g_{\text{Moon}}}{g_{\text{Earth}}}$."),
            ],
        },

        "resultant-line": {
            "replace": [
                (r"The spec's phrase (9.5): an", r"The specification's phrase (Higher tier): an"),
            ],
        },

        "free-body": {
            "replace": [
                (r"""The June 2025 report (Q8(b)(iii)): "examiners""", r"""Edexcel's June 2025 examiners' report said: "examiners"""),
                (r"a contact force at the point of contact (N1); on", r"a contact force at the point of contact; on"),
                (r"""<li><b>Label</b> each arrow with the force's <b>name and size</b>. "Force vectors must have a size as well as a direction" — unlabelled arrows scored 1 of 2.</li>""",
                 r"""<li><b>Label</b> each arrow with the <b>name of the force</b> (weight, upthrust, tension, air resistance). AQA often prints one arrow and asks you to complete the free body diagram. AQA's mark scheme for a question like this gave one mark for an arrow of the right length and direction, judged by eye against the printed arrow, and one mark for the name of the force. A size written beside the name was ignored, and so was the word "buoyancy": write upthrust.</li>"""),
                (r"an acceleration that way (N5).</p>", r"an acceleration that way.</p>"),
                (r"Label each arrow with the name and size of the force", r"Label each arrow with the name of the force"),
                (r"are labelled with their sizes, and have lengths in proportion.",
                 r"are labelled with the name of the force, and have lengths in proportion."),
                (r"The two arrows are the <b>same length</b> and both labelled with 5 N.",
                 r"The two arrows are the <b>same length</b>, and each is labelled with the name of its force."),
                (r"labelled with name and size; lengths", r"labelled with the name of the force; lengths"),
            ],
        },

        "keywords-forces-effects": {
            "replace": [
                (r"<b>Free body force diagram</b>", r"<b>Free body force diagram (Higher only)</b>"),
            ],
            "question_tags": {"fe-kw-q8": HT},
        },

        "scale-resultant": {
            "replace": [
                (r"The June 2025 scheme (Q8(c)) accepted", r"Edexcel's June 2025 mark scheme accepted"),
                (r"; Nov 2020 (Q9(b)) accepted Pythagoras in place of the drawing. The marks were for", r". Edexcel's marks were for"),
                (r"""(June 2023: "arrow head must be present")""", r"""(Edexcel, June 2023: "arrow head must be present")"""),
                (r"""June 2018 2H Q7(a)(ii): "reject""", r"""Edexcel, June 2018: "reject"""),
                (r"<p><b>Pythagoras check</b>",
                 r"""<p><b>On an AQA paper</b> you may be asked to draw a vector diagram. AQA's mark scheme for a four-mark question like this gave one mark for drawing both forces to the same scale, one for the resultant in the correct direction with an arrowhead, one for its size within a small range, and one for its direction as an angle in degrees (from the horizontal, from the vertical, or as a bearing). A calculated size was allowed for the size mark, but the scheme said that a vector diagram must be drawn to gain full marks.</p><p><b>Pythagoras check</b>"""),
                (r"""Trig is not required ("scale drawings only" in the spec) but is accepted if correct.""",
                 r"""Trig is not required ("scale drawings only" in the specification), and when AQA asks for a vector diagram a calculation without the drawing does not score full marks."""),
            ],
            "omit_facts": ["What did the 2025 scheme mark in a resultant-by-drawing question?"],
        },

        "equilibrium-triangle": {
            "replace": [
                (r"The spec's 'isolated object or system' (9.5):", r"The specification's 'isolated object or system':"),
            ],
        },

        # ---- 4.5.3 Forces and elasticity -----------------------------

        "two-forces": {
            "replace": [
                DEFORMATION,
                (r"distorting", r"deforming"),
                DEFORMED,
                (r"<b>distort</b>", r"<b>deform</b>"),
            ],
        },

        "elastic-inelastic": {
            "title": "Elastic and inelastic deformation",
            "replace": [
                (r"""<p>The <b>elastic limit</b> is the point beyond which the distortion stops being elastic: stretch a spring past it and it will not return to its original length. Up to the elastic limit the extension is also <b>proportional</b> to the force (Hooke's law, N3) for a spring — strictly the straight line ends at the <b>limit of proportionality</b>, just before the elastic limit, but for a GCSE spring the two are treated as the same point. The spec's and the papers' word is <b>distortion</b> (the 2019 paper asked about "the distortion of the piece of rubber") and the two kinds are <b>elastic</b> and <b>inelastic</b>, not "plastic".</p>""",
                 r"""<p>Up to the <b>limit of proportionality</b> the extension of a spring is <b>directly proportional</b> to the force (Hooke's law). Stretch a spring past this limit and it no longer obeys Hooke's law. Stretch it a little further, past its <b>elastic limit</b>, and it will not return to its original length. For a GCSE spring the two limits are treated as the same point, and <b>limit of proportionality</b> is the term in AQA's specification. For a spring that stayed longer after it was unloaded, AQA's mark scheme gave one mark for "inelastically deformed" and one for "it went past its limit of proportionality", and accepted "elastic limit" in its place. AQA's word for a change of shape is <b>deformation</b>, and the two kinds are <b>elastic</b> and <b>inelastic</b>.</p>"""),
                DEFORMATION,
                DEFORMED,
                (r"Spring B was stretched <b>beyond its elastic limit</b>",
                 r"Spring B was stretched <b>beyond its limit of proportionality</b>"),
                (r"so it was not stretched beyond its <b>elastic limit</b>",
                 r"so it was not stretched beyond its <b>limit of proportionality</b>"),
                (r"Because it was stretched <b>beyond its elastic limit</b>.",
                 r"""Because it was stretched <b>beyond its limit of proportionality</b>. An AQA mark scheme accepted "elastic limit" here."""),
                (r"State what the elastic limit is",
                 r"State what the limit of proportionality and the elastic limit are"),
            ],
        },

        "energy-stored": {
            "replace": [DEFORMATION],
        },

        "spring-practical": {
            "replace": [
                (r"(June 2023 Q7(a)(ii): read with no load", r"(Edexcel, June 2023: read with no load"),
                (r"(June 2023 Q7(a)(iii): a change", r"(Edexcel, June 2023: a change"),
                (r"and how it is used); ruler vertical and clamped; wait for the spring to stop moving; do not load past the elastic limit (check",
                 r"""and how it is used). When AQA asked for one technique to improve the accuracy of the length measurements, its mark scheme gave two marks for either of these: use a <b>set square</b> to line up the bottom of the spring with the ruler scale, or attach a <b>horizontal pointer</b> to the bottom of the spring so that the pointer goes across the ruler scale. Clamp the ruler <b>vertical</b>: a ruler that is not vertical gives wrong extension readings. Wait for the spring to stop moving; do not load past the limit of proportionality (the graph stops being a straight line there), and check that the spring has not passed its elastic limit (check"""),
                (r"eye level, pointer, zero reading, not past the limit",
                 r"eye level, a horizontal pointer or a set square, a vertical ruler, zero reading, not past the limit"),
                (r"Read at eye level with a pointer (parallax); ruler vertical; let it settle; stay below the elastic limit; repeat unloading.",
                 r"Read at eye level with a horizontal pointer, or a set square, across the ruler scale (parallax); ruler vertical; let it settle; stay on the straight part of the graph (below the limit of proportionality); repeat unloading."),
            ],
        },

        "spring-plan": {
            "replace": [
                (r"read the pointer <b>at eye level</b> (no parallax);",
                 r"read a <b>horizontal pointer</b> (or a set square held against the ruler) <b>at eye level</b> (no parallax);"),
                (r"stay <b>below the elastic limit</b> (check", r"stay <b>below the limit of proportionality</b> (the straight part of the graph), and check that it has not passed its elastic limit (check"),
                DEFORMATION,
            ],
        },

        "keywords-matter": {
            "replace": [
                DEFORMATION,
                (r"Distortion", r"Deformation"),
                ATMOSPHERIC_DEFINITION,
                (r"<b>Upthrust (Physics only)</b>", r"<b>Upthrust (Higher, Physics only)</b>"),
                (r"than its upper; equal to the <b>weight of fluid displaced</b>.</td>", r"than its upper.</td>"),
                (r"<b>Floating (Physics only)</b></td><td>An object floats when the <b>upthrust equals its weight</b> — it displaces its own weight of fluid before being fully immersed (it is less dense than the fluid).",
                 r"<b>Floating (Higher, Physics only)</b></td><td>An object floats when the <b>upthrust equals its weight</b> (it is less dense than the fluid)."),
                (r"The two that lose marks most: extension is the change in length, not the length; and upthrust equals the weight of fluid displaced, not the weight of the object.",
                 r"The one that loses marks most: extension is the change in length, not the length."),
            ],
            "omit": ["fm-kw-q3"],
        },

        # ---- 4.5.4 Moments, levers and gears -------------------------

        "moment-nn": {
            "replace": [
                (r"(the June 2024 scheme's one-mark question)", r"(a one-mark question on Edexcel's June 2024 paper)"),
                (r"Units trap (June 2022 report, Q6):", r"Units trap (Edexcel's June 2022 examiners' report):"),
                (r"<p><b>Situations with rotation</b> (9.6P):", r"<p><b>Situations with rotation</b>:"),
                (r"<p><b>Moment of a force</b> (9.7P) $= $ force $\times$ <b>distance normal to the direction of the force</b> (the perpendicular distance from the pivot to the force's line of action).",
                 r"<p><b>Moment of a force</b> $= $ force $\times$ <b>perpendicular distance from the pivot to the line of action of the force</b>."),
                (r"why a long spanner loosens a stiff nut.",
                 r"""why a stiff nut is loosened by pushing at the far end of the spanner. If a question asks how to increase a moment without increasing the force, write "apply the force further from the pivot": an AQA mark scheme did not allow "increase the length of the lever"."""),
                (r"Use moment = force × distance normal to the direction of the force",
                 r"Use moment = force × perpendicular distance from the pivot to the line of action of the force"),
                (r"Longer spanner, bigger moment.", r"Apply the force further from the pivot and the moment is bigger."),
                (r"Moment = force × distance normal (perpendicular) to the direction of the force, from the pivot. Unit N m.",
                 r"Moment = force × perpendicular distance from the pivot to the line of action of the force. Unit N m."),
                (r"(longer spanner, handle far from the hinge)",
                 r"(apply the force further from the pivot, as with a handle far from the hinge)"),
            ],
        },

        "balance-nn": {
            "replace": [
                (r"about the same pivot.</p><p>The June 2024 scheme (Q6(b)(i), 2 marks) gave",
                 r"about the same pivot. AQA's specification puts it this way: if an object is balanced, the total clockwise moment about a pivot equals the total anticlockwise moment about that pivot.</p><p>Edexcel's June 2024 mark scheme gave"),
                (r"""The June 2022 report: "just saying""", r"""Edexcel's June 2022 examiners' report: "just saying"""),
            ],
        },

        "levers-gears": {
            "replace": [
                (r"<b>same on both wheels</b> (an interaction pair), but", r"<b>same on both wheels</b> (Newton's third law), but"),
                (r"<li><b>Turns × teeth is the same for both wheels</b> (turns of A : turns of B = teeth of B : teeth of A): a 10-tooth wheel must turn twice to turn a 20-tooth wheel once, because the same number of teeth pass the contact point on each.</li>",
                 r""),
                (r"<p>The June 2024 scheme (Q6(c)): a gear with three times the teeth turns at a third of the rate; to make an output turn <b>twice as fast</b>, add a wheel with <b>half the teeth</b> meshing with it.</p>",
                 r"""<p>On a bicycle the gears are joined by a chain. When AQA asked how the force on the pedal causes a moment about the rear axle, its mark scheme gave one mark for "the force on the pedal causes a moment about the pedal axle" and one for "which causes a force on the chain"; the force on the chain then causes a moment about the rear axle.</p>"""),
                (r"(a) How many times does the rear gear turn for one turn of the pedals? (b) Compare the moment on the rear gear with the moment on the pedal wheel. (c) Explain why the cyclist changes to a 32-tooth rear gear for a hill. (4 marks)",
                 r"(a) Describe how the force on the pedal causes a moment about the rear axle. (b) Compare the moment on the rear gear with the moment on the pedal wheel. (c) Explain why the cyclist changes to a 32-tooth rear gear for a hill. (4 marks)"),
                (r"<b>(a)</b> The <b>chain moves the same distance round both wheels</b>, so turns × teeth is the same for both (or gear ratio $48:16 = 3:1$ — June 2019 2H Q4(c)(i)): $48 \div 16 = 3$ turns of the rear gear per pedal turn.",
                 r"<b>(a)</b> The force on the pedal causes a <b>moment about the pedal axle</b>; this causes a <b>force on the chain</b>, which causes a <b>moment about the rear axle</b>."),
                (r" — more turning force to climb — while the wheel turns only 1.5 times per pedal turn, so the bike goes slower.",
                 r", which is what a hill needs. In exchange the wheel turns fewer times for each turn of the pedals, so the bike goes slower."),
                (r"State the link between numbers of teeth and the numbers of turns",
                 r"Follow the force through a gear system: a moment about one axle, a force on the chain or the teeth, a moment about the next axle"),
            ],
            "omit": ["fe-n8-q2", "fe-n8-q5"],
            "omit_facts": [
                "How are numbers of teeth and numbers of turns related?",
                "To double the speed of an output gear, what do you add?",
            ],
        },

        "moments-hard": {
            "replace": [
                (r" (N6's diagram)", r""),
            ],
        },

        "levers-hard": {
            "title": "Levers: force multipliers and the work done",
            "replace": [
                (r"<tr><td>tweezers, fishing rod, your forearm</td><td>effort between pivot and load</td><td>effort <b>closer</b> than load</td><td><b>distance / speed multiplier</b>: a small movement of the effort moves the load a long way, but the effort must be <b>bigger</b> than the load</td></tr>",
                 r""),
                (r"<p>The June 2023 scheme (Q6(b)(ii), the forearm): the biceps is a distance multiplier — attached close to the elbow, it had to pull with <b>212 N</b> to hold the forearm and a ball whose own moment about the elbow was only 4.8 N m; the scheme accepted either adding up the total moment or adding the extra force the ball needed to the force already there.</p>",
                 r""),
                (r"Classify a lever by where the pivot, effort and load are",
                 r"Identify the pivot, the effort and the load on a lever"),
                (r"The second equation is the one students miss, and it is the key to the winch question.",
                 r"The second equation is the one students miss."),
            ],
            "omit": ["fe-t6-q2", "fe-t6-q5"],
            "omit_facts": [
                "Example of a distance multiplier lever?",
                "Biceps holding a weight in the hand",
            ],
        },

        # ---- 4.5.5 Pressure and pressure differences in fluids -------

        "fluid-pressure": {
            "title": "Pressure in a fluid: acting at right angles to every surface",
            "replace": [
                (r"\text{total pressure} = \text{fluid} + \text{atmospheric}",
                 r"\text{force at right angles to any surface}"),
                (r"<p>The <b>total pressure</b> at a depth in a liquid is the pressure <b>due to the liquid</b> plus the <b>atmospheric pressure</b> pressing on its surface (about 100 kPa at sea level). A surface",
                 r"<p>A surface"),
                (r"State that the pressure in a fluid is due to the fluid and to the atmosphere",
                 r"State that a fluid is a liquid or a gas, and that its pressure acts in every direction"),
                (r"The pressure at a point in a fluid is the pressure due to the fluid itself plus the atmospheric pressure on top of it, and it pushes at right angles",
                 r"The pressure at a point in a fluid pushes at right angles"),
            ],
            "omit": ["fm-n8-q3"],
            "omit_facts": ["Total pressure at a depth in a liquid?"],
        },

        "depth-density": {
            "replace": [
                (r"""<p>The June 2022 report (Q4(c), a graph of pressure against depth for fresh water, asked how the line for sea water would differ): "increasing the density increases the pressure" — the pressures are <b>greater</b> at every depth, the line is <b>steeper</b> (a larger gradient), <b>both are straight lines</b> — linear: the extra pressure is proportional to the extra depth, but the line has an <b>intercept</b>, so the whole thing is $y = mx + c$, not $y = mx$ (the 1-mark question before it, Q4(b)(iii)) — and the <b>intercept is the same</b>, the <b>atmospheric pressure</b> at the surface. The question was "Compare" for 2 marks: any two of those four.</p>""",
                 r"""<p>When AQA asked why the pressure increases with depth, its mark scheme gave one mark for saying that the height (or mass, or volume) of the column of water above increases, and one for saying that this increases the weight, or force, of the water acting. "More water above" was allowed; "more water" on its own did not score. Another AQA mark scheme allowed the equation for the second mark: in $P = h \rho g$ the density and $g$ stay constant, so the pressure increases with the depth.</p>"""),
                (r"<li>Both would be <b>straight lines</b> (linear, with the same positive intercept).</li><li>It would start from the <b>same intercept</b> — the atmospheric pressure at the surface. In June 2022 (2H Q4(c)) the mark scheme gave the marks for any two of these four.</li>",
                 r"<li>Both would be <b>straight lines</b>: the pressure due to a liquid is proportional to the depth. Any two of these three points answer the question.</li>"),
                (r" (the total, with the atmosphere added, less than doubles)", r""),
                (r"(June 2025 Q1(d): the force", r"(Edexcel, June 2025: the force"),
            ],
            "omit_facts": ["Sea water on a pressure–depth graph (2022)?"],
        },

        "liquid-pressure": {
            "replace": [
                (r"$g$ (10 N/kg). This is the pressure <b>due to the liquid</b>; the <b>total</b> pressure at that depth adds the atmospheric pressure on the surface. The",
                 r"$g$ (N/kg). For $g$, " + G_GIVEN + r". This is the pressure <b>due to the liquid</b>. The"),
                (r" with $\Delta h$ the difference in depth — the atmosphere cancels out.",
                 r", with $\Delta h$ the difference in depth."),
                (r"forgetting the atmosphere", r"rounding the answer too early"),
                (r"The June 2025 report (Q1(a)(i), finding a height from a pressure):", r"Edexcel's June 2025 examiners' report (on finding a height from a pressure):"),
                (r"$\Delta P = \Delta h \rho g$ — the atmosphere cancels.",
                 r"$\Delta P = \Delta h \rho g$, with $\Delta h$ the difference in depth."),
            ],
            "omit": ["fm-n11-q4"],
        },

        "upthrust-floating": {
            "title": "Upthrust, floating and sinking",
            "replace": [
                (r"\text{upthrust} = \text{weight of fluid displaced}",
                 r"\text{pressure on the bottom} > \text{pressure on the top}"),
                (r"<p><b>Why there is an upthrust</b> (15.15P):", r"<p><b>Why there is an upthrust</b>:"),
                (r"<p><b>How big it is</b> (15.16P): the upthrust equals the <b>weight of the fluid displaced</b> by the object — the weight of the fluid that would have filled the space the object takes up. A 1 m³ block fully under water displaces 1000 kg of water, so the upthrust is 10 000 N whatever the block is made of. So an object weighed in air and then in water seems to <b>lose weight</b>: the loss is the upthrust, which is the weight of water displaced (the June 2025 Q9(a) chain).</p>",
                 r""),
                (r"""<p><b>Floating and sinking</b> (15.17P): an object floats when the <b>upthrust equals its weight</b>. It sinks into the fluid until it has displaced fluid weighing as much as itself; if that happens before it is fully under, it <b>floats</b> with the rest above the surface; if even fully immersed the displaced fluid weighs less than the object, upthrust < weight and it <b>sinks</b>. In terms of density: an object <b>less dense</b> than the fluid floats (it can displace its own weight of fluid with only part of its volume); one <b>denser</b> sinks. A steel ship floats because the hull and the air inside it together are less dense than water — its shape displaces a large volume. The June 2022 report (Q3(c), a wood sample in water): "wood is <b>less dense</b> than water and would <b>float</b>" scored, but the second mark, "<b>less water would be displaced</b>" (than the wood's own volume), was rarely given.</p>""",
                 r"""<p><b>Floating and sinking</b>: an object floats when the <b>upthrust equals its weight</b>. As an object sinks further into a liquid its bottom surface gets deeper, so the pressure on it is greater and the upthrust is bigger. If the upthrust becomes equal to the weight before the object is fully under, it <b>floats</b> with the rest above the surface. If the upthrust is still less than the weight when the object is fully under, it <b>sinks</b>. In terms of density: an object <b>less dense</b> than the fluid floats; one <b>denser</b> sinks. A steel ship floats because the hull and the air inside it together are less dense than water.</p>"""),
                (r"(b) Floating: the <b>weight of the ball = the weight of water displaced</b>.",
                 r"(b) The upthrust needed is the <b>same in both liquids</b>: the weight of the ball."),
                (r"…so a <b>smaller volume</b> of sea water has the same weight, so <b>less sea water needs to be displaced</b> to support the ball, and less of the ball is below the surface (Q6(c)(ii)).",
                 r"…so the pressure in it increases faster with depth, and the upthrust reaches the weight of the ball with <b>less of the ball below the surface</b>."),
                (r""", and "the upthrust equals the weight of water displaced" on its own also scored both.""", r"."),
                (r"the upthrust (the <b>weight of water displaced</b>) grows until",
                 r"the upthrust grows (the bottom of the block is deeper, so the pressure on it is greater) until"),
                (r"…which happens before the block is fully under — only part of its volume (60 %) needs to be submerged to displace its own weight of water — so it floats",
                 r"…which happens before the block is fully under, so it floats"),
                (r"the ship's shape displaces a large volume of water, enough to weigh as much as the ship, before it is submerged; the ball cannot displace its own weight of water",
                 r"the ship's hull and the air inside it are, together, less dense than water; the ball is denser than water"),
                (r"State that the upthrust equals the weight of fluid displaced",
                 r"State that the upthrust on a floating object equals its weight"),
                (r"The upthrust equals the weight of the fluid the object displaces. If that can match",
                 r"If the upthrust can match"),
                (r"Upthrust = weight: the object displaces its own weight of fluid before it is fully immersed (less dense than the fluid).",
                 r"Upthrust = weight, reached before the object is fully immersed (it is less dense than the fluid)."),
                (r"Hull plus enclosed air is less dense than water; its shape displaces a large volume, enough to weigh as much as the ship.",
                 r"Hull plus enclosed air is less dense than water, so the upthrust equals the ship's weight before the ship is fully under."),
                (r"than its upper; equal to the <b>weight of fluid displaced</b>.", r"than its upper."),
                (r"An object floats when the <b>upthrust equals its weight</b> — it displaces its own weight of fluid before being fully immersed (it is less dense than the fluid).",
                 r"An object floats when the <b>upthrust equals its weight</b> (it is less dense than the fluid)."),
            ],
            "omit": ["fm-n12-q2", "fm-n12-q3"],
            "omit_facts": ["Size of the upthrust?"],
        },

        "floating-words": {
            "title": "Floating and sinking: by forces and by density",
            "replace": [
                (r"Two routes, one link", r"Two routes"),
                (r"the object displaces enough fluid for the <b>upthrust to equal its weight</b> before it is fully immersed;",
                 r"the <b>upthrust equals its weight</b> before it is fully immersed;"),
                (r"even <b>fully immersed</b> the fluid displaced weighs less than the object: <b>upthrust < weight</b>, a resultant",
                 r"even <b>fully immersed</b> the <b>upthrust is less than the weight</b>: a resultant"),
                (r"the object is <b>less dense</b> than the fluid, so its own volume of fluid would weigh more than it — it needs to displace <b>less than its own volume</b> (the 2022 second mark)",
                 r"the object is <b>less dense</b> than the fluid, so the upthrust reaches its weight before it is fully under"),
                (r"the object is <b>more dense</b> than the fluid: its own volume of fluid weighs less than it, so it cannot displace enough",
                 r"the object is <b>more dense</b> than the fluid, so even fully under the upthrust is less than its weight"),
                (r"""The June 2022 report (Q3(c)): "most candidates understood that wood is less dense than water and would float" — one mark — but "not many scored a second mark for explaining that <b>less water would be displaced</b>". That second idea is the bridge between the two routes, and a question that says <i>explain</i> wants it. For the force route""",
                 r"For the force route"),
                (r" and its shape displaces a large volume; load it and it sits lower, displacing more.",
                 r"; load it and it sits lower, so the pressure on the bottom of the hull is greater and so is the upthrust."),
                (r"so the upthrust from the air it displaces exceeds its weight.",
                 r"so the upthrust from the air around it exceeds its weight."),
                (r"Fully submerged, the cork displaces its own volume of water; the <b>upthrust equals the weight of that water</b>, which is <b>greater than the cork's weight</b> because cork is less dense than water.",
                 r"Fully submerged, the <b>upthrust</b> on the cork is <b>greater than the cork's weight</b>, because cork is less dense than water."),
                (r"displacing less, until the upthrust has fallen to <b>equal its weight</b>",
                 r"so its bottom surface is less deep and the upthrust falls until it <b>equals its weight</b>"),
                (r"Even when fully immersed the ball displaces only its own volume of water, and that water weighs <b>less than the ball</b> (steel is denser than water), so the <b>upthrust is less than the weight</b>.",
                 r"Even when the ball is fully immersed, the <b>upthrust is less than its weight</b> (steel is denser than water)."),
                (r"its weight is greater, so it must displace more water for the upthrust to equal the larger weight",
                 r"its weight is greater, so it sinks deeper until the upthrust equals the larger weight"),
                (r"More weight, more water to displace.", r"More weight needs more upthrust, so the hull sits deeper."),
                (r"Explain floating and sinking by comparing densities, with the displaced-volume link",
                 r"Explain floating and sinking by comparing densities"),
                (r" The mark the 2022 examiners said was rarely scored is the link between them: a less dense object displaces less than its own volume of fluid to match its weight.",
                 r""),
            ],
            # the two questions marked on "less water displaced than its own volume",
            # which is an Edexcel mark and not in 4.5.5.1.2
            "omit": ["fm-t7-q1", "fm-t7-q5"],
            "omit_facts": ["The 2022 second mark"],
        },

        "atmospheric-height": {
            "replace": [
                (r"\text{less air above} \rightarrow \text{less weight of air} \rightarrow \text{lower pressure}",
                 r"\text{fewer molecules above} \rightarrow \text{fewer collisions} \rightarrow \text{lower pressure}"),
                (r"is the pressure of the air: the <b>weight of the column of air above</b> a surface, spread over that surface, about <b>100 kPa</b> (100 000 N on every square metre) at sea level — plus the constant bombardment of air molecules (Topic 14), which is the same thing seen from the particle side. We",
                 r"is the pressure of the air, about <b>100 kPa</b> (100 000 N on every square metre) at sea level. It is created by <b>air molecules colliding with a surface</b>, and its size is set by the <b>weight of the column of air above</b> that surface. We"),
                (r"<p><b>Why it falls with height</b>: higher up there is <b>less air above</b> you, so a <b>smaller weight of air</b> presses down on each square metre, so the pressure is lower.",
                 r"""<p><b>Why it falls with height</b>: air molecules colliding with a surface create the pressure. Higher up there are <b>fewer air molecules above</b> you, so a <b>smaller weight of air</b> presses down and there are <b>fewer collisions</b> with each square metre, so the pressure is lower. AQA's mark scheme for a three-mark "explain" gave the first mark for saying that air molecules colliding with a surface create pressure, the second for fewer molecules above a surface (or molecules further apart) at a greater height, and the third for fewer collisions with the surface, or for the smaller weight of air."""),
                (r"The June 2023 scheme (Q4(b)) gave marks for", r"Edexcel's June 2023 mark scheme gave marks for"),
                (r""", and for the explanation any one of "air becomes <b>less dense</b>" (particles further apart, fewer per m³), "<b>smaller weight of air above</b>" (less depth of atmosphere above you) or "<b>lower temperature</b>" — the same three in Nov 2021 Q4(b)(ii); the June 2024 scheme (Q4(c)) wanted""",
                 r"; its June 2024 mark scheme wanted"),
                (r"the June 2023 scheme (Q4(b)(ii)) says", r"Edexcel's June 2023 mark scheme says"),
                (r"<ul><li>Higher up there is <b>less air above</b>, so a <b>smaller weight of air</b> presses down on each unit of area.</li><li>The air higher up is also <b>less dense</b> (particles further apart), so each extra kilometre of height removes less weight — which is why the fall is non-linear. Mark schemes also accept a third reason: the <b>lower temperature</b> higher up.</li></ul>",
                 r"<ul><li><b>Air molecules colliding with a surface</b> create the pressure.</li><li>Higher up there are <b>fewer air molecules above</b> a surface (a smaller weight of air), so there are <b>fewer collisions</b> with each unit of area. The air higher up is also <b>less dense</b> (molecules further apart), which is why the fall is non-linear.</li></ul>"),
                (r"The <b>weight of the air above</b> a surface pressing down on it (the air particles colliding with the surface).",
                 r"<b>Air molecules colliding with the surface</b>. The size of the pressure is set by the weight of the air above the surface."),
                (r"The atmosphere presses on everything with about 100 kPa at sea level — the weight of all the air above. Climb, and there is less air above you, so less weight pressing down, so lower pressure;",
                 r"Air molecules colliding with a surface create atmospheric pressure, about 100 kPa at sea level. Climb, and there are fewer molecules above you, so less weight of air and fewer collisions, so lower pressure;"),
                (r"Less air above → smaller weight of air pressing down; the air is less dense higher up; (and it is colder). Any one scores (2023, 2021); g is ignored.",
                 r"Air molecules colliding with a surface create the pressure. Higher up there are fewer molecules above (a smaller weight of air, and the air is less dense), so there are fewer collisions. A change in the value of $g$ is not the reason."),
                ATMOSPHERIC_DEFINITION,
            ],
        },

        "pressure-graphs": {
            "replace": [
                (r"\text{depth: a straight line rising from atmospheric pressure}", r"\text{depth: a straight line rising}"),
                (r"linear, pressure proportional to depth (plus the constant atmosphere)",
                 r"linear, the pressure due to the liquid is proportional to depth"),
                (r"<th>Pressure against depth (liquid)</th>", r"<th>Pressure against depth (liquid; Higher only)</th>"),
                (r"less air above → less weight → lower pressure; and the air is less dense",
                 r"air molecules colliding with a surface create the pressure; less air above → fewer collisions (less weight of air) → lower pressure; and the air is less dense"),
                (r"<td>2023 Q4(b): decrease with height (1)", r"<td>Edexcel, 2023: decrease with height (1)"),
                (r"; 2024 Q4(c): decreases as height increases", r"; Edexcel, 2024: decreases as height increases"),
                (r"<b>Percentage change</b> (2024 Q4(c)(iii)):", r"<b>Percentage change</b> (Edexcel, 2024):"),
                (r"<tr><td><b>Intercept</b></td><td>about 100 kPa at sea level</td><td><b>atmospheric pressure</b> at the surface (depth 0), the same whatever the liquid</td></tr>",
                 r"<tr><td><b>Start</b></td><td>about 100 kPa at sea level</td><td>zero at the surface, for the pressure due to the liquid</td></tr>"),
                (r"<td>2022 Q4(c), 2 marks, any two of: pressures <b>greater</b>; <b>steeper gradient</b>; <b>both straight lines</b>; <b>same intercept</b> (atmospheric)</td>",
                 r"<td>what to say when comparing a denser liquid with a less dense one: pressures <b>greater</b> at every depth; <b>steeper gradient</b>; <b>both straight lines</b></td>"),
                (r"(linear: the pressure due to the water is proportional to depth, added to the constant atmospheric pressure).</li><li>Both start from <b>atmospheric pressure</b>, about 100 kPa, at the surface.</li>",
                 r"(linear: the pressure due to the water is proportional to depth).</li><li>The height graph starts at about 100 kPa at sea level; the pressure due to the water starts at zero at the surface.</li>"),
                (r"straight, proportional increase, intercept = atmospheric pressure",
                 r"straight, the pressure due to the liquid proportional to depth"),
                (r"steeper for the denser one, same intercept", r"steeper for the denser one"),
                (r"it rises in proportion to depth, starting from atmospheric pressure at the surface, and a denser liquid gives a steeper line from the same start.",
                 r"it rises in proportion to depth, and a denser liquid gives a steeper line."),
                (r"Depth: straight line, rising, intercept = atmospheric pressure.",
                 r"Depth: straight line, rising, steeper for a denser liquid."),
            ],
            # the worked example and the first question read a graph of total
            # pressure (liquid plus atmosphere), which 4.5.5.1.2 does not ask for
            "omit_parts": [1],
            "omit": ["fm-t5-q1"],
            "question_tags": {"fm-t5-q2": HT_PHYS},
        },
    },
}
