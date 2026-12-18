#!/usr/bin/env python3
"""Validate every topic file in data/ and write data/manifest.json.

Run this after adding or editing a topic file:
    python3 tools/build_manifest.py
"""

import glob
import json
import os
import sys

# Import the validator from the same folder
sys.path.insert(0, os.path.dirname(__file__))
from validate import validate_file, section_question_ids  # noqa: E402


def main():
    root = os.path.join(os.path.dirname(__file__), "..")
    data_dir = os.path.join(root, "data")

    paths = sorted(glob.glob(os.path.join(data_dir, "*.json")))
    paths = [path for path in paths if not path.endswith("manifest.json") and not path.endswith("config.json")]

    entries = []
    failed = False

    # Type ids and question ids must be unique across the whole site, not
    # just within a file: the app looks questions up by id alone, so two
    # "power" types in different topics would share progress and answers.
    seen_type_ids = {}
    seen_question_ids = {}

    for path in paths:
        problems = validate_file(path)
        if problems:
            failed = True
            print(f"FAIL {os.path.basename(path)}")
            for problem in problems:
                print(f"  - {problem}")
            continue

        with open(path, encoding="utf-8") as handle:
            topic = json.load(handle)

        clashes = []
        for calc_type in topic["types"]:
            if calc_type["id"] in seen_type_ids:
                clashes.append(f"type id '{calc_type['id']}' is also used in {seen_type_ids[calc_type['id']]}")
            seen_type_ids[calc_type["id"]] = topic["id"]
            questions = [calc_type["worked"]] + calc_type["practice"]
            for question in questions:
                if question["id"] in seen_question_ids:
                    clashes.append(f"question id '{question['id']}' is also used in {seen_question_ids[question['id']]}")
                seen_question_ids[question["id"]] = topic["id"]
        for question_id in section_question_ids(topic):
            if question_id in seen_question_ids:
                clashes.append(f"question id '{question_id}' is also used in {seen_question_ids[question_id]}")
            seen_question_ids[question_id] = topic["id"]
        if clashes:
            failed = True
            print(f"FAIL {os.path.basename(path)}")
            for clash in clashes:
                print(f"  - {clash}")
            continue

        entries.append({
            "id": topic["id"],
            "file": os.path.basename(path),
            "title": topic["title"],
            "order": topic["order"],
            "types": len(topic["types"]),
            "sections": len(topic.get("sections") or []),
            **({"course": topic["course"]} if topic.get("course") else {}),
        })

    if failed:
        print("Manifest not written: fix the problems above first.")
        return 1

    # Sort by order so the manifest reads naturally
    entries.sort(key=lambda entry: entry["order"])

    manifest = {"topics": entries}
    manifest_path = os.path.join(data_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)
        handle.write("\n")

    total_types = sum(entry["types"] for entry in entries)
    print(f"Wrote manifest with {len(entries)} topics, {total_types} types, {total_types * 7} questions.")
    courses = sorted({entry.get("course", "") for entry in entries} - {""})
    for course in courses:
        count = sum(1 for entry in entries if entry.get("course") == course)
        print(f"  of which {count} belong to the '{course}' course (their borrowed sections and types are counted in the files they come from).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
