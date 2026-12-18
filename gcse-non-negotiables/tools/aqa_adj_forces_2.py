# AQA adjustments from the AQA Higher papers (PMT sets B and C, 2018-2024)
#
# Forces page, sub-topics 4.5.6 (forces and motion) and 4.5.7 (momentum).
# Sub-topics 4.5.1 to 4.5.5 are in aqa_adj_forces_1.py.
# What each change rests on is in tools/aqa_notes.md.

HT = ["H"]
PHYS = ["P"]
HT_PHYS = ["H", "P"]

G_QUESTION = r"Use the value the question gives; AQA papers print 9.8 N/kg."

AREA_NOTE = (
    "On the AQA course, finding a distance from the area under a velocity–time graph is "
    "<b>Higher tier only</b>. Finding an acceleration from the gradient is for both tiers."
)

ADJ = {
    "aqa-forces": {

        # ---- 4.5.6.1 Describing motion -------------------------------

        "typical-speeds": {
            "blurb": "Typical everyday speeds, the acceleration of free fall, and the size of everyday accelerations.",
            "replace": [
                (r"g = 10\ \text{m/s}^2", r"g \approx 9.8\ \text{m/s}^2"),
                (r"Recall that $g = 10$ m/s² in free fall",
                 r"Use the value of $g$ the question gives for free fall (AQA papers print 9.8 N/kg)"),
                (r"<td>Sound in air</td><td>about 340 m/s</td>",
                 r"<td>Sound in air</td><td>about 340 m/s (it varies with temperature; AQA's specification gives 330 m/s as a typical value, so use the value a question gives)</td>"),
                (r"accelerates at $g = 10$ m/s² (ignoring air resistance). Its speed increases by 10 m/s every second.",
                 r"accelerates at $g$, about 9.8 m/s² (ignoring air resistance). " + G_QUESTION +
                 r" The questions here say to take $g = 10$ m/s², which means the speed increases by 10 m/s every second."),
                (r"<td>Free fall</td><td>10 m/s²</td>", r"<td>Free fall</td><td>about 10 m/s²</td>"),
                (r"Calculate its speed after 2 s of free fall.",
                 r"Calculate its speed after 2 s of free fall. Take $g = 10$ m/s²."),
                (r"Calculate its speed after 3 s. (Ignore air resistance.)",
                 r"Calculate its speed after 3 s. (Ignore air resistance; take $g = 10$ m/s².)"),
                (r"Calculate its speed after 1.5 s.",
                 r"Calculate its speed after 1.5 s. (Take $g = 10$ m/s².)"),
                (r"About 340 m/s. 300 000 000 m/s is the speed of light.",
                 r"About 340 m/s. The speed varies with temperature, and AQA's specification gives 330 m/s as a typical value. 300 000 000 m/s is the speed of light."),
                (r"10 m/s² (or 10 N/kg)",
                 r"Use the value the question gives. AQA papers print 9.8 N/kg, which is 9.8 m/s² in free fall. Some questions say to take 10."),
                (r"1.5 m/s, 6 m/s, 340 m/s",
                 r"1.5 m/s, 6 m/s, about 340 m/s (AQA's specification gives 330 m/s for sound)"),
            ],
        },

        "suvat": {
            "replace": [
                (r"$a = g = 10$ m/s². For something",
                 r"$a = g$: use the value the question gives (AQA papers print 9.8 N/kg, which is 9.8 m/s²). For something"),
            ],
        },

        "vt-graphs": {
            "note": AREA_NOTE,
            "replace": [
                (r"<td>Area under the line</td><td>Distance travelled</td>",
                 r"<td>Area under the line (Higher tier)</td><td>Distance travelled</td>"),
                (r"Find a distance from the area under the line (rectangle or triangle)",
                 r"Higher tier: find a distance from the area under the line (rectangle or triangle)"),
                (r"Area under a velocity–time graph gives…",
                 r"Higher tier: area under a velocity–time graph gives…"),
            ],
            "question_tags": {
                "t2-n6-q1b": HT,
                "t2-n6-q1c": HT,
                "t2-n6-q2b": HT,
            },
        },

        "graphs-hard": {
            "note": AREA_NOTE + " The worked example and the area questions in this section are Higher tier.",
            "question_tags": {
                "t2-t1-q1a": HT,
                "t2-t1-q2a": HT,
                "t2-t1-q2c": HT,
                "t2-t1-q2d": HT,
            },
        },

        "curved-graphs": {
            # tangents are HT (section tag); the skydiver's velocity-time graph is Physics only as well
            "question_tags": {
                "t2-t2-q2": HT_PHYS,
                "t2-t2-q2a": HT_PHYS,
                "t2-t2-q2b": HT_PHYS,
                "t2-t2-q2c": HT_PHYS,
            },
        },

        "kinematics-route": {
            "replace": [
                (r'"falls freely" → $10$ m/s²', r'"falls freely" → $g$, the value the question gives'),
                (r"$g = 10$ m/s² downwards, whatever its mass. Use it as a in the equations of motion.",
                 r"$g$ downwards, whatever its mass: about 9.8 m/s². Use the value the question gives as $a$ in the equations of motion."),
            ],
        },

        "circular-motion": {
            "blurb": "An object moving in a circle at a constant speed has a changing velocity, so it is accelerating.",
            "replace": [
                (r"State that a resultant (centripetal) force acts towards the centre of the circle",
                 r"Give examples of motion in a circle at constant speed"),
                (r"Say which real force provides the centripetal force in a given situation",
                 r"Explain why a changing velocity means the object is accelerating"),
                (r"Predict what happens when the centripetal force is removed",
                 r"Explain why a satellite in a circular orbit is accelerating"),
                (r"""<p>A changing velocity is an acceleration. By Newton's first law, an accelerating object must have a <b>resultant force</b> on it. For circular motion that resultant force acts <b>towards the centre of the circle</b> — at right angles to the velocity, which is why it changes the direction and not the speed. We call it the <b>centripetal force</b> ("centre-seeking").</p>""",
                 r"""<p>Acceleration is the rate of change of velocity, so a changing velocity is an acceleration. An object moving in a circle is accelerating even though its speed does not change. By Newton's first law, an accelerating object must have a <b>resultant force</b> on it.</p>"""),
                (r"""<p><b>Centripetal force is not an extra force.</b> It is the name for whichever real force happens to be doing the job of pulling the object towards the centre:</p><table class='tbl'><tr><th>Situation</th><th>What provides the centripetal force</th></tr><tr><td>Satellite or planet in orbit</td><td>Gravity</td></tr><tr><td>Car going round a bend or roundabout</td><td>Friction between the tyres and the road</td></tr><tr><td>Ball on a string, hammer throw</td><td>Tension in the string / wire</td></tr><tr><td>Clothes in a spinning washing machine drum</td><td>The contact (normal) force from the drum</td></tr><tr><td>Electron orbiting a nucleus (old model)</td><td>Electrostatic attraction</td></tr></table><p><b>Remove the force</b> (the string breaks, the road is icy) and the object no longer accelerates: it carries on in a straight line at a tangent to the circle, at the speed it had — Newton's first law again.</p>""",
                 r""),
                (r"Gravity is the centripetal force. It acts at right angles",
                 r"Gravity acts at right angles"),
                (r"<li>So its velocity is changing (and it is accelerating) even though its speed stays at 8 m/s.</li>",
                 r"<li>So its velocity is changing even though its speed stays at 8 m/s.</li><li>Acceleration is the rate of change of velocity, so the car is accelerating.</li>"),
                (r"Explain why the car's velocity is changing even though its speed is not.",
                 r"Explain why the car is accelerating even though its speed is not changing."),
            ],
            "omit": ["t2-t6-q2", "t2-t6-q3", "t2-t6-q4", "t2-t6-q5", "t2-t6-q6"],
            "omit_facts": ["centripetal force"],
        },

        # ---- 4.5.6.2 Newton's laws -----------------------------------

        "trolley-practical": {
            "replace": [
                (r"The weight of the hanging mass is the force pulling the trolley: $F = m \times g$.",
                 r"The weight of the hanging mass is the force pulling the trolley: $F = m \times g$. The force that acts through the string is called the <b>tension</b>."),
                (r"Calculate the force pulling the trolley.",
                 r"Calculate the force pulling the trolley. (Take $g = 10$ N/kg.)"),
                (r"Calculate (a) the force accelerating the trolley and (b) the expected acceleration.",
                 r"Calculate (a) the force accelerating the trolley and (b) the expected acceleration. Take $g = 10$ N/kg."),
            ],
        },

        "force-pairs": {
            "replace": [
                (r"one on each object (9.1c).</p>", r"one on each object.</p>"),
                (r"""June 2025 1H Q8(a)(iii) gave a mark for "equal and opposite", a mark for "the force exerted by the foot on the ball" and a mark for "the force exerted by the ball on the foot"; "action and reaction" on its own is capped at 1 mark and an answer in terms of energy scores nothing (June 2022 1H Q7(c)(ii)).""",
                 r"""in June 2025 an Edexcel mark scheme gave a mark for "equal and opposite", a mark for "the force exerted by the foot on the ball" and a mark for "the force exerted by the ball on the foot". In that scheme and in one from June 2022, "action and reaction" on its own scored 1 mark at most and an answer in terms of energy scored nothing."""),
            ],
        },

        "third-law-trap": {
            "replace": [
                (r"Use Newton's third law to explain why momentum is conserved in a collision",
                 r"Apply Newton's third law to a collision between two named objects"),
                (r"<p><b>Collisions.</b> When object A hits object B, A pushes B and B pushes A with equal and opposite forces, for the same contact time. Equal and opposite forces for the same time produce equal and opposite <i>changes in momentum</i> — one gains exactly what the other loses. That is why the total momentum is conserved: Newton's third law is the reason behind the rule you use in the momentum section.</p>",
                 r"<p><b>Collisions.</b> When object A hits object B, the force of A on B is equal to the force of B on A and in the opposite direction. Name both forces with both objects.</p>"),
                (r"(b) State the third-law partner of each.",
                 r"(b) State the third-law partner of each. (Take $g = 10$ N/kg.)"),
                (r"but the forward force on the car comes from the road.",
                 r"but the forward force on the car is the friction force of the road on the tyres."),
            ],
            "omit": ["t2-t5-q4"],
        },

        "resultant-motion": {
            # nothing here is Higher only on 8463; the terminal-velocity explanations are Physics only
            "tags": [],
            "blurb": "'Explain the motion' questions are marked on a chain: which forces act, which is bigger, so which way the resultant points, so what the acceleration does.",
            "note": "On the AQA course, explaining how the forces on a falling object change until it reaches terminal velocity is <b>Physics only</b>: the skydiver rows of the table, the worked example and the question badged P. The rest of the section is for everyone.",
            "replace": [
                (r"<b>Systems</b> (9.5):", r"<b>Systems:</b>"),
            ],
            "question_tags": {
                "fe-t4-q1": PHYS,
            },
        },

        "resultant-acceleration": {
            "note": "On the AQA course, explaining how the forces on a falling object change until it reaches terminal velocity is <b>Physics only</b>: the falling-object table and the question badged P. Saying that the resultant force is zero at terminal velocity, finding a resultant force and using it in $F = ma$ are for everyone.",
            "replace": [
                (r"with $g = 10$ N/kg.</p>",
                 r"with the value of $g$ the question gives (AQA papers print 9.8 N/kg).</p>"),
                (r"experiences 800 N of air resistance. Which statement is correct?",
                 r"experiences 800 N of air resistance. Take $g = 10$ N/kg. Which statement is correct?"),
                (r"<td>Accelerates at 10 m/s²</td>", r"<td>Accelerates at $g$ (about 10 m/s²)</td>"),
                (r"the acceleration is still $10$ m/s² downwards — gravity",
                 r"the acceleration is still $g$ (about 10 m/s²) downwards — gravity"),
                (r"what is its acceleration? (Ignore air resistance.)",
                 r"what is its acceleration? (Ignore air resistance; take $g = 10$ m/s².)"),
                (r"until she reaches terminal velocity. (Do not consider the parachute.)",
                 r"until she reaches terminal velocity. (Do not consider the parachute; take $g = 10$ N/kg.)"),
                (r"Calculate the lift's acceleration.",
                 r"Calculate the lift's acceleration. ($g = 10$ N/kg.)"),
            ],
            "question_tags": {
                "t2-t4-q3": PHYS,
            },
        },

        "inertial-mass": {
            "replace": [
                (r"is the tendency of an object to keep doing what it is doing — to stay at rest, or to keep moving at constant velocity (Newton's first law).",
                 r"is the tendency of an object to continue in its state of rest or of uniform motion (Newton's first law)."),
            ],
        },

        "planning-trolley": {
            "replace": [
                (r"with two 6-mark questions to write in full", r"with a 6-mark question to write in full"),
                (r"the questions use the same kit for mass, and for a ramp.",
                 r"the question uses the same kit for mass."),
            ],
            "omit": ["t2-tp-q2"],
        },

        # ---- 4.5.6.3 Forces and braking ------------------------------

        "stopping-distance-nn": {
            "replace": [
                (r"<b>state of the road</b> (wet, icy, gravel) — anything that changes the friction",
                 r"a <b>wet or icy road</b>, and <b>going downhill</b>"),
                (r"<p>The exam loves asking which part a factor affects.",
                 r"""<p>For the road, write <b>wet or icy</b>: an AQA mark scheme ignored "weather" on its own. When you explain why something makes the stopping distance longer, say that stopping distance is thinking distance plus braking distance, then what happens to the reaction time (or the braking force), then which of the two distances increases. In an AQA mark scheme "it increases the stopping distance" on its own was not enough.</p><p>The exam loves asking which part a factor affects."""),
                (r"Speed, mass, brakes, tyres, road surface (friction)",
                 r"Speed, mass, condition of the brakes, condition of the tyres, a wet or icy road, going downhill"),
            ],
        },

        "reaction-time": {
            "replace": [
                (r"A ruler falls 45 cm before it is caught. Calculate the reaction time.",
                 r"A ruler falls 45 cm before it is caught. Calculate the reaction time. (Take $g = 10$ m/s².)"),
                (r"How far, in cm, will a ruler fall before she catches it?",
                 r"How far, in cm, will a ruler fall before she catches it? (Take $g = 10$ m/s².)"),
            ],
        },

        "braking-v-squared": {
            "replace": [
                (r"""<p>To stop a car, the brakes must transfer all of its kinetic energy <b>to the thermal store of the brakes and the surroundings</b> (by heating). If asked what happens to the KE, name that destination — June 2019 Q1(b): "must include destination of final energy"; "the KE decreases" on its own does not score.""",
                 r"""<p>To stop a car, <b>work is done by the friction force</b> in the brakes. This reduces the car's kinetic energy and increases the <b>internal (thermal) energy of the brakes</b>, so their temperature rises; the energy then spreads to the surroundings. An AQA mark scheme ignored "friction" on its own, so say that work is done by it. If asked what happens to the kinetic energy, say where it ends up: an Edexcel mark scheme said the answer "must include destination of final energy", so "the KE decreases" on its own does not score."""),
            ],
        },

        "estimation-motion": {
            "note": "On the AQA course, estimating speeds and accelerations, and the forces when a road vehicle accelerates, is for both tiers. Estimating the forces when a road vehicle <b>decelerates</b> (the worked example and the questions badged H) is <b>Higher tier only</b>.",
            "question_tags": {
                "t2-t13-q2": HT,
                "t2-t13-q3": HT,
                "t2-t13-q4": HT,
            },
        },

        "keywords-motion": {
            "replace": [
                (r'<td>"momentum stays the same" — whose momentum? the total</td>',
                 r'<td>"the momentum of one object stays the same" — it is the total momentum of all the objects that is conserved</td>'),
                (r"""<tr><td><b>Centripetal force</b></td><td>The <b>resultant force</b> acting <b>towards the centre</b> of the circle that keeps an object moving in a circle</td><td>"the force that pulls you outwards" — that is not a force</td></tr>""",
                 r""),
                (r"""— one mark at most on its own (June 2022 Q7(c)(ii), June 2025 Q8(a)(iii)); the other marks are for naming the two forces, "the force of the foot on the ball" and "the force of the ball on the foot", and saying they are opposite. Energy gets nothing</td>""",
                 r"""— in two Edexcel mark schemes this scored one mark at most on its own; the other marks were for naming the two forces, "the force of the foot on the ball" and "the force of the ball on the foot", and saying they are opposite. An answer about energy scored nothing</td>"""),
                (r"<td><b>Inertial mass</b></td>", r"<td><b>Inertial mass</b> (Higher tier)</td>"),
                (r"<td><b>Momentum</b></td>", r"<td><b>Momentum</b> (Higher tier)</td>"),
                (r"<td><b>Conservation of momentum</b></td>", r"<td><b>Conservation of momentum</b> (Higher tier)</td>"),
            ],
            "omit": ["t2-kw-q10"],
            "omit_facts": ["Define centripetal force"],
            "question_tags": {
                "t2-kw-q8": HT,
            },
        },

        # ---- 4.5.7 Momentum (Higher tier) ----------------------------

        "conservation-momentum": {
            "note": "On the AQA course all of momentum is Higher tier. Saying what conservation of momentum means is for Combined Science and Physics; the <b>calculations</b> (the worked example, the calculation practice and the questions badged P) are <b>Physics only</b>.",
            "replace": [
                (r" This follows from Newton's third law (see the pairs section).", r""),
                (r"Explain, using Newton's third law, why momentum is conserved in a collision or explosion (four steps)",
                 r"Say what 'momentum is conserved' means: the total momentum before an event equals the total momentum after it"),
            ],
            # parts 2 and 3: the Newton's-third-law derivation and its worked answer (not in 8463)
            "omit_parts": [2, 3],
            "omit": ["t2-t8-q7", "t2-t8-q8"],
            "omit_facts": ["Why is momentum conserved (4 steps)"],
            "question_tags": {
                "t2-t8-q1": HT_PHYS,
                "t2-t8-q2": HT_PHYS,
                "t2-t8-q3": HT_PHYS,
                "t2-t8-q4": HT_PHYS,
                "t2-t8-q6": HT_PHYS,
            },
        },

        "force-momentum": {
            "blurb": "Why airbags, crumple zones, seatbelts and helmets work: they make the stop take longer, so the rate of change of momentum is smaller, and so is the force.",
            "replace": [
                (r"A longer time means a smaller force, and it is the force that does the damage.",
                 r"A longer time means a smaller <b>rate of change of momentum</b>, which means a smaller force, and it is the force that does the damage."),
                (r"""<p><b>The chain the schemes credit</b> (Nov 2020 Q9(b): "with spring, time for contact greater, less impact force"), in order: (1) the momentum change is the same with or without the feature; (2) the feature increases the time taken to stop; (3) force = change in momentum ÷ time, so (4) the force on the person is smaller, so less injury. "It absorbs the impact" names no quantity and is in no scheme.</p>""",
                 r"""<p><b>The chain to write</b>, in order: (1) the feature <b>increases the time taken to stop</b>; (2) so the <b>rate of change of momentum decreases</b>; (3) so the <b>force</b> on the person is <b>smaller</b>, so there is less injury. Force is the rate of change of momentum, which is why (2) leads to (3). AQA's mark schemes for questions on protective pads, soft foam and a flexible bumper each gave one mark for each of these three links. They did not accept "slows down time". In one of them "reduces momentum" was not enough for the second mark, and in another "reduces impact" was not enough for the third, although the other two allowed "impact" for "force"; write that the force is reduced. "It absorbs the impact" names no quantity.</p>"""),
                (r"<li>The driver's change in momentum is the same whether or not the airbag is there (she goes from her speed to rest).</li><li>The airbag increases the time taken for her head to stop.</li><li>Force = change in momentum ÷ time, so a longer time means a smaller force on her.</li><li>A smaller force means less injury.</li>",
                 r"<li>The airbag increases the time taken for the driver to stop.</li><li>So the rate of change of her momentum decreases (her change in momentum is the same with or without the airbag).</li><li>So the force on her is smaller, and a smaller force means less injury.</li>"),
                (r"A crumple zone makes the stop take longer, and $F = \Delta p \div t$ gets smaller.",
                 r"A crumple zone makes the stop take longer, so the rate of change of momentum, $F = \Delta p \div t$, gets smaller."),
                (r"Same momentum change, longer time, smaller force",
                 r"Longer time to stop, so a smaller rate of change of momentum, so a smaller force"),
            ],
        },
    },
}
