"""Import the reviewed PPS Batch 2 ZIP contents from an extracted directory."""

import argparse
from collections import Counter
import json
from pathlib import Path


SUBJECT = Path(__file__).resolve().parents[2] / 'college/1-1/programming-problem-solving'
PAPER_FIELDS = ('source', 'exam_date', 'scheme', 'subject_code', 'branch', 'exam_type')
# These variants add a separate task to the shared prompt.
FAQ_EXCLUSIONS = {
    'array-declaration-initialisation': '2024-01-R22-22ES1IT101-EndSem-B-6',
    'structures-vs-unions': '2026-01-R25-25ES1DS101-EndSem-B-9a',
}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def index(items, field):
    result = {item[field]: item for item in items}
    if len(result) != len(items):
        raise ValueError(f'Duplicate {field}')
    return result


def save_if_changed(path, records):
    if not path.exists() or read(path) != records:
        temporary = path.with_suffix('.tmp')
        temporary.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        temporary.replace(path)


def import_batch(directory):
    target = SUBJECT / 'teacher-questions'
    questions_path = target / 'questions.json'
    faqs_path = target / 'faqs.json'
    register_path = target / 'source-register.json'
    questions = read(questions_path)
    by_id = index(questions, 'id')
    faqs = index(read(faqs_path), 'id')
    additions = index(read(directory / 'questions-additions.json'), 'id')
    proposals = index(read(directory / 'faq-proposals.json'), 'id')
    papers = index(read(directory / 'source-register.json'), 'paper_id')
    catalog = index(read(SUBJECT / 'exam-prep/end-semester.json')['sources'], 'filename')
    # Copies in the independent exam-prep catalog share the canonical paper identity.
    def source_identity(filename):
        source = catalog.get(filename, {})
        return source.get('duplicate_of') or source.get('id') or filename

    counts = Counter(record['paper_id'] for record in additions.values())
    if (len(papers), len(additions), len(proposals)) != (5, 110, 19) or counts != {
        paper_id: paper['question_count'] for paper_id, paper in papers.items()
    }:
        raise ValueError('Unexpected Batch 2 paper, occurrence or FAQ counts')
    index(papers.values(), 'sha256')
    if register_path.exists() and read(register_path) != list(papers.values()):
        raise ValueError('Batch 2 source register conflicts with the repository')

    existing_sources = {}
    existing_paper_ids = {}
    for record in questions:
        existing_sources.setdefault(source_identity(record['source']), []).append(record)
        if record.get('paper_id'):
            existing_paper_ids.setdefault(record['paper_id'], []).append(record)
    for paper_id, paper in papers.items():
        if catalog[paper['source']]['sha256'] != paper['sha256']:
            raise ValueError(f'Source checksum differs from exam-prep catalog: {paper_id}')
        imported = [r for r in additions.values() if r['paper_id'] == paper_id]
        existing = existing_sources.get(source_identity(paper['source']), [])
        for matches in (existing, existing_paper_ids.get(paper_id, [])):
            if matches and index(matches, 'id') != index(imported, 'id'):
                raise ValueError(f'Paper already exists with different records: {paper_id}')
        for record in imported:
            expected_id = f"{paper_id}-{record['part']}-{record['question']}"
            if (record['id'] != expected_id or record['exam'] != 'EndSem'
                    or any(record[field] != paper[field] for field in PAPER_FIELDS)
                    or record['r25_unit'] not in range(1, 6)
                    or any(unit not in range(1, 6) for unit in record['cross_reference'])
                    or record.get('page', 0) not in catalog[paper['source']]['question_pages']
                    or not set(record.get('source_pages', [])).issubset(catalog[paper['source']]['question_pages'])):
                raise ValueError(f'Invalid occurrence metadata: {record["id"]}')

    pending = [record for key, record in additions.items() if key not in by_id]
    if any(by_id[key] != record for key, record in additions.items() if key in by_id):
        raise ValueError('Batch 2 occurrence ID conflicts with an existing record')
    by_id.update(additions)
    for group_id, proposal in proposals.items():
        group = faqs.setdefault(group_id, {'id': group_id, 'question_ids': []})
        reviewed = (key for key in proposal['question_ids'] if key != FAQ_EXCLUSIONS.get(group_id))
        group['question_ids'] = list(dict.fromkeys([*group['question_ids'], *reviewed]))

    for group_id, group in faqs.items():
        evidence = [by_id[key] for key in group['question_ids']]
        if (len(evidence) != len(set(group['question_ids']))
                or len({record['r25_unit'] for record in evidence}) != 1
                or len({source_identity(record['source']) for record in evidence}) < 2):
            raise ValueError(f'Invalid FAQ evidence: {group_id}')

    save_if_changed(questions_path, questions + pending)
    save_if_changed(faqs_path, list(faqs.values()))
    save_if_changed(register_path, list(papers.values()))
    print(f'Added {len(pending)} occurrences. Total: {len(by_id)} occurrences, {len(faqs)} FAQ groups.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='Extracted PPS Batch 2 ZIP directory')
    import_batch(parser.parse_args().directory)
