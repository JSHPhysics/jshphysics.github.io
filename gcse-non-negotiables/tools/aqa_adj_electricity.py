# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Page: aqa-electricity (AQA 4.2). Read by tools/build_aqa.py.
# Find text is the Edexcel original; the page-wide rules run afterwards.

LEVELS_RP4 = (
    r"<p>AQA marks the six-mark method in levels, not one point at a time. "
    r"An AQA question showed a lamp's results from −6 V to +6 V in steps of 1 V and asked for the method. "
    r"Its mark scheme said that an answer in the top level needs a circuit that would work "
    r"and a way to get the negative values. Its list of points also had the range of potential "
    r"difference used (0 to 6 V), the interval (1 V), repeat readings with a mean, and discarding "
    r"anomalies.</p>"
)

ADJ = {
    "aqa-electricity": {

        "ldr-thermistor": {
            "replace": [
                ('— the pd sharing — is in T5.</p>', "— the pd sharing — is in <a href='#aqa-electricity/sensing-circuits'>Sensing circuits: how an LDR or thermistor switches something</a>.</p>"),
            ],
        },
        "circuits-hard": {
            "replace": [
                ('(the June 2024 3-marker, N6)', "(the June 2024 3-marker in <a href='#aqa-electricity/circuits-nn'>Series and parallel circuits: the rules</a>)"),
            ],
        },
        "charge-forces": {
            "replace": [
                ('around each charge (N7).', "around each charge (see <a href='#aqa-electricity/electric-fields'>Electric fields: the definition and the diagram</a>)."),
                ('(by induction, N3)', "(by induction: see <a href='#aqa-electricity/static-phenomena'>Explaining shocks, lightning and attraction by induction</a>)"),
                ('<b>accelerates away</b> (T1).', "<b>accelerates away</b> (see <a href='#aqa-electricity/electron-force-chains'>Two chains to write: electrons, and force → acceleration</a>)."),
            ],
        },

        # ---- 4.2.1 ----------------------------------------------------
        "circuit-symbols": {
            "replace": [
                (r"named in the specification (10.2). The long", r"named in the specification. The long"),
                (r"Thirteen symbols to draw from memory", r"Thirteen symbols and the fuse to draw from memory"),
                (r"diode, LED, thermistor and LDR", r"diode, LED, thermistor, LDR and fuse"),
            ],
            "note": "AQA also asks for the fuse symbol: a rectangle with the wire drawn straight through it. "
                    "AQA draws the LED and the LDR inside a circle. An AQA mark scheme allowed an LED drawn without the circle.",
        },
        "charge-nn": {
            "replace": [
                (r"<p><b>Closed circuit</b> (10.10): a current", r"<p><b>Closed circuit</b>: a current"),
                (r"<p><b>Conservation of current</b> (10.11): charge", r"<p><b>Conservation of current</b>: charge"),
            ],
        },
        "ohm-nn": {
            "replace": [
                (r"<b>Changing resistance changes current</b> (10.12): for", r"<b>Changing resistance changes current</b>: for"),
            ],
        },
        "iv-characteristics": {
            "replace": [
                ('(T3 explains why that raises the resistance)', "(<a href='#aqa-electricity/iv-explain'>Explaining the I–V curves, and the gradient trap</a> says why that raises the resistance)"),
                ('The June 2024 scheme (Q8(b)(ii)):', 'The June 2024 Edexcel scheme (Q8(b)(ii)):'),
                (r"the resistance statement must be there, not just the gradient.</p>",
                 r"the resistance statement must be there, not just the gradient. "
                 "In an AQA question a student predicted that doubling the potential difference across a "
                 "lamp would give four times the power. To explain why the current does not double, AQA's "
                 "mark scheme accepted <b>the resistance of the filament lamp increases</b> or <b>current is "
                 "not proportional to potential difference</b>; it ignored \"the graph is not a straight line\" "
                 "and \"the graph is not linear\".</p>"),
                (r"connected between a transformer and a battery being charged",
                 r"connected between an a.c. supply and a battery being charged"),
            ],
        },
        "iv-practical": {
            "replace": [
                ('The June 2024 scheme (Q8(a)) gave', 'The June 2024 Edexcel scheme (Q8(a)) gave'),
                ('The June 2022 report (Q2(c),', 'The June 2022 Edexcel report (Q2(c),'),
                (r"<figcaption>The circuit for 10.17a. The variable resistor",
                 r"<figcaption>The circuit. The variable resistor"),
                (r"— draw and label every component.</p>",
                 r"— draw and label every component.</p>" + LEVELS_RP4),
            ],
            "note": "AQA's required practical 4 covers a diode as well as the resistor and the filament lamp.",
        },
        "iv-explain": {
            "replace": [
                ('(electron–ion collisions, N9)', "(electron–ion collisions: see <a href='#aqa-electricity/heating-effect'>The heating effect of a current</a>)"),
                ('The 2024 scheme accepted', 'The 2024 Edexcel scheme accepted'),
                (r"the current is <b>proportional</b> to the pd — double the pd",
                 r"the current is <b>directly proportional</b> to the pd — double the pd"),
                (r"→ ions vibrate more → more collisions → resistance ↑.</p>",
                 r"→ ions vibrate more → more collisions → resistance ↑. "
                 r"An AQA mark scheme gave three marks for: the current increases; this causes the "
                 r"temperature of the filament to increase; so the resistance increases. "
                 "\"The resistance increases and then levels off\" did not score.</p>"),
            ],
        },
        "sensing-circuits": {
            "replace": [
                (r"<p><b>Exploring the variation</b> (10.21): to", r"<p><b>Exploring the variation</b>: to"),
            ],
        },
        "planning-electricity": {
            "replace": [
                (' (T6 there), applied', ', applied'),
                (r" Any six of the seven points for the six marks.",
                 r" AQA marks a six-mark method in levels, so the plan has to work as a whole and be in a sensible order."),
                (r"<p><b>6 marks</b> — one mark per row.</p>",
                 r"<p><b>6 marks</b>, marked in levels: the plan has to work as a whole.</p>"),
                (r"<ul><li>Any six of the seven points.</li></ul>",
                 r"<ul><li>An AQA question showed a lamp's results from −6 V to +6 V in steps of 1 V and asked "
                 r"for the method. Its mark scheme said that the top level needs a circuit that would work and "
                 r"a way to get the negative values. Its list of points also had the range and the interval of "
                 r"the potential difference and discarding anomalies.</li></ul>"),
            ],
            "note": "The thermistor investigation is not an AQA required practical, but AQA can still ask you to plan it.",
        },

        # ---- 4.2.2 ----------------------------------------------------
        "circuits-nn": {
            "replace": [
                (r"in <b>series</b> circuits (10.15) and to <b>explain</b> parallel ones (10.14): you",
                 r"in <b>series</b> circuits and to <b>explain</b> parallel ones: you"),
            ],
        },
        "series-parallel-practical": {
            "replace": [
                (r"explain the <b>design</b> of such circuits (10.16): every",
                 r"explain the <b>design</b> of such circuits: every"),
            ],
            "note": "This is not AQA's required practical 3. Required practical 3 measures resistance: "
                    "how it changes with the length of a wire, and the total resistance of resistors in series and in parallel. "
                    "The meter rules here are the ones it needs.",
        },

        # ---- 4.2.3 ----------------------------------------------------
        "mains": {
            "replace": [
                (r"(thermal) (10.32).</p>", r"(thermal).</p>"),
                (r"<b>Why the switch and fuse are in the live wire</b> (10.39): opening",
                 r"<b>Why the switch and fuse are in the live wire</b>: opening"),
                (r"<p><b>Live to earth</b> (10.41): there", r"<p><b>Live to earth</b>: there"),
                (r"carries the current <b>to</b> the appliance from the supply; the dangerous one",
                 r"carries the <b>alternating potential difference</b> from the supply; the dangerous one"),
                (r"That is also why water (a conductor) and mains electricity are kept apart.</p>",
                 r"That is also why water (a conductor) and mains electricity are kept apart. "
                 r"A person standing on the floor is at <b>earth potential</b> (0 V), so touching a live wire "
                 r"puts a large potential difference across them. A live wire can be dangerous even when a "
                 r"switch in the circuit is open, because the wire on the supply side of the switch is still live.</p>"),
                (r"<li>A person touching the wire <b>connects live to earth</b>, so a <b>large current flows through them</b> — an electric shock.</li>",
                 r"<li>The person is at <b>earth potential</b> (0 V), so touching the wire puts a "
                 r"<b>large potential difference</b> across them and a <b>large current flows through them</b> "
                 r"to earth — an electric shock.</li>"),
                (r"Live carries the current to the appliance at 230 V;",
                 r"Live carries the alternating potential difference from the supply (230 V);"),
            ],
        },
        "mains-safety": {
            "replace": [
                ('the normal current (T6).', "the normal current (see <a href='#aqa-electricity/power-hard'>Energy and power the hard way: ratings, fuses and time</a>)."),
                ('<th>The chain (one mark a link)</th>', '<th>The chain</th>'),
                (r"a person (or water) touching the live provides a <b>path to earth</b>",
                 r"a person touching the live is at <b>earth potential</b> (0 V), so there is a large pd "
                 r"across them and they provide a <b>path to earth</b>"),
            ],
        },

        # ---- 4.2.4 ----------------------------------------------------
        "power-nn": {
            "replace": [
                ('The June 2025 report (Q3(b)):', 'The June 2025 Edexcel report (Q3(b)):'),
                ('the June 2023 report (Q8(b)(i))', 'the June 2023 Edexcel report (Q8(b)(i))'),
                (r"energy transferred $= P \times t$ (10.42) — the higher", r"energy transferred $= P \times t$ — the higher"),
                (r"$P = I \times V$ (10.30: the power transferred", r"$P = I \times V$ (the power transferred"),
                (r"<tr><td>current, pd and time</td><td>$E = I \times V \times t$</td></tr>",
                 r"<tr><td>current, pd and time</td><td>$P = I \times V$, then $E = P \times t$ "
                 r"(in one line: $E = I \times V \times t$)</td></tr>"),
                (r"</table><p>Why $P = IV$: each coulomb",
                 r"</table><p>AQA's equation sheet gives $P = VI$ and $E = Pt$, but not $E = IVt$. "
                 r"Use them one after the other: find the power, then the energy. An AQA mark scheme for a "
                 r"five-mark calculation gave a mark for the power found in the first step, so write it down.</p>"
                 r"<p>Why $P = IV$: each coulomb"),
                (r"$P = I^2 \times R$ and $E = I \times V \times t$, choosing by what is given",
                 r"$P = I^2 \times R$ and $E = P \times t$ one after the other, choosing by what is given"),
            ],
        },
        "pd-energy": {
            "replace": [
                ('add up to the pd of the source (N6).', "add up to the pd of the source (see <a href='#aqa-electricity/circuits-nn'>Series and parallel circuits: the rules</a>)."),
                (r"— the same as 10.27's $E = I \times V \times t$ (N10).</p>",
                 r"— which is $E = P \times t$ with $P = I \times V$ (see <a href='#aqa-electricity/power-nn'>Power and energy: the four equations</a>).</p>"),
            ],
        },
        "heating-effect": {
            "replace": [
                ('so the electrons collide more often (T3).', "so the electrons collide more often (see <a href='#aqa-electricity/iv-explain'>Explaining the I–V curves, and the gradient trap</a>)."),
                (r"heats the resistor</b> (10.22). Why (10.24): the free", r"heats the resistor</b>. Why: the free"),
                (r"to the surroundings (10.23). That", r"to the surroundings. That"),
                (r"<b>Reducing the waste</b> (10.25): energy", r"<b>Reducing the waste</b>: energy"),
            ],
        },
        "power-hard": {
            "replace": [
                (r"<p><b>Power ratings and stored energy</b> (10.42): a 3 kW kettle",
                 r"<p><b>Power ratings and stored energy</b>: a 3 kW kettle"),
            ],
        },
        "national-grid": {
            "replace": [
                ("the 2022 scheme's route", "the 2022 Edexcel scheme's route"),
                (r"<p><b>Where</b> (13.9): a", r"<p><b>Where</b>: a"),
                (r"<p><b>Why</b> (13.8), as a chain:", r"<p><b>Why</b>, as a chain:"),
                (r'"it is more efficient" alone is a conclusion, not a reason.</p>',
                 r'"it is more efficient" alone is a conclusion, not a reason. '
                 r"An AQA mark scheme gave three marks for this explanation: a very high potential difference "
                 r"means very low currents; so less thermal energy is transferred to the surroundings; "
                 r"which increases the efficiency of power transmission. Write all three.</p>"),
            ],
        },
        "grid-chain": {
            "replace": [
                (r" The Foundation version says it in words; the Higher Physics version (13.11P) names $P = IV$ and $P = I^2R$ and can put numbers in.",
                 r" Say it in words, or name $P = IV$ and $P = I^2R$ and put numbers in."),
                (r"Add the equations for the Higher Physics version",
                 r"Add the equations $P = IV$ and $P = I^2R$ when the question gives numbers"),
                (r"<tr><td>why use <b>a.c.</b> in the grid?</td><td>transformers only work with a.c. (a changing field is needed to induce a pd) → a.c. lets the pd be stepped up and down</td></tr>",
                 r""),
                (r"<p><b>With the equations</b> (13.11P, Higher Physics): $P = IV$", r"<p><b>With the equations</b>: $P = IV$"),
                (r"used (the transmission-loss section, Higher Physics).</p>", r"used.</p>"),
            ],
            "omit_facts": ["Why must the grid use a.c."],
            "omit": ["ei-t7-q2"],
            "question_tags": {"ei-t7-q3": [], "ei-t7-q4": []},
        },
        "keywords-electricity": {
            "replace": [
                (r"A component whose current is <b>proportional to the pd</b> across it (constant resistance)",
                 r"A component whose current is <b>directly proportional to the pd</b> across it at "
                 r"<b>constant temperature</b> (constant resistance)"),
                (r"The brown wire at <b>230 V</b> (alternating) that carries the current to the appliance; the switch and fuse are in it.",
                 r"The brown wire, at about <b>230 V</b>, that carries the alternating potential difference from the supply; the switch and fuse are in it."),
                (r"<li>Live: at <b>230 V</b>, carries the current <b>to</b> the appliance.</li>",
                 r"<li>Live: at <b>230 V</b>, carries the alternating potential difference <b>from the supply</b>.</li>"),
            ],
        },

        # ---- 4.2.5 Static electricity (Physics only) ------------------
        "charging-friction": {
            "replace": [
                ('The June 2023 report (Q1(a)(ii)):', 'The June 2023 Edexcel report (Q1(a)(ii)):'),
                ('The June 2023 scheme (Q1(b), 2 marks, any two):', 'The June 2023 Edexcel scheme (Q1(b), 2 marks, any two):'),
                (r"<i>and</i> friction as the cause.</p>",
                 r"<i>and</i> friction as the cause. An AQA mark scheme gave three marks for explaining why "
                 r"a cloth became positively charged: electrons are transferred from the cloth to the rod; "
                 r"electrons are negatively charged; so there are more positive charges than negative charges "
                 "on the cloth. \"More protons than electrons\" on its own was ignored, and any mention of "
                 r"positive charge being transferred scored 0 for the whole answer.</p>"),
                (r"The balloon has <b>gained electrons</b>, so it has an excess of negative charge; the jumper has <b>lost</b> the same number and is left <b>positively charged</b>.",
                 r"<b>Electrons are negatively charged</b>, so the balloon, which has <b>gained electrons</b>, "
                 r"has an excess of negative charge; the jumper has <b>lost</b> the same number, so it has "
                 r"more positive charges than negative charges and is left <b>positively charged</b>."),
                (r"<li>The rod has <b>gained electrons</b> (negative); the cloth has <b>lost</b> the same number and is <b>positive</b>.</li>",
                 r"<li><b>Electrons are negatively charged</b>, so the rod, which has <b>gained electrons</b>, "
                 r"is negative; the cloth has <b>lost</b> the same number, so it has <b>more positive charges "
                 r"than negative charges</b> and is <b>positive</b>.</li>"),
            ],
        },
        "static-phenomena": {
            "replace": [
                ('lightning — discharges it (T3).', "lightning — discharges it (see <a href='#aqa-electricity/sparks'>Sparks and shocks: from a build-up of charge to a flow through the air</a>)."),
                (r"Three things the spec names — shocks", r"Three things to explain — shocks"),
            ],
        },
        "electric-fields": {
            "title": "Electric fields: the definition and the diagram",
            "replace": [
                ('and a spark jumps (T7).', "and a spark jumps (see <a href='#aqa-electricity/fields-explain'>Explaining static with the field idea</a>)."),
                ('The June 2024 scheme (Q1(b), 1 mark):', 'The June 2024 Edexcel scheme (Q1(b), 1 mark):'),
                ("(the 2024 scheme's mark for Q1(c)(i))", "(the 2024 Edexcel scheme's mark for Q1(c)(i))"),
                (r"radial around a point charge, parallel and evenly spaced between two plates, arrows from positive to negative.",
                 r"radial around a charged sphere, with arrows away from a positive charge and towards a negative one."),
                (r"Draw the field around a point charge and between parallel plates, with directions",
                 r"Draw the field around an isolated charged sphere, with its direction"),
                (r"<figcaption>The two field patterns the spec asks for.</figcaption>",
                 r"<figcaption>Two field patterns. AQA asks you to draw only the first: the field around an isolated charged sphere.</figcaption>"),
                (r"<p><b>Definition</b> (11.9P): an electric field", r"<p><b>Definition</b>: an electric field"),
                (r"<table class='tbl'><tr><th>Point charge</th><th>Parallel plates</th></tr><tr><td><b>radial</b>: straight lines out from (or in to) the charge, evenly spaced round it; arrows outwards for +, inwards for −; the field gets <b>weaker with distance</b> as the lines spread</td><td><b>uniform</b>: straight, <b>parallel</b>, <b>equally spaced</b> lines from the + plate to the − plate, at right angles to the plates; the <b>same strength</b> everywhere between them (the lines bulge only at the edges)</td></tr></table>",
                 r"<p>The field around a point charge (an isolated charged sphere) is <b>radial</b>: straight lines out from (or in to) the charge, evenly spaced round it; arrows outwards for +, inwards for −; the field gets <b>weaker with distance</b> as the lines spread.</p>"),
                (r"the field is uniform", r"the field is the same everywhere"),
                ("<p>The June 2025 scheme (Q4(a)): straight lines with arrows <b>from the positive plate to the negative plate</b> — 2 marks; correct lines with the arrows the wrong way — 1. The schemes ask for <b>at least three</b> straight lines (2025: two); draw four or five, equally spaced, straight (June 2022 Q1(a): \"do not allow curved lines\"), with an arrowhead on each.</p>",
                 r""),
                (r"<p><b>Why fields explain static</b> (11.10P): a charged", r"<p><b>Why fields explain static</b>: a charged"),
                (r"A student draws field lines between parallel plates that cross each other.",
                 r"A student draws a field diagram in which two field lines cross each other."),
            ],
            "omit": ["se-n7-q3"],
            "omit_facts": ["Field between parallel plates"],
        },
        "keywords-static": {
            "replace": [
                (r"Has <b>gained electrons</b> (more electrons than protons).",
                 r"Has <b>gained electrons</b>, so it has more negative charges than positive charges."),
                (r"Has <b>lost electrons</b> (fewer electrons than protons).",
                 r"Has <b>lost electrons</b>, so it has more positive charges than negative charges."),
                ("<tr><td><b>Bonding (bonding line)</b></td><td>A <b>conductor connecting</b> two objects so that they stay at the <b>same potential</b> and no spark can jump between them.</td><td>\"a safety wire\"</td></tr>",
                 r""),
                ("<tr><td><b>Uniform field</b></td><td>A field with the <b>same strength and direction everywhere</b>: parallel, equally spaced lines (between parallel plates).</td><td>\"a straight field\"</td></tr>",
                 r""),
                (r"Define earthing, discharge, spark and bonding", r"Define earthing, discharge and spark"),
                (r"Define electric field, field line, uniform and radial fields", r"Define electric field, field line and radial field"),
            ],
            "omit": ["se-kw-q6"],
            "omit_facts": ["bonding (bonding line)", "uniform field"],
        },
        "electron-force-chains": {
            "title": "Two chains to write: electrons, and force → acceleration",
            "replace": [
                ('is <b>induced</b>, T2)', "is <b>induced</b>: see <a href='#aqa-electricity/induction-explain'>Induction: why a neutral object is attracted</a>)"),
                ("the first mark is that <b>X is in Y's electric field</b> (2018 2H Q4(c)(i), 2025 Q4(b)(ii)); and the schemes credit", "the first mark in Edexcel's schemes is that <b>X is in Y's electric field</b> (2018 2H Q4(c)(i), 2025 Q4(b)(ii)); and they credit"),
                (r"The moving-apart chain is about a force: 'they repel' on its own is not an explanation — the examiners want the force named, its direction given, and the acceleration that follows.",
                 r"The moving-apart chain is about a force: say the charges are the same, say that like charges repel, then name the force, give its direction and say that the object accelerates."),
                (r"<th>The chain (one mark a link)</th>", r"<th>The chain</th>"),
                (r"→ the rod has <b>gained electrons</b> so it is <b>negative</b> → the cloth has <b>lost</b> them so it is <b>positive</b>, by the same amount",
                 r"→ <b>electrons are negatively charged</b>, so the rod, which has gained them, is <b>negative</b> "
                 r"→ the cloth has <b>lost</b> them, so it has <b>more positive charges than negative charges</b>: "
                 r"it is <b>positive</b>, by the same amount"),
                ("\"They repel\" names the rule but not what happens to the object: a <b>resultant force</b>",
                 "\"They repel\" names the rule. The rest of the chain says what happens to the object: a <b>resultant force</b>"),
                ("So \"they repel, so the ball moves away\" leaves out the force.",
                 "So after \"they repel\", name the force on the ball."),
                (r"add that it moves until the <b>thread's pull balances</b> the repulsion.</p>",
                 r"add that it moves until the <b>thread's pull balances</b> the repulsion. "
                 r"An AQA mark scheme gave marks for saying that both objects have the same charge and that "
                 r"like charges repel, and the wrong sign of charge did not score. So state the sign and the "
                 r"rule first, then finish the chain.</p>"),
                ("; \"it <b>repels</b>\" with no force or direction.</p>", ".</p>"),
                (r"<p><b>3 marks</b> — one mark per row.</p>", r"<p><b>3 marks.</b> The chain, one link per row.</p>"),
                ("Which answer gains all the marks for \"explain why the two charged balls move apart\"?",
                 "Which answer gives the whole chain for \"explain why the two charged balls move apart\"?"),
            ],
            "omit": ["se-t1-q5"],
            "omit_facts": ["Why is 'they repel so it moves away' not enough"],
        },
        "sparks": {
            "replace": [
                (r"pulls electrons off air molecules; the air becomes a conductor for an instant.</p>",
                 r"pulls electrons off air molecules (the air is <b>ionised</b>); the air becomes a conductor for an instant.</p>"),
                (r"The object is left <b>discharged</b>.</p>",
                 r"The object is left <b>discharged</b>. An AQA mark scheme, for a spark between a negatively "
                 r"charged rod and an earthed conductor, gave three marks for: the large potential difference "
                 r"between the two objects; causes electrons to move through the air; from the rod to the "
                 r"conductor. Saying that the earthed conductor is positively charged did not score.</p>"),
                (r"(through the air), discharging the object.</li>",
                 r"(through the air), for example from a negatively charged object to an earthed conductor, discharging the object.</li>"),
            ],
        },
        "field-diagrams": {
            "replace": [
                ('the 2025 scheme (Q4(a)) gave 1 of 2 marks', 'the 2025 Edexcel scheme (Q4(a)) gave 1 of 2 marks'),
                ("<tr><td>parallel plates: lines <b>straight, parallel, equally spaced</b>, at right angles to the plates, from the + plate to the − plate</td><td>the field is <b>uniform</b></td><td>lines fanning out or curving in the middle, unequal gaps (the 2025 guidance: lines \"do not have to touch plates\", and curved ends at the edges are ignored)</td></tr>",
                 r""),
                (r"— next to a point charge, or between the plates rather than at their edges. Two like charges side by side: the lines curve away from each other and there is one point midway between them where the field is zero; a positive and a negative: the lines run from one to the other.</p>",
                 r"— next to the charge.</p>"),
                (r"Draw the field between two oppositely charged parallel plates",
                 r"Show the field getting weaker with distance by letting the lines spread out"),
                (r"A negative charge is placed in a uniform field whose lines point",
                 r"A negative charge is placed in an electric field whose lines point"),
                (r" plates: straight, parallel, equally spaced;", r""),
            ],
            "omit_parts": [1],
            "omit": ["se-t6-q3", "se-t6-q5"],
            "omit_facts": ["What did the 2025 scheme give for plate field lines"],
        },
        "fields-explain": {
            "replace": [
                ('In June 2018 (2H Q4(c)(i)) the mark scheme gave', 'In June 2018 (2H Q4(c)(i)) the Edexcel mark scheme gave'),
                ('<p><b>3 marks</b> — one mark per row.</p>', '<p><b>3 marks.</b> One step per row.</p>'),
                (r"<tr><td>a lightning conductor's point</td><td>the field is <b>strongest at a sharp point</b> (lines bunched), so the air breaks down there first and the strike is led to the conductor rather than the building</td></tr>",
                 r""),
                (", so in a fields question \"repel\" earns nothing extra.</li>", ".</li>"),
                (r"it pulls <b>electrons off air molecules</b>, the air <b>conducts</b>",
                 r"it pulls <b>electrons off air molecules</b> (the air is <b>ionised</b>), the air <b>conducts</b>"),
                (r"it <b>pulls electrons off the air molecules</b>, so the air becomes a <b>conductor</b>.",
                 r"it <b>pulls electrons off the air molecules</b> (the air is <b>ionised</b>), so the air becomes a <b>conductor</b>."),
            ],
            "omit": ["se-t7-q5"],
            "omit_facts": ["Why is the field strongest at a sharp point"],
        },
    },
}
