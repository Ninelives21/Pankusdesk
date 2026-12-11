#!/usr/bin/env python3
"""Verify PPS teacher answer records and their published question and note targets."""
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


def main():
    data = read("teacher-questions/answer-pilot.json")
    assert data["schema_version"] == 1
    questions = {q["id"]: q for q in read("teacher-questions/questions.json")}
    topics = {t["id"]: t for t in read("teacher-class-notes-topic-index.json")["topics"]}
    manifest = read("teacher-class-notes-manifest.json")
    master = (SUBJECT / manifest["html"]).read_text(encoding="utf-8")
    views = {unit: (SUBJECT / f"teacher-notes-unit-{unit}.html").read_text(encoding="utf-8")
             for unit in range(1, 6)}
    seen_questions, seen_views, related_topics = set(), set(), set()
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
            assert question_id not in seen_questions, question_id
            seen_questions.add(question_id)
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
                assert normalized_wording(existing["question"]) == normalized_wording(record["question_text"]), (
                    file, anchor, "wording"
                )

    for unit in (1, 2, 3):
        expected = {q["id"] for q in questions.values() if q["r25_unit"] == unit}
        assert expected <= seen_questions, (f"Unanswered Unit {unit} questions", sorted(expected - seen_questions))

    print(f'PPS TEACHER ANSWERS: PASS · {len(data["answers"])} answers · {len(seen_questions)} occurrences'
          f' · {len(seen_views)} additional destinations · {len(related_topics)} related topic panels')


if __name__ == "__main__":
    main()
