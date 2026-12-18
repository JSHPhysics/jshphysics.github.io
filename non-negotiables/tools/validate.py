#!/usr/bin/env python3
"""Validate one or more Non-negotiables topic JSON files against SCHEMA.md.

Usage: python3 tools/validate.py data/kinematics.json [more files...]
Exit code 0 when every file passes, 1 otherwise.
"""

import json
import os
import re
import sys

# The filter tags the app understands: read from data/config.json next to
# the files being validated when it exists, else the A-level boards
VALID_BOARDS = {"AQA", "OCR A", "OCR B", "Edexcel", "WJEC"}

# The course ids config.json offers (empty: the site has one course), and
# the folder the file being validated sits in (borrowed sections are
# looked up in its sibling files)
VALID_COURSES = set()
DATA_DIR = "."


def load_board_tags(path):
    """Set VALID_BOARDS from the config.json in the same folder as `path`."""
    global VALID_BOARDS, VALID_COURSES, DATA_DIR
    DATA_DIR = os.path.dirname(os.path.abspath(path))
    VALID_COURSES = set()
    config_path = os.path.join(os.path.dirname(os.path.abspath(path)), "config.json")
    if os.path.exists(config_path):
        with open(config_path, encoding="utf-8") as handle:
            config = json.load(handle)
        options = config.get("filter", {}).get("options")
        if options:
            VALID_BOARDS = set(options)
        VALID_COURSES = {option.get("id") for option in (config.get("courses") or {}).get("options") or []}

# kebab-case identifiers only
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Characters that indicate LaTeX or HTML slipped into plain-text fields
FORBIDDEN = re.compile(r"(\\\(|\\\[|\$|<[a-z/][^>]*>|\^\{|_\{)")


def check_text(problems, where, text, min_len=1):
    """Check a plain-text field: non-empty string, no LaTeX/HTML markup."""
    if not isinstance(text, str):
        problems.append(f"{where}: expected a string")
        return
    if len(text.strip()) < min_len:
        problems.append(f"{where}: empty or too short")
    if FORBIDDEN.search(text):
        problems.append(f"{where}: contains LaTeX or HTML markup: {text[:60]!r}")


def check_rich(problems, where, text, min_len=1):
    """Check a section text field: HTML with TeX between dollars is allowed,
    but the dollars must pair up."""
    if not isinstance(text, str):
        problems.append(f"{where}: expected a string")
        return
    if len(text.strip()) < min_len:
        problems.append(f"{where}: empty or too short")
    if text.count("$") % 2 == 1:
        problems.append(f"{where}: unpaired $ in {text[:60]!r}")


def check_lines(problems, where, lines, lo, hi):
    """Check an array of plain-text working lines."""
    if not isinstance(lines, list):
        problems.append(f"{where}: expected a list of strings")
        return
    if not (lo <= len(lines) <= hi):
        problems.append(f"{where}: {len(lines)} lines, expected {lo}–{hi}")
    for index, line in enumerate(lines):
        check_text(problems, f"{where}[{index}]", line)


def check_answer(problems, where, answer, max_tolerance=0.2):
    """Check an answer object: numeric value, string unit, optional tolerance."""
    if not isinstance(answer, dict):
        problems.append(f"{where}: expected an object")
        return
    value = answer.get("value")
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        problems.append(f"{where}.value: must be a JSON number, got {value!r}")
    if "unit" not in answer or not isinstance(answer["unit"], str):
        problems.append(f"{where}.unit: must be a string (use \"\" if dimensionless)")
    tolerance = answer.get("tolerance")
    if tolerance is not None:
        if not isinstance(tolerance, (int, float)) or not (0 < tolerance <= max_tolerance):
            problems.append(f"{where}.tolerance: must be a fraction between 0 and {max_tolerance}")
    # Flag suspicious precision: an answer with more than 5 s.f. is usually unrounded
    if isinstance(value, float) and not value.is_integer():
        digits = re.sub(r"[^0-9]", "", repr(value).split("e")[0]).lstrip("0")
        if len(digits) > 5:
            problems.append(f"{where}.value: {value!r} looks unrounded (give 3 s.f.)")


def check_boards(problems, where, boards):
    """Check a boards array: non-empty subset of VALID_BOARDS."""
    if not isinstance(boards, list) or not boards:
        problems.append(f"{where}: must be a non-empty list")
        return
    for board in boards:
        if board not in VALID_BOARDS:
            problems.append(f"{where}: unknown board {board!r}; valid: {sorted(VALID_BOARDS)}")


GRAPH_KINDS = {"line", "curve", "dashed", "data", "tangent"}


def check_axis(problems, where, axis):
    """Check one graph axis: label, numeric range, step dividing the range."""
    if not isinstance(axis, dict):
        problems.append(f"{where}: missing or not an object")
        return
    check_text(problems, f"{where}.label", axis.get("label"))
    for key in ("min", "max", "step"):
        value = axis.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            problems.append(f"{where}.{key}: must be a number")
            return
    span = axis["max"] - axis["min"]
    if span <= 0:
        problems.append(f"{where}: max must exceed min")
        return
    majors = span / axis["step"]
    if abs(majors - round(majors)) > 1e-6:
        problems.append(f"{where}: step {axis['step']} does not divide the range {span} exactly")
    if majors > 20:
        problems.append(f"{where}: {majors:.0f} major divisions is too many (max 20)")


def check_graph(problems, where, graph):
    """Check a graph spec: axes, series, marks, shaded regions."""
    if not isinstance(graph, dict):
        problems.append(f"{where}: must be an object")
        return
    check_axis(problems, f"{where}.x", graph.get("x"))
    check_axis(problems, f"{where}.y", graph.get("y"))
    x_axis = graph.get("x") if isinstance(graph.get("x"), dict) else {}
    y_axis = graph.get("y") if isinstance(graph.get("y"), dict) else {}

    def inside(point):
        """Is a point within the axis ranges (with a little slack)?"""
        if not all(isinstance(axis.get(k), (int, float)) for axis in (x_axis, y_axis) for k in ("min", "max")):
            return True
        return (x_axis["min"] - 1e-9 <= point[0] <= x_axis["max"] + 1e-9 and
                y_axis["min"] - 1e-9 <= point[1] <= y_axis["max"] + 1e-9)

    series_list = graph.get("series")
    if not isinstance(series_list, list) or not series_list:
        problems.append(f"{where}.series: must be a non-empty list")
        series_list = []
    for index, series in enumerate(series_list):
        swhere = f"{where}.series[{index}]"
        if not isinstance(series, dict):
            problems.append(f"{swhere}: must be an object")
            continue
        kind = series.get("kind", "line")
        if kind not in GRAPH_KINDS:
            problems.append(f"{swhere}.kind: unknown kind {kind!r}")
        points = series.get("points")
        minimum = 1 if kind == "data" else 2
        if not isinstance(points, list) or len(points) < minimum:
            problems.append(f"{swhere}.points: need at least {minimum} point(s)")
            continue
        for pindex, point in enumerate(points):
            if (not isinstance(point, list) or len(point) != 2 or
                    not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in point)):
                problems.append(f"{swhere}.points[{pindex}]: must be [x, y] numbers")
            elif not inside(point):
                problems.append(f"{swhere}.points[{pindex}]: {point} lies outside the axes")
        if kind == "curve" and len(points) < 8:
            problems.append(f"{swhere}: a curve needs at least 8 points to look smooth")
        if kind == "tangent" and len(points) != 2:
            problems.append(f"{swhere}: a tangent is exactly two end points")
        fit = series.get("fit")
        if fit is not None and (not isinstance(fit, list) or len(fit) != 2):
            problems.append(f"{swhere}.fit: must be two end points")

    for index, mark in enumerate(graph.get("marks", []) or []):
        if not isinstance(mark, dict) or not all(isinstance(mark.get(k), (int, float)) for k in ("x", "y")):
            problems.append(f"{where}.marks[{index}]: x and y must be numbers")
        elif not inside([mark["x"], mark["y"]]):
            problems.append(f"{where}.marks[{index}]: lies outside the axes")

    for index, region in enumerate(graph.get("shade", []) or []):
        if not isinstance(region, dict) or not all(isinstance(region.get(k), (int, float)) for k in ("from", "to")):
            problems.append(f"{where}.shade[{index}]: from and to must be numbers")
        elif region.get("series", 0) >= len(series_list):
            problems.append(f"{where}.shade[{index}]: series index out of range")

    if "alt" in graph:
        check_text(problems, f"{where}.alt", graph["alt"], min_len=10)


def check_question(problems, where, question, expected_id, is_worked):
    """Check a worked example or a practice question."""
    if not isinstance(question, dict):
        problems.append(f"{where}: expected an object")
        return

    if question.get("id") != expected_id:
        problems.append(f"{where}.id: expected {expected_id!r}, got {question.get('id')!r}")

    check_text(problems, f"{where}.question", question.get("question"), min_len=20)

    if is_worked:
        check_lines(problems, f"{where}.steps", question.get("steps"), 3, 9)
    else:
        check_text(problems, f"{where}.hint", question.get("hint"), min_len=10)
        check_lines(problems, f"{where}.walkthrough", question.get("walkthrough"), 2, 8)

    check_answer(problems, f"{where}.answer", question.get("answer"))

    if "graph" in question:
        check_graph(problems, f"{where}.graph", question["graph"])

    if "boards" in question:
        check_boards(problems, f"{where}.boards", question["boards"])


def check_type(problems, where, ctype, seen_type_ids):
    """Check one calculation type and everything inside it."""
    if not isinstance(ctype, dict):
        problems.append(f"{where}: expected an object")
        return

    type_id = ctype.get("id")
    if not isinstance(type_id, str) or not KEBAB.match(type_id):
        problems.append(f"{where}.id: must be kebab-case, got {type_id!r}")
    elif type_id in seen_type_ids:
        problems.append(f"{where}.id: duplicate id {type_id!r}")
    else:
        seen_type_ids.add(type_id)

    check_text(problems, f"{where}.name", ctype.get("name"), min_len=5)

    equations = ctype.get("equations")
    if not isinstance(equations, list) or not equations:
        problems.append(f"{where}.equations: must be a non-empty list")
    else:
        for index, equation in enumerate(equations):
            check_text(problems, f"{where}.equations[{index}]", equation)

    check_boards(problems, f"{where}.boards", ctype.get("boards"))
    check_text(problems, f"{where}.method", ctype.get("method"), min_len=40)
    check_lines(problems, f"{where}.commonErrors", ctype.get("commonErrors"), 2, 4)

    check_question(problems, f"{where}.worked", ctype.get("worked"), f"{type_id}-w", True)

    practice = ctype.get("practice")
    if not isinstance(practice, list) or len(practice) != 6:
        count = len(practice) if isinstance(practice, list) else "none"
        problems.append(f"{where}.practice: must have exactly 6 questions, found {count}")
        practice = practice if isinstance(practice, list) else []
    for index, question in enumerate(practice):
        check_question(problems, f"{where}.practice[{index}]", question, f"{type_id}-p{index + 1}", False)


def validate_file(path):
    """Validate one topic file; return a list of problem strings."""
    problems = []
    load_board_tags(path)

    try:
        with open(path, encoding="utf-8") as handle:
            topic = json.load(handle)
    except Exception as error:
        return [f"{path}: cannot parse JSON: {error}"]

    if not isinstance(topic, dict):
        return [f"{path}: top level must be an object"]

    topic_id = topic.get("id")
    if not isinstance(topic_id, str) or not KEBAB.match(topic_id):
        problems.append(f"id: must be kebab-case, got {topic_id!r}")
    else:
        # The file name must match the id
        file_stem = path.split("/")[-1].removesuffix(".json")
        if file_stem != topic_id:
            problems.append(f"id {topic_id!r} does not match file name {file_stem!r}")

    check_text(problems, "title", topic.get("title"), min_len=3)
    check_text(problems, "subtitle", topic.get("subtitle"), min_len=5)

    if not isinstance(topic.get("order"), int):
        problems.append("order: must be an integer")

    if "course" in topic and topic["course"] not in VALID_COURSES:
        problems.append(f"course: {topic['course']!r} is not a course id in config.json")
    check_replace(problems, "replace", topic.get("replace"))

    types = topic.get("types")
    has_notes = bool(topic.get("sections")) or bool(topic.get("placeholder"))
    if not isinstance(types, list):
        problems.append("types: must be a list")
        types = []
    elif not types and not has_notes:
        problems.append("types: must be a non-empty list (unless the topic has sections or a placeholder)")

    seen_type_ids = set()
    for index, ctype in enumerate(types):
        check_type(problems, f"types[{index}]", ctype, seen_type_ids)

    if "sections" in topic or "bands" in topic or "facts" in topic:
        check_sections(problems, topic, seen_type_ids)

    return problems


# ---------------------------------------------------------------------
# Revision content: bands, sections and key facts (see SCHEMA.md)
# ---------------------------------------------------------------------

PART_KINDS = {"explain", "worked", "practice", "types", "facts"}
QUESTION_TYPES = {"numeric", "choice", "written", "draw", "group"}
SECTION_TAGS = {"H", "P"}


def check_tags(problems, where, tags):
    if tags is None:
        return
    if not isinstance(tags, list) or any(tag not in SECTION_TAGS for tag in tags):
        problems.append(f"{where}.tags: must be a list drawn from {sorted(SECTION_TAGS)}")


def check_section_question(problems, where, question, seen_question_ids, allow_group=True):
    """A question inside a section (TeX notation, several types)."""
    if not isinstance(question, dict):
        problems.append(f"{where}: must be an object")
        return
    qid = question.get("id")
    if not isinstance(qid, str) or not qid:
        problems.append(f"{where}.id: missing")
    elif qid in seen_question_ids:
        problems.append(f"{where}.id: '{qid}' is used twice in this file")
    else:
        seen_question_ids.add(qid)

    qtype = question.get("type")
    if qtype not in QUESTION_TYPES:
        problems.append(f"{where}.type: must be one of {sorted(QUESTION_TYPES)}, got {qtype!r}")
        return
    if qtype == "group" and not allow_group:
        problems.append(f"{where}: a group cannot contain a group")
        return

    check_rich(problems, f"{where}.text", question.get("text"), min_len=3)
    check_tags(problems, where, question.get("tags"))
    if question.get("boards") is not None:
        check_boards(problems, where, question.get("boards"))
    if question.get("graph") is not None:
        check_graph(problems, f"{where}.graph", question["graph"])

    if qtype == "group":
        parts = question.get("parts")
        if not isinstance(parts, list) or not parts:
            problems.append(f"{where}.parts: must be a non-empty list")
            return
        for index, child in enumerate(parts):
            check_section_question(problems, f"{where}.parts[{index}]", child, seen_question_ids, allow_group=False)
        return

    if qtype == "numeric":
        # Estimation questions accept a wide spread, so the cap is looser here
        check_answer(problems, where, question.get("answer"), max_tolerance=0.6)
        walkthrough = question.get("walkthrough")
        if not isinstance(walkthrough, list) or not walkthrough:
            problems.append(f"{where}.walkthrough: must be a non-empty list of lines")
    elif qtype == "choice":
        options = question.get("options")
        if not isinstance(options, list) or len(options) < 2:
            problems.append(f"{where}.options: need at least two")
        correct = question.get("correct")
        if not isinstance(correct, int) or not options or not (0 <= correct < len(options)):
            problems.append(f"{where}.correct: must index an option")
        check_rich(problems, f"{where}.explain", question.get("explain"), min_len=3)
    elif qtype == "written":
        check_rich(problems, f"{where}.model", question.get("model"), min_len=3)
    elif qtype == "draw":
        if question.get("grid") is None:
            problems.append(f"{where}.grid: a draw question needs a grid")
        else:
            grid = dict(question["grid"])
            if not grid.get("series"):
                # A blank grid is drawn with no series; the checker needs axes only
                grid["series"] = [{"kind": "line", "points": [[grid["x"]["min"], grid["y"]["min"]], [grid["x"]["max"], grid["y"]["max"]]]}]
            if not grid.get("alt"):
                grid["alt"] = "Blank grid for drawing"
            check_graph(problems, f"{where}.grid", grid)
        check_rich(problems, f"{where}.model", question.get("model"), min_len=3)
        if question.get("check") and question.get("answerGraph") is None:
            problems.append(f"{where}.answerGraph: needed when check is true")


def check_sections(problems, topic, type_ids):
    """Bands, sections (with their parts and questions) and key facts."""
    bands = topic.get("bands") or []
    band_ids = set()
    for index, band in enumerate(bands):
        where = f"bands[{index}]"
        if not isinstance(band, dict) or not isinstance(band.get("id"), str):
            problems.append(f"{where}: needs an id")
            continue
        if band["id"] in band_ids:
            problems.append(f"{where}.id: '{band['id']}' used twice")
        band_ids.add(band["id"])
        check_rich(problems, f"{where}.title", band.get("title"), min_len=2)

    subtopics = topic.get("subtopics") or []
    subtopic_ids = set()
    for index, subtopic in enumerate(subtopics):
        where = f"subtopics[{index}]"
        if not isinstance(subtopic, dict) or not isinstance(subtopic.get("id"), str) or not isinstance(subtopic.get("label"), str):
            problems.append(f"{where}: needs an id and a label")
            continue
        if subtopic["id"] in subtopic_ids:
            problems.append(f"{where}.id: '{subtopic['id']}' used twice")
        subtopic_ids.add(subtopic["id"])

    sections = topic.get("sections") or []
    if not isinstance(sections, list):
        problems.append("sections: must be a list")
        return
    seen_section_ids = set()
    seen_question_ids = set()
    placed_types = set()

    for index, section in enumerate(sections):
        where = f"sections[{index}]"
        if not isinstance(section, dict):
            problems.append(f"{where}: must be an object")
            continue
        if "from" in section:
            check_borrowed(problems, where, section, topic, band_ids if bands else None, subtopic_ids, seen_section_ids, placed_types)
            continue
        sid = section.get("id")
        if not isinstance(sid, str) or not KEBAB.match(sid):
            problems.append(f"{where}.id: must be kebab-case, got {sid!r}")
        elif sid in seen_section_ids or sid in type_ids:
            problems.append(f"{where}.id: '{sid}' clashes with another section or type")
        else:
            seen_section_ids.add(sid)
        check_rich(problems, f"{where}.title", section.get("title"), min_len=3)
        if bands and section.get("band") not in band_ids:
            problems.append(f"{where}.band: '{section.get('band')}' is not a band id")
        check_tags(problems, where, section.get("tags"))
        if "subtopic" in section:
            names = section["subtopic"]
            if not isinstance(names, list) or not names or any(name not in subtopic_ids for name in names):
                problems.append(f"{where}.subtopic: must list ids from the topic's subtopics, got {names!r}")
        for item_index, item in enumerate(section.get("checklist") or []):
            check_rich(problems, f"{where}.checklist[{item_index}]", item, min_len=3)

        parts = section.get("parts")
        if not isinstance(parts, list) or not parts:
            problems.append(f"{where}.parts: must be a non-empty list")
            continue
        for part_index, part in enumerate(parts):
            pwhere = f"{where}.parts[{part_index}]"
            kind = part.get("kind") if isinstance(part, dict) else None
            if kind not in PART_KINDS:
                problems.append(f"{pwhere}.kind: must be one of {sorted(PART_KINDS)}, got {kind!r}")
                continue
            if kind == "explain":
                check_rich(problems, f"{pwhere}.title", part.get("title"), min_len=2)
                check_rich(problems, f"{pwhere}.html", part.get("html"), min_len=10)
                if part.get("graph") is not None:
                    check_graph(problems, f"{pwhere}.graph", part["graph"])
            elif kind == "worked":
                check_rich(problems, f"{pwhere}.title", part.get("title"), min_len=2)
                check_rich(problems, f"{pwhere}.question", part.get("question"), min_len=5)
                steps = part.get("steps")
                if not isinstance(steps, list) or not steps:
                    problems.append(f"{pwhere}.steps: must be a non-empty list")
                if part.get("graph") is not None:
                    check_graph(problems, f"{pwhere}.graph", part["graph"])
            elif kind == "practice":
                check_rich(problems, f"{pwhere}.title", part.get("title"), min_len=2)
                questions = part.get("questions")
                if not isinstance(questions, list) or not questions:
                    problems.append(f"{pwhere}.questions: must be a non-empty list")
                    continue
                for q_index, question in enumerate(questions):
                    check_section_question(problems, f"{pwhere}.questions[{q_index}]", question, seen_question_ids)
            elif kind == "types":
                ids = part.get("ids")
                if not isinstance(ids, list) or not ids:
                    problems.append(f"{pwhere}.ids: must be a non-empty list of type ids")
                    continue
                for type_id in ids:
                    if type_id not in type_ids:
                        problems.append(f"{pwhere}.ids: '{type_id}' is not a type in this file")
                    elif type_id in placed_types:
                        problems.append(f"{pwhere}.ids: '{type_id}' is embedded by two sections")
                    placed_types.add(type_id)
            elif kind == "facts":
                items = part.get("items")
                if not isinstance(items, list) or not items:
                    problems.append(f"{pwhere}.items: must be a non-empty list")

    facts = topic.get("facts")
    if facts is not None:
        if not isinstance(facts, list) or not facts:
            problems.append("facts: must be a non-empty list")
        else:
            for index, item in enumerate(facts):
                if not isinstance(item, dict):
                    problems.append(f"facts[{index}]: must be an object")
                    continue
                check_rich(problems, f"facts[{index}].q", item.get("q"), min_len=2)
                check_rich(problems, f"facts[{index}].a", item.get("a"), min_len=1)
                if item.get("section") is not None and item["section"] not in seen_section_ids:
                    problems.append(f"facts[{index}].section: '{item['section']}' is not a section id")


def check_replace(problems, where, pairs):
    """A replace list: [[find, with], ...], every find non-empty."""
    if pairs is None:
        return
    ok = isinstance(pairs, list) and all(
        isinstance(pair, list) and len(pair) == 2 and all(isinstance(text, str) for text in pair) and pair[0]
        for pair in pairs)
    if not ok:
        problems.append(f"{where}: must be a list of [find, with] pairs of strings")


_SOURCE_CACHE = {}


def load_source(topic_id):
    """The topic file a section is borrowed from, or None."""
    if topic_id not in _SOURCE_CACHE:
        path = os.path.join(DATA_DIR, f"{topic_id}.json")
        try:
            with open(path, encoding="utf-8") as handle:
                _SOURCE_CACHE[topic_id] = json.load(handle)
        except Exception:
            _SOURCE_CACHE[topic_id] = None
    return _SOURCE_CACHE[topic_id]


BORROW_KEYS = {"from", "id", "as", "band", "title", "spec", "tags", "subtopic", "blurb",
               "omit", "omitParts", "omitFacts", "questionTags", "replace", "note", "noteTitle"}


def check_borrowed(problems, where, entry, topic, band_ids, subtopic_ids, seen_section_ids, placed_types):
    """A section taken from another topic file: { from, id, ...changes }."""
    unknown = set(entry) - BORROW_KEYS
    if unknown:
        problems.append(f"{where}: a borrowed section cannot set {sorted(unknown)}")
    source_topic = load_source(entry.get("from")) if isinstance(entry.get("from"), str) else None
    if source_topic is None:
        problems.append(f"{where}.from: no topic file '{entry.get('from')}'")
        return
    if source_topic.get("id") == topic.get("id"):
        problems.append(f"{where}.from: a topic cannot borrow from itself")
        return
    source = next((section for section in source_topic.get("sections") or []
                   if section.get("id") == entry.get("id") and "from" not in section), None)
    if source is None:
        problems.append(f"{where}: '{entry.get('from')}' has no section '{entry.get('id')}' of its own")
        return
    sid = entry.get("as", entry.get("id"))
    if not isinstance(sid, str) or not KEBAB.match(sid):
        problems.append(f"{where}.as: must be kebab-case, got {sid!r}")
    elif sid in seen_section_ids:
        problems.append(f"{where}: section id '{sid}' is used twice on this page (give one of them an `as`)")
    else:
        seen_section_ids.add(sid)
    if "title" in entry:
        check_rich(problems, f"{where}.title", entry["title"], min_len=3)
    if band_ids is not None and entry.get("band", source.get("band")) not in band_ids:
        problems.append(f"{where}.band: '{entry.get('band', source.get('band'))}' is not a band id")
    check_tags(problems, where, entry.get("tags"))
    if "subtopic" in entry:
        names = entry["subtopic"]
        if not isinstance(names, list) or not names or any(name not in subtopic_ids for name in names):
            problems.append(f"{where}.subtopic: must list ids from the topic's subtopics, got {names!r}")
    check_replace(problems, f"{where}.replace", entry.get("replace"))
    if "note" in entry:
        check_rich(problems, f"{where}.note", entry["note"], min_len=10)

    question_ids = set(section_question_ids({"sections": [source]}))
    for part in source.get("parts") or []:
        if part.get("kind") == "practice":
            question_ids.update(question.get("id") for question in part.get("questions") or [])
    type_ids = [type_id for part in source.get("parts") or [] if part.get("kind") == "types" for type_id in part.get("ids") or []]
    omit = entry.get("omit") or []
    if not isinstance(omit, list):
        problems.append(f"{where}.omit: must be a list of question or type ids")
        omit = []
    for item in omit:
        if item not in question_ids and item not in type_ids:
            problems.append(f"{where}.omit: '{item}' is not a question or embedded type of {entry['from']}/{entry['id']}")
    omit_parts = entry.get("omitParts") or []
    if not isinstance(omit_parts, list) or any(not isinstance(i, int) or i < 0 or i >= len(source.get("parts") or []) for i in omit_parts):
        problems.append(f"{where}.omitParts: must list part positions of the borrowed section")
    cards = [item.get("q", "") for item in source_topic.get("facts") or [] if item.get("section") == entry.get("id")]
    for text in entry.get("omitFacts") or []:
        if not isinstance(text, str) or not any(text in card for card in cards):
            problems.append(f"{where}.omitFacts: no flashcard of {entry['from']}/{entry['id']} contains {text!r}")
    retag = entry.get("questionTags") or {}
    if not isinstance(retag, dict):
        problems.append(f"{where}.questionTags: must be an object of question id to tags")
        retag = {}
    for question_id, tags in retag.items():
        if question_id not in question_ids:
            problems.append(f"{where}.questionTags: '{question_id}' is not a question of {entry['from']}/{entry['id']}")
        check_tags(problems, f"{where}.questionTags[{question_id}]", tags)
    own_types = {ctype.get("id") for ctype in topic.get("types") or []}
    for type_id in type_ids:
        if type_id in omit:
            continue
        if type_id in own_types:
            problems.append(f"{where}: borrowed type '{type_id}' clashes with a type of this file")
        elif type_id in placed_types:
            problems.append(f"{where}: type '{type_id}' is embedded by two sections on this page")
        placed_types.add(type_id)


def section_question_ids(topic):
    """Every question id inside a topic's sections, flattening groups."""
    ids = []
    for section in topic.get("sections") or []:
        for part in section.get("parts") or []:
            if part.get("kind") != "practice":
                continue
            for question in part.get("questions") or []:
                if question.get("type") == "group":
                    ids.extend(child.get("id") for child in question.get("parts") or [])
                else:
                    ids.append(question.get("id"))
    return ids


def main(paths):
    """Validate every path given; print a report; return the exit code."""
    all_ok = True

    for path in paths:
        problems = validate_file(path)
        if problems:
            all_ok = False
            print(f"FAIL {path}: {len(problems)} problem(s)")
            for problem in problems:
                print(f"  - {problem}")
        else:
            # Count content for the summary line
            with open(path, encoding="utf-8") as handle:
                topic = json.load(handle)
            type_count = len(topic["types"])
            section_count = len(topic.get("sections") or [])
            extra = len(section_question_ids(topic))
            print(f"OK   {path}: {type_count} types, {type_count * 7} questions; {section_count} sections, {extra} section questions, {len(topic.get('facts') or [])} facts")

    return 0 if all_ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
