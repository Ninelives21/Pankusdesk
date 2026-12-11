#!/usr/bin/env python3
"""Verify PPS teacher answer records and their published question and note targets."""
import argparse
import json
from pathlib import Path
import re

SUBJECT = Path(__file__).resolve().parents[2] / "college/1-1/programming-problem-solving"


def read(file):
    return json.loads((SUBJECT / file).read_text(encoding="utf-8"))


def question_items(data):
    """Find records in the existing nested exam-prep collections."""
    if isinstance(data, dict):
        if {"id", "question", "marks"} <= data.keys():
            yield data
        for value in data.values():
            yield from question_items(value)
    elif isinstance(data, list):
        for value in data:
            yield from question_items(value)


def normalized_wording(text):
    # The consolidated collection wraps printed code in Markdown fences.
    return " ".join(re.sub(r"(?m)^```[^\n]*$", "", text).split())


def archive_wording_matches(existing, record):
    question = normalized_wording(record["question_text"]).removesuffix(".")
    archived = normalized_wording(existing["question"]).removesuffix(".")
    # These archive occurrences preserve the same wording and code with
    # independent transcription of capitalization, spacing and part labels.
    if existing["id"] == "mid2-2026-d":
        archived = archived.replace("following program?", "following program")
        question = question.replace("#include<", "#include <").replace("#define sqr(x)(", "#define sqr(x) (")
    elif existing["id"] == "mid2-2026-6-a":
        archived = archived.replace("the String", "the string")
    elif existing["id"] == "endsem-2026-9-a":
        for part in existing["question_parts"]:
            archived += f' {part["label"].strip("()")}. {part["text"]}'
    return archived == question


def print_inventory(questions, bindings):
    for unit in range(1, 6):
        records = [q for q in questions.values() if q["r25_unit"] == unit]
        pending = [q for q in records if q["id"] not in bindings]
        distinct = {bindings[q["id"]] for q in records if q["id"] in bindings}
        print(f"Unit {unit}: {len(records) - len(pending)}/{len(records)} answered"
              f" · {len(distinct)} canonical answers · {len(pending)} pending")
        for question in pending:
            print(f'  {question["id"]} ({question["exam"]}, {question["marks"]} marks): {question["question_text"]}')
            candidates = {}
            for record in records:
                if record["id"] not in bindings:
                    continue
                exact = normalized_wording(question["question_text"]) == normalized_wording(record["question_text"])
                same_topic = question.get("topic") and question["topic"].casefold() == (record.get("topic") or "").casefold()
                if exact or same_topic:
                    key = bindings[record["id"]]
                    hint = ("same wording" if exact else "same topic")
                    if key not in candidates or exact:
                        candidates[key] = (hint, record["id"], record["marks"])
            for key, (hint, occurrence, marks) in candidates.items():
                print(f"    Review candidate: {key} · {hint} · {occurrence} ({marks} marks)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="store_true", help="Report pending occurrences and review candidates.")
    parser.add_argument("--require-complete", nargs="+", type=int, choices=range(1, 6), default=[],
                        help="Fail if any named unit has unanswered occurrences.")
    args = parser.parse_args()

    data = read("teacher-questions/answer-pilot.json")
    assert data["schema_version"] == 1
    records = read("teacher-questions/questions.json")
    questions = {q["id"]: q for q in records}
    assert len(questions) == len(records), "Duplicate question occurrence ID"
    faqs = read("teacher-questions/faqs.json")
    assert len({faq["id"] for faq in faqs}) == len(faqs), "Duplicate FAQ ID"
    for faq in faqs:
        ids = faq["question_ids"]
        assert len(ids) == len(set(ids)), faq["id"]
        evidence = [questions[key] for key in ids]
        assert len({q["r25_unit"] for q in evidence}) == 1, faq["id"]
        assert len({q.get("paper_id") or q["source"] for q in evidence if q["exam"] != "QBank"}) >= 2, faq["id"]
    topics = {t["id"]: t for t in read("teacher-class-notes-topic-index.json")["topics"]}
    manifest = read("teacher-class-notes-manifest.json")
    master = (SUBJECT / manifest["html"]).read_text(encoding="utf-8")
    views = {unit: (SUBJECT / f"teacher-notes-unit-{unit}.html").read_text(encoding="utf-8")
             for unit in range(1, 6)}
    bindings, seen_views, related_topics = {}, set(), set()
    exam_records = {}

    for answer_id, answer in data["answers"].items():
        assert answer["blocks"] and answer["occurrences"], answer_id
        assert answer["coverage"] in {"full", "partial", "not-covered"}, answer_id
        assert bool(answer["references"]) == (answer["coverage"] != "not-covered"), answer_id
        assert answer["coverage"] != "partial" or answer.get("supplementary"), answer_id
        assert answer["technical_correction"] == bool(answer.get("clarification")), answer_id
        assert answer["verification"] in {"source-reviewed", "compiled-and-tested"}, answer_id
        anchors = set()
        for ref in answer["references"]:
            topic = topics[ref["topic"]]
            anchor = topic["anchor"]
            assert anchor not in anchors, (answer_id, anchor)
            anchors.add(anchor)
            pages = {p["pdf_page"] for p in topic["pages"] if p["source_id"] == manifest["source"]["id"]}
            assert ref["pages"] and sorted(set(ref["pages"])) == ref["pages"], (answer_id, anchor)
            assert set(ref["pages"]) <= pages, (answer_id, anchor, ref["pages"], pages)
            target = re.compile(r'\bid="' + re.escape(anchor) + '"')
            assert len(target.findall(master)) == len(target.findall(views[topic["unit"]])) == 1, anchor
            if ref.get("related", True):
                related_topics.add(anchor)

        for block in answer["blocks"] + answer.get("supplementary", []):
            if block["type"] == "figure":
                asset = SUBJECT / block["path"]
                assert asset.is_file() and f'/{block["path"]}"' in master, (answer_id, asset)

        for occurrence in answer["occurrences"]:
            question_id = occurrence["question_id"]
            record = questions[question_id]
            assert question_id not in bindings, question_id
            bindings[question_id] = answer_id
            variant = occurrence.get("variant")
            assert variant is None or variant in answer.get("variants", {}), (question_id, variant)
            for file, anchor in occurrence.get("views", {}).items():
                assert (file, anchor) not in seen_views and (SUBJECT / file).is_file(), (file, anchor)
                seen_views.add((file, anchor))
                if file not in exam_records:
                    collection = read(f"exam-prep/{Path(file).stem}.json")
                    exam_records[file] = {q["id"]: q for q in question_items(collection)}
                existing = exam_records[file][anchor]
                assert existing["marks"] == record["marks"], (file, anchor, "marks")
                assert archive_wording_matches(existing, record), (
                    file, anchor, "wording"
                )

    if args.inventory:
        print_inventory(questions, bindings)

    for unit in args.require_complete:
        expected = {q["id"] for q in questions.values() if q["r25_unit"] == unit}
        assert expected <= bindings.keys(), (f"Unanswered Unit {unit} questions", sorted(expected - bindings.keys()))

    print(f'PPS TEACHER ANSWERS: PASS · {len(data["answers"])} answers · {len(bindings)} occurrences'
          f' · {len(seen_views)} additional destinations · {len(related_topics)} related topic panels')


if __name__ == "__main__":
    main()
