#!/usr/bin/env python3
"""Write the AQA course: data/aqa-*.json.

The AQA pages (AQA GCSE Physics 8463) are the Edexcel pages' sections
sorted into AQA's topic structure, with the sections AQA alone needs
(tools/aqa_new_<page>.py) put among them. A section is not copied: each entry
below names the Edexcel topic file and section it comes from, and the app
borrows it when the page loads (see "Courses and borrowed sections" in
SCHEMA.md). So an edit to an Edexcel module shows on the AQA page as soon
as that topic is rebuilt, and a question keeps its id on both.

Run after changing the structure below, then rebuild the manifest:
    python3 tools/build_aqa.py && python3 tools/build_manifest.py

What each entry can change is the AQA spec reference, the H / P tags
(AQA's tiering is not Edexcel's), the sub-topic, and what to leave out
(questions, flashcards, wording that is Edexcel's alone). The notes are in
tools/aqa_notes.md: what was left out, what AQA needs that Edexcel does
not have, and the limits of reusing Edexcel's mark-scheme wording.
"""

import json
import os
import sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data")

H = ["H"]
P = ["P"]
HP = ["H", "P"]
BOTH = []          # both tiers, both sciences: removes Edexcel's tags


def B(source, section, spec, sub=None, tags=None, band=None, name=None, title=None,
      omit=None, omit_facts=None, omit_parts=None, replace=None, question_tags=None, note=None):
    """One borrowed section. `tags=None` keeps the Edexcel tags."""
    entry = {"from": source, "id": section, "spec": spec}
    if name:
        entry["as"] = name
    if sub:
        entry["subtopic"] = [sub] if isinstance(sub, str) else list(sub)
    if tags is not None:
        entry["tags"] = tags
    if band:
        entry["band"] = band
    if title:
        entry["title"] = title
    if omit:
        entry["omit"] = omit
    if omit_facts:
        entry["omitFacts"] = omit_facts
    if omit_parts:
        entry["omitParts"] = omit_parts
    if replace:
        entry["replace"] = replace
    if question_tags:
        entry["questionTags"] = question_tags
    if note:
        entry["note"] = note
        entry["noteTitle"] = "For AQA"
    return entry


BANDS = {
    "nn": "The non-negotiables",
    "tricky": "The tricky bits",
}

HOWTO = [
    "Start with the non-negotiables. Do not move on from a section until every practice question is green.",
    "Read each explanation, then cover it and say it back. For an equation, write it out with every symbol labelled and its unit.",
    "Do the practice questions <b>before</b> opening the hint or walkthrough. Write every calculation in EWAU layout on paper first, then type the answer to check it.",
    "For \"explain\" and \"state what is meant by\" questions, write your answer in full sentences, then compare it with the model answer word by word.",
    "Fill in the traffic-light self-check at the end of each section. Anything red or amber is what to revise next.",
    "Most sections are shared with the Edexcel course; some were written for AQA alone, from AQA's own papers. Where a section says what a mark scheme or an examiners' report said and does not name the exam board, it is an <b>Edexcel</b> one. Where AQA's mark schemes word a mark differently, the section says so and names AQA.",
    "Some symbols differ from the AQA equation sheet: the shared sections write distance and extension as $x$ where AQA writes $s$ and $e$. The sections written for AQA use AQA's symbols, and $g = 9.8$ N/kg.",
]

G_LINE = ["These questions use $g = 10$ N/kg. AQA papers give the value in the question, usually 9.8 N/kg: in the exam, use the value the question gives."]

TAGS_LINE = " Sections marked <b>H</b> are Higher tier only; <b>P</b> is Physics only (not Combined Science: Trilogy)."

# Edexcel topic numbers that appear in cross-references, as AQA topics.
# Applied after the links (and after each entry's own replacements).
TOPIC_NAMES = [
    ("Topic 15", "the Forces topic"), ("Topic 14", "the Particle model topic"),
    ("Topic 13", "the Magnetism topic"), ("Topic 12", "the Magnetism topic"),
    ("Topic 11", "the Electricity topic"), ("Topic 10", "the Electricity topic"),
    ("Topic 9", "the Forces topic"), ("Topic 8", "the Forces topic"),
    ("Topic 7", "the Space physics topic"), ("Topic 6", "the Atomic structure topic"),
    ("Topic 5", "the Waves topic"), ("Topic 4", "the Waves topic"),
    ("Topic 3", "the Energy topic"), ("Topic 2", "the Forces topic"),
    ("Topic 1", "the Skills page"),
]

WORDING = [
    ("Topic 1, T6", "the Skills page"),
    ("Topic 1 (T6 there)", "the Skills page"),
    ("(Topic 12 T7)", "(the d.c. motor section)"),
    ("(Topic 11 T1)", "(the static electricity sections)"),
    ("the Topic 6 page", "the Atomic structure page"),
    ("Core practical 14.11", "The specific heat capacity practical"),
    ("Core practical", "Required practical"),
    ("core practical", "required practical"),
]

# after a topic number has become a name: "the Topic 11 chain" -> "the the Electricity topic chain"
TIDY = [("the the ", "the "), ("The the ", "The ")]

SEVEN_STEPS = [("Edexcel marks the 6-mark", "Examiners mark the 6-mark")]


# ---------------------------------------------------------------------
# The eight AQA topics, and a skills page in front of them
# ---------------------------------------------------------------------

TOPICS = []

TOPICS.append({
    "id": "aqa-skills",
    "title": "Skills: units, maths and practical method",
    "subtitle": "SI units, prefixes, standard form, rearranging, graphs and the practical-method questions",
    "spec": "AQA · Maths and working scientifically",
    "order": 1000,
    "figure": "measurements",
    "lede": "AQA has no topic for these, but every topic uses them: units, prefixes, converting, significant figures, standard form, rearranging, proportion, laying out a calculation, graphs, and the questions about planning and evaluating a practical.",
    "bands": {
        "nn": "Units, prefixes, conversions and the maths every calculation needs. These must be automatic: nothing in any other topic works without them.",
        "tricky": "Working as a physicist: reading the question, graphs, proportionality, planning and evaluating a practical, and estimating.",
    },
    "factsBlurb": "The skills on flip cards: every unit and every prefix. Cover, say the answer out loud, then flip to check.",
    "sections": [
        B("key-concepts", "si-units", "MS 1, WS 4.2, 4.3",
          replace=[("The equations on the Edexcel sheet only work", "The equations on the equation sheet only work")]),
        B("key-concepts", "prefixes-nn", "WS 4.4"),
        B("key-concepts", "converting", "WS 4.5"),
        B("key-concepts", "sig-figs", "MS 2a"),
        B("key-concepts", "standard-form-nn", "MS 1b"),
        B("key-concepts", "rearranging-nn", "MS 3b, 3c"),
        B("key-concepts", "proportion", "MS 1c"),
        B("key-concepts", "ewau", "MS 3c"),
        B("key-concepts", "keywords-ws", "WS 2, WS 3",
          replace=[(" — Edexcel has also marked", " — examiners have also marked")]),
        B("key-concepts", "reading-questions", "WS 4.1"),
        B("key-concepts", "multi-step", "MS 3c"),
        B("key-concepts", "graph-skills", "MS 4",
          replace=[(", as Edexcel does:", ", as exam papers do:")]),
        B("key-concepts", "proportionality", "MS 1c, 4b"),
        B("key-concepts", "planning-practical", "WS 2.2, 2.3"),
        B("key-concepts", "evaluating-methods", "WS 2.7, 3.7"),
        B("key-concepts", "estimation", "MS 1d",
          replace=[("on an Edexcel paper means", "on an exam paper means")]),
    ],
})

TOPICS.append({
    "id": "aqa-energy",
    "howto_extra": G_LINE,
    "title": "Energy",
    "subtitle": "Energy stores and systems, power, conservation and dissipation, efficiency, energy resources",
    "spec": "AQA 4.1 · Paper 1",
    "order": 1010,
    "figure": "circular-shm",
    "lede": "Everything in AQA topic 4.1, in spec order. Specific heat capacity (4.1.1.3) is on the Particle model page, where 4.3.2.2 covers it again; work done by a force is on the Forces page (4.5.2).",
    "subtopics": [
        {"id": "s1", "label": "4.1.1", "title": "Energy changes in a system, and the ways energy is stored"},
        {"id": "s2", "label": "4.1.2", "title": "Conservation and dissipation of energy"},
        {"id": "s3", "label": "4.1.3", "title": "National and global energy resources"},
    ],
    "bands": {
        "nn": "The stores, the law of conservation, the equations and the definitions. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "Describing energy changes in the examiner's words, chaining equations, working backwards from an efficiency, and the explanations that are marked on particular phrases.",
    },
    "sections": [
        B("energy-and-work", "stores-pathways", "4.1.1.1", "s1",
          replace=[("Edexcel uses eight of them", "The exam uses eight of them")]),
        B("energy-and-work", "ke", "4.1.1.2", "s1"),
        B("forces-and-matter", "energy-stored", "4.1.1.2", "s1"),
        B("energy-and-work", "gpe", "4.1.1.2", "s1"),
        B("energy-and-work", "power-nn", "4.1.1.4", "s1"),
        B("energy-and-work", "conservation", "4.1.2.1", "s2"),
        B("energy-and-work", "sankey", "4.1.1.1, 4.1.2.1", "s2"),
        B("energy-and-work", "dissipation", "4.1.2.1", "s2"),
        B("energy-and-work", "insulation", "4.1.2.1", "s2"),
        B("particle-model", "insulation", "4.1.2.1", "s2", name="thermal-insulation"),
        B("forces-and-their-effects", "lubrication", "4.1.2.1", "s2"),
        B("energy-and-work", "efficiency-nn", "4.1.2.2", "s2"),
        B("energy-and-work", "resources", "4.1.3", "s3"),
        B("energy-and-work", "keywords-energy", "4.1", ["s1", "s2", "s3"],
          replace=[("Edexcel wants stores and pathways.", "The answer names stores and pathways.")]),
        B("energy-and-work", "store-changes", "4.1.1.1", "s1"),
        B("energy-and-work", "gpe-ke", "4.1.1.2", "s1"),
        B("energy-and-work", "ke-traps", "4.1.1.2", "s1"),
        B("energy-and-work", "power-hard", "4.1.1.4", "s1"),
        B("energy-and-work", "efficiency-hard", "4.1.2.2", "s2"),
        B("energy-and-work", "energy-graphs", "4.1.1.2", "s1"),
        B("energy-and-work", "explain-dissipation", "4.1.2.1", "s2"),
        B("energy-and-work", "resources-trends", "4.1.3", "s3"),
        B("energy-and-work", "energy-chains", "4.1.1", "s1"),
        B("energy-and-work", "planning-energy", "4.1.1.2, 4.1.2.2", ["s1", "s2"]),
    ],
})

TOPICS.append({
    "id": "aqa-electricity",
    "title": "Electricity",
    "subtitle": "Current, potential difference and resistance, circuits, mains electricity, power, the National Grid and static",
    "spec": "AQA 4.2 · Paper 1",
    "order": 1020,
    "figure": "circuit",
    "lede": "Everything in AQA topic 4.2, in spec order. Static electricity (4.2.5) is Physics only. How a transformer works is on the Magnetism page (4.7.3).",
    "subtopics": [
        {"id": "s1", "label": "4.2.1", "title": "Current, potential difference and resistance"},
        {"id": "s2", "label": "4.2.2", "title": "Series and parallel circuits"},
        {"id": "s3", "label": "4.2.3", "title": "Domestic uses and safety"},
        {"id": "s4", "label": "4.2.4", "title": "Energy transfers"},
        {"id": "s5", "label": "4.2.5", "title": "Static electricity (Physics only)"},
    ],
    "bands": {
        "nn": "Charge, current, potential difference and resistance, the circuit rules, the component graphs, mains electricity and the power equations. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "The practicals, explaining the curves, two-step circuit calculations, sensing circuits, the mains-safety chains and the static explanations.",
    },
    "sections": [
        B("electricity-and-circuits", "circuit-symbols", "4.2.1.1", "s1"),
        B("electricity-and-circuits", "charge-current", "4.2.1.2", "s1"),
        B("electricity-and-circuits", "charge-nn", "4.2.1.2", "s1"),
        B("electricity-and-circuits", "ohm-nn", "4.2.1.3", "s1"),
        B("electricity-and-circuits", "iv-characteristics", "4.2.1.4", "s1"),
        B("electricity-and-circuits", "ldr-thermistor", "4.2.1.4", "s1"),
        B("electricity-and-circuits", "circuits-nn", "4.2.2", "s2",
          replace=[("<p>Edexcel asks you to <b>calculate</b>", "<p>The exam asks you to <b>calculate</b>")]),
        B("electricity-and-circuits", "mains", "4.2.3.1, 4.2.3.2", "s3"),
        B("electricity-and-circuits", "power-nn", "4.2.4.1, 4.2.4.2", "s4"),
        B("electricity-and-circuits", "pd-energy", "4.2.4.2", "s4"),
        B("electricity-and-circuits", "heating-effect", "4.2.4.2", "s4"),
        B("electromagnetic-induction", "national-grid", "4.2.4.3", "s4"),
        B("electricity-and-circuits", "keywords-electricity", "4.2.1 to 4.2.4", ["s1", "s2", "s3", "s4"]),
        B("static-electricity", "charging-friction", "4.2.5.1", "s5"),
        B("static-electricity", "charge-forces", "4.2.5.1", "s5"),
        B("static-electricity", "static-phenomena", "4.2.5.1", "s5"),
        B("static-electricity", "electric-fields", "4.2.5.2", "s5"),
        B("static-electricity", "keywords-static", "4.2.5", "s5"),
        B("electricity-and-circuits", "iv-practical", "4.2.1.4 · RP 4", "s1"),
        B("electricity-and-circuits", "series-parallel-practical", "4.2.2", "s2",
          title="Testing series and parallel circuits"),
        B("electricity-and-circuits", "iv-explain", "4.2.1.4", "s1"),
        B("electricity-and-circuits", "circuits-hard", "4.2.2", "s2",
          replace=[("go beyond what Edexcel asks you to calculate", "go beyond what the exam asks you to calculate")]),
        B("electricity-and-circuits", "sensing-circuits", "4.2.1.4", "s1"),
        B("electricity-and-circuits", "power-hard", "4.2.4", "s4"),
        B("electricity-and-circuits", "mains-safety", "4.2.3.2", "s3"),
        B("electricity-and-circuits", "electron-model", "4.2.1, 4.2.4", ["s1", "s4"]),
        B("electromagnetic-induction", "grid-chain", "4.2.4.3", "s4"),
        B("electricity-and-circuits", "planning-electricity", "4.2.1.4 · RP 4", "s1"),
        B("static-electricity", "electron-force-chains", "4.2.5.1", "s5"),
        B("static-electricity", "induction-explain", "4.2.5.1", "s5"),
        B("static-electricity", "sparks", "4.2.5.1, 4.2.5.2", "s5"),
        B("static-electricity", "field-diagrams", "4.2.5.2", "s5"),
        B("static-electricity", "fields-explain", "4.2.5.2", "s5"),
    ],
})

TOPICS.append({
    "id": "aqa-particle-model",
    "title": "Particle model of matter",
    "subtitle": "Density, changes of state, internal energy, specific heat capacity and latent heat, gas pressure",
    "spec": "AQA 4.3 · Paper 1",
    "order": 1030,
    "figure": "particle-model",
    "lede": "Everything in AQA topic 4.3, in spec order, with specific heat capacity from 4.1.1.3.",
    "subtopics": [
        {"id": "s1", "label": "4.3.1", "title": "Changes of state and the particle model"},
        {"id": "s2", "label": "4.3.2", "title": "Internal energy and energy transfers"},
        {"id": "s3", "label": "4.3.3", "title": "Particle model and pressure"},
    ],
    "bands": {
        "nn": "The three states, density, changes of state, the two thermal equations and gas pressure. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "Particle answers that score, density the hard way, heating graphs, the practicals and the gas-pressure chains.",
    },
    "sections": [
        B("particle-model", "three-states", "4.3.1.1", "s1"),
        B("particle-model", "density-nn", "4.3.1.1", "s1"),
        B("particle-model", "density-practical", "4.3.1.1 · RP 5", "s1",
          title="The density required practical: regular solid, irregular solid, liquid"),
        B("particle-model", "density-states", "4.3.1.1", "s1"),
        B("particle-model", "changes-of-state", "4.3.1.2", "s1"),
        B("particle-model", "shc-slh-defined", "4.3.2.1 to 4.3.2.3", "s2"),
        B("particle-model", "thermal-equations", "4.1.1.3, 4.3.2.2, 4.3.2.3", "s2"),
        B("particle-model", "gas-pressure", "4.3.3.1", "s3"),
        B("particle-model", "compressing-gas", "4.3.3.2", "s3"),
        B("particle-model", "keywords-particle", "4.3", ["s1", "s2", "s3"],
          omit=["pm-kw-q3"], omit_facts=["absolute zero", "kelvin scale"],
          note="AQA does not need absolute zero or the kelvin scale: leave those two rows of the table."),
        B("particle-model", "motion-words", "4.3.1.1, 4.3.3.1", ["s1", "s3"]),
        B("particle-model", "density-hard", "4.3.1.1", "s1"),
        B("particle-model", "density-plan", "4.3.1.1 · RP 5", "s1"),
        B("particle-model", "heating-cooling-graphs", "4.3.2.3", "s2"),
        B("particle-model", "shc-vs-slh", "4.3.2.2, 4.3.2.3", "s2"),
        B("particle-model", "water-practical", "4.1.1.3 · RP 1", "s2",
          title="The specific heat capacity required practical: the 6-marker and the melting-ice graph"),
        B("particle-model", "explaining-pressure", "4.3.3.1, 4.3.3.2", "s3"),
        B("particle-model", "work-on-gas", "4.3.3.3", "s3"),
    ],
})

TOPICS.append({
    "id": "aqa-atomic-structure",
    "title": "Atomic structure",
    "subtitle": "Atoms and isotopes, nuclear radiation, half-life, contamination, uses, fission and fusion",
    "spec": "AQA 4.4 · Paper 1",
    "order": 1040,
    "figure": "half-life",
    "lede": "Everything in AQA topic 4.4, in spec order. Background radiation, the medical uses of radiation and fission and fusion (4.4.3 and 4.4.4) are Physics only.",
    "subtopics": [
        {"id": "s1", "label": "4.4.1", "title": "Atoms and isotopes"},
        {"id": "s2", "label": "4.4.2", "title": "Atoms and nuclear radiation"},
        {"id": "s3", "label": "4.4.3", "title": "Hazards and uses of radioactive emissions and of background radiation (Physics only)"},
        {"id": "s4", "label": "4.4.4", "title": "Nuclear fission and fusion (Physics only)"},
    ],
    "bands": {
        "nn": "The atom, isotopes, the radiations, decay equations, half-life and the hazards. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "How the model of the atom changed, choosing a source, half-life the hard way, the explain marks on contamination, and fission and fusion.",
    },
    "sections": [
        B("radioactivity", "atom", "4.4.1.1", "s1", omit=["ra-n1-q5"],
          note="AQA does not need the positron: leave that row of the table."),
        B("radioactivity", "isotopes", "4.4.1.2", "s1"),
        B("radioactivity", "electrons-ions", "4.4.1.1", "s1"),
        B("radioactivity", "radiation-types", "4.4.2.1", "s2",
          note="AQA does not need beta-plus (β⁺) radiation: leave that column of the table. On an AQA paper a beta particle is always a fast electron (beta-minus)."),
        B("radioactivity", "decays", "4.4.2.2", "s2", omit=["ra-n6-q2", "ra-n6-q4"], omit_facts=["Beta-plus"],
          note="AQA asks for decay equations for alpha and beta (beta-minus) decay only. It does not need beta-plus (β⁺) decay: leave that row of the table."),
        B("radioactivity", "half-life-nn", "4.4.2.3", "s2"),
        B("radioactivity", "dangers-precautions", "4.4.2.4", "s2"),
        B("radioactivity", "background", "4.4.3.1", "s3", tags=P),
        B("radioactivity", "uses-radioactivity", "4.4.2, 4.4.3.3", ["s2", "s3"], tags=P,
          note="AQA does not name PET scanners. It asks about two medical uses: exploring internal organs (tracers) and controlling or destroying unwanted tissue."),
        B("radioactivity", "keywords-radioactivity", "4.4", ["s1", "s2"], omit_facts=["positron"],
          note="AQA does not need the positron: leave that row of the table."),
        B("radioactivity", "atomic-model", "4.4.1.3", "s1"),
        B("radioactivity", "choosing-source", "4.4.2.1, 4.4.3.2", ["s2", "s3"]),
        B("radioactivity", "half-life-hard", "4.4.2.3", "s2"),
        B("radioactivity", "contamination-explain", "4.4.2.4", "s2"),
        B("radioactivity", "tumours", "4.4.3.3", "s3"),
        B("radioactivity", "fission-reactor", "4.4.4.1", "s4"),
        B("radioactivity", "fusion", "4.4.4.2", "s4"),
        B("radioactivity", "nuclear-power", "4.4.4.1, 4.1.3", "s4"),
    ],
})

TOPICS.append({
    "id": "aqa-forces",
    "howto_extra": G_LINE,
    "title": "Forces",
    "subtitle": "Forces and their interactions, work, elasticity, moments, pressure, motion, Newton's laws, stopping and momentum",
    "spec": "AQA 4.5 · Paper 2",
    "order": 1050,
    "figure": "forces",
    "lede": "Everything in AQA topic 4.5, in spec order. It is the largest topic on the course, so use the picker to work through one part at a time.",
    "subtopics": [
        {"id": "s1", "label": "4.5.1", "title": "Forces and their interactions"},
        {"id": "s2", "label": "4.5.2", "title": "Work done and energy transfer"},
        {"id": "s3", "label": "4.5.3", "title": "Forces and elasticity"},
        {"id": "s4", "label": "4.5.4", "title": "Moments, levers and gears (Physics only)"},
        {"id": "s5", "label": "4.5.5", "title": "Pressure and pressure differences in fluids (Physics only)"},
        {"id": "s6", "label": "4.5.6", "title": "Forces and motion"},
        {"id": "s7", "label": "4.5.7", "title": "Momentum (Higher tier only)"},
    ],
    "bands": {
        "nn": "The definitions, the equations and the single-step calculations for every part of the topic. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "Vector diagrams, graphs the hard way, the practicals, and the explanations that are marked on particular phrases.",
    },
    "sections": [
        # 4.5.1 Forces and their interactions
        B("forces-and-their-effects", "vectors-scalars-nn", "4.5.1.1", "s1"),
        B("forces-and-their-effects", "force-types", "4.5.1.2", "s1"),
        B("motion-and-forces", "weight", "4.5.1.3", "s1"),
        B("astronomy", "weight-elsewhere-nn", "4.5.1.3", "s1", tags=BOTH),
        B("forces-and-their-effects", "resultant-line", "4.5.1.4", "s1"),
        B("forces-and-their-effects", "free-body", "4.5.1.4", "s1", tags=H),
        # 4.5.2 Work
        B("energy-and-work", "work", "4.5.2", "s2"),
        # 4.5.3 Elasticity
        B("forces-and-matter", "two-forces", "4.5.3", "s3"),
        B("forces-and-matter", "elastic-inelastic", "4.5.3", "s3"),
        B("forces-and-matter", "hooke-nn", "4.5.3", "s3"),
        B("forces-and-matter", "energy-stored", "4.5.3", "s3"),
        B("forces-and-matter", "linear-nonlinear", "4.5.3", "s3"),
        B("forces-and-matter", "spring-practical", "4.5.3 · RP 6", "s3",
          title="The spring required practical: extension against force, and the work done"),
        # 4.5.4 Moments
        B("forces-and-their-effects", "moment-nn", "4.5.4", "s4"),
        B("forces-and-their-effects", "balance-nn", "4.5.4", "s4"),
        B("forces-and-their-effects", "levers-gears", "4.5.4", "s4"),
        # 4.5.5 Pressure
        B("forces-and-matter", "pressure-nn", "4.5.5.1.1", "s5"),
        B("forces-and-matter", "fluid-pressure", "4.5.5.1.1", "s5"),
        B("forces-and-matter", "depth-density", "4.5.5.1.2", "s5", tags=HP),
        B("forces-and-matter", "liquid-pressure", "4.5.5.1.2", "s5"),
        B("forces-and-matter", "upthrust-floating", "4.5.5.1.2", "s5", tags=HP),
        B("forces-and-matter", "atmospheric-height", "4.5.5.2", "s5"),
        B("forces-and-matter", "keywords-matter", "4.5.3, 4.5.5", ["s3", "s5"]),
        # 4.5.6 Forces and motion
        B("motion-and-forces", "scalars-vectors", "4.5.6.1.1 to 4.5.6.1.3", "s6"),
        B("motion-and-forces", "speed-nn", "4.5.6.1.2", "s6",
          replace=[("<p>Edexcel writes distance as $x$.", "<p>This page writes distance as $x$ (the AQA equation sheet writes $s$).")]),
        B("motion-and-forces", "typical-speeds", "4.5.6.1.2, 4.5.6.1.5", "s6"),
        B("motion-and-forces", "measuring-speed", "4.5.6.1.2", "s6"),
        B("motion-and-forces", "dt-graphs", "4.5.6.1.4", "s6"),
        B("motion-and-forces", "acceleration-nn", "4.5.6.1.5", "s6"),
        B("motion-and-forces", "suvat", "4.5.6.1.5", "s6"),
        B("motion-and-forces", "vt-graphs", "4.5.6.1.5", "s6"),
        B("motion-and-forces", "newton-first", "4.5.6.2.1", "s6"),
        B("motion-and-forces", "f-ma", "4.5.6.2.2", "s6"),
        B("motion-and-forces", "core-practical", "4.5.6.2.2 · RP 7", "s6", name="trolley-practical"),
        B("motion-and-forces", "newton-third", "4.5.6.2.3", "s6"),
        B("forces-and-their-effects", "force-pairs", "4.5.6.2.3", "s6"),
        B("motion-and-forces", "stopping-distance-nn", "4.5.6.3", "s6"),
        B("motion-and-forces", "keywords", "4.5.6", "s6", name="keywords-motion"),
        B("forces-and-their-effects", "keywords-forces-effects", "4.5.1, 4.5.4", ["s1", "s4"]),
        # 4.5.7 Momentum
        B("motion-and-forces", "momentum-nn", "4.5.7.1", "s7"),

        # The tricky bits, in the same order
        B("forces-and-their-effects", "scale-resultant", "4.5.1.4", "s1"),
        B("forces-and-their-effects", "resolving", "4.5.1.4", "s1"),
        B("forces-and-their-effects", "equilibrium-triangle", "4.5.1.4", "s1"),
        B("forces-and-their-effects", "resultant-motion", "4.5.1.4, 4.5.6.2", ["s1", "s6"]),
        B("forces-and-their-effects", "friction-explain", "4.5.1.2, 4.5.2", ["s1", "s2"]),
        B("astronomy", "weight-hard", "4.5.1.3", "s1", tags=BOTH),
        B("energy-and-work", "work-hard", "4.5.2", "s2",
          replace=[("so it joins Topic 2 to Topic 8", "so it joins motion to energy")]),
        B("forces-and-matter", "extension-not-length", "4.5.3", "s3"),
        B("forces-and-matter", "fx-graphs-hard", "4.5.3", "s3"),
        B("forces-and-matter", "spring-plan", "4.5.3 · RP 6", "s3"),
        B("forces-and-their-effects", "moments-hard", "4.5.4", "s4"),
        B("forces-and-their-effects", "levers-hard", "4.5.4", "s4"),
        B("forces-and-matter", "pressure-hard", "4.5.5.1", "s5"),
        B("forces-and-matter", "pressure-graphs", "4.5.5", "s5"),
        B("forces-and-matter", "floating-words", "4.5.5.1.2", "s5", tags=HP),
        B("motion-and-forces", "graphs-hard", "4.5.6.1.4, 4.5.6.1.5", "s6"),
        B("motion-and-forces", "curved-graphs", "4.5.6.1.4, 4.5.6.1.5", "s6", tags=H),
        B("motion-and-forces", "kinematics-route", "4.5.6.1.5", "s6"),
        B("motion-and-forces", "resultant-acceleration", "4.5.6.1.5, 4.5.6.2", "s6"),
        B("motion-and-forces", "third-law-trap", "4.5.6.2.3", "s6"),
        B("motion-and-forces", "circular-motion", "4.5.6.1.3", "s6"),
        B("motion-and-forces", "inertial-mass", "4.5.6.2.1, 4.5.6.2.2", "s6"),
        B("motion-and-forces", "core-practical-analysis", "4.5.6.2.2 · RP 7", "s6", name="trolley-practical-analysis"),
        B("motion-and-forces", "planning-practical", "4.5.6.2.2 · RP 7", "s6", name="planning-trolley", replace=SEVEN_STEPS),
        B("motion-and-forces", "reaction-time", "4.5.6.3.2", "s6"),
        B("motion-and-forces", "braking-v-squared", "4.5.6.3.1, 4.5.6.3.4", "s6"),
        B("motion-and-forces", "estimation", "4.5.6.2.2, 4.5.6.3.4", "s6", name="estimation-motion"),
        B("motion-and-forces", "conservation-momentum", "4.5.7.2", "s7"),
        B("motion-and-forces", "force-momentum", "4.5.7.3", "s7", tags=HP),
    ],
})

TOPICS.append({
    "id": "aqa-waves",
    "title": "Waves",
    "subtitle": "Wave properties, sound and ultrasound, the electromagnetic spectrum, lenses, colour and black body radiation",
    "spec": "AQA 4.6 · Paper 2",
    "order": 1060,
    "figure": "waves",
    "lede": "Everything in AQA topic 4.6, in spec order.",
    "subtopics": [
        {"id": "s1", "label": "4.6.1", "title": "Waves in air, fluids and solids"},
        {"id": "s2", "label": "4.6.2", "title": "Electromagnetic waves"},
        {"id": "s3", "label": "4.6.3", "title": "Black body radiation (Physics only)"},
    ],
    "bands": {
        "nn": "The wave words, the two wave equations, the two kinds of wave, the spectrum with its uses and dangers. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "Graphs with the wrong axis, the explanation phrases, refraction, echo distances, seismic waves, ray diagrams and the practicals.",
    },
    "sections": [
        B("waves", "what-is-a-wave", "4.6.1.1", "s1"),
        B("waves", "transverse-longitudinal", "4.6.1.1", "s1"),
        B("waves", "wave-words", "4.6.1.2", "s1"),
        B("waves", "period-nn", "4.6.1.2", "s1"),
        B("waves", "wave-equations", "4.6.1.2", "s1"),
        B("waves", "measuring-wave-speed", "4.6.1.2", "s1"),
        B("waves", "boundaries", "4.6.1.3", "s1"),
        B("light-and-em", "reflection", "4.6.1.3", "s1"),
        B("waves", "sound-ear", "4.6.1.4, 4.6.1.5", "s1",
          title="Sound, the ear and ultrasound", omit=["wv-n8-q4"], omit_facts=["infrasound"], omit_parts=[2],
          note="AQA does not use the word infrasound. It needs the range of human hearing (20 Hz to 20 kHz), ultrasound, and seismic waves."),
        B("waves", "keywords-waves", "4.6.1", "s1", omit=["wv-kw-q3"],
          note="AQA does not need the word infrasound."),
        B("light-and-em", "em-waves", "4.6.2.1", "s2"),
        B("light-and-em", "spectrum", "4.6.2.1", "s2"),
        B("light-and-em", "refraction", "4.6.2.2", "s2"),
        B("light-and-em", "dangers", "4.6.2.3", "s2"),
        B("light-and-em", "uses", "4.6.2.4", "s2"),
        B("light-and-em", "colour", "4.6.2.6", "s2"),
        B("light-and-em", "keywords-light", "4.6.2", "s2",
          omit=["le-kw-q5", "le-kw-q7", "le-kw-q8"],
          omit_facts=["critical angle", "total internal reflection", "power of a lens"],
          note="AQA does not need the critical angle, total internal reflection or the power of a lens: leave those rows of the table."),
        B("light-and-em", "thermal-radiation", "4.6.3.1, 4.6.3.2", "s3"),

        B("waves", "wave-graphs-hard", "4.6.1.2", "s1"),
        B("waves", "explain-wave-types", "4.6.1.1", "s1"),
        B("waves", "wave-refraction", "4.6.2.2", ["s1", "s2"]),
        B("waves", "echo-distances", "4.6.1.5", "s1"),
        B("waves", "seismic", "4.6.1.5", "s1"),
        B("waves", "core-practical-waves", "4.6.1.2 · RP 8", "s1", name="waves-practical"),
        B("waves", "planning-waves", "4.6.1.2 · RP 8", "s1"),
        B("light-and-em", "ray-practical", "4.6.1.3, 4.6.2.2 · RP 9", ["s1", "s2"]),
        B("light-and-em", "refraction-explain", "4.6.2.2", "s2"),
        B("light-and-em", "absorb-transmit", "4.6.2.2", "s2"),
        B("light-and-em", "radio-atoms", "4.6.2.3", "s2"),
        B("light-and-em", "em-calc-hard", "4.6.1.2, 4.6.2.1", "s2"),
        B("light-and-em", "lens-diagrams", "4.6.2.5", "s2"),
        B("light-and-em", "radiation-practical", "4.6.2.2 · RP 10", "s2", tags=BOTH),
        B("light-and-em", "thermal-balance", "4.6.3.2", "s3"),
    ],
})

TOPICS.append({
    "id": "aqa-magnetism",
    "title": "Magnetism and electromagnetism",
    "subtitle": "Magnets and fields, electromagnets, the motor effect, induced potential and transformers",
    "spec": "AQA 4.7 · Paper 2",
    "order": 1070,
    "figure": "magnetism",
    "lede": "Everything in AQA topic 4.7, in spec order. The whole of 4.7.3 (induced potential, generators, microphones and transformers) is Higher tier and Physics only.",
    "subtopics": [
        {"id": "s1", "label": "4.7.1", "title": "Permanent and induced magnetism, magnetic forces and fields"},
        {"id": "s2", "label": "4.7.2", "title": "The motor effect"},
        {"id": "s3", "label": "4.7.3", "title": "Induced potential, transformers and the National Grid (Higher tier, Physics only)"},
    ],
    "bands": {
        "nn": "Poles, fields, the field of a current, the motor effect and the induction chain. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "The explanation chains, field diagrams, Fleming's left-hand rule on diagrams, the motor, generators and the transformer questions.",
    },
    "sections": [
        B("magnetism-and-motor-effect", "poles", "4.7.1.1", "s1"),
        B("magnetism-and-motor-effect", "permanent-induced", "4.7.1.1", "s1"),
        B("magnetism-and-motor-effect", "field-lines", "4.7.1.2", "s1"),
        B("magnetism-and-motor-effect", "compass-earth", "4.7.1.2", "s1"),
        B("magnetism-and-motor-effect", "wire-field", "4.7.2.1", "s2"),
        B("magnetism-and-motor-effect", "solenoid", "4.7.2.1", "s2"),
        B("magnetism-and-motor-effect", "motor-effect", "4.7.2.2", "s2"),
        B("magnetism-and-motor-effect", "flhr", "4.7.2.2", "s2"),
        B("magnetism-and-motor-effect", "motor-force-nn", "4.7.2.2", "s2"),
        B("magnetism-and-motor-effect", "keywords-magnetism", "4.7.1, 4.7.2", ["s1", "s2"]),
        B("electromagnetic-induction", "inducing-pd", "4.7.3.1", "s3", tags=HP),
        B("electromagnetic-induction", "induced-size-direction", "4.7.3.1", "s3", tags=HP),
        B("electromagnetic-induction", "alternator-dynamo", "4.7.3.2", "s3", tags=HP),
        B("electromagnetic-induction", "speaker-microphone", "4.7.2.4, 4.7.3.3", ["s2", "s3"], tags=HP),
        B("electromagnetic-induction", "transformer", "4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "turns-ratio", "4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "transformer-power", "4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "transmission-loss", "4.2.4.3, 4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "keywords-induction", "4.7.3", "s3", tags=HP),

        B("magnetism-and-motor-effect", "magnet-force-chains", "4.7.1.1", "s1"),
        B("magnetism-and-motor-effect", "magnet-test", "4.7.1.1", "s1"),
        B("magnetism-and-motor-effect", "field-diagrams-mag", "4.7.1.2, 4.7.2.1", ["s1", "s2"]),
        B("magnetism-and-motor-effect", "electromagnet-practical", "4.7.2.1", "s2"),
        B("magnetism-and-motor-effect", "flhr-diagrams", "4.7.2.2", "s2"),
        B("magnetism-and-motor-effect", "motor-force-hard", "4.7.2.2", "s2"),
        B("magnetism-and-motor-effect", "dc-motor", "4.7.2.3", "s2", tags=H),
        B("electromagnetic-induction", "induction-chain-exam", "4.7.3.1", "s3", tags=HP),
        B("electromagnetic-induction", "dynamo-harder", "4.7.3.1, 4.7.3.2", "s3", tags=HP),
        B("electromagnetic-induction", "output-graphs", "4.7.3.2", "s3", tags=HP),
        B("electromagnetic-induction", "mic-vs-speaker", "4.7.2.4, 4.7.3.3", ["s2", "s3"], tags=HP),
        B("electromagnetic-induction", "transformer-six", "4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "transformer-hard", "4.7.3.4", "s3", tags=HP),
        B("electromagnetic-induction", "induction-practical", "4.7.3.1", "s3", tags=HP),
    ],
})

TOPICS.append({
    "id": "aqa-space",
    "title": "Space physics",
    "subtitle": "The solar system, the life cycle of a star, orbits and satellites, red-shift",
    "spec": "AQA 4.8 · Paper 2 · Physics only",
    "order": 1080,
    "figure": "astrophysics",
    "lede": "AQA topic 4.8, in spec order. The whole topic is Physics only.",
    "subtopics": [
        {"id": "s1", "label": "4.8.1", "title": "Solar system; stability of orbital motions; satellites"},
        {"id": "s2", "label": "4.8.2", "title": "Red-shift"},
    ],
    "bands": {
        "nn": "The solar system, the life cycles of stars, orbits and red-shift. If any of these is not yet green, it comes before anything in the second band.",
        "tricky": "How a star forms and stays stable, and explaining orbits in the words the marks are on.",
    },
    "sections": [
        B("astronomy", "solar-system", "4.8.1.1", "s1"),
        B("astronomy", "star-cycles", "4.8.1.2", "s1"),
        B("astronomy", "orbits", "4.8.1.3", "s1",
          note="AQA asks you to compare planets, moons and artificial satellites. It does not ask for the names geostationary and polar orbit."),
        B("astronomy", "circular-orbits", "4.8.1.3", "s1", tags=HP),
        B("astronomy", "redshift", "4.8.2", "s2", omit=["as-n5-q5"]),
        B("astronomy", "keywords-astronomy", "4.8", ["s1", "s2"],
          omit=["as-kw-q3", "as-kw-q4"], omit_facts=["cosmic microwave background", "geostationary"],
          note="AQA does not need the cosmic microwave background, the Steady State theory or the geostationary orbit: leave those rows of the table."),
        B("astronomy", "star-balance", "4.8.1.1, 4.8.1.2", "s1"),
        B("astronomy", "orbit-explain", "4.8.1.3", "s1", tags=HP),
    ],
})


# ---------------------------------------------------------------------

def load_adjustments():
    """The AQA adjustments made after reading AQA's own papers.

    Each tools/aqa_adj_<name>.py holds ADJ = {page id: {section id: {...}}},
    where the section id is the one the AQA page shows and the inner keys
    are omit, omit_facts, omit_parts, replace, question_tags (added to what
    the entry above already has) and tags, note, blurb, title (which take
    its place)."""
    import glob
    import importlib.util
    merged = {}
    for path in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "aqa_adj_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for page, sections in module.ADJ.items():
            for section, change in sections.items():
                merged.setdefault(page, {}).setdefault(section, []).append((os.path.basename(path), change))
    return merged


def load_new_sections():
    """The sections written for AQA alone: tools/aqa_new_<name>.py.

    Each module has PAGE (the AQA page id), SECTIONS (sections written
    with revlib, each with a "subtopic" list where the page has a picker
    and, optionally, "after": the id of the section it follows), FACTS,
    and optionally TYPES (calculation types of its own) and REMOVE (ids of
    borrowed sections it takes the place of)."""
    import glob
    import importlib.util
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    found = {}
    for path in sorted(glob.glob(os.path.join(here, "aqa_new_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        found.setdefault(module.PAGE, []).append(module)
    return found


def add_new_sections(topic, modules):
    """Put a page's own sections among the borrowed ones. Returns problems."""
    import copy
    problems = []
    for module in modules:
        for gone in getattr(module, "REMOVE", []):
            before = len(topic["sections"])
            topic["sections"] = [e for e in topic["sections"] if e.get("as", e["id"]) != gone]
            topic.setdefault("removed", set()).add(gone)
            if len(topic["sections"]) == before:
                problems.append(f"{topic['id']}: REMOVE names a section the page does not have: {gone}")
        for section in copy.deepcopy(module.SECTIONS):
            after = section.pop("after", None)
            ids = [e.get("as", e["id"]) for e in topic["sections"]]
            if after is None:
                topic["sections"].append(section)
            elif after in ids:
                topic["sections"].insert(ids.index(after) + 1, section)
            else:
                problems.append(f"{topic['id']}: {section['id']}: 'after' names a section the page does not have: {after}")
                topic["sections"].append(section)
        topic.setdefault("facts", []).extend(copy.deepcopy(getattr(module, "FACTS", [])))
        topic.setdefault("types", []).extend(copy.deepcopy(getattr(module, "TYPES", [])))
    return problems


ADJ_LISTS = {"omit": "omit", "omit_facts": "omitFacts", "omit_parts": "omitParts", "replace": "replace"}
ADJ_VALUES = {"tags": "tags", "note": "note", "blurb": "blurb", "title": "title"}


def apply_adjustments(topic, adjustments):
    """Merge the adjustment files into a page's entries. Returns problems."""
    problems = []
    wanted = adjustments.get(topic["id"], {})
    shown = {entry.get("as", entry["id"]): entry for entry in topic["sections"] if "from" in entry}
    for section, changes in wanted.items():
        entry = shown.get(section)
        if entry is None and section in topic.get("removed", ()):
            continue        # a section written for AQA has taken its place
        if entry is None:
            problems.append(f"{topic['id']}: adjustment for a section the page does not have: {section}")
            continue
        for filename, change in changes:
            for key, value in change.items():
                if key in ADJ_LISTS:
                    target = entry.setdefault(ADJ_LISTS[key], [])
                    for item in value:
                        item = list(item) if key == "replace" else item
                        if item not in target:
                            target.append(item)
                elif key == "question_tags":
                    entry.setdefault("questionTags", {}).update(value)
                elif key in ADJ_VALUES:
                    entry[ADJ_VALUES[key]] = value
                    if key == "note":
                        entry["noteTitle"] = "For AQA"
                        if not value:       # "" takes the note away
                            del entry["note"], entry["noteTitle"]
                else:
                    problems.append(f"{filename}: {section}: unknown key {key}")
    return problems


def check_replacements(topic_id, entry, original, facts):
    """Every replacement must find its text, or an Edexcel edit has silently undone it."""
    problems = []
    def escaped(text):
        return json.dumps(text, ensure_ascii=False)[1:-1]
    section_text = json.dumps(original, ensure_ascii=False)
    card_texts = [json.dumps(card, ensure_ascii=False) for card in facts if card.get("section") == entry["id"]]
    for find, put in entry.get("replace", []):
        find_e, put_e = escaped(find), escaped(put)
        hit = find_e in section_text or any(find_e in card for card in card_texts)
        if not hit:
            problems.append(f"{topic_id}: {entry.get('as', entry['id'])}: replacement text not found: {find[:70]!r}")
        section_text = section_text.replace(find_e, put_e)
        card_texts = [card.replace(find_e, put_e) for card in card_texts]
    return problems


def main():
    sources = {}
    adjustments = load_adjustments()

    def source(topic_id):
        if topic_id not in sources:
            with open(os.path.join(DATA, topic_id + ".json"), encoding="utf-8") as handle:
                sources[topic_id] = json.load(handle)
        return sources[topic_id]

    # Where each Edexcel section lives in the AQA course (first use wins),
    # so links written as #edexcel-topic/section can be pointed at it
    links = []
    seen = set()
    for topic in TOPICS:
        for entry in topic["sections"]:
            if "from" not in entry:
                continue
            key = (entry["from"], entry["id"])
            if key in seen:
                continue
            seen.add(key)
            links.append((f"#{entry['from']}/{entry['id']}'", f"#{topic['id']}/{entry.get('as', entry['id'])}'"))

    failed = False
    new_sections = load_new_sections()
    for topic in TOPICS:
        for problem in add_new_sections(topic, new_sections.get(topic["id"], [])):
            print(problem)
            failed = True
        for problem in apply_adjustments(topic, adjustments):
            print(problem)
            failed = True
        bands = [{"id": band_id, "prefix": band_id[0].upper(), "title": BANDS[band_id], "blurb": topic["bands"][band_id]}
                 for band_id in ("nn", "tricky")]
        sections = []
        for entry in topic["sections"]:
            if "from" in entry:
                original = next((s for s in source(entry["from"]).get("sections", []) if s["id"] == entry["id"]), None)
                if original is None:
                    print(f"{topic['id']}: no section {entry['from']}/{entry['id']}")
                    failed = True
                    continue
                for problem in check_replacements(topic["id"], entry, original, source(entry["from"]).get("facts", [])):
                    print(problem)
                    failed = True
            sections.append(entry)
        # the non-negotiables first, then the tricky bits, each in the order written above
        def band_of(entry):
            if "from" not in entry:
                return entry["band"]
            if "band" in entry:
                return entry["band"]
            original = next(s for s in source(entry["from"])["sections"] if s["id"] == entry["id"])
            return original["band"]
        ordered = [e for e in sections if band_of(e) == "nn"] + [e for e in sections if band_of(e) == "tricky"]
        if len(ordered) != len(sections):
            print(f"{topic['id']}: a section is in neither band")
            failed = True

        out = {
            "id": topic["id"],
            "course": "aqa",
            "title": topic["title"],
            "subtitle": topic["subtitle"],
            "spec": topic["spec"],
            "order": topic["order"],
            "figure": topic["figure"],
            "lede": topic["lede"] + TAGS_LINE,
            "howto": (["Use the picker under the heading to see one part of the topic at a time."] if topic.get("subtopics") else []) + HOWTO + topic.get("howto_extra", []),
            "bands": bands,
            "replace": [list(pair) for pair in links + WORDING + TOPIC_NAMES + TIDY],
            "sections": ordered,
            "types": topic.get("types", []),
        }
        if topic.get("subtopics"):
            out["subtopics"] = topic["subtopics"]
        if topic.get("factsBlurb"):
            out["factsBlurb"] = topic["factsBlurb"]
        if topic.get("facts"):
            out["facts"] = topic["facts"]
        path = os.path.join(DATA, topic["id"] + ".json")
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(out, handle, indent=1, ensure_ascii=False)
            handle.write("\n")
        print(f"wrote {os.path.basename(path)}: {len(ordered)} sections")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
