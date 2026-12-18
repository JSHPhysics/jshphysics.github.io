"""AQA-only sections for aqa-waves. Built into data/aqa-waves.json by build_aqa.py.

W1 Magnification (with the calculation type aq-magnification)   nn      P
W2 Transparent, translucent and opaque                          nn      P
W3 The perfect black body                                       nn      P
W4 Required practical 9 through its errors                      tricky  P
W5 Required practical 10: risk, precision and resolution        tricky  (all students)
W6 The P–S time gap, and reading an ultrasound trace            tricky  H P
W7 Clouds at night and the Earth's temperature                  tricky  H P

Every numeric answer is computed here. The evidence for the wording is in
aqa_evidence/new_waves.md.
"""

from math import exp

from revlib import (
    axis, choice, curve, diagram, explain, fact, fmt, graph, group, label, line,
    mark_scheme, marks, numeric, practice, section, sf, types, worked, written,
)
from le_diagrams import ACCENT, INK, INK2, LINE, dashed, ray, solid, text

PAGE = "aqa-waves"

SECTIONS = []
FACTS = []
REMOVE = []


def part(letter, question):
    """Give a group part its label."""
    question["label"] = letter
    return question


# =====================================================================
# Drawings
# =====================================================================


def can_svg():
    """A hollow container with a small hole: the ray that goes in is
    reflected many times and gets weaker each time."""
    svg = ""
    # the container: a rectangle with a gap in its left wall
    svg += solid(120, 40, 380, 40, INK, 3)
    svg += solid(380, 40, 380, 200, INK, 3)
    svg += solid(120, 200, 380, 200, INK, 3)
    svg += solid(120, 40, 120, 104, INK, 3)
    svg += solid(120, 124, 120, 200, INK, 3)
    # the ray: in through the hole, then from wall to wall
    path = [(20, 150), (120, 114), (330, 40), (380, 92), (240, 200), (150, 40), (120, 70)]
    widths = [2.4, 2.4, 2.0, 1.6, 1.2, 0.8]
    for index in range(len(path) - 1):
        x1, y1 = path[index]
        x2, y2 = path[index + 1]
        svg += ray(x1, y1, x2, y2, ACCENT, True, widths[index])
    svg += text(60, 100, "small hole", 12, INK2)
    svg += dashed(88, 104, 116, 112, INK2)
    svg += text(250, 226, "a little is absorbed at every reflection", 12, INK2)
    svg += text(250, 24, "inside of the container", 12, INK2)
    return svg


def trace_svg(first, second, timebase):
    """An oscilloscope screen, ten divisions wide: the transmitted pulse at
    division `first`, the reflected pulse at division `second`."""
    left, top, size = 40, 30, 40
    svg = ""
    for column in range(11):
        x = left + column * size
        svg += solid(x, top, x, top + 4 * size, LINE, 1)
    for row in range(5):
        y = top + row * size
        svg += solid(left, y, left + 10 * size, y, LINE, 1)
    base = top + 3 * size
    points = [(left, base)]
    for position, height in ((first, 2.4 * size), (second, 1.3 * size)):
        x = left + position * size
        points += [(x, base), (x, base - height), (x + 5, base)]
    points.append((left + 10 * size, base))
    path = " ".join("%.1f,%.1f" % point for point in points)
    svg += "<polyline points='%s' style='fill:none;stroke:%s;stroke-width:2.5'/>" % (path, ACCENT)
    svg += text(left + first * size + 4, top - 8, "transmitted pulse", 12, INK)
    svg += text(left + second * size + 4, top - 8, "reflected pulse", 12, INK)
    svg += text(left + 5 * size, top + 4 * size + 24, "time: each division is " + timebase, 13, INK)
    return svg


def night_svg():
    """The ground at night under a clear sky (A) and under cloud (B)."""
    svg = ""
    svg += solid(20, 220, 500, 220, INK, 3)
    svg += text(260, 244, "Earth's surface at night", 12, INK2)
    # cloud over the right-hand half
    svg += "<rect x='290' y='70' width='190' height='34' rx='17' style='fill:%s;opacity:0.18;stroke:%s;stroke-width:1.5'/>" % (ACCENT, LINE)
    svg += text(385, 62, "thick cloud", 12, INK2)
    # A: radiation leaves for space
    for x in (90, 130, 170):
        svg += ray(x, 216, x, 30, ACCENT, True, 2)
    svg += text(130, 20, "emitted into space", 12, INK)
    svg += "<circle cx='210' cy='196' r='4' style='fill:%s'/>" % INK
    svg += text(224, 200, "A", 14, INK, "start", "bold")
    # B: radiation goes up and is sent back down by the cloud
    for x in (330, 390):
        svg += ray(x, 216, x + 14, 106, ACCENT, True, 2)
        svg += ray(x + 16, 106, x + 30, 216, ACCENT, True, 2)
    svg += "<circle cx='452' cy='196' r='4' style='fill:%s'/>" % INK
    svg += text(466, 200, "B", 14, INK, "start", "bold")
    svg += text(318, 150, "reflected back", 12, INK, "end")
    return svg


# =====================================================================
# W1 · Magnification
# =====================================================================


def tq(qid, question, hint, walkthrough, value, unit):
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return {"id": qid, "question": question, "hint": hint, "walkthrough": walkthrough, "answer": {"value": value, "unit": unit}}


# worked example
MW_OBJECT, MW_IMAGE = 1.2, 4.2                     # cm
MW = sf(MW_IMAGE / MW_OBJECT, 3)
# p1, p2: direct
M1_OBJECT, M1_IMAGE = 2.0, 5.0                      # cm
M1 = sf(M1_IMAGE / M1_OBJECT, 3)
M2_OBJECT, M2_IMAGE = 16, 4                         # mm
M2 = sf(M2_IMAGE / M2_OBJECT, 3)
# p3: rearrange for the image height
M3_MAG, M3_OBJECT = 4, 1.5                          # cm
M3 = sf(M3_MAG * M3_OBJECT, 3)
# p4: mixed units
M4_OBJECT_MM, M4_IMAGE_CM = 8, 3.6
M4 = sf(M4_IMAGE_CM * 10 / M4_OBJECT_MM, 3)
# p5: rearrange for the object height, then answer in mm
M5_MAG, M5_IMAGE_CM = 12, 3.0
M5 = sf(M5_IMAGE_CM * 10 / M5_MAG, 3)
# p6: two steps on a projector
M6_SLIDE_H_MM, M6_IMAGE_H_M, M6_SLIDE_W_MM = 24, 1.2, 36
M6_MAG = sf(M6_IMAGE_H_M * 1000 / M6_SLIDE_H_MM, 3)
M6 = sf(M6_MAG * M6_SLIDE_W_MM / 1000, 3)

MAGNIFICATION = {
    "id": "aq-magnification",
    "name": "Magnification of a lens: image height ÷ object height",
    "equations": ["magnification = image height / object height", "no unit; both heights in mm, or both in cm"],
    "boards": ["Foundation", "Higher"],
    "method": "Magnification is the image height divided by the object height. It is on the AQA equation sheet. Put both heights in the same unit first (both in mm or both in cm), then divide: the units cancel, so the answer is a number with no unit. A magnification greater than 1 means the image is bigger than the object; less than 1 means it is smaller (diminished). To find a height instead: image height = magnification × object height, and object height = image height / magnification.",
    "commonErrors": [
        "Dividing the object height by the image height (the image height goes on top)",
        "Dividing a height in cm by a height in mm without converting one of them",
        "Writing a unit such as cm after the answer: magnification has no unit",
        "Using the distances from the lens when the question gives the heights",
    ],
    "worked": {
        "id": "aq-magnification-w",
        "question": "In a ray diagram the object is " + fmt(MW_OBJECT) + " cm tall and the image formed by a convex lens is " + fmt(MW_IMAGE) + " cm tall. Calculate the magnification.",
        "steps": [
            "Known: image height = " + fmt(MW_IMAGE) + " cm, object height = " + fmt(MW_OBJECT) + " cm (same unit). Unknown: magnification.",
            "magnification = image height / object height",
            "magnification = " + fmt(MW_IMAGE) + " / " + fmt(MW_OBJECT),
            "magnification = " + fmt(MW) + " (no unit)",
        ],
        "answer": {"value": MW, "unit": ""},
    },
    "practice": [
        tq("aq-magnification-p1",
           "A stamp is " + fmt(M1_OBJECT) + " cm tall. Seen through a magnifying glass its image is " + fmt(M1_IMAGE) + " cm tall. Calculate the magnification.",
           "Image height on top, object height underneath.",
           ["image height = " + fmt(M1_IMAGE) + " cm, object height = " + fmt(M1_OBJECT) + " cm, find the magnification.",
            "magnification = image height / object height = " + fmt(M1_IMAGE) + " / " + fmt(M1_OBJECT),
            "magnification = " + fmt(M1) + " (no unit)"], M1, ""),
        tq("aq-magnification-p2",
           "A concave lens forms an image " + fmt(M2_IMAGE) + " mm tall of an object " + fmt(M2_OBJECT) + " mm tall. Calculate the magnification.",
           "The image is smaller than the object, so expect an answer less than 1.",
           ["image height = " + fmt(M2_IMAGE) + " mm, object height = " + fmt(M2_OBJECT) + " mm, find the magnification.",
            "magnification = image height / object height = " + fmt(M2_IMAGE) + " / " + fmt(M2_OBJECT),
            "magnification = " + fmt(M2) + " (no unit; less than 1, so the image is diminished)"], M2, ""),
        tq("aq-magnification-p3",
           "A convex lens gives a magnification of " + fmt(M3_MAG) + ". The object is " + fmt(M3_OBJECT) + " cm tall. Calculate the height of the image in cm.",
           "Rearrange: image height = magnification × object height.",
           ["magnification = " + fmt(M3_MAG) + ", object height = " + fmt(M3_OBJECT) + " cm, find the image height.",
            "image height = magnification × object height = " + fmt(M3_MAG) + " × " + fmt(M3_OBJECT),
            "image height = " + fmt(M3) + " cm"], M3, "cm"),
        tq("aq-magnification-p4",
           "An ant is " + fmt(M4_OBJECT_MM) + " mm long. Its image through a lens is " + fmt(M4_IMAGE_CM) + " cm long. Calculate the magnification.",
           "Put both lengths in mm first: " + fmt(M4_IMAGE_CM) + " cm = " + fmt(M4_IMAGE_CM * 10) + " mm.",
           ["image = " + fmt(M4_IMAGE_CM) + " cm = " + fmt(M4_IMAGE_CM * 10) + " mm, object = " + fmt(M4_OBJECT_MM) + " mm, find the magnification.",
            "magnification = image height / object height = " + fmt(M4_IMAGE_CM * 10) + " / " + fmt(M4_OBJECT_MM),
            "magnification = " + fmt(M4) + " (no unit)"], M4, ""),
        tq("aq-magnification-p5",
           "A watchmaker's lens gives a magnification of " + fmt(M5_MAG) + ". The image of a screw is " + fmt(M5_IMAGE_CM) + " cm long. Calculate the real length of the screw in mm.",
           "object height = image height / magnification, then change cm to mm.",
           ["magnification = " + fmt(M5_MAG) + ", image = " + fmt(M5_IMAGE_CM) + " cm = " + fmt(M5_IMAGE_CM * 10) + " mm, find the object length.",
            "object height = image height / magnification = " + fmt(M5_IMAGE_CM * 10) + " / " + fmt(M5_MAG),
            "object length = " + fmt(M5) + " mm"], M5, "mm"),
        tq("aq-magnification-p6",
           "A projector lens forms an image " + fmt(M6_IMAGE_H_M) + " m tall of a slide " + fmt(M6_SLIDE_H_MM) + " mm tall. The slide is " + fmt(M6_SLIDE_W_MM) + " mm wide. Calculate the width of the image in metres.",
           "Find the magnification from the two heights (both in mm), then multiply the slide's width by it.",
           ["image height = " + fmt(M6_IMAGE_H_M) + " m = " + fmt(M6_IMAGE_H_M * 1000) + " mm, slide height = " + fmt(M6_SLIDE_H_MM) + " mm.",
            "magnification = " + fmt(M6_IMAGE_H_M * 1000) + " / " + fmt(M6_SLIDE_H_MM) + " = " + fmt(M6_MAG),
            "image width = magnification × slide width = " + fmt(M6_MAG) + " × " + fmt(M6_SLIDE_W_MM) + " = " + fmt(M6_MAG * M6_SLIDE_W_MM) + " mm",
            "image width = " + fmt(M6) + " m"], M6, "m"),
    ],
}

TYPES = [MAGNIFICATION]

s = section(
    "aq-magnification-nn", "nn", "Magnification", "4.6.2.5",
    equations=[r"\text{magnification} = \dfrac{\text{image height}}{\text{object height}}"],
    blurb="Magnification says how many times taller the image is than the object. The equation is on the AQA equation sheet, the answer has no unit, and the two heights must be in the same unit before you divide.",
    tags=["P"],
    checklist=[
        "Use magnification = image height ÷ object height from the equation sheet",
        "Put both heights in mm, or both in cm, before dividing",
        "Give the answer as a number with no unit, and say what a value above or below 1 tells you",
    ],
    parts=[
        explain(
            "One equation, three things to get right",
            r"<p>$$\text{magnification} = \dfrac{\text{image height}}{\text{object height}}$$</p>"
            "<ol><li><b>Image on top.</b> The image height is divided by the object height. A magnifying glass that makes a 2 mm letter look 6 mm tall has a magnification of 3.</li>"
            "<li><b>Same unit for both heights.</b> AQA's specification says the two heights should both be measured in mm or both in cm. If a question gives one of each, change one before you divide.</li>"
            "<li><b>No unit.</b> Magnification is a ratio: a length divided by a length, so the units cancel. Write the number alone.</li></ol>"
            "<table class='tbl'><tr><th>Magnification</th><th>What it tells you</th><th>Word for the image</th></tr>"
            "<tr><td>greater than 1</td><td>the image is taller than the object</td><td>magnified</td></tr>"
            "<tr><td>equal to 1</td><td>the image is the same height as the object</td><td>same size</td></tr>"
            "<tr><td>less than 1</td><td>the image is shorter than the object</td><td>diminished</td></tr></table>"
            "<p>On a ray diagram you measure the two heights with a ruler: from the principal axis to the tip of the object arrow, and from the axis to the tip of the image arrow. "
            "How to draw those diagrams, and how to describe the image, is in <a href='#aqa-waves/lens-diagrams'>Lens ray diagrams: real and virtual images</a>.</p>",
        ),
        types(["aq-magnification"], "Calculation practice", "A worked example and six questions. The first two are straight division; the others need a rearrangement or a change of unit."),
        practice("Magnification", [
            choice("aq-wv-mag-q1", "What is the unit of magnification?",
                   ["cm", "mm", "It has no unit", "dioptres"], 2,
                   "Magnification is one height divided by another height in the same unit, so the units cancel. It is a ratio."),
            choice("aq-wv-mag-q2", "A lens gives a magnification of 0.4. What does this tell you about the image?",
                   ["It is taller than the object", "It is shorter than the object", "It is the same height as the object", "It is upside down"], 1,
                   "A magnification below 1 means the image height is smaller than the object height: the image is diminished. The number says nothing about which way up the image is."),
            written("aq-wv-mag-q3", "A student measures an object height of 5 mm and an image height of 2 cm, and writes: magnification $= 2 \\div 5 = 0.4$ cm. Give the two mistakes the student has made. (2)",
                    marks(["The heights are in different units. Both must be in mm (or both in cm): 2 cm is 20 mm, so the magnification is $20 \\div 5 = 4$.",
                           "Magnification has <b>no unit</b>, because it is a ratio of two heights."]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "uses"
SECTIONS.append(s)

FACTS += [
    fact("Equation for the magnification produced by a lens?", r"$\text{magnification} = \dfrac{\text{image height}}{\text{object height}}$. It is on the AQA equation sheet.", "aq-magnification-nn"),
    fact("Unit of magnification?", "None. It is a ratio of two heights, so the units cancel.", "aq-magnification-nn"),
    fact("What must be true of the two heights before you divide?", "They are in the same unit: both in mm or both in cm.", "aq-magnification-nn"),
    fact("A magnification of 0.5 means…", "The image is half the height of the object. The image is diminished.", "aq-magnification-nn"),
    fact("How do you find the image height from the magnification?", "image height = magnification × object height.", "aq-magnification-nn"),
]


# =====================================================================
# W2 · Transparent, translucent and opaque
# =====================================================================

s = section(
    "aq-transparent-translucent", "nn", "Transparent, translucent and opaque", "4.6.2.6",
    equations=[r"\text{transparent: transmits, clear view}", r"\text{translucent: transmits, scattered}", r"\text{opaque: transmits no light}"],
    blurb="Three words for what a material does to the light that falls on it. Transparent and translucent objects both transmit light; an opaque object transmits none.",
    tags=["P"],
    checklist=[
        "State what is meant by transparent, translucent and opaque, and give an example of each",
        "Explain why you can see clearly through a transparent object and cannot through a translucent one",
        "Describe what happens to the light that an opaque object does not reflect",
    ],
    parts=[
        explain(
            "Three words, sorted by what happens to the light",
            "<table class='tbl'><tr><th></th><th>Transparent</th><th>Translucent</th><th>Opaque</th></tr>"
            "<tr><td>Light transmitted?</td><td><b>yes</b></td><td><b>yes</b></td><td><b>no</b></td></tr>"
            "<tr><td>What happens to the light</td><td>it passes straight through, so rays from each point of an object stay together</td><td>it passes through but is <b>scattered</b> in many directions on the way</td><td>it is <b>reflected</b> or <b>absorbed</b>; none comes out of the other side</td></tr>"
            "<tr><td>What you see</td><td>a clear view of what is behind</td><td>light and blurred shapes, with no clear image</td><td>nothing of what is behind; only the object itself</td></tr>"
            "<tr><td>Examples</td><td>window glass, clean water, air</td><td>frosted glass, tracing paper, a thin white lampshade</td><td>wood, metal, brick</td></tr></table>"
            "<p>AQA's specification puts it in one line: objects that transmit light are either transparent or translucent. So the first question to ask of any object is whether light gets through it at all. If it does, the second question is whether the light is scattered on the way.</p>"
            "<p>Scattering is why a translucent object gives no clear image. Light from one point behind the object leaves the other side travelling in many directions, in the same way that a rough surface scatters light in "
            "<a href='#aqa-waves/reflection'>diffuse reflection</a>.</p>"
            "<p>An opaque object can still have a colour. Its colour is set by the wavelengths it reflects most strongly, and the wavelengths it does not reflect are absorbed: see "
            "<a href='#aqa-waves/colour'>Colour: absorption and filters</a>. A coloured filter is transparent to some wavelengths and absorbs the others.</p>",
        ),
        worked(
            "Explaining what you see through frosted glass",
            "A bathroom window is made of frosted glass. The room is bright in daytime, but nobody outside can see in clearly. Explain both observations. (2 marks)",
            [
                "Frosted glass is <b>translucent</b>: it <b>transmits</b> light, so daylight gets into the room.",
                "The light is <b>scattered</b> in many directions as it passes through, so the rays from each point of an object no longer stay together and no clear image can be seen.",
            ],
        ),
        practice("Transparent, translucent and opaque", [
            choice("aq-wv-trans-q1", "Which word describes a sheet of tracing paper?",
                   ["Transparent", "Translucent", "Opaque", "Specular"], 1,
                   "Light passes through tracing paper, but it is scattered on the way, so you see light and blurred shapes with no clear image."),
            choice("aq-wv-trans-q2", "A torch is shone at a block of material in a dark room. No light comes out of the other side. What does this show about the block?",
                   ["It is transparent", "It is translucent", "It is opaque", "It is a filter"], 2,
                   "An opaque object transmits no light. The light that falls on it is reflected or absorbed."),
            written("aq-wv-trans-q3", "Give one similarity and one difference between a transparent object and a translucent object. (2)",
                    marks(["Similarity: both <b>transmit</b> light.",
                           "Difference: a translucent object <b>scatters</b> the light as it passes through, so you cannot see clearly through it. A transparent object lets the light pass straight through, so you can."]), lines=3),
            written("aq-wv-trans-q4", "A gardener paints the glass of a greenhouse with a thin white wash for the summer. The plants inside still grow, but from outside they can only be seen as blurred green shapes. Explain why. (2)",
                    marks(["The painted glass is <b>translucent</b>: it still <b>transmits</b> light, so light reaches the plants.",
                           "The light is <b>scattered</b> as it passes through the wash, so no clear image of the plants is formed."]), lines=3),
            written("aq-wv-trans-q5", "White light falls on an opaque green door. Describe what happens to the light. (2)",
                    marks(["The door <b>reflects</b> green light (the wavelengths of green are the ones reflected most strongly).",
                           "The other wavelengths are <b>absorbed</b>. No light is transmitted, because the door is opaque."]), lines=3),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "colour"
SECTIONS.append(s)

FACTS += [
    fact("What does a transparent object do to light?", "It transmits light without scattering it, so you can see clearly through it.", "aq-transparent-translucent"),
    fact("What does a translucent object do to light?", "It transmits light but scatters it, so you cannot see a clear image through it.", "aq-transparent-translucent"),
    fact("What does an opaque object do to light?", "It transmits none. The light is reflected or absorbed.", "aq-transparent-translucent"),
    fact("Objects that transmit light are either…", "Transparent or translucent.", "aq-transparent-translucent"),
    fact("One example each: transparent, translucent, opaque?", "Window glass; frosted glass or tracing paper; wood or metal.", "aq-transparent-translucent"),
]


# =====================================================================
# W3 · The perfect black body
# =====================================================================

WIEN = 2898.0          # peak wavelength in μm × temperature in K
SECOND = 14388.0       # hc/k in μm K


def planck(wavelength, kelvin):
    return wavelength ** -5 / (exp(SECOND / (wavelength * kelvin)) - 1)


BB_TEMPS = [4000, 5000, 6000]                      # °C, as labelled on the graph
BB_SCALE = 9.4 / planck(WIEN / (BB_TEMPS[-1] + 273), BB_TEMPS[-1] + 273)


def bb_curve(celsius):
    kelvin = celsius + 273
    points = []
    for step in range(0, 39):
        x = round(0.1 + 0.05 * step, 2)
        points.append([x, round(BB_SCALE * planck(x, kelvin), 3)])
    return curve(points)


BB_PEAKS = [round(WIEN / (t + 273), 2) for t in BB_TEMPS]    # 0.68, 0.55, 0.46 μm
BB_STAR_PEAK = 0.6                                           # μm: between the 4000 and 5000 °C peaks
assert BB_PEAKS[1] < BB_STAR_PEAK < BB_PEAKS[0]

BB_GRAPH = graph(
    axis("wavelength in μm", 2, 0.5),
    axis("intensity in arbitrary units", 10, 2),
    [bb_curve(t) for t in BB_TEMPS],
    "Three curves of intensity against wavelength for a black body at 4000, 5000 and 6000 degrees Celsius. Each rises steeply to a peak and falls away slowly. The hotter the body, the higher the whole curve and the shorter the wavelength of its peak: about 0.68, 0.55 and 0.46 micrometres.",
    labels=[label(1.2, 7.4, "top curve: 6000 °C", "start"), label(1.2, 6.6, "middle curve: 5000 °C", "start"), label(1.2, 5.8, "bottom curve: 4000 °C", "start")],
)

s = section(
    "aq-black-body", "nn", "The perfect black body", "4.6.3.1, 4.6.3.2",
    equations=[r"\text{absorbs all the radiation incident on it}", r"\text{reflects none, transmits none}", r"\text{best possible emitter}"],
    blurb="A perfect black body absorbs all of the radiation that falls on it. Because a good absorber is also a good emitter, it is the best possible emitter too. No real object is perfect, but a small hole in a hollow container comes close.",
    tags=["P"],
    checklist=[
        "State what is meant by a perfect black body",
        "Explain why a perfect black body is also the best possible emitter",
        "Explain why a small hole in a hollow container looks black",
        "Use a graph of intensity against wavelength to compare bodies at different temperatures",
    ],
    parts=[
        explain(
            "What the words mean",
            "<p>All objects absorb and emit infrared radiation, whatever their temperature. A <b>perfect black body</b> is the limiting case. You can say what it is in three ways, and they all describe the same object:</p>"
            "<ul><li>it <b>absorbs all of the radiation incident on it</b> (incident means falling on it);</li>"
            "<li>it does <b>not reflect or transmit any</b> radiation;</li>"
            "<li>it is the <b>best possible emitter</b> of radiation.</li></ul>"
            "<p>AQA has asked what is meant by a perfect black body for one mark, and its mark scheme accepted any one of those three statements.</p>"
            "<p><b>Why the best absorber is the best emitter.</b> A good absorber of radiation is also a good emitter. A matt black surface shows both in the "
            "<a href='#aqa-waves/radiation-practical'>required practical on surfaces</a>. A perfect black body absorbs everything, so nothing can emit better at the same temperature.</p>"
            "<p><b>Black does not mean dark.</b> The name is about absorbing. A perfect black body still emits, and how much it emits at each wavelength depends only on its temperature "
            "(<a href='#aqa-waves/thermal-radiation'>Every body radiates: intensity and wavelength</a>). If it is hot enough it glows.</p>"
            "<p><b>Reflected fraction.</b> A question may define a quantity for you, such as the fraction of the incident radiation that a surface reflects. For a perfect black body that fraction is 0, because it reflects nothing.</p>",
        ),
        explain(
            "A small hole in a hollow container",
            diagram(can_svg(), 500, 240, "Light that enters the small hole is reflected many times inside. A little is absorbed at every reflection, so almost none finds its way back out.") +
            "<p>Make a small hole in the side of a closed tin can and the hole looks black, even if the inside of the can is shiny. The explanation has two steps:</p>"
            "<ol><li>Light that goes in through the hole is <b>reflected many times</b> inside the can before it meets the hole again.</li>"
            "<li>At <b>each reflection some of the light (energy) is absorbed</b>, so very little light leaves through the hole.</li></ol>"
            "<p>AQA's mark scheme gave one mark for each of those two steps. The hole absorbs nearly all the radiation that falls on it, so the hole behaves almost like a perfect black body. The can itself does not.</p>",
        ),
        worked(
            "Why an opening looks black",
            "A potter's kiln is a hollow brick box with pale walls inside. When the kiln is cold, the small spy-hole in its door looks black. Explain why. (2 marks)",
            [
                "Light that enters the spy-hole is <b>reflected many times</b> by the walls inside the kiln before it can reach the hole again.",
                "At <b>each reflection some of the light is absorbed</b>, so very little light comes back out of the hole, and the hole looks black.",
                "Check: the answer says <b>many</b> reflections and says that energy is <b>absorbed at each one</b>. Both ideas are needed for both marks.",
            ],
        ),
        practice("The perfect black body", [
            written("aq-wv-bb-q1", "State what is meant by a perfect black body. (1)",
                    marks(["An object that <b>absorbs all of the radiation incident on it</b>. "
                           "(Also correct: an object that does not reflect or transmit any radiation; or an object that is the best possible emitter of radiation.)"]), lines=2),
            choice("aq-wv-bb-q2", "Radiation falls on a perfect black body. How much of it is reflected?",
                   ["All of it", "About half of it", "None of it", "Only the infrared"], 2,
                   "A perfect black body absorbs all the radiation incident on it. It does not reflect or transmit any."),
            choice("aq-wv-bb-q3", "Four objects are at the same temperature. Which emits the most radiation from each square metre of its surface?",
                   ["A shiny silver object", "A white object", "A perfect black body", "A transparent object"], 2,
                   "A good absorber is also a good emitter. A perfect black body is the best possible absorber, so it is the best possible emitter."),
            written("aq-wv-bb-q4", "The windows of an unlit house across the street look black in the daytime, although the walls inside the rooms are painted in pale colours. Explain why. (2)",
                    marks(["Light that enters through a window is <b>reflected many times</b> inside the room before it reaches the window again.",
                           "At <b>each reflection some of the light is absorbed</b>, so very little light leaves through the window."]), lines=3,
                    hint="Treat the room as a hollow container and the window as the small hole."),
            written("aq-wv-bb-q5", "A student says: \"A perfect black body cannot give out any radiation, because it is black.\" Explain why the student is wrong. (2)",
                    marks(["A perfect black body is defined by what it <b>absorbs</b>: all the radiation incident on it.",
                           "A good absorber is also a good <b>emitter</b>, so a perfect black body is the <b>best possible emitter</b>. All bodies emit radiation, whatever their temperature."]), lines=3),
            group("aq-wv-bb-q6",
                  "The graph shows how the intensity of the radiation emitted by a perfect black body depends on wavelength, at three temperatures.",
                  [
                      part("a", written("aq-wv-bb-q6a", "Describe how the distribution of intensity changes as the temperature of the body increases. Use the graph. (3)",
                                        marks(["The intensity of <b>every wavelength</b> increases.",
                                               "The <b>shorter the wavelength, the more rapid</b> the increase in intensity.",
                                               "The <b>peak intensity is at a shorter wavelength</b>."]), lines=4,
                                        hint="Compare the three curves at one wavelength, then at a short and a long wavelength, then look at where each peak is.")),
                      part("b", choice("aq-wv-bb-q6b", "A star emits its maximum intensity at a wavelength of " + fmt(BB_STAR_PEAK) + " μm. Treat the star as a perfect black body. What is the best estimate of its surface temperature?",
                                       ["Below 4000 °C", "Between 4000 °C and 5000 °C", "Between 5000 °C and 6000 °C", "Above 6000 °C"], 1,
                                       "The 4000 °C curve peaks at about " + fmt(BB_PEAKS[0]) + " μm and the 5000 °C curve at about " + fmt(BB_PEAKS[1]) + " μm. A peak at " + fmt(BB_STAR_PEAK) + " μm lies between them, so the temperature lies between 4000 °C and 5000 °C.",
                                       hint="Find the wavelength of the peak of each curve.")),
                      part("c", written("aq-wv-bb-q6c", "A fourth body is at 3000 °C. Describe how its curve would compare with the 4000 °C curve. (2)",
                                        marks(["It would be <b>lower at every wavelength</b> (less intensity).",
                                               "Its <b>peak would be at a longer wavelength</b> (further to the right, beyond " + fmt(BB_PEAKS[0]) + " μm)."]), lines=2)),
                  ],
                  graph=BB_GRAPH),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "thermal-radiation"
SECTIONS.append(s)

FACTS += [
    fact("What is a perfect black body?", "An object that absorbs all of the radiation incident on it. It does not reflect or transmit any.", "aq-black-body"),
    fact("How good an emitter is a perfect black body?", "The best possible. A good absorber is also a good emitter.", "aq-black-body"),
    fact("Why does a small hole in a tin can look black?", "Light going in is reflected many times inside, and some is absorbed at each reflection, so very little comes back out.", "aq-black-body"),
    fact("What fraction of incident radiation does a perfect black body reflect?", "None (0).", "aq-black-body"),
    fact("A black body gets hotter. Three changes to its intensity–wavelength curve?", "The intensity of every wavelength increases; the increase is more rapid at shorter wavelengths; the peak is at a shorter wavelength.", "aq-black-body"),
    fact("Does a perfect black body always look black?", "No. It emits radiation that depends on its temperature, so a hot one glows.", "aq-black-body"),
]


# =====================================================================
# W4 · Required practical 9 through its errors
# =====================================================================

# worked example: four image distances (cm), symmetric about the mean
RW = [23.5, 24.1, 24.9, 24.3]
RW_RANGE = sf(max(RW) - min(RW), 3)
RW_UNC = sf((max(RW) - min(RW)) / 2, 2)
RW_MEAN = sf(sum(RW) / len(RW), 3)
assert abs((max(RW) - RW_MEAN) - RW_UNC) < 1e-9

# the reflection table for the practice group
R_TABLE = [
    (15, [14, 16, 15, 17]),
    (35, [36, 34, 35, 33]),
    (55, [53, 57, 56, 54]),
    (75, [70, 78, 74, 82]),
]
R75 = R_TABLE[3][1]
R75_RANGE = max(R75) - min(R75)
R75_UNC = sf(R75_RANGE / 2, 2)
R75_MEAN = sf(sum(R75) / len(R75), 3)
assert abs((max(R75) - R75_MEAN) - R75_UNC) < 1e-9
R55 = R_TABLE[2][1]
R55_UNC = sf((max(R55) - min(R55)) / 2, 2)

r_rows = "".join(
    "<tr><td>" + str(angle) + "°</td><td>" + ", ".join(str(value) + "°" for value in tests) + "</td></tr>"
    for angle, tests in R_TABLE)
# two columns only: a five-column table is wider than a phone inside a question stem
R_TABLE_HTML = ("<table class='tbl'><tr><th>Angle of incidence</th><th>Angle of reflection in tests 1 to 4</th></tr>"
                + r_rows + "</table>")

# refraction: three readings of the angle of refraction
RF = [31, 35, 39]
RF_MEAN = sf(sum(RF) / len(RF), 3)
RF_UNC = sf((max(RF) - min(RF)) / 2, 2)
assert abs((max(RF) - RF_MEAN) - RF_UNC) < 1e-9

s = section(
    "aq-rp9-errors", "tricky", "Required practical 9: the questions about errors", "4.6.1.3, 4.6.2.2 · RP 9",
    equations=[r"\text{uncertainty} = \pm\dfrac{\text{range}}{2}", r"\text{range} = \text{largest} - \text{smallest}"],
    blurb="Several of AQA's questions on the reflection and refraction practical have been about the quality of the results: what kind of error spread them out, what the student did to cause it, how big the uncertainty is, and whether the results support the conclusion.",
    tags=["P"],
    checklist=[
        "Name the type of error that gives a spread of repeat readings, and suggest a specific cause",
        "Calculate an uncertainty as half the range of the repeat readings",
        "Say whether a set of results supports a conclusion, using values from the table",
        "Explain why readings cannot be recorded to more decimal places than the resolution of the protractor allows",
        "State how to change the apparatus to investigate diffuse reflection",
    ],
    parts=[
        explain(
            "A spread of readings: the type of error and its cause",
            "<p>In this practical you draw a ray diagram several times for the same angle of incidence and measure the angle of reflection (or refraction) each time. The readings never all agree. Two questions follow.</p>"
            "<p><b>What type of error is it?</b> A <b>random</b> error. It makes each reading differ from the true value by a different amount, sometimes above and sometimes below, which is why the repeats are spread out. "
            "AQA's mark schemes gave the mark for \"random\", and one of them said that \"human error\" was insufficient.</p>"
            "<p><b>What did the student do to cause it?</b> Name one specific thing that could come out differently each time:</p>"
            "<ul><li><b>misjudging the centre of the ray</b> when marking it (a ray from a ray box has some width);</li>"
            "<li><b>not putting the mirror or the ray box back in the same position</b> each time;</li>"
            "<li>the student's <b>eye or head not being in the same position</b> for each reading (parallax);</li>"
            "<li>the <b>protractor not being in the correct position</b>.</li></ul>"
            "<p>The answer has to say what went wrong. In AQA's mark schemes \"measuring the angle incorrectly\" was insufficient, because it does not say how. One scheme said the same of \"moving the mirror\", which does not say that the mirror went back in a different place.</p>"
            "<p>A <b>narrow ray</b> reduces the first cause. An AQA mark scheme gave one mark for saying that it is harder to judge where the centre of a wider ray is, and one for saying that this causes a larger uncertainty in the measurements (it allowed \"increasing random errors\").</p>",
        ),
        explain(
            "Uncertainty, resolution and judging a conclusion",
            "<p><b>Uncertainty from repeats.</b> Take the range of the repeat readings (largest minus smallest) and halve it:</p>"
            r"<p>$$\text{uncertainty} = \pm\dfrac{\text{largest} - \text{smallest}}{2}$$</p>"
            "<p>AQA's mark schemes also accepted a second route: calculate the mean, then take the difference between the mean and the reading furthest from it. Show the range or the mean in your working, because that step is the first mark.</p>"
            "<p><b>Resolution.</b> A protractor marked every 1° has a resolution of 1°. It cannot be used to measure to one decimal place, so readings such as 13.2° and 13.6° should not be recorded from it: "
            "the protractor cannot measure the difference between them. Record each reading to the nearest degree.</p>"
            "<p><b>Does the conclusion stand?</b> When a question asks whether you agree with a conclusion such as \"the angle of incidence equals the angle of reflection\", make a judgement and then quote the table. Either line can score:</p>"
            "<table class='tbl'><tr><th>Judgement</th><th>Use of the data</th></tr>"
            "<tr><td>Agree: within experimental accuracy the two angles are the same (or nearly the same).</td><td>Name an angle of incidence where at least one reading of the angle of reflection is exactly equal to it; or calculate a mean and compare it.</td></tr>"
            "<tr><td>Not fully: the angle of reflection is usually a little different from the angle of incidence.</td><td>Name the angle of incidence where the readings are furthest out or most spread.</td></tr></table>"
            "<p><b>Extra evidence</b> for the conclusion means results for <b>angles of incidence not yet measured</b>. AQA's mark scheme allowed a stated new angle, ignored \"repeat the measurements\" and said that changing the mirror was insufficient.</p>"
            "<p><b>Diffuse reflection</b> with the same method: replace the mirror with an <b>irregular reflecting surface</b>. In AQA's mark scheme \"replace the mirror with paper\" was insufficient, and \"use a glass block\" was not accepted.</p>",
        ),
        worked(
            "Uncertainty from four repeats",
            "A student uses a convex lens to form an image on a screen. Without moving the object, the student measures the distance from the lens to the image four times: "
            + ", ".join(fmt(v) + " cm" for v in RW) + ". Calculate the uncertainty in the measurements. (2 marks)",
            [
                "Range $=$ largest $-$ smallest $= " + fmt(max(RW)) + " - " + fmt(min(RW)) + " = " + fmt(RW_RANGE) + "$ cm.",
                r"Uncertainty $= \dfrac{" + fmt(RW_RANGE) + "}{2} = \\pm " + fmt(RW_UNC) + "$ cm.",
                "Check by the other route: the mean is $" + fmt(RW_MEAN) + "$ cm, and the readings furthest from it are $" + fmt(min(RW)) + "$ cm and $" + fmt(max(RW)) + "$ cm, each $" + fmt(RW_UNC) + "$ cm away. The two routes agree here.",
            ],
        ),
        practice("The reflection and refraction practical", [
            group("aq-wv-rp9-q1",
                  "A student shines a ray from a ray box at a plane mirror, draws the ray diagram and measures the angle of reflection. The student does this four times for each angle of incidence. The table shows the results." + R_TABLE_HTML,
                  [
                      part("a", choice("aq-wv-rp9-q1a", "For each angle of incidence the angle of reflection has a range of values. What type of error causes this?",
                                       ["Random error", "Systematic error", "Zero error", "Human error"], 0,
                                       "A random error changes each reading by a different amount, so repeats are spread about the true value. A systematic or zero error would shift every reading the same way. \"Human error\" does not name a type of error.")),
                      part("b", written("aq-wv-rp9-q1b", "Suggest what the student may have done to cause each angle of reflection to have a range of values. (1)",
                                        marks(["Any one specific cause: misjudged where the <b>centre of the ray</b> was when marking it; did <b>not put the mirror (or the ray box) back in the same position</b> each time; "
                                               "did not have the eye in the same position for each reading; did not place the protractor in the correct position."]), lines=2,
                                        hint="Say exactly what was done differently from one test to the next.")),
                      part("c", numeric("aq-wv-rp9-q1c", "Calculate the uncertainty in the angle of reflection when the angle of incidence is 75°.",
                                        R75_UNC, "°", "Half the range of the four readings.",
                                        ["Readings: " + ", ".join(str(v) + "°" for v in R75) + ".",
                                         "Range $= " + str(max(R75)) + " - " + str(min(R75)) + " = " + str(R75_RANGE) + "$°",
                                         r"Uncertainty $= \dfrac{" + str(R75_RANGE) + "}{2} = \\pm " + fmt(R75_UNC) + "$°",
                                         "(Or: mean $= " + fmt(R75_MEAN) + "$°, and the furthest reading is $" + fmt(R75_UNC) + "$° from it.)"])),
                      part("d", written("aq-wv-rp9-q1d", "The student concludes that the angle of incidence is equal to the angle of reflection. Explain whether you agree. Use values from the table. (2)",
                                        marks(["A judgement: within experimental accuracy the angle of reflection <b>is the same as</b> (or nearly the same as) the angle of incidence. "
                                               "(Also a fair judgement: the angle of reflection is usually a little different from the angle of incidence.)",
                                               "Data to support it: at 15° and at 35° one of the four readings is exactly equal to the angle of incidence; or the mean at 55° is 55°; or at 75° the readings are spread from 70° to 82°, much more than at the other angles."]), lines=4)),
                      part("e", written("aq-wv-rp9-q1e", "State what extra evidence the student could collect to support the conclusion. (1)",
                                        marks(["Results for <b>angles of incidence that have not been measured yet</b>, for example 25°, 45° and 65°."]), lines=2)),
                      part("f", written("aq-wv-rp9-q1f", "State one change to the apparatus that would let the student use the same method to investigate diffuse reflection. (1)",
                                        marks(["Replace the mirror with an <b>irregular (rough) reflecting surface</b>."]), lines=2)),
                  ]),
            numeric("aq-wv-rp9-q2", "In the refraction part of the practical a student measures the angle of refraction three times for one angle of incidence: " + ", ".join(str(v) + "°" for v in RF) + ". Calculate the uncertainty in the angle of refraction.",
                    RF_UNC, "°", "Find the range, then halve it.",
                    ["Range $= " + str(max(RF)) + " - " + str(min(RF)) + " = " + str(max(RF) - min(RF)) + "$°",
                     r"Uncertainty $= \dfrac{" + str(max(RF) - min(RF)) + "}{2} = \\pm " + fmt(RF_UNC) + "$°",
                     "(Or: mean $= " + fmt(RF_MEAN) + "$°, and $" + str(max(RF)) + " - " + fmt(RF_MEAN) + " = " + fmt(RF_UNC) + "$°.)"]),
            written("aq-wv-rp9-q3", "A student uses a protractor marked every 1° and records three angles of refraction as 13.2°, 13.6° and 12.9°. Explain why the student should not have recorded the results in this way. (2)",
                    marks(["The <b>resolution</b> of the protractor is 1°.",
                           "So it <b>cannot be used to measure to one decimal place</b>: it cannot measure the difference between these readings."]), lines=3),
            written("aq-wv-rp9-q4", "A ray box can be fitted with a wide slit or a narrow slit. Explain why the narrow slit gives better results. (2)",
                    marks(["It is <b>harder to judge where the centre of a wider ray is</b> (so a narrow ray can be marked more exactly).",
                           "A wide ray causes a <b>larger uncertainty</b> in the measured angles (larger random errors)."]), lines=3),
            choice("aq-wv-rp9-q5", "A student measures the angle of reflection four times for an angle of incidence of 40°. The readings are 43°, 43°, 44° and 43°. Which describes the readings?",
                   ["Precise but not accurate", "Accurate but not precise", "Accurate and precise", "Neither accurate nor precise"], 0,
                   "The four readings cluster closely, so they are precise. They are all about 3° above the angle of incidence, so they are not accurate. A shift of every reading in the same direction is a systematic error, for example a protractor that was not lined up with the normal."),
        ]),
    ],
)
s["subtopic"] = ["s1", "s2"]
s["after"] = "ray-practical"
SECTIONS.append(s)

FACTS += [
    fact("Repeat readings of an angle are spread out. What type of error?", "Random error.", "aq-rp9-errors"),
    fact("Two specific causes of the spread in the reflection practical?", "Misjudging the centre of the ray; not putting the mirror or the ray box back in the same position.", "aq-rp9-errors"),
    fact("How do you calculate an uncertainty from repeat readings?", "Half the range: (largest − smallest) ÷ 2, written with a ± sign.", "aq-rp9-errors"),
    fact("Why can a protractor marked in degrees not give a reading of 13.6°?", "Its resolution is 1°, so it cannot measure to one decimal place.", "aq-rp9-errors"),
    fact("Extra evidence to support the law of reflection?", "Results for angles of incidence that have not been measured yet.", "aq-rp9-errors"),
    fact("How do you change the reflection practical to study diffuse reflection?", "Replace the mirror with an irregular reflecting surface.", "aq-rp9-errors"),
    fact("Why use a narrow ray?", "It is harder to judge where the centre of a wider ray is, which gives a larger uncertainty.", "aq-rp9-errors"),
]


# =====================================================================
# W5 · Required practical 10: risk, precision and resolution
# =====================================================================

LW = [("Matt black", 74.6), ("Shiny black", 72.4), ("Matt white", 71.8), ("Shiny silver", 33.6)]
LW_ROUNDED = [(name, int(round(value))) for name, value in LW]
assert LW_ROUNDED[1][1] == LW_ROUNDED[2][1]

LP = [("Matt black", 70.9), ("Shiny black", 69.2), ("Matt white", 68.7), ("Shiny silver", 30.4)]
LP_ROUNDED = [(name, int(round(value))) for name, value in LP]
assert LP_ROUNDED[1][1] == LP_ROUNDED[2][1]


def cube_table(rows):
    html = "<table class='tbl'><tr><th>Type of surface</th><th>Detector reading in °C</th></tr>"
    for name, value in rows:
        html += "<tr><td>" + name + "</td><td>" + fmt(value) + "</td></tr>"
    return html + "</table>"


s = section(
    "aq-rp10-quality", "tricky", "Required practical 10: risk, precision and resolution", "4.6.2.2 · RP 10",
    blurb="Around the Leslie cube AQA asks about the experiment as an experiment: how to cut the risk from boiling water, what must be kept the same, what would show the readings are precise, and what a coarser detector would do to the conclusion.",
    checklist=[
        "Suggest a sensible way to reduce the risk from the boiling water",
        "State the control variable: the distance between each side of the cube and the detector",
        "Explain why one reading for each surface cannot show that the detector is precise",
        "Explain how the resolution of the detector affects a conclusion drawn from two close readings",
    ],
    parts=[
        explain(
            "Four questions about the experiment",
            "<p>The method is in <a href='#aqa-waves/radiation-practical'>Required practical: how a surface affects radiation</a>: a hollow metal cube with four different vertical sides is filled with boiling water, "
            "and an infrared detector is pointed at each side in turn.</p>"
            "<table class='tbl'><tr><th>Question</th><th>What to write</th><th>What does not answer it</th></tr>"
            "<tr><td>Boiling water is a hazard. How could the <b>risk of harm</b> be reduced?</td>"
            "<td>A practical step that makes a scald less likely: <b>do the experiment standing up</b>; use <b>slightly cooler</b> water; <b>do not touch the hot cube</b>.</td>"
            "<td>\"Use cold water\": the experiment would no longer work. An AQA mark scheme did not accept it. It said \"pour the water in carefully\" was insufficient and it ignored goggles and gloves.</td></tr>"
            "<tr><td>What is the <b>control variable</b>?</td>"
            "<td>The <b>distance between each side of the cube and the infrared detector</b>.</td>"
            "<td>The type of surface (that is what you change) and the detector reading (that is what you measure).</td></tr>"
            "<tr><td>Why can the four readings not show that the detector is <b>precise</b>?</td>"
            "<td>The measurement for each surface has <b>not been repeated</b>, so there is nothing to show that repeat readings <b>cluster closely</b>.</td>"
            "<td>Repeating \"to find a mean\", \"to spot anomalies\" or \"to make it more accurate\". Those are reasons to repeat, but they are not what precise means. An AQA mark scheme did not accept them.</td></tr>"
            "<tr><td>How would a detector with a <b>coarser resolution</b> affect the conclusion?</td>"
            "<td>Work out what the detector would read for each surface. If two readings become the same, the experiment can no longer tell those two surfaces apart, so a conclusion that ranks them cannot be made.</td>"
            "<td>\"The conclusion is wrong\" without the readings. An AQA mark scheme said that was insufficient.</td></tr></table>"
            "<p><b>Why standing up?</b> If the cube is knocked over, a student who is standing can step back. A seated student gets the water in the lap.</p>"
            "<p><b>Resolution</b> is the smallest change in a quantity that an instrument can show. A detector with a resolution of 1 °C shows 72.4 °C and 71.8 °C both as 72 °C.</p>",
        ),
        worked(
            "What a coarser detector does to the conclusion",
            "A student fills a Leslie cube with boiling water and points an infrared detector at each side. The detector has a resolution of 0.1 °C." + cube_table(LW) +
            "The student concludes: \"A black surface always emits more infrared radiation than a white surface.\" Explain how using a detector with a resolution of 1 °C would have affected the conclusion. (2 marks)",
            [
                "Round each reading to the nearest 1 °C, as the coarser detector would show it: " + ", ".join(name.lower() + " " + str(value) for name, value in LW_ROUNDED) + ".",
                "The shiny black and the matt white sides would <b>both read " + str(LW_ROUNDED[1][1]) + " °C</b>.",
                "So the matt white side would appear to emit <b>the same amount</b> of infrared as the shiny black side, and the student <b>could not conclude</b> that a black surface always emits more than a white one.",
            ],
        ),
        practice("Risk, precision and resolution", [
            group("aq-wv-rp10-q1",
                  "A different student does the same experiment with another cube and a detector that has a resolution of 0.1 °C. The table shows the readings." + cube_table(LP),
                  [
                      part("a", written("aq-wv-rp10-q1a", "The cube is filled with boiling water. Suggest one way to reduce the risk of harm. (1)",
                                        marks(["Any one sensible practical step: do the experiment <b>standing up</b>; use <b>slightly cooler</b> water; <b>do not touch</b> the hot cube."]), lines=2)),
                      part("b", choice("aq-wv-rp10-q1b", "What is the control variable in this investigation?",
                                       ["The type of surface", "The reading on the detector", "The distance between each side of the cube and the detector", "The colour of the detector"], 2,
                                       "The type of surface is what is changed and the reading is what is measured. The detector must be the same distance from every side, or a side could read higher only because the detector was closer to it.")),
                      part("c", written("aq-wv-rp10-q1c", "Give the reason why these four readings cannot be used to show that the detector gives precise readings. (1)",
                                        marks(["The measurement for each surface has <b>not been repeated</b>, so there is no set of repeat readings to show that they <b>cluster closely</b>."]), lines=2)),
                      part("d", numeric("aq-wv-rp10-q1d", "A detector with a resolution of 1 °C is used in place of this one. What would it read for the shiny black side?",
                                        LP_ROUNDED[1][1], "°C", "Round the reading to the nearest whole degree.",
                                        ["The shiny black side read " + fmt(LP[1][1]) + " °C on the detector with a resolution of 0.1 °C.",
                                         "A detector with a resolution of 1 °C shows the nearest whole degree.",
                                         "It would read " + str(LP_ROUNDED[1][1]) + " °C."], tolerance=0.001)),
                      part("e", written("aq-wv-rp10-q1e", "The student concludes: \"A shiny black surface emits more infrared radiation than a matt white surface.\" Explain how using the detector with a resolution of 1 °C would have affected this conclusion. (2)",
                                        marks(["The student <b>could not make this conclusion</b>: the matt white surface would appear to emit the same amount of infrared as the shiny black surface.",
                                               "The readings for the shiny black and the matt white sides would <b>both be " + str(LP_ROUNDED[1][1]) + " °C</b>."]), lines=3)),
                  ]),
            choice("aq-wv-rp10-q2", "A student measures the reading for the matt black side five times and gets five values that are very close together. What does this show about the readings?",
                   ["They are precise", "They are accurate", "They have a high resolution", "They have no systematic error"], 0,
                   "Precise measurements are ones where repeat readings cluster closely. Whether they are close to the true value (accurate) is a different question."),
            written("aq-wv-rp10-q3", "A student moves the detector closer to the cube when measuring the shiny silver side, because the reading was low. Explain why the results can no longer be compared fairly. (2)",
                    marks(["The <b>distance between the side of the cube and the detector</b> is the control variable and it has been changed.",
                           "The reading depends on the distance as well as on the surface, so a difference in the readings could be caused by the distance and not by the type of surface."]), lines=3),
            choice("aq-wv-rp10-q4", "Which change would reduce the risk of harm from the boiling water and still let the experiment work?",
                   ["Filling the cube with cold water", "Doing the experiment standing up", "Moving the detector further away", "Using a detector with a higher resolution"], 1,
                   "Standing up means you can move away quickly if the cube is knocked over. Cold water removes the hazard but the sides would then emit too little infrared to compare. The detector changes do nothing about the hazard."),
        ]),
    ],
)
s["subtopic"] = ["s2"]
s["after"] = "radiation-practical"
SECTIONS.append(s)

FACTS += [
    fact("Leslie cube: one way to reduce the risk from the boiling water?", "Do the experiment standing up (or use slightly cooler water, or do not touch the hot cube).", "aq-rp10-quality"),
    fact("Leslie cube: the control variable?", "The distance between each side of the cube and the infrared detector.", "aq-rp10-quality"),
    fact("What would show that a detector gives precise readings?", "Repeat readings for the same surface that cluster closely.", "aq-rp10-quality"),
    fact("What is the resolution of an instrument?", "The smallest change in the quantity that it can show.", "aq-rp10-quality"),
    fact("Two readings, 72.4 °C and 71.8 °C, on a detector with a resolution of 1 °C?", "Both read 72 °C, so the two surfaces cannot be told apart.", "aq-rp10-quality"),
]


# =====================================================================
# W6 · The P–S time gap, and reading an ultrasound trace
# =====================================================================

# worked example: the gap at two distances
PW_VP, PW_VS, PW_D = 6.0, 3.6, 360              # km/s, km/s, km
PW_TP = sf(PW_D / PW_VP, 3)
PW_TS = sf(PW_D / PW_VS, 3)
PW_GAP = sf(PW_TS - PW_TP, 3)
PW_GAP2 = sf(2 * PW_D / PW_VS - 2 * PW_D / PW_VP, 3)
assert PW_GAP2 == 2 * PW_GAP

# practice: the gap at one station, then the distance of another
PQ_VP, PQ_VS, PQ_D = 5.0, 3.0, 450
PQ_TP = sf(PQ_D / PQ_VP, 3)
PQ_TS = sf(PQ_D / PQ_VS, 3)
PQ_GAP = sf(PQ_TS - PQ_TP, 3)
PQ_GAP_B = 150
PQ_D_B = sf(PQ_D * PQ_GAP_B / PQ_GAP, 4)

# S-wave wavelength with a km/s conversion
SW_F, SW_V_KM = 2.5, 3.2
SW_LAMBDA = sf(SW_V_KM * 1000 / SW_F, 3)

# ultrasound traces
UW_V, UW_BASE, UW_FIRST, UW_SECOND = 5900, 5, 1, 6          # m/s, μs per division, divisions
UW_DIVS = UW_SECOND - UW_FIRST
UW_T = UW_DIVS * UW_BASE
UW_FULL = 0.5 * UW_V * UW_T * 1e-6
UW_D = sf(UW_FULL, 2)

UQ_V, UQ_BASE, UQ_FIRST, UQ_SECOND = 4700, 4, 2, 8
UQ_DIVS = UQ_SECOND - UQ_FIRST
UQ_T = UQ_DIVS * UQ_BASE
UQ_FULL = 0.5 * UQ_V * UQ_T * 1e-6
UQ_D = sf(UQ_FULL, 2)
UQ_NOT_HALVED = sf(UQ_V * UQ_T * 1e-6, 2)

SN_V, SN_BASE, SN_FIRST, SN_SECOND = 1500, 20, 1, 5          # m/s, ms per division
SN_T = (SN_SECOND - SN_FIRST) * SN_BASE
SN_D = sf(0.5 * SN_V * SN_T * 1e-3, 3)

s = section(
    "aq-ps-gap-trace", "tricky", "The P–S time gap, and reading an ultrasound trace", "4.6.1.5",
    equations=[r"s = vt", r"\text{distance to earthquake} \propto \text{time between P and S arriving}", r"\text{depth} = \tfrac{1}{2} \times v \times t"],
    blurb="Two cases where the time comes from an instrument, not from the question. A seismometer records a P-wave and then an S-wave, and the gap between them gives the distance to the earthquake. An oscilloscope shows two ultrasound pulses, and the gap between them gives a depth.",
    tags=["H", "P"],
    checklist=[
        "Describe how the time between the P-wave and the S-wave arriving depends on the distance to the earthquake",
        "Use a known time gap and distance to find another distance",
        "Read the time between two pulses from a trace: divisions × time for each division",
        "Calculate a depth from a trace, converting μs or ms and halving",
    ],
    parts=[
        explain(
            "P first, S second: what the gap tells you",
            "<p>An earthquake sends out P-waves and S-waves at the same moment. P-waves travel faster, so at any seismometer the P-wave arrives first and the S-wave arrives later "
            "(what each wave is, and where it can travel, is in <a href='#aqa-waves/seismic'>Seismic waves and what they tell us about the Earth</a>).</p>"
            "<p>Close to the earthquake the S-wave is only a little behind. Further away it has had longer to fall behind. If each wave keeps to a steady speed:</p>"
            "<ul><li>the time for each wave to arrive is $t = \\dfrac{s}{v}$, so both times are proportional to the distance $s$;</li>"
            "<li>so the <b>time between the two waves arriving is directly proportional to the distance</b> from the earthquake to the seismometer.</li></ul>"
            "<p>AQA asked for this relationship for two marks. Its mark scheme gave both marks for saying that the distance is directly proportional to the time between the two waves arriving, "
            "and one mark for saying only that a greater distance means a greater time, or that there is a positive correlation. \"Directly proportional\" is the stronger statement: double the distance, double the gap.</p>"
            "<p>This is how a seismometer station finds how far away an earthquake was without knowing when it happened: it only needs the gap.</p>"
            "<p><b>Units.</b> Seismic speeds are usually given in km/s. Use km with km/s to get a time in seconds, or convert to m/s ($\\times 1000$) when a wavelength in metres is wanted from $v = f\\lambda$. "
            "In an AQA mark scheme for a wavelength calculation, a speed left in km/s still earned the substitution and rearrangement marks; only the final answer mark needed the converted value.</p>",
        ),
        worked(
            "The gap at one distance and at double the distance",
            "P-waves travel at " + fmt(PW_VP) + " km/s and S-waves at " + fmt(PW_VS) + " km/s through the rock near an earthquake. Calculate the time between the P-wave and the S-wave arriving at a seismometer "
            + fmt(PW_D) + " km away, and at one " + fmt(2 * PW_D) + " km away.",
            [
                "P-wave: $t = \\dfrac{s}{v} = \\dfrac{" + fmt(PW_D) + "}{" + fmt(PW_VP) + "} = " + fmt(PW_TP) + "$ s. (km divided by km/s gives seconds.)",
                "S-wave: $t = \\dfrac{" + fmt(PW_D) + "}{" + fmt(PW_VS) + "} = " + fmt(PW_TS) + "$ s.",
                "Time between them $= " + fmt(PW_TS) + " - " + fmt(PW_TP) + " = " + fmt(PW_GAP) + "$ s.",
                "At " + fmt(2 * PW_D) + " km both travel times double, so the gap doubles: $" + fmt(PW_GAP2) + "$ s. Twice the distance gives twice the gap, which is what directly proportional means.",
            ],
        ),
        explain(
            "Reading the time from an ultrasound trace",
            diagram(trace_svg(UW_FIRST, UW_SECOND, str(UW_BASE) + " μs"), 480, 230,
                    "The screen of an oscilloscope connected to an ultrasound probe on a steel block. The first pulse is the one sent into the block. The second is its reflection from a crack.") +
            "<p>Ultrasound is partly reflected at a boundary, such as a crack inside a metal block. A probe on the surface sends in a pulse and detects the reflection, and both pulses appear on a screen "
            "(the idea, and the halving, are in <a href='#aqa-waves/echo-distances'>Echoes and ultrasound: the distance is half</a>). The new skill is getting the time from the screen:</p>"
            "<ol><li><b>Count the divisions</b> between the start of the transmitted pulse and the start of the reflected pulse.</li>"
            "<li><b>Multiply by the time for each division</b> (printed beside the screen, often in μs).</li>"
            "<li><b>Convert</b>: 1 μs $= 1 \\times 10^{-6}$ s; 1 ms $= 1 \\times 10^{-3}$ s.</li>"
            "<li>The pulse went to the crack and back, so <b>depth</b> $= \\tfrac{1}{2} \\times v \\times t$.</li>"
            "<li>Round as the question asks (often 2 significant figures).</li></ol>"
            "<p>AQA set this for four marks: one for the time from the trace, one for the substitution with the half, one for the calculated value and one for rounding it to 2 significant figures. "
            "Its mark scheme gave three of the four marks to an answer that was correct except for the halving, and it let the later marks be scored when the squares were miscounted. So show every line.</p>",
        ),
        worked(
            "Depth of a crack from the trace",
            "The diagram shows the screen of an oscilloscope connected to an ultrasound probe on a steel block."
            + diagram(trace_svg(UW_FIRST, UW_SECOND, str(UW_BASE) + " μs"), 480, 230, "The transmitted pulse and the pulse reflected from a crack in the steel block.")
            + "Each division on the time axis is " + str(UW_BASE) + " μs. Ultrasound travels at " + str(UW_V) + " m/s in steel. Determine the depth of the crack below the surface. Give your answer to 2 significant figures. (4 marks)",
            [
                "The pulses start at division " + str(UW_FIRST) + " and division " + str(UW_SECOND) + ": " + str(UW_DIVS) + " divisions apart.",
                "Time $= " + str(UW_DIVS) + " \\times " + str(UW_BASE) + " = " + str(UW_T) + "$ μs $= " + str(UW_T) + " \\times 10^{-6}$ s.",
                "Depth $= \\tfrac{1}{2} \\times v \\times t = \\tfrac{1}{2} \\times " + str(UW_V) + " \\times " + str(UW_T) + " \\times 10^{-6} = " + fmt(sf(UW_FULL, 4)) + "$ m.",
                "To 2 significant figures: $" + fmt(UW_D) + "$ m.",
            ],
        ),
        practice("Time gaps and traces", [
            written("aq-wv-ps-q1", "A P-wave and an S-wave from the same earthquake arrive at a seismometer at different times. Describe the relationship between the distance from the earthquake to the seismometer and the time between the two waves arriving. (2)",
                    marks(["The distance is <b>directly proportional</b> to the time between the two waves arriving (worth both marks).",
                           "One mark only for: the greater the distance, the greater the time between them."]), lines=2),
            choice("aq-wv-ps-q2", "Seismometer X records a gap of 20 s between the P-wave and the S-wave from an earthquake. Seismometer Y records a gap of 60 s from the same earthquake. How do their distances from the earthquake compare?",
                   ["Y is three times as far away as X", "Y is one third as far away as X", "Y is 40 km further away than X", "They are the same distance away"], 0,
                   "The gap is directly proportional to the distance. Three times the gap means three times the distance."),
            group("aq-wv-ps-q3",
                  "P-waves travel at " + fmt(PQ_VP) + " km/s and S-waves at " + fmt(PQ_VS) + " km/s through the rock in one region. Seismometer A is " + fmt(PQ_D) + " km from an earthquake.",
                  [
                      part("a", numeric("aq-wv-ps-q3a", "Calculate the time between the P-wave and the S-wave arriving at seismometer A.",
                                        PQ_GAP, "s", "Find each travel time with $t = \\dfrac{s}{v}$, then subtract.",
                                        ["P-wave: $t = \\dfrac{" + fmt(PQ_D) + "}{" + fmt(PQ_VP) + "} = " + fmt(PQ_TP) + "$ s",
                                         "S-wave: $t = \\dfrac{" + fmt(PQ_D) + "}{" + fmt(PQ_VS) + "} = " + fmt(PQ_TS) + "$ s",
                                         "Time between them $= " + fmt(PQ_TS) + " - " + fmt(PQ_TP) + " = " + fmt(PQ_GAP) + "$ s"])),
                      part("b", numeric("aq-wv-ps-q3b", "Seismometer B records a time of " + str(PQ_GAP_B) + " s between the two waves from the same earthquake. Calculate the distance from the earthquake to seismometer B.",
                                        PQ_D_B, "km", "The distance is directly proportional to the time gap. Use your answer to part (a).",
                                        ["At A: " + fmt(PQ_D) + " km gives a gap of " + fmt(PQ_GAP) + " s.",
                                         "Distance is directly proportional to the gap, so distance to B $= " + fmt(PQ_D) + " \\times \\dfrac{" + str(PQ_GAP_B) + "}{" + fmt(PQ_GAP) + "}$",
                                         "Distance to B $= " + fmt(PQ_D_B) + "$ km"])),
                  ]),
            numeric("aq-wv-ps-q4", "An S-wave has a frequency of " + fmt(SW_F) + " Hz and travels at " + fmt(SW_V_KM) + " km/s. Calculate its wavelength in metres.",
                    SW_LAMBDA, "m", "Convert km/s to m/s first, then rearrange $v = f\\lambda$.",
                    ["$v = " + fmt(SW_V_KM) + "$ km/s $= " + fmt(SW_V_KM * 1000) + "$ m/s",
                     "$v = f\\lambda$, so $\\lambda = \\dfrac{v}{f} = \\dfrac{" + fmt(SW_V_KM * 1000) + "}{" + fmt(SW_F) + "}$",
                     "$\\lambda = " + fmt(SW_LAMBDA) + "$ m"]),
            group("aq-wv-ps-q5",
                  "An ultrasound probe is placed on a brass bar to look for a crack. The diagram shows the screen. Each division on the time axis is " + str(UQ_BASE) + " μs. Ultrasound travels at " + str(UQ_V) + " m/s in brass."
                  + diagram(trace_svg(UQ_FIRST, UQ_SECOND, str(UQ_BASE) + " μs"), 480, 230, "The transmitted pulse and the pulse reflected from the crack."),
                  [
                      part("a", choice("aq-wv-ps-q5a", "What is the time between the transmitted pulse and the reflected pulse, in seconds?",
                                       ["$2.4 \\times 10^{-5}$ s", "$2.4 \\times 10^{-6}$ s", "$2.4 \\times 10^{-2}$ s", "$6 \\times 10^{-6}$ s"], 0,
                                       "The pulses are " + str(UQ_DIVS) + " divisions apart: $" + str(UQ_DIVS) + " \\times " + str(UQ_BASE) + " = " + str(UQ_T) + "$ μs. One microsecond is $1 \\times 10^{-6}$ s, so $" + str(UQ_T) + "$ μs $= 2.4 \\times 10^{-5}$ s.",
                                       hint="Count the divisions between the two pulses, multiply by the time for one division, then convert from μs.")),
                      part("b", numeric("aq-wv-ps-q5b", "Determine the depth of the crack below the surface of the bar. Give your answer in metres to 2 significant figures.",
                                        UQ_D, "m", "The pulse travels to the crack and back, so depth $= \\tfrac{1}{2} \\times v \\times t$. Round to 2 significant figures.",
                                        ["Time $= " + str(UQ_T) + "$ μs $= " + str(UQ_T) + " \\times 10^{-6}$ s",
                                         "Depth $= \\tfrac{1}{2} \\times v \\times t = \\tfrac{1}{2} \\times " + str(UQ_V) + " \\times " + str(UQ_T) + " \\times 10^{-6}$",
                                         "Depth $= " + fmt(sf(UQ_FULL, 4)) + "$ m",
                                         "To 2 significant figures: $" + fmt(UQ_D) + "$ m"], tolerance=0.005)),
                      part("c", choice("aq-wv-ps-q5c", "A student works out the depth of this crack as " + fmt(UQ_NOT_HALVED) + " m. Which mistake has the student made?",
                                       ["Did not halve the distance", "Did not convert from μs", "Miscounted the divisions", "Used the speed of sound in air"], 0,
                                       "$" + str(UQ_V) + " \\times " + str(UQ_T) + " \\times 10^{-6}$ is the distance to the crack and back. The depth is half of it.")),
                  ]),
            numeric("aq-wv-ps-q6", "A boat's echo sounder shows the transmitted pulse at division " + str(SN_FIRST) + " and the pulse reflected from the sea bed at division " + str(SN_SECOND)
                    + " of its screen. Each division is " + str(SN_BASE) + " ms. Sound travels at " + str(SN_V) + " m/s in sea water. Calculate the depth of the water.",
                    SN_D, "m", "Divisions apart × time for one division gives the time in ms. Convert to seconds, then halve the distance.",
                    ["Divisions apart $= " + str(SN_SECOND) + " - " + str(SN_FIRST) + " = " + str(SN_SECOND - SN_FIRST) + "$, so time $= " + str(SN_SECOND - SN_FIRST) + " \\times " + str(SN_BASE) + " = " + str(SN_T) + "$ ms $= " + fmt(SN_T / 1000) + "$ s",
                     "Depth $= \\tfrac{1}{2} \\times v \\times t = \\tfrac{1}{2} \\times " + str(SN_V) + " \\times " + fmt(SN_T / 1000) + "$",
                     "Depth $= " + fmt(SN_D) + "$ m"]),
        ]),
    ],
)
s["subtopic"] = ["s1"]
s["after"] = "seismic"
SECTIONS.append(s)

FACTS += [
    fact("Which arrives first at a seismometer, the P-wave or the S-wave?", "The P-wave. It travels faster.", "aq-ps-gap-trace"),
    fact("How does the time between the P-wave and the S-wave arriving depend on the distance to the earthquake?", "The distance is directly proportional to the time between them arriving.", "aq-ps-gap-trace"),
    fact("A seismometer twice as far from an earthquake records a P–S gap that is…", "Twice as long.", "aq-ps-gap-trace"),
    fact("How do you get a time from an oscilloscope trace?", "Count the divisions between the two pulses and multiply by the time for each division.", "aq-ps-gap-trace"),
    fact("Depth of a crack from an ultrasound trace?", r"Depth $= \tfrac{1}{2} \times v \times t$, because the pulse goes to the crack and back.", "aq-ps-gap-trace"),
    fact("1 μs in seconds? 1 ms in seconds?", r"$1 \times 10^{-6}$ s; $1 \times 10^{-3}$ s.", "aq-ps-gap-trace"),
]


# =====================================================================
# W7 · Clouds at night and the Earth's temperature
# =====================================================================

AL_INCIDENT, AL_REFLECTED = 400, 340             # W on each square metre of fresh snow
AL_SNOW = sf(AL_REFLECTED / AL_INCIDENT, 2)
AL_SEA = 0.06
AL_SEA_ABSORBED = sf((1 - AL_SEA) * AL_INCIDENT, 3)

BAL_GRAPH = graph(
    axis("year", 2000, 50, mn=1800),
    axis("rate of energy transfer in arbitrary units", 102, 2, mn=94),
    [
        line([[1800, 100], [2000, 100]]),
        line([[1800, 100], [1850, 100], [1900, 99.4], [1950, 98.4], [2000, 97]]),
    ],
    "Two lines against year from 1800 to 2000. The radiation absorbed from space stays level at 100 units. The radiation emitted into space is 100 units until 1850 and then falls to 97 units by 2000.",
    labels=[label(1990, 100.6, "absorbed from space", "end"), label(1990, 96.2, "emitted into space", "end")],
)

s = section(
    "aq-clouds-night", "tricky", "Clouds at night and the Earth's temperature", "4.6.3.2",
    equations=[r"\text{emits more than it absorbs} \rightarrow \text{cools}", r"\text{absorbs more than it emits} \rightarrow \text{warms}"],
    blurb="The same radiation balance, used on weather and climate. At night the ground emits more radiation than it absorbs, so it cools; cloud sends some of that radiation back. Over two centuries the Earth has emitted a little less than it absorbs, so it has warmed.",
    tags=["H", "P"],
    checklist=[
        "Explain why the Earth's surface cools at night, by comparing radiation emitted with radiation absorbed",
        "Explain why a cloudy night stays warmer than a clear night",
        "Use a given definition, such as the fraction of radiation a surface reflects, in an explanation",
        "Use a graph of radiation absorbed and emitted to explain a change in the Earth's temperature",
    ],
    parts=[
        explain(
            "A clear night and a cloudy night",
            diagram(night_svg(), 520, 256, "At night the surface emits infrared radiation. Under a clear sky (A) most of it goes into space. Under thick cloud (B) much of it is reflected back towards the surface.") +
            "<p>The rule is the one in <a href='#aqa-waves/thermal-balance'>Radiate what you absorb: constant temperature and the Earth</a>: "
            "a body that emits radiation faster than it absorbs radiation cools down. Apply it to the ground and the air just above it.</p>"
            "<p><b>At night</b> no radiation arrives from the Sun, but the warm surface keeps emitting infrared. So <b>more radiation is emitted from the Earth than is absorbed from space</b>, and the surface and the air above it cool.</p>"
            "<p><b>Cloud reflects radiation.</b> Under thick cloud, much of the radiation the surface emits is reflected back towards the Earth and absorbed again. "
            "Under a clear sky there is nothing to send it back, so <b>a larger proportion of the radiation is emitted into space</b>. The air under the clear sky cools faster.</p>"
            "<p>AQA set this for three marks and its mark scheme gave one for each of those three points: more is emitted than absorbed at night; cloud reflects radiation; "
            "where there is no cloud a larger proportion is emitted into space.</p>"
            "<p><b>In the daytime the same cloud works the other way.</b> It reflects radiation from the Sun back into space before it reaches the ground, so less is absorbed and a cloudy day is cooler than a clear one. "
            "Say which radiation you mean: from the Sun coming down, or from the surface going up.</p>",
        ),
        explain(
            "When the question defines a new quantity",
            "<p>These questions often start by defining something you have not met and then ask you to use it. One AQA question defined the <b>albedo</b> of an object: a measure of how much of the Sun's radiation the object reflects, "
            "compared with the total that falls on it. A perfect reflector has an albedo of 1.0 and a perfect absorber has an albedo of 0.0. You are not expected to know the word, only to use the definition:</p>"
            "<table class='tbl'><tr><th>Surface</th><th>Fraction reflected</th><th>What that means</th></tr>"
            "<tr><td>a <a href='#aqa-waves/aq-black-body'>perfect black body</a></td><td>0</td><td>absorbs all the radiation incident on it</td></tr>"
            "<tr><td>the Earth's surface, on average</td><td>about 0.3</td><td>absorbs most of what reaches it</td></tr>"
            "<tr><td>thick cloud</td><td>0.6 to 0.9</td><td>reflects most of what reaches it</td></tr></table>"
            "<p>Thick cloud is a good reflector, and it reflects from both sides: sunlight from above, and the surface's own radiation from below.</p>",
        ),
        explain(
            "The Earth over two hundred years",
            "<p>The temperature of the Earth depends on the rate at which it absorbs radiation, the rate at which it emits radiation, and how much is reflected into space. "
            "When a graph or diagram shows these, compare them at the start and at the end:</p>"
            "<ol><li><b>State the change</b>: the temperature has increased (or decreased).</li>"
            "<li><b>Then</b>: the radiation absorbed from space was equal to the radiation emitted into space, so the temperature was constant.</li>"
            "<li><b>Now</b>: less radiation is emitted than is absorbed, so there is a <b>net absorption</b> of radiation, and the temperature rises.</li></ol>"
            "<p>AQA's mark scheme gave one mark for each of those three steps, and allowed \"energy\" in place of \"radiation\". Use numbers from the figure where it has them.</p>",
        ),
        worked(
            "Frost on a clear night",
            "Gardeners expect frost after a clear, still night but not after a cloudy one. Explain why the ground gets colder on a clear night than on a cloudy night. (3 marks)",
            [
                "At night the ground <b>emits more radiation than it absorbs</b>, so its temperature falls.",
                "On a cloudy night the <b>cloud reflects radiation</b> back towards the ground, where it is absorbed again.",
                "On a clear night a <b>larger proportion of the radiation is emitted into space</b>, so the ground loses energy faster and gets colder.",
            ],
        ),
        practice("Radiation balance in the atmosphere", [
            choice("aq-wv-cloud-q1", "On a clear night the temperature of the ground falls. Which statement explains this?",
                   ["The ground emits more radiation than it absorbs", "The ground absorbs more radiation than it emits", "The ground stops emitting radiation", "The ground emits and absorbs radiation at the same rate"], 0,
                   "A body cools when it emits radiation faster than it absorbs it. At night nothing arrives from the Sun, but the ground still emits."),
            written("aq-wv-cloud-q2", "Two deserts are at the same temperature at sunset. One has a clear sky all night and the other is covered by thick cloud. Explain which desert is colder at dawn. (3)",
                    marks(["At night more radiation is <b>emitted</b> from the ground than is <b>absorbed</b> from space, so both cool.",
                           "The cloud <b>reflects radiation</b> back towards the ground.",
                           "Under the clear sky a <b>larger proportion of the radiation is emitted into space</b>, so the desert with the clear sky is colder at dawn."]), lines=4),
            group("aq-wv-cloud-q3",
                  "The albedo of a surface is the radiation it reflects divided by the total radiation incident on it. Sunlight delivers " + str(AL_INCIDENT) + " W to each square metre of a field of fresh snow, and the snow reflects " + str(AL_REFLECTED) + " W of it.",
                  [
                      part("a", numeric("aq-wv-cloud-q3a", "Calculate the albedo of the snow.",
                                        AL_SNOW, "", "Reflected ÷ incident. The answer has no unit.",
                                        ["Albedo $= \\dfrac{\\text{radiation reflected}}{\\text{radiation incident}} = \\dfrac{" + str(AL_REFLECTED) + "}{" + str(AL_INCIDENT) + "}$",
                                         "Albedo $= " + fmt(AL_SNOW) + "$ (no unit)"])),
                      part("b", numeric("aq-wv-cloud-q3b", "The sea has an albedo of " + fmt(AL_SEA) + ". Calculate the power absorbed by each square metre of sea when the same " + str(AL_INCIDENT) + " W falls on it. Assume none is transmitted.",
                                        AL_SEA_ABSORBED, "W", "Find the fraction that is not reflected.",
                                        ["Fraction reflected $= " + fmt(AL_SEA) + "$, so fraction absorbed $= 1 - " + fmt(AL_SEA) + " = " + fmt(sf(1 - AL_SEA, 3)) + "$",
                                         "Power absorbed $= " + fmt(sf(1 - AL_SEA, 3)) + " \\times " + str(AL_INCIDENT) + "$",
                                         "Power absorbed $= " + fmt(AL_SEA_ABSORBED) + "$ W"])),
                      part("c", written("aq-wv-cloud-q3c", "Sea ice covered in snow melts and leaves open sea. Explain what this does to the temperature of the surface in sunlight. (2)",
                                        marks(["The sea has a much lower albedo than snow, so it <b>reflects less</b> and <b>absorbs more</b> of the incident radiation.",
                                               "The surface now absorbs radiation faster than before (faster than it emits), so its <b>temperature increases</b>."]), lines=3)),
                  ]),
            choice("aq-wv-cloud-q4", "The albedo of a surface is the fraction of the incident radiation that it reflects. A perfect reflector has an albedo of 1 and a perfect absorber has an albedo of 0. What is the albedo of a perfect black body?",
                   ["0", "0.5", "1", "It depends on its temperature"], 0,
                   "Albedo is the fraction of the incident radiation that is reflected. A perfect black body absorbs all the radiation incident on it and reflects none."),
            written("aq-wv-cloud-q5", "The graph shows the rate at which the Earth absorbs radiation from space and the rate at which it emits radiation into space, from 1800 to 2000. Explain how the temperature of the Earth and its atmosphere has changed over this time. Use the graph. (3)",
                    marks(["The temperature has <b>increased</b>.",
                           "In 1800 (and until about 1850) the radiation absorbed from space was <b>equal to</b> the radiation emitted into space, both 100 units, so the temperature was constant.",
                           "Since then <b>less radiation has been emitted</b> (97 units in 2000) than absorbed (100 units), so there is a <b>net absorption</b> of radiation."]), lines=4,
                    graph=BAL_GRAPH,
                    hint="Compare the two lines at the start and at the end."),
            written("aq-wv-cloud-q6", "A cloudy day is cooler than a clear day, but a cloudy night is warmer than a clear night. Explain both observations. (4)",
                    mark_scheme([
                        ("Day: reflection", "Cloud <b>reflects radiation from the Sun</b> back into space."),
                        ("Day: effect", "So the ground <b>absorbs less</b> radiation and its temperature rises less."),
                        ("Night: reflection", "Cloud <b>reflects the radiation emitted by the ground</b> back towards the ground."),
                        ("Night: effect", "So a smaller proportion is emitted into space and the ground <b>cools more slowly</b>."),
                    ]), lines=5),
        ]),
    ],
)
s["subtopic"] = ["s3"]
s["after"] = "thermal-balance"
SECTIONS.append(s)

FACTS += [
    fact("Why does the ground cool at night?", "It emits more radiation than it absorbs from space.", "aq-clouds-night"),
    fact("Why is a cloudy night warmer than a clear night?", "Cloud reflects radiation back towards the Earth. Under a clear sky a larger proportion is emitted into space.", "aq-clouds-night"),
    fact("Why is a cloudy day cooler than a clear day?", "Cloud reflects radiation from the Sun back into space, so the ground absorbs less.", "aq-clouds-night"),
    fact("The Earth emits less radiation than it absorbs. What happens?", "There is a net absorption of radiation, so the temperature of the Earth and its atmosphere increases.", "aq-clouds-night"),
    fact("Three things the temperature of the Earth depends on?", "The rate of absorption of radiation, the rate of emission of radiation, and the reflection of radiation into space.", "aq-clouds-night"),
]
