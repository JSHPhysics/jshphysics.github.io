"""AQA-only sections for aqa-skills. Built into data/aqa-skills.json by build_aqa.py.

A1  aq-equation-sheet       (N)  The AQA equation sheet: choosing the right equation
A2  aq-how-aqa-marks        (T)  How AQA marks, with AQA's command words
A3  aq-required-practicals  (N)  The ten required practicals in one table
A4  aq-ws-marks             (T)  Working-scientifically marks inside topic questions

The evidence for every marking statement is in aqa_evidence/new_skills.md.
Every numeric answer is computed here, never typed.
"""
from revlib import (
    section, explain, worked, practice, numeric, choice, written, marks,
    mark_scheme, fact, ewau, sf, fmt,
)

PAGE = "aqa-skills"

SECTIONS = []
FACTS = []
TYPES = []
REMOVE = []


def big(value):
    """A whole number with thin spaces between the thousands, for TeX."""
    return "{:,}".format(int(value)).replace(",", r"\,")


# =====================================================================
# A1 · The AQA equation sheet
# =====================================================================

# worked example: elastic potential energy, extension given in cm
w_k = 240          # N/m
w_e_cm = 5.0       # cm
w_e = w_e_cm / 100
w_Ee = sf(0.5 * w_k * w_e ** 2, 2)          # 0.30 J

# q5: gravitational potential energy with g printed
q5_m, q5_g, q5_h = 65, 9.8, 12
q5_Ep = sf(q5_m * q5_g * q5_h, 2)           # 7600 J
q5_exact = q5_m * q5_g * q5_h

# q6: spring, extension in cm, wants the energy
q6_k, q6_e_cm = 150, 8.0
q6_e = q6_e_cm / 100
q6_Ee = sf(0.5 * q6_k * q6_e ** 2, 2)       # 0.48 J

SHEET_TABLE = (
    "<table class='tbl'><tr><th>AQA topic</th><th>Equations on the sheet</th></tr>"
    r"<tr><td>4.1 Energy</td><td>$E_k = \tfrac{1}{2} m v^2$ &nbsp; $E_e = \tfrac{1}{2} k e^2$ &nbsp; $E_p = m g h$ &nbsp; $\Delta E = m c \Delta\theta$ &nbsp; $P = \dfrac{E}{t}$ &nbsp; $P = \dfrac{W}{t}$ &nbsp; "
    r"$\text{efficiency} = \dfrac{\text{useful output energy transfer}}{\text{total input energy transfer}}$ &nbsp; $\text{efficiency} = \dfrac{\text{useful power output}}{\text{total power input}}$</td></tr>"
    r"<tr><td>4.2 Electricity</td><td>$Q = I t$ &nbsp; $V = I R$ &nbsp; $P = V I$ &nbsp; $P = I^2 R$ &nbsp; $E = P t$ &nbsp; $E = Q V$</td></tr>"
    r"<tr><td>4.3 Particle model</td><td>$\rho = \dfrac{m}{V}$ &nbsp; $\Delta E = m c \Delta\theta$ &nbsp; $E = m L$ &nbsp; $p V = \text{constant}$ (physics only)</td></tr>"
    r"<tr><td>4.5 Forces</td><td>$W = m g$ &nbsp; $W = F s$ &nbsp; $F = k e$ &nbsp; $E_e = \tfrac{1}{2} k e^2$ &nbsp; $s = v t$ &nbsp; $a = \dfrac{\Delta v}{t}$ &nbsp; $v^2 - u^2 = 2 a s$ &nbsp; $F = m a$ &nbsp; "
    r"$p = m v$ (Higher) &nbsp; $F = \dfrac{m \Delta v}{\Delta t}$ (Higher, physics only) &nbsp; $M = F d$ (physics only) &nbsp; $p = \dfrac{F}{A}$ (physics only) &nbsp; $p = h \rho g$ (Higher, physics only)</td></tr>"
    r"<tr><td>4.6 Waves</td><td>$v = f \lambda$ &nbsp; $T = \dfrac{1}{f}$ &nbsp; $\text{magnification} = \dfrac{\text{image height}}{\text{object height}}$ (physics only)</td></tr>"
    r"<tr><td>4.7 Magnetism</td><td>$F = B I l$ (Higher) &nbsp; $\dfrac{V_p}{V_s} = \dfrac{n_p}{n_s}$ (Higher, physics only) &nbsp; $V_p I_p = V_s I_s$ (Higher, physics only)</td></tr>"
    "</table>"
)

s = section(
    "aq-equation-sheet", "nn", "The equation sheet: choosing the right equation", "MS 3b, 3c · Physics Equations Sheet",
    blurb="The equations are printed on the Physics Equations Sheet you are given in the exam. The sheet only helps if you can find the one equation that fits the question quickly, and know what each of AQA's symbols means.",
    checklist=[
        "Know what is on the equation sheet and roughly where, so you can find an equation in seconds",
        "Choose the equation from the quantities a question gives and the one it asks for",
        "Read AQA's symbols, including the letters that mean two things",
        "Use the value of g printed in the question",
    ],
    parts=[
        explain(
            "The sheet, and how to use it",
            "<p>Calculation questions on an AQA paper say <b>\"Use the Physics Equations Sheet.\"</b> The equation sheet you are given lists the equations in words and in symbols. "
            "The skill being tested is <b>selection</b>: reading the question, listing the quantities it gives and the one it wants, and finding the equation that holds exactly those.</p>"
            "<ol class='list'>"
            r"<li>Write down the symbol for each quantity given, with its value: $m = \ldots$, $h = \ldots$ Write the unknown with a question mark: $E_p = ?$</li>"
            "<li>Scan the sheet for an equation with <b>those symbols and no other unknown</b>.</li>"
            "<li>The value of $g$ is <b>printed in the question</b> (\"gravitational field strength = 9.8 N/kg\"). Use the value you are given.</li>"
            "<li>If no single equation has them all, the question has two steps: find an equation that gives a quantity the second equation needs (see <a href='#aqa-skills/multi-step'>Multi-step calculations</a>).</li>"
            "<li>Copy the equation down as it is printed before you put any numbers in.</li></ol>"
            "<p>Scanning the whole sheet under time pressure is slow, so it pays to know what is on it. Here it is by topic. Atomic structure (4.4) and Space physics (4.8) have no equations on the sheet.</p>"
            + SHEET_TABLE +
            "<p>A few questions give you an equation that is not on the sheet, printed in the question itself. Treat it the same way: list what you have, substitute, rearrange.</p>"
            "<p>A question may also ask you to write down the equation which links three named quantities, for one mark. Find it on the sheet and copy it. An AQA mark scheme gave that mark for the words (wave speed = frequency × wavelength) and allowed the symbols ($v = f \\lambda$).</p>"
            "<p>Look through your own copy of the sheet before the exam. The layout on the real sheet is the one you need to be able to find your way around.</p>",
        ),
        explain(
            "AQA's symbols, and the letters that mean two things",
            "<table class='tbl'><tr><th>Symbol</th><th>Can mean</th><th>How to tell</th></tr>"
            r"<tr><td>$W$</td><td>weight (N) <i>or</i> work done (J)</td><td>$W = m g$ is weight; $W = F s$ and $P = \dfrac{W}{t}$ are work done</td></tr>"
            r"<tr><td>$p$ (small)</td><td>pressure (Pa) <i>or</i> momentum (kg m/s)</td><td>$p = \dfrac{F}{A}$, $p = h \rho g$ and $p V = \text{constant}$ are pressure; $p = m v$ is momentum</td></tr>"
            r"<tr><td>$P$ (capital)</td><td>power (W)</td><td>$P = \dfrac{E}{t}$, $P = V I$, $P = I^2 R$. On AQA's sheet a capital $P$ is always power</td></tr>"
            r"<tr><td>$\rho$ (rho)</td><td>density (kg/m³)</td><td>a Greek letter with a tail that curls; it is a different letter from $p$</td></tr>"
            r"<tr><td>$E$</td><td>energy (J)</td><td>$E_k$ kinetic, $E_p$ gravitational potential, $E_e$ elastic potential; $\Delta E = m c \Delta\theta$ is a change in thermal energy; plain $E$ is energy transferred ($E = P t$, $E = Q V$) or the energy for a change of state ($E = m L$)</td></tr>"
            r"<tr><td>$e$ (small)</td><td>extension (m)</td><td>$F = k e$ and $E_e = \tfrac{1}{2} k e^2$. It is the <b>change</b> in length, never the length itself</td></tr>"
            r"<tr><td>$s$</td><td>distance (m)</td><td>$s = v t$, $W = F s$, $v^2 - u^2 = 2 a s$. Do not confuse it with s, the unit for seconds</td></tr>"
            r"<tr><td>$V$ (capital)</td><td>potential difference (V) <i>or</i> volume (m³)</td><td>with $I$, $R$ or $Q$ it is potential difference; with $m$, $\rho$ or $p$ it is volume</td></tr>"
            r"<tr><td>$v$ (small)</td><td>velocity or speed (m/s) <i>or</i> wave speed (m/s)</td><td>the context tells you; the unit is the same</td></tr>"
            r"<tr><td>$Q$</td><td>charge flow (C)</td><td>$Q = I t$, $E = Q V$. AQA does not use $Q$ for thermal energy</td></tr>"
            r"<tr><td>$M$ and $m$</td><td>moment of a force (N m) and mass (kg)</td><td>capital $M = F d$ is a moment; small $m$ is always mass</td></tr>"
            r"<tr><td>$T$</td><td>period (s)</td><td>$T = \dfrac{1}{f}$. Temperature is $\theta$ in $\Delta E = m c \Delta\theta$</td></tr>"
            r"<tr><td>$n_p$, $n_s$</td><td>number of turns on the primary and secondary coils</td><td>the subscript tells you which coil, as in $V_p$, $I_p$, $V_s$, $I_s$</td></tr></table>"
            "<p>In your working, say what a symbol stands for the first time you use it: \"$W$ = weight = …\". It takes two seconds and stops you putting a weight into the work done equation.</p>",
            tone="warn",
        ),
        worked(
            "Picking the equation",
            "A spring has a spring constant of " + str(w_k) + " N/m. It is stretched so that its extension is " + fmt(w_e_cm) + " cm. Calculate the elastic potential energy stored in the spring. Use the Physics Equations Sheet.",
            [
                r"List what is given: spring constant $k = " + str(w_k) + r"$ N/m, extension $e = " + fmt(w_e_cm) + r"$ cm. Wanted: elastic potential energy, $E_e = ?$",
                r"Scan the sheet for an equation with $k$, $e$ and an energy. $F = k e$ has $k$ and $e$ but gives a force. $E_e = \tfrac{1}{2} k e^2$ is the one.",
                r"Convert first: $e = " + fmt(w_e_cm) + r"$ cm $= " + fmt(w_e) + r"$ m.",
                r"Substitute: $E_e = \tfrac{1}{2} \times " + str(w_k) + r" \times " + fmt(w_e) + r"^2 = " + "{:.2f}".format(w_Ee) + r"$ J.",
                "The method each time: list the symbols given, then find the equation that holds exactly those and the unknown.",
            ],
        ),
        practice("Choosing the equation", [
            choice("aq-sk-eqs-q1", "A question gives a force and the distance moved along the line of action of the force. It asks for the energy transferred. Which equation from the sheet do you need?",
                   [r"$F = m a$", r"$W = F s$", r"$P = \dfrac{W}{t}$", r"$W = m g$"], 1,
                   r"A force, a distance and an energy: work done, $W = F s$. In $W = m g$ the same letter $W$ stands for weight, and that equation has no distance in it."),
            choice("aq-sk-eqs-q2", r"In the equation $E_e = \tfrac{1}{2} k e^2$, what does $e$ stand for?",
                   ["The length of the spring", "The extension of the spring", "The energy stored", "The charge on an electron"], 1,
                   r"$e$ is the extension: the stretched length minus the original length, in metres. $E_e$ is the elastic potential energy and $k$ is the spring constant."),
            choice("aq-sk-eqs-q3", "A question gives the current in a heating element, its resistance and the time it is switched on for. It asks for the energy transferred. Which pair of equations do you need?",
                   [r"$V = I R$ then $E = Q V$", r"$P = I^2 R$ then $E = P t$", r"$Q = I t$ then $V = I R$", r"$P = V I$ then $Q = I t$"], 1,
                   r"Current and resistance give the power through $P = I^2 R$. Power and time give the energy through $E = P t$. ($V = I R$, then $Q = I t$, then $E = Q V$ also works, but it takes three steps.)"),
            choice("aq-sk-eqs-q4", "A question gives an initial velocity, a final velocity and a distance. It asks for the acceleration. Which equation from the sheet do you need?",
                   [r"$a = \dfrac{\Delta v}{t}$", r"$v^2 - u^2 = 2 a s$", r"$F = m a$", r"$s = v t$"], 1,
                   r"No time is given, so you need the equation with $u$, $v$, $a$ and $s$ and no $t$: $v^2 - u^2 = 2 a s$."),
            numeric("aq-sk-eqs-q5",
                    "A climber of mass " + str(q5_m) + " kg climbs " + str(q5_h) + " m up a rock face. gravitational field strength = " + str(q5_g) + " N/kg. Choose the equation from the sheet and calculate the gain in the climber's gravitational potential energy. Give your answer to 2 significant figures.",
                    q5_Ep, "J",
                    r"Mass, gravitational field strength and height are given, and an energy is wanted. Which equation on the sheet has exactly those?",
                    ewau(r"E_p = m g h", str(q5_m) + r" \times " + str(q5_g) + r" \times " + str(q5_h), fmt(sf(q5_exact, 4)) + r" \approx " + str(q5_Ep), "J (2 significant figures)")),
            numeric("aq-sk-eqs-q6",
                    "A spring with a spring constant of " + str(q6_k) + " N/m is stretched. Its extension is " + fmt(q6_e_cm) + " cm. Choose the equation from the sheet and calculate the elastic potential energy stored in the spring.",
                    q6_Ee, "J",
                    r"A spring constant and an extension are given, and an energy is wanted. Which equation on the sheet has exactly those? Change the extension to metres first.",
                    [r"<b>Convert:</b> $e = " + fmt(q6_e_cm) + r"$ cm $= " + fmt(q6_e) + r"$ m"]
                    + ewau(r"E_e = \tfrac{1}{2} k e^2", r"\tfrac{1}{2} \times " + str(q6_k) + r" \times " + fmt(q6_e) + "^2", fmt(q6_Ee), "J")),
            written("aq-sk-eqs-q7", r"A student is asked for the pressure a box exerts on the floor. The question gives the weight of the box and the area of its base. The student writes down $\rho = \dfrac{m}{V}$. Explain the mistake and state the equation the student should use. (2)",
                    marks([r"$\rho$ is density (mass ÷ volume). Pressure has the symbol $p$, which is a different letter.",
                           r"A force (the weight) and an area are given and a pressure is wanted, so the equation is $p = \dfrac{F}{A}$."]), lines=3, tags=["P"]),
        ]),
    ],
)
s["after"] = "standard-form-nn"
SECTIONS.append(s)

FACTS += [
    fact("What does an AQA calculation question tell you to use?", "The Physics Equations Sheet: the equation sheet you are given in the exam", "aq-equation-sheet"),
    fact("How do you choose an equation from the sheet?", "List the symbols for what is given and what is wanted, then find the equation with exactly those", "aq-equation-sheet"),
    fact(r"On AQA's sheet, $W$ can mean…", r"weight ($W = m g$) or work done ($W = F s$)", "aq-equation-sheet"),
    fact(r"On AQA's sheet, small $p$ can mean…", r"pressure ($p = \dfrac{F}{A}$) or momentum ($p = m v$); capital $P$ is power", "aq-equation-sheet"),
    fact(r"AQA's symbols for distance and for extension?", r"$s$ for distance ($W = F s$) and $e$ for extension ($F = k e$)", "aq-equation-sheet"),
    fact(r"AQA's symbols for the three energies in mechanics?", r"$E_k$ kinetic, $E_p$ gravitational potential, $E_e$ elastic potential", "aq-equation-sheet"),
    fact(r"Which value of $g$ do you use on an AQA paper?", "The one printed in the question (usually 9.8 N/kg)", "aq-equation-sheet"),
]


# =====================================================================
# A2 · How AQA marks, with AQA's command words
# =====================================================================

# worked example: power of a heater, two conversions, 2 s.f.
m_E_kJ, m_t_min = 81, 4.4
m_E = m_E_kJ * 1000
m_t = m_t_min * 60                      # 264 s
m_P_exact = m_E / m_t                   # 306.8…
m_P = sf(m_P_exact, 2)                  # 310 W
m_P_wrong = sf(m_E / m_t_min, 2)        # time left in minutes: 18 000

# q1: charge flow, time in minutes, current in mA
c_I_mA, c_t_min = 250, 12
c_I = c_I_mA / 1000
c_t = c_t_min * 60
c_Q = sf(c_I * c_t, 3)                  # 180 C

# q2: a student's unconverted answer, 4-mark question E = P t
k_P_kW, k_t_min = 2.2, 3.0
k_P = k_P_kW * 1000
k_t = k_t_min * 60
k_E = sf(k_P * k_t, 3)                  # 396 000 J
k_E_wrong = sf(k_P * k_t_min, 3)        # 6600 J (minutes not converted)

# q6: frequency in standard form
f_v = 3.0e8
f_lam_cm = 12
f_lam = f_lam_cm / 100
f_f = sf(f_v / f_lam, 2)                # 2.5e9 Hz
f_mant = f_f / 1e9

COMMAND_TABLE = (
    "<table class='tbl'><tr><th>Command word</th><th>It wants</th><th>Example</th></tr>"
    "<tr><td><b>Give</b> / <b>Name</b> / <b>Write down</b> / <b>What…</b> / <b>Which…</b></td><td>A short answer with no reasoning. \"Give <b>one</b> reason\" wants one.</td><td>\"Give the unit.\" <i>J/kg</i></td></tr>"
    "<tr><td><b>Describe</b></td><td>What happens, or what you would do, in order. No reasons are needed. \"Describe a method\" is a set of steps someone else could follow.</td><td>\"Describe how the speed changes.\" <i>It increases for 4 s and is then constant at 12 m/s.</i></td></tr>"
    "<tr><td><b>Explain</b></td><td>Why, with the reason linked to the result: <i>because</i>, <i>so</i>. The marks are for the links, so a 2-mark answer is a fact and its consequence.</td><td>\"Explain why the gas pressure rises.\" <i>The particles move faster, so they hit the walls more often and with more force.</i></td></tr>"
    "<tr><td><b>Calculate</b></td><td>A number from an equation, with the working shown.</td><td>\"Calculate the charge flow.\" <i>equation, substitution, answer</i></td></tr>"
    "<tr><td><b>Determine</b></td><td>A number that you must get some of the data for yourself, usually from a graph or a table.</td><td>\"Determine the spring constant. Use the graph.\" <i>read a point off the line, then calculate</i></td></tr>"
    "<tr><td><b>Estimate</b></td><td>An approximate value: from an area under a curve, by extending a line on a graph, or from the spread of repeated readings. The question usually adds \"Show how you determine your estimate\", and the working is marked.</td><td>\"Estimate the uncertainty.\" <i>half the range</i></td></tr>"
    "<tr><td><b>Compare</b></td><td>How two or more things are similar and how they differ. Every point must mention both. With data, say <b>how much</b> bigger or smaller.</td><td>\"Compare the two atoms.\" <i>Both have 6 protons; carbon-14 has 2 more neutrons than carbon-12.</i></td></tr>"
    "<tr><td><b>Suggest</b></td><td>Apply what you know to a situation you have not met. A sensible, practical idea scores, even if it is not one you were taught.</td><td>\"Suggest one way to reduce the risk.\" <i>Do the experiment standing up.</i></td></tr>"
    "<tr><td><b>Use</b> (the graph, the data, Figure 2, the equations sheet)</td><td>The answer must come from that source. Values read from it should appear in your working.</td><td>\"Use data from the table in your answer.\"</td></tr>"
    "<tr><td><b>Complete</b> / <b>Draw</b> / <b>Sketch</b></td><td>Complete: fill in what is missing in a diagram, table or sentence. Draw: an accurate diagram or line. Sketch: the right shape with the key features.</td><td>\"Complete the ray diagram.\"</td></tr>"
    "<tr><td><b>Show…</b></td><td>\"Show how you worked out your answer\" and \"Show on the graph how you obtained your answer\" mean the working or the lines on the graph carry marks of their own.</td><td>\"Show how you determine your estimate.\"</td></tr></table>"
)

s = section(
    "aq-how-aqa-marks", "tricky", "How AQA marks: calculations, command words and levels", "WS 3.3, WS 4.1, MS 3c",
    blurb="A calculation is marked one step at a time, so a slip costs one mark and the rest can still score. Written answers are marked on particular points, or by levels in the 4-mark and 6-mark questions. Knowing which is which tells you what to write down.",
    checklist=[
        "Set out a calculation so that the conversion, substitution, rearrangement and answer each show",
        "Give the unit, the significant figures or standard form when the question asks for them",
        "Answer Give, Describe, Explain, Determine, Estimate, Compare and Suggest questions in the way each one needs",
        "Write a 4-mark or 6-mark answer that is detailed, linked and in a logical order",
        "Replace vague answers such as human error with what went wrong",
    ],
    parts=[
        explain(
            "A calculation, mark by mark",
            "<p>AQA's mark schemes give a calculation one mark for each step you would write down:</p>"
            "<table class='tbl'><tr><th>Step</th><th>What earns the mark</th><th>If you slip</th></tr>"
            "<tr><td><b>Conversion</b></td><td>changing a value to the unit the equation needs: minutes to seconds, kJ to J, cm to m, mA to A</td><td>You lose <b>this mark only</b>. An AQA mark scheme for a question with a time in hours allowed the substitution, rearrangement and answer marks for working that used a time that had not been converted.</td></tr>"
            "<tr><td><b>Substitution</b></td><td>the numbers put into the equation from the sheet</td><td>A wrong value carried forward from an earlier step can still be substituted correctly and score.</td></tr>"
            "<tr><td><b>Rearrangement</b></td><td>the equation rearranged for the unknown, when the unknown is not the subject already</td><td>You can substitute first and rearrange the numbers, or rearrange the symbols first.</td></tr>"
            "<tr><td><b>Answer</b></td><td>the value worked out correctly</td><td>An answer worked out correctly from your own earlier slip is allowed.</td></tr>"
            "<tr><td><b>Unit, significant figures or standard form</b></td><td>a separate mark, <b>only when the question asks</b>: \"Give the unit\", \"Give your answer to 2 significant figures\", \"Give your answer in standard form\"</td><td>These marks can be earned with a wrong number. AQA mark schemes allowed \"a calculated value correctly rounded to 2 sig figs\", a unit \"consistent with their numerical answer\" (2300 kJ/kg in place of 2 300 000 J/kg), and standard form for an incorrectly calculated value.</td></tr></table>"
            "<p>The schemes also say that the correct final answer scores all the marks. The working is there for the day you press the wrong key: each line you wrote down can still score, and a wrong number on its own cannot.</p>"
            "<p>In a two-step calculation the value from the first step feeds the second. If the first value is wrong, the scheme allows a correct substitution of \"their calculated value\" in the second step. So finish the question even when you doubt your first answer.</p>"
            "<p>When the answer line asks for a number of significant figures, write the unrounded value first and then the rounded one. They are two separate marks.</p>",
        ),
        explain(
            "Short written answers: what counts and what does not",
            "<p>A written answer is marked against a list of points. AQA's mark schemes sort what students write in four ways, and it helps to know them.</p>"
            "<table class='tbl'><tr><th>The answer is…</th><th>What that means</th><th>Examples from AQA mark schemes</th></tr>"
            "<tr><td><b>Allowed</b></td><td>different words from the expected answer, but the same physics: it scores</td><td>\"Parallax error\" was allowed for \"random error\" when a student's eye was not level with a scale.</td></tr>"
            "<tr><td><b>Insufficient</b></td><td>true, but too vague to earn the mark</td><td>\"Human error\", \"wastes less energy\", \"measuring the angle incorrectly\" and \"reduces impact\" were each marked as insufficient. Say what went wrong, where the energy goes, or which quantity is reduced.</td></tr>"
            "<tr><td><b>Ignored</b></td><td>earns nothing and costs nothing; the rest of the answer is still marked</td><td>\"Fair test\" was ignored where the mark was for saying that two variables had been changed at once. \"Wear safety goggles\" was ignored as a way to reduce the risk from a cube of hot water.</td></tr>"
            "<tr><td><b>Not accepted</b></td><td>wrong physics: it loses the mark, even beside a correct point</td><td>\"Inversely proportional\" was not accepted as a description of a curve on which one quantity fell as the other rose, quickly at first and then more gradually. \"Use cold water\" was not accepted as a safety improvement, because the experiment needs the water hot.</td></tr></table>"
            "<p><b>Marks that depend on each other.</b> In a question that asks which of several metals conducts best and for a reason, the reason mark depends on choosing the right metal. In a method question, the mark for \"divide the distance by the time\" depended on having said how the distance and the time were measured. Make the choice or the measurement clear before you give the reason or the calculation.</p>"
            "<p><b>Lists.</b> If the question asks for <b>two</b> reasons, give two. Extra answers do not earn extra marks, and a wrong extra answer puts a right one at risk.</p>",
            tone="warn",
        ),
        explain(
            "AQA's command words",
            COMMAND_TABLE +
            "<p>Explain and Calculate are the two command words AQA's Higher papers use most, followed by Give, Describe, Determine and Suggest. Underline the command word before you read the rest of the question.</p>"
            "<p><b>Describe is not Explain.</b> \"Describe how the temperature changes\" is answered from the graph: it falls quickly at first, then more slowly. Reasons earn nothing there. \"Explain why\" answered with a description earns nothing without the <i>because</i>.</p>",
        ),
        explain(
            "Levels: the 4-mark and 6-mark answers",
            "<p>Six-mark written answers, and some four-mark ones, are marked by <b>levels</b>. The examiner reads the whole answer, decides which level describes it, then picks a mark inside that level. In a levels answer there is no mark for each separate fact. Other four-mark answers are marked one mark for each point, so you cannot tell which kind you have: write every four-mark answer as a linked account that also contains four clear points.</p>"
            "<table class='tbl'><tr><th>Question</th><th>Levels</th><th>What the top level needs, in the words of AQA's mark schemes</th></tr>"
            "<tr><td>6 marks: explain</td><td>Level 3 (5–6), Level 2 (3–4), Level 1 (1–2)</td><td>\"A detailed explanation … with a logical sequence\". Level 1 was \"some relevant points but fragmented with no logical structure\".</td></tr>"
            "<tr><td>6 marks: describe a method or plan</td><td>Level 3 (5–6), Level 2 (3–4), Level 1 (1–2)</td><td>The plan \"would lead to the production of a valid outcome. All key steps are identified and logically sequenced.\" At Level 2 most steps are there, but the method \"is not fully logically sequenced\".</td></tr>"
            "<tr><td>4 marks, when marked by levels: explain</td><td>Level 2 (3–4), Level 1 (1–2)</td><td>Relevant points \"identified, given in detail and logically linked to form a clear account\". At Level 1 \"there are attempts at logically linking. The resulting account is not fully clear.\"</td></tr>"
            "<tr><td>4 marks, when marked by levels: describe</td><td>Level 2 (3–4), Level 1 (1–2)</td><td>Facts, events or processes \"identified and given in detail to form an accurate account\". At Level 1 they are \"simply stated but their relevance is not clear\".</td></tr>"
            "<tr><td>4 marks, when marked by levels: compare</td><td>Level 2 (3–4), Level 1 (1–2)</td><td>\"The way(s) in which they are similar / different is made clear and (where appropriate) the magnitude of the similarity / difference is noted.\"</td></tr></table>"
            "<p>What this means for your answer:</p>"
            "<ul><li><b>Order matters.</b> Write the steps or the links in the order they happen. A method must be one that would work if someone followed it.</li>"
            "<li><b>Link the points.</b> \"The current increases, <b>so</b> the force on the coil increases, <b>so</b> the cone moves further\" is a linked account. Three separate facts are Level 1.</li>"
            "<li><b>Use the numbers</b> in a compare question: \"twice as far\", \"30 m more\".</li>"
            "<li><b>Cover everything the question names.</b> If it asks about two things, an answer about one of them cannot reach the top level.</li></ul>"
            "<p>For the method questions, the seven steps in <a href='#aqa-skills/planning-practical'>Planning a practical: the 6-mark method question</a> give you the order.</p>",
        ),
        worked(
            "A calculation with two conversions",
            "A heater transfers " + str(m_E_kJ) + " kJ of energy in " + fmt(m_t_min) + " minutes. Calculate the power of the heater. Use the Physics Equations Sheet. Give your answer to 2 significant figures. (5 marks)",
            [
                r"<b>Conversion (1):</b> $E = " + str(m_E_kJ) + r"$ kJ $= " + big(m_E) + r"$ J",
                r"<b>Conversion (1):</b> $t = " + fmt(m_t_min) + r" \times 60 = " + fmt(m_t) + r"$ s",
                r"<b>Substitution (1):</b> $P = \dfrac{E}{t} = \dfrac{" + big(m_E) + "}{" + fmt(m_t) + "}$",
                r"<b>Answer (1):</b> $P = " + "{:.1f}".format(m_P_exact) + r"$ W",
                r"<b>Significant figures (1):</b> $P = " + str(m_P) + r"$ W",
                r"A student who leaves the time in minutes gets $\dfrac{" + big(m_E) + "}{" + fmt(m_t_min) + "} = " + big(m_P_wrong) + r"$ W to 2 significant figures. That is one conversion mark lost. The substitution, the calculation and the rounding can all still score, because each was done correctly with the student's own value.",
            ],
        ),
        practice("How the marks are earned", [
            numeric("aq-sk-mk-q1",
                    "The current in a lamp is " + str(c_I_mA) + " mA. The lamp is switched on for " + str(c_t_min) + " minutes. Calculate the charge flow through the lamp. Use the Physics Equations Sheet.",
                    c_Q, "C",
                    r"Two conversions before you substitute into $Q = I t$: mA to A, and minutes to seconds.",
                    [r"<b>Convert:</b> $I = " + str(c_I_mA) + r"$ mA $= " + fmt(c_I) + r"$ A",
                     r"<b>Convert:</b> $t = " + str(c_t_min) + r" \times 60 = " + fmt(c_t) + r"$ s"]
                    + ewau(r"Q = I t", fmt(c_I) + r" \times " + fmt(c_t), fmt(c_Q), "C")),
            choice("aq-sk-mk-q2",
                   "A kettle has a power of " + fmt(k_P_kW) + " kW. It is switched on for " + fmt(k_t_min) + " minutes. A 4-mark question asks for the energy transferred: one mark for each of the two conversions, one for the substitution and one for the answer. "
                   r"A student writes: $P = " + big(k_P) + r"$ W, then $E = " + big(k_P) + r" \times " + fmt(k_t_min) + " = " + big(k_E_wrong) + r"$ J. How many marks does the answer score?",
                   ["4", "3", "1", "0"], 1,
                   r"The power was converted to watts (1). The time was left in minutes, so that conversion mark is lost. The substitution into $E = P t$ (1) and the calculation (1) were both done correctly with the student's own values. The correct answer is $" + big(k_P) + r" \times " + fmt(k_t) + " = " + big(k_E) + r"$ J."),
            choice("aq-sk-mk-q3",
                   "A graph shows the temperature of a cup of tea falling as it cools. The question says: \"Describe how the temperature of the tea changes.\" Which answer fits the command word?",
                   ["Energy is transferred from the tea to the cooler air", "The temperature falls quickly at first and then more slowly", "The particles in the tea lose kinetic energy", "The tea is hotter than the room"], 1,
                   "Describe wants what happens, read from the graph. The energy transfer and the particles are reasons, which belong in an Explain answer."),
            choice("aq-sk-mk-q4",
                   "A student measures the time for ten swings of a pendulum three times. Why does repeating the measurement and calculating a mean improve the result?",
                   ["It reduces the effect of random errors", "It removes human error", "It makes it a fair test", "It makes each measurement more accurate"], 0,
                   "Random errors scatter the readings above and below the true value, so they partly cancel in a mean. An AQA mark scheme gave the mark for \"to reduce the effect of random errors\", allowed \"gives a more accurate mean\" and ignored \"measurements are more accurate\": each single reading is no better than before. \"Human error\" is too vague to score."),
            written("aq-sk-mk-q5",
                    "The table shows the braking distance of a car on a dry road and on a wet road.<table class='tbl'><tr><th>Speed in m/s</th><th>Dry road: braking distance in m</th><th>Wet road: braking distance in m</th></tr>"
                    "<tr><td>10</td><td>7</td><td>10</td></tr><tr><td>20</td><td>28</td><td>40</td></tr><tr><td>30</td><td>63</td><td>90</td></tr></table>"
                    "Compare how speed affects the braking distance on the two roads. (4)",
                    "<p>Marked by levels. A Level 2 answer (3–4 marks) says clearly how the two roads are similar and how they differ, and uses the numbers to say by how much.</p>"
                    + marks([
                        "<b>Similar:</b> on both roads the braking distance increases as the speed increases.",
                        "<b>Similar, with the size:</b> on both roads doubling the speed from 10 m/s to 20 m/s makes the braking distance four times as big (7 m to 28 m; 10 m to 40 m). The braking distance is not directly proportional to the speed on either road.",
                        "<b>Different:</b> at every speed the braking distance is greater on the wet road.",
                        "<b>Different, with the size:</b> the gap grows with speed: 3 m more at 10 m/s, 12 m more at 20 m/s and 27 m more at 30 m/s.",
                    ])
                    + "<p>An answer that only lists features (\"it goes up on both\", \"wet is longer\") with no sizes is Level 1 (1–2 marks).</p>",
                    lines=6, hint="Every point should mention both roads. Use the numbers to say by how much."),
            numeric("aq-sk-mk-q6",
                    "A microwave has a wavelength of " + str(f_lam_cm) + r" cm. The speed of microwaves is $3.0 \times 10^8$ m/s. Calculate the frequency of the microwave. Use the Physics Equations Sheet. Give your answer in standard form.",
                    f_f, "Hz",
                    r"Convert the wavelength to metres, then rearrange $v = f \lambda$ for $f$.",
                    [r"<b>Convert:</b> $\lambda = " + str(f_lam_cm) + r"$ cm $= " + fmt(f_lam) + r"$ m",
                     r"<b>Equation:</b> $v = f \lambda$",
                     r"<b>Substitute:</b> $3.0 \times 10^8 = f \times " + fmt(f_lam) + "$",
                     r"<b>Rearrange:</b> $f = \dfrac{3.0 \times 10^8}{" + fmt(f_lam) + "}$",
                     r"<b>Answer:</b> $f = " + big(f_f) + r"$ Hz",
                     r"<b>Standard form:</b> $f = " + fmt(f_mant) + r" \times 10^9$ Hz. This last line is a mark of its own."]),
            written("aq-sk-mk-q7",
                    "A student measures the angle of reflection of a ray of light from a mirror five times and gets five different values. The student writes: \"The results are different because of human error.\" Explain why this answer is too vague, and give a better one. (2)",
                    marks(["\"Human error\" does not say what went wrong, so it cannot earn a mark.",
                           "Name a practical cause that would give a spread of values: misjudging the centre of the ray when marking it, or not putting the mirror or the ray box back in the same position each time."]), lines=3),
        ]),
    ],
)
s["after"] = "reading-questions"
SECTIONS.append(s)

FACTS += [
    fact("The marks in an AQA calculation, in order?", "Conversion, substitution, rearrangement, answer; the unit, significant figures or standard form is a separate mark when the question asks for it", "aq-how-aqa-marks"),
    fact("You forget to convert minutes to seconds but do everything else correctly. What do you lose?", "One mark: the conversion. The other steps can still score with your own value", "aq-how-aqa-marks"),
    fact("\"Describe\" wants…", "what happens, or what you would do, in order; no reasons", "aq-how-aqa-marks"),
    fact("\"Explain\" wants…", "the reason linked to the result: because, so", "aq-how-aqa-marks"),
    fact("\"Determine\" wants…", "a number for which you get some of the data yourself, usually from a graph", "aq-how-aqa-marks"),
    fact("\"Compare\" wants…", "similarities and differences, both things mentioned each time, with the size of the difference where there is data", "aq-how-aqa-marks"),
    fact("How are 6-mark and 4-mark answers marked?", "6-mark answers by three levels (5–6, 3–4, 1–2). Some 4-mark answers by two levels (3–4, 1–2), others one mark for each point. In a levels answer, detail, links and logical order decide the level", "aq-how-aqa-marks"),
    fact("Why does \"human error\" not score?", "It is too vague: say what went wrong, such as the eye not being level with the scale", "aq-how-aqa-marks"),
]


# =====================================================================
# A3 · The ten required practicals
# =====================================================================

# q4: density of an irregular solid by displacement
d_mass = 54.6           # g
d_v1, d_v2 = 50, 71     # cm3
d_vol = d_v2 - d_v1     # 21 cm3
d_rho = sf(d_mass / d_vol, 2)     # 2.6 g/cm3
assert abs(d_mass / d_vol - d_rho) < 1e-9   # exact, so the walkthrough shows no rounding step

RP_TABLE = (
    "<table class='tbl'><tr><th>RP</th><th>What you find out</th><th>What you measure</th><th>What you do with it</th><th>Where it is</th></tr>"
    r"<tr><td><b>1</b></td><td>The specific heat capacity of a material</td><td>mass of the block or liquid; temperature rise; energy supplied (joulemeter, or power × time)</td><td>$c = \dfrac{\Delta E}{m \Delta\theta}$</td>"
    "<td><a href='#aqa-particle-model/water-practical'>The specific heat capacity required practical</a> (Particle model page)</td></tr>"
    "<tr><td><b>2</b><br>physics only</td><td>How well different materials insulate, and how the thickness of a material changes that</td><td>temperature of hot water against time, with each material or number of layers around the container</td><td>compare the temperature drop in a fixed time; plot cooling curves</td>"
    "<td><a href='#aqa-energy/aq-energy-insulation-practical'>Required practical 2: testing thermal insulators</a>, with <a href='#aqa-energy/thermal-insulation'>Reducing unwanted energy transfer: thermal insulation</a> (Energy page)</td></tr>"
    r"<tr><td><b>3</b></td><td>How the resistance of a wire depends on its length (at constant temperature); the resistance of resistors in series and in parallel</td><td>potential difference and current for each length or combination</td><td>$R = \dfrac{V}{I}$; plot resistance against length</td>"
    "<td><a href='#aqa-electricity/aq-el-rp3'>Required practical 3: what changes the resistance of a circuit</a> (Electricity page)</td></tr>"
    "<tr><td><b>4</b></td><td>The I–V characteristics of a resistor at constant temperature, a filament lamp and a diode</td><td>current through the component for a range of potential differences, in both directions</td><td>plot current against potential difference</td>"
    "<td><a href='#aqa-electricity/iv-practical'>Required practical: I–V characteristics</a>; the diode is in <a href='#aqa-electricity/aq-el-fuse-led-diode'>The fuse, diode and LED symbols, and the diode in required practical 4</a> (Electricity page)</td></tr>"
    r"<tr><td><b>5</b></td><td>The density of a regular solid, an irregular solid and a liquid</td><td>mass on a balance; volume from the dimensions, by displacement, or with a measuring cylinder</td><td>$\rho = \dfrac{m}{V}$</td>"
    "<td><a href='#aqa-particle-model/density-practical'>The density required practical</a> and <a href='#aqa-particle-model/aq-density-measurements'>Required practical 5: how good are the measurements?</a> (Particle model page)</td></tr>"
    r"<tr><td><b>6</b></td><td>How the extension of a spring depends on the force on it</td><td>length of the spring for each weight added; extension = length − original length</td><td>plot force against extension; $k = \dfrac{F}{e}$ from the straight part</td>"
    "<td><a href='#aqa-forces/spring-practical'>The spring required practical</a> (Forces page)</td></tr>"
    r"<tr><td><b>7</b></td><td>How acceleration depends on the force (constant mass), and on the mass (constant force)</td><td>acceleration of a trolley, from light gates or from distance and time</td><td>plot acceleration against force, and against $\dfrac{1}{\text{mass}}$</td>"
    "<td><a href='#aqa-forces/trolley-practical'>Required practical: force, mass and acceleration</a> and <a href='#aqa-forces/aq-forces-rp7-stopwatch'>Required practical 7 with a stopwatch and a ruler</a> (Forces page)</td></tr>"
    r"<tr><td><b>8</b></td><td>The frequency, wavelength and speed of waves in a ripple tank and of waves in a solid</td><td>ripple tank: length of several waves, number of waves passing in a timed interval; string or rod: frequency and wavelength</td><td>$v = f \lambda$</td>"
    "<td><a href='#aqa-waves/waves-practical'>Required practical: speed, frequency and wavelength in a fluid and a solid</a> (Waves page)</td></tr>"
    "<tr><td><b>9</b><br>physics only</td><td>How different surfaces reflect light and how different substances refract it</td><td>angles of incidence, reflection and refraction with a ray box and a protractor</td><td>compare the angles for each surface or substance</td>"
    "<td><a href='#aqa-waves/ray-practical'>Ray diagrams that score, and the refraction practical</a> and <a href='#aqa-waves/aq-rp9-errors'>Required practical 9: the questions about errors</a> (Waves page)</td></tr>"
    "<tr><td><b>10</b></td><td>How the infrared radiation a surface absorbs or emits depends on the kind of surface</td><td>reading of an infrared detector at the same distance from each face of a cube of hot water</td><td>compare the readings for matt black, shiny black, white and silver surfaces</td>"
    "<td><a href='#aqa-waves/radiation-practical'>Required practical: how a surface affects radiation</a> and <a href='#aqa-waves/aq-rp10-quality'>Required practical 10: risk, precision and resolution</a> (Waves page)</td></tr>"
    "</table>"
)

s = section(
    "aq-required-practicals", "nn", "The ten required practicals: what each one is and where to find it", "8.2 · RP 1 to 10",
    blurb="AQA names ten practicals that every Physics student carries out, and the papers set questions on them. This is the list, with the section that covers each one.",
    checklist=[
        "Name the ten required practicals and say what each one finds out",
        "State what is measured in each practical and which equation or graph uses the measurements",
        "Find the section that covers each practical",
    ],
    parts=[
        explain(
            "The ten, in one table",
            "<p>Practicals 2 and 9 are for Physics only. The other eight are also in Combined Science: Trilogy.</p>"
            + RP_TABLE +
            "<p>AQA's specification says that questions on practical work are worth at least 15% of the marks. A question can be set on one of these ten or on an experiment you have not seen, which uses the same skills.</p>",
        ),
        explain(
            "What the questions ask, whichever practical it is",
            "<ul><li><b>The variables.</b> The independent variable is the one you change, the dependent variable is the one you measure, and the control variables are kept the same. The definitions are in <a href='#aqa-skills/keywords-ws'>Key words: the definitions that score</a>.</li>"
            "<li><b>The method.</b> \"Describe a method\" for 6 marks is marked by levels on whether the plan would work and is in a logical order: <a href='#aqa-skills/planning-practical'>Planning a practical: the 6-mark method question</a>.</li>"
            "<li><b>The measurements.</b> Resolution, zero error, random error, repeats and uncertainty: <a href='#aqa-skills/aq-ws-marks'>Working scientifically inside topic questions</a>.</li>"
            "<li><b>The improvement.</b> What to change and why: <a href='#aqa-skills/evaluating-methods'>Evaluating a method: accuracy, precision and errors</a>.</li>"
            "<li><b>The results.</b> Plotting, the line of best fit, the gradient and what the shape shows: <a href='#aqa-skills/graph-skills'>Graph skills: plotting, best fit, gradient</a>.</li></ul>",
        ),
        practice("Which practical, which measurements", [
            choice("aq-sk-rp-q1", "In the required practical on force and acceleration, the force on a trolley is changed and the acceleration is measured. Which quantity must be kept the same?",
                   ["The total mass being accelerated", "The acceleration", "The force on the trolley", "The time taken"], 0,
                   "The force is the independent variable and the acceleration is the dependent variable. The mass being accelerated is the control variable. That is why masses are moved from the trolley to the hanger, so the total stays the same."),
            choice("aq-sk-rp-q2", "Which two measurements are needed to find the density of a small stone with an irregular shape?",
                   ["Its mass, and the volume of water it displaces", "Its mass, and its length, width and height", "Its weight, and its surface area", "Its volume, and the temperature of the water"], 0,
                   r"Density is mass ÷ volume. An irregular solid has no simple dimensions to measure, so its volume is found by displacement: the rise in the water level in a measuring cylinder, or the water it pushes out of a displacement can."),
            choice("aq-sk-rp-q3", "In the required practical on infrared radiation, a detector is pointed at each face of a cube filled with hot water. Which variable must be controlled?",
                   ["The distance between each face of the cube and the detector", "The colour of each face", "The reading on the detector", "The texture of each face"], 0,
                   "The kind of surface (its colour and texture) is the independent variable and the detector reading is the dependent variable. An AQA mark scheme gave the control-variable mark for the distance between each side of the cube and the infrared detector."),
            numeric("aq-sk-rp-q4",
                    "A stone has a mass of " + fmt(d_mass) + " g. It is lowered into a measuring cylinder of water. The water level rises from " + str(d_v1) + " cm³ to " + str(d_v2) + " cm³. Calculate the density of the stone. Give your answer to 2 significant figures.",
                    d_rho, "g/cm³",
                    "The volume of the stone is the rise in the water level.",
                    [r"<b>Volume:</b> $V = " + str(d_v2) + " - " + str(d_v1) + " = " + str(d_vol) + r"$ cm³"]
                    + ewau(r"\rho = \dfrac{m}{V}", r"\dfrac{" + fmt(d_mass) + "}{" + str(d_vol) + "}", fmt(d_rho), "g/cm³ (2 significant figures)")),
            choice("aq-sk-rp-q5", "A student finds the resistance of five different lengths of the same wire. Which two instruments does the student need, apart from a ruler?",
                   ["An ammeter and a voltmeter", "A joulemeter and a thermometer", "A balance and a stopwatch", "A newtonmeter and a micrometer"], 0,
                   r"The resistance of each length comes from $R = \dfrac{V}{I}$: the voltmeter measures the potential difference across the wire and the ammeter measures the current in it."),
            written("aq-sk-rp-q6", "A student wraps a beaker of hot water in one layer of newspaper and measures how far its temperature falls in ten minutes. The student repeats this with two, three and four layers. Name the independent variable, the dependent variable and two control variables. (4)",
                    mark_scheme([
                        ("Independent", "the <b>number of layers</b> of newspaper"),
                        ("Dependent", "the <b>temperature drop</b> in ten minutes (or the final temperature)"),
                        ("Control", "the <b>starting temperature</b> of the water"),
                        ("Control", "the <b>volume (or mass) of water</b>; the same beaker and the same time are also control variables"),
                    ]), lines=4, tags=["P"]),
        ]),
    ],
)
s["after"] = "keywords-ws"
SECTIONS.append(s)

FACTS += [
    fact("How many required practicals are there in AQA Physics, and which are Physics only?", "Ten; practicals 2 (thermal insulation) and 9 (reflection and refraction of light) are Physics only", "aq-required-practicals"),
    fact("Required practical 1 finds…", r"the specific heat capacity of a material, from $c = \dfrac{\Delta E}{m \Delta\theta}$", "aq-required-practicals"),
    fact("Required practical 3 investigates…", "how the resistance of a wire depends on its length, and resistors in series and in parallel", "aq-required-practicals"),
    fact("Required practical 4 investigates…", "the I–V characteristics of a resistor, a filament lamp and a diode", "aq-required-practicals"),
    fact("Required practical 5 finds…", "the density of a regular solid, an irregular solid and a liquid", "aq-required-practicals"),
    fact("Required practicals 6 and 7 investigate…", "6: force and extension for a spring. 7: how force and mass affect acceleration", "aq-required-practicals"),
    fact("Required practical 8 measures…", "the frequency, wavelength and speed of waves in a ripple tank and in a solid", "aq-required-practicals"),
    fact("Required practical 10 investigates…", "how the infrared radiation absorbed or emitted depends on the kind of surface", "aq-required-practicals"),
]


# =====================================================================
# A4 · Working-scientifically marks inside topic questions
# =====================================================================

# worked example: uncertainty from four readings
u_vals = [24.6, 25.1, 24.3, 25.2]            # cm
u_range = round(max(u_vals) - min(u_vals), 2)   # 0.9
u_unc = sf(u_range / 2, 2)                      # 0.45
u_unc_1dp = 0.5                                 # 0.45 rounded half up to match the 1 d.p. of the mean
assert u_unc == 0.45
u_mean = sf(sum(u_vals) / len(u_vals), 3)       # 24.8

# q1: uncertainty from three times
t_vals = [2.84, 2.90, 2.78]                  # s
t_range = round(max(t_vals) - min(t_vals), 2)   # 0.12
t_unc = sf(t_range / 2, 2)                      # 0.06
t_mean = sf(sum(t_vals) / len(t_vals), 3)       # 2.84

# q2: uncertainty from four angles
a_vals = [33, 36, 31, 34]                    # degrees
a_range = max(a_vals) - min(a_vals)             # 5
a_unc = a_range / 2                             # 2.5

# q5: zero error corrected
z_zero = 0.03          # g
z_read = 12.48         # g
z_true = round(z_read - z_zero, 2)              # 12.45

s = section(
    "aq-ws-marks", "tricky", "Working scientifically inside topic questions", "WS 1.1, 1.2, 1.6, 3.4, 3.7",
    blurb="AQA sets one-mark and two-mark questions about how science works in the middle of questions on space, waves, density or forces: why a theory changed, why peer review matters, what kind of error was made, what the uncertainty is. Each has a particular answer.",
    checklist=[
        "Explain why scientists replace a model or theory, with an example",
        "Give a reason why peer review is important",
        "Say why data supports a prediction",
        "Identify a random error, a zero error and the effect of resolution, and say what to do about each",
        "Calculate an uncertainty as half the range of repeated readings",
        "Say what repeated readings show about precision",
    ],
    parts=[
        explain(
            "Models, predictions and peer review",
            "<p><b>A scientific model</b> is an idea used to explain observations and data. Two models can both be in use, because one model may not explain every observation: light is described as a wave in some situations and as a stream of particles in others.</p>"
            "<p><b>Why a model or theory is replaced.</b> An AQA mark scheme gave four marks for this chain, with an example:</p>"
            "<ol><li>There is <b>new evidence</b> (new observations or data from experiments).</li>"
            "<li>The new evidence <b>cannot be explained by the existing model</b>, or predictions made with the old model turn out to be wrong.</li>"
            "<li>The <b>new model explains the new evidence</b>, or its predictions turn out to be correct.</li>"
            "<li><b>An example:</b> the nuclear model of the atom replacing the plum pudding model (alpha particles bouncing back from gold foil could not be explained by the plum pudding model); the Big Bang theory replacing other theories of how the universe began.</li></ol>"
            "<p>The one-mark version, \"Give the reason why scientists sometimes have to change a theory\", is the first two steps in one sentence: <i>there are new observations or evidence that do not fit the current theory</i>.</p>"
            "<p><b>Why data supports a prediction.</b> When measured values are <b>very close to</b> the predicted values, the data supports the prediction, and so it provides evidence that the equation or model used to make the prediction works. For a prediction of direct proportionality, the data supports it when the graph is a <b>straight line through the origin</b>.</p>"
            "<p><b>Peer review</b> is the checking of a scientist's new results and methods by other scientists who work in the same field, before the work is published. An AQA mark scheme gave the mark for any one of these reasons why it matters:</p>"
            "<ul><li>it detects <b>false claims</b></li><li>it detects <b>inaccurate data</b> or mistakes</li><li>it detects <b>bias</b></li><li>it <b>checks the validity</b> of new data</li><li>it helps scientists reach a <b>consensus</b> (agreement)</li></ul>"
            "<p>The same scheme ignored \"shows the data is accurate\" and \"proves a theory\". Peer review checks the work. It cannot prove that a theory is true. Reports of science in newspapers and online are not peer reviewed, so they may be oversimplified, inaccurate or biased.</p>",
        ),
        explain(
            "Measurement marks: resolution, zero error, random error, repeats",
            "<p>The definitions are in <a href='#aqa-skills/keywords-ws'>Key words: the definitions that score</a>. This is how AQA sets them inside a practical question, and what its mark schemes credited.</p>"
            "<table class='tbl'><tr><th>The question</th><th>What scores</th><th>What does not</th></tr>"
            "<tr><td>\"What is the <b>resolution</b> of the thermometer?\"</td><td>The size of the smallest division on its scale, with the unit: 0.1 °C, 1 mm, 1°.</td><td>the largest reading on the scale (that is the range)</td></tr>"
            "<tr><td>\"Explain why this instrument is <b>not suitable</b>.\" (2)</td><td>State its resolution, then the consequence. A protractor has a resolution of 1°, <b>so</b> it could not be used to measure the difference between the results, which were less than 1° apart. A metre rule has a lower resolution than a micrometer, <b>so</b> the measurement of a small width is less accurate.</td><td>\"The resolution is too low\" on its own was ignored, and \"fewer decimal places\" was marked as insufficient: say what the resolution is, or which instrument's is lower.</td></tr>"
            "<tr><td>\"The balance had a <b>zero error</b>. Explain how the readings can be corrected.\" (2)</td><td>Record the reading on the balance with nothing on it (1). Subtract that value from each reading, or add it if the balance reads below zero (1).</td><td>In another AQA mark scheme, \"zero the balance\" was ignored where the readings had already been taken: the question is about correcting them afterwards.</td></tr>"
            "<tr><td>\"Why does the zero error <b>not matter</b> in this experiment?\"</td><td>When only the <b>change</b> in the reading is used (a difference between two readings), the zero error is in both readings and cancels.</td><td></td></tr>"
            "<tr><td>\"Which <b>type of error</b> is caused if the eye is not level with the liquid in a measuring cylinder?\"</td><td><b>Random error</b>, because the eye would not be in the same position each time. \"Parallax error\" was allowed.</td><td>\"Human error\" was marked as insufficient. \"Systematic error\" was allowed only where the answer made clear that the student always looked from above (or always from below).</td></tr>"
            "<tr><td>\"Suggest one cause of the <b>spread</b> in the results.\"</td><td>A practical cause that would differ from one reading to the next: misjudging the centre of a ray, or not replacing the mirror or ray box in the same position.</td><td>\"Measuring the angle incorrectly\" was marked as insufficient.</td></tr>"
            "<tr><td>\"Give two reasons for taking <b>repeat readings</b>.\"</td><td>Any two of: to calculate a mean; to reduce the effect of random errors; to identify (and remove) anomalous results.</td><td>\"Reduces human error\" was marked as insufficient; \"makes the measurements more accurate\" was ignored in another scheme.</td></tr>"
            "<tr><td>\"Why can these results <b>not show</b> that the method gives <b>precise</b> readings?\"</td><td>Each measurement was taken only once. Repeat readings are needed to show that the values are close together (cluster closely).</td><td>Repeating \"to find a mean\", \"to check accuracy\" or \"to spot anomalies\" was not accepted here: precision is about how close together the repeats are.</td></tr>"
            "<tr><td>\"How do the results show the 4th reading made the data <b>less precise</b>?\"</td><td>Precise results show little variation (1); the 4th result was further from the mean than the others, so the range increased (1).</td><td>Calling the 4th result \"an anomaly\" was ignored.</td></tr>"
            "<tr><td>\"Why can <b>no conclusion</b> be drawn?\" (two things were changed)</td><td>Two (independent) variables were changed at the same time (1), so it is not possible to know which one caused the effect (1).</td><td>\"It was not a fair test\" was ignored.</td></tr></table>",
        ),
        explain(
            "Uncertainty: half the range",
            r"<p>Every measurement has some uncertainty. For a set of repeated readings AQA uses the range of the readings about the mean:</p>"
            r"<p>$$\text{uncertainty} = \pm\dfrac{\text{range}}{2} = \pm\dfrac{\text{largest value} - \text{smallest value}}{2}$$</p>"
            "<p>The question says \"Calculate the uncertainty\" or \"Estimate the uncertainty. Show how you determine your estimate.\" It is two marks: one for the range (or the mean), one for the uncertainty. The answer line already has the ± sign printed.</p>"
            "<p>A wider spread means a larger uncertainty. That is the link to use when a question asks why a change makes results worse. An AQA mark scheme on a ray box with a wide beam gave one mark for \"it is harder to judge where the centre of a wider ray is\" and one for \"causing a larger uncertainty in the measurements\".</p>",
        ),
        worked(
            "Uncertainty from repeated readings",
            "A student measures the length of 10 waves in a ripple tank four times: " + ", ".join(fmt(v) + " cm" for v in u_vals) + ". Calculate the mean and the uncertainty in the measurements. (3 marks)",
            [
                r"<b>Mean:</b> $\dfrac{" + " + ".join(fmt(v) for v in u_vals) + "}{4} = " + fmt(u_mean) + r"$ cm",
                r"<b>Range:</b> largest − smallest $= " + fmt(max(u_vals)) + " - " + fmt(min(u_vals)) + " = " + fmt(u_range) + r"$ cm",
                r"<b>Uncertainty:</b> $\pm\dfrac{" + fmt(u_range) + r"}{2} = \pm" + fmt(u_unc) + r"$ cm",
                r"Write the result as the mean with its uncertainty: $" + fmt(u_mean) + r"$ cm $\pm\ " + fmt(u_unc) + r"$ cm. Rounded to match the mean, that is $\pm\ " + fmt(u_unc_1dp) + r"$ cm.",
            ],
        ),
        practice("Working scientifically in a topic question", [
            numeric("aq-sk-ws-q1",
                    "A student times a trolley rolling down a ramp three times: " + ", ".join("{:.2f} s".format(v) for v in t_vals) + ". Calculate the uncertainty in the time. Type the value without the ± sign.",
                    t_unc, "s",
                    "Find the range (largest minus smallest), then halve it.",
                    [r"<b>Range:</b> $" + "{:.2f}".format(max(t_vals)) + " - " + "{:.2f}".format(min(t_vals)) + " = " + "{:.2f}".format(t_range) + r"$ s",
                     r"<b>Uncertainty:</b> $\pm\dfrac{" + "{:.2f}".format(t_range) + r"}{2} = \pm" + "{:.2f}".format(t_unc) + r"$ s"]),
            numeric("aq-sk-ws-q2",
                    "A student measures an angle of refraction four times: " + ", ".join(str(v) + "°" for v in a_vals) + ". Estimate the uncertainty in the angle of refraction. Type the value without the ± sign.",
                    a_unc, "°",
                    "Half the range of the four readings.",
                    [r"<b>Range:</b> $" + str(max(a_vals)) + " - " + str(min(a_vals)) + " = " + str(a_range) + r"$°",
                     r"<b>Uncertainty:</b> $\pm\dfrac{" + str(a_range) + r"}{2} = \pm" + fmt(a_unc) + r"$°"]),
            choice("aq-sk-ws-q3", "A student reads the level of water in a measuring cylinder several times. Each time, the student's eye is at a different height compared with the water level. Which type of error does this cause?",
                   ["Random error", "Systematic error", "Zero error", "Resolution error"], 0,
                   "The eye is in a different position each time, so some readings are too high and some too low by different amounts: a random error (a parallax error). It would be systematic only if the student always looked from above, or always from below."),
            written("aq-sk-ws-q4", "A student notices that a top pan balance reads " + fmt(z_zero) + " g when nothing is on it. The student has already recorded the masses of five objects with this balance, one of which was " + fmt(z_read) + " g. Explain how the readings should be corrected, and give the corrected value for this object. (3)",
                    marks(["Record the reading on the balance with nothing on it: the zero error is " + fmt(z_zero) + " g.",
                           "Subtract the zero error from each of the five readings.",
                           r"For this object: $" + fmt(z_read) + " - " + fmt(z_zero) + " = " + fmt(z_true) + r"$ g."]), lines=3),
            written("aq-sk-ws-q5", "A team of astronomers has new measurements that do not fit an existing theory. Before the results are published they are sent for peer review. Give one reason why peer review is important. (1)",
                    marks(["Any <b>one</b> of: it detects false claims; it detects inaccurate data or mistakes; it detects bias; it checks the validity of the new data; it helps scientists reach a consensus.",
                           "\"It proves the theory\" and \"it shows the data is accurate\" do not score: other scientists check the work, which is different from proving it."]), lines=2),
            written("aq-sk-ws-q6", "The plum pudding model of the atom was replaced by the nuclear model. Explain why scientists replace an old scientific model with a new one. Use this example in your answer. (4)",
                    mark_scheme([
                        ("New evidence", "New experimental evidence was found: some alpha particles fired at thin gold foil were deflected through large angles, and a few came straight back."),
                        ("Old model fails", "This could <b>not be explained</b> by the plum pudding model, in which the positive charge is spread through the whole atom."),
                        ("New model works", "The <b>nuclear model explains the new evidence</b>: the positive charge and most of the mass are in a very small nucleus, which repels the few alpha particles that pass close to it."),
                        ("Example", "The example is named and used: the nuclear model replaced the plum pudding model."),
                    ]), lines=5),
            choice("aq-sk-ws-q7", "A student measures the thickness of a coin with a ruler marked in millimetres and gets 2 mm. A micrometer gives 1.85 mm. Why is the ruler less suitable for this measurement?",
                   ["The ruler has a lower resolution", "The ruler has a zero error", "The ruler causes a random error", "The ruler is too long"], 0,
                   "The smallest change the ruler can show is 1 mm, which is about half the thickness of the coin. The micrometer shows changes of 0.01 mm. An AQA mark scheme gave one mark for the metre rule having a lower resolution and one for the measurement being less accurate."),
            written("aq-sk-ws-q8", "A student measures the infrared radiation emitted by four different surfaces. Each surface is measured once. Give the reason why these results cannot be used to show that the detector gives precise readings. (1)",
                    marks(["Each measurement was made only once. The measurements need to be <b>repeated</b> to show that the readings for the same surface are <b>close together</b> (cluster closely)."]), lines=2),
        ]),
    ],
)
s["after"] = "evaluating-methods"
SECTIONS.append(s)

FACTS += [
    fact("Why do scientists replace an old model with a new one?", "New evidence cannot be explained by the old model; the new model explains it", "aq-ws-marks"),
    fact("Give one reason why peer review is important.", "It detects false claims (or mistakes, inaccurate data, bias), checks validity, helps reach a consensus. It does not prove a theory", "aq-ws-marks"),
    fact("When does data support a prediction?", "When the measured values are very close to the predicted values", "aq-ws-marks"),
    fact("Uncertainty from repeated readings?", r"Half the range: $\pm\dfrac{\text{largest} - \text{smallest}}{2}$", "aq-ws-marks"),
    fact("How do you correct readings from a balance with a zero error?", "Record the reading with nothing on the balance, then subtract it from (or add it to) every reading", "aq-ws-marks"),
    fact("Eye not level with the scale, in a different place each time: which type of error?", "Random error (a parallax error)", "aq-ws-marks"),
    fact("What do you need in order to show that readings are precise?", "Repeat readings that are close together", "aq-ws-marks"),
    fact("Two variables were changed at once. What can you conclude?", "Nothing: you cannot tell which variable caused the effect", "aq-ws-marks"),
]
