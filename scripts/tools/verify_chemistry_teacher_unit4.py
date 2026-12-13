#!/usr/bin/env python3
"""Check source-preserving Unit 4 Q&A, tables, figures and unchanged neighbours."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

from build_chemistry_teacher_unit4 import build, render_block, render_question, source_text, unit4_section
from verify_cfe_revision_structure import Document

ROOT = Path(__file__).resolve().parents[2]
SUBJECT = ROOT / 'college/1-1/chemistry-engineers'
RELATIVE_PAGE = 'college/1-1/chemistry-engineers/teacher-notes-unit-wise.html'
NOTES_PAGE = SUBJECT / 'teacher-notes-unit-4.html'
TEACHER_PDF = SUBJECT / 'assets/teacher-notes-unit-wise/unit-4-polymeric-materials-lc.pdf'
TEACHER_PDF_SHA256 = '9511590d6f45720b34e4bf7c8d028771caa8edf5e818ec2bc994f19c2217dca1'
CURATED = {
    'mid2': {f'u4-mid2-q{i}' for i in range(1, 7)},
    'endsem': {f'u4-endsem-q{i}' for i in range(1, 13)},
    'faqs': {f'u4-faqs-q{i}' for i in range(1, 26)},
}
RELOCATED = {f'u4-mid2-q{i}' for i in range(7, 19)}


def question_ids(node):
    return {child.attrs['id'] for child in node.elements() if child.has_class('collection-question')}


def verify_provenance(doc, notes):
    unit = doc.ids['unit-4']
    headings = {}
    reverse = set()
    for section in (node for node in notes.nodes if node.has_class('document-page')):
        for node in section.elements():
            if node.tag not in ('h2', 'h3'):
                continue
            identifier = section.attrs['id'] if node.tag == 'h2' else node.attrs['id']
            badge = next(n for n in node.elements() if 'data-pdf-page' in n.attrs)
            headings[identifier] = int(badge.attrs['data-pdf-page'])
        target = None
        for node in section.children:
            if isinstance(node, str):
                continue
            if node.tag in ('h2', 'h3'):
                target = section.attrs['id'] if node.tag == 'h2' else node.attrs['id']
            if node.has_class('related-questions'):
                links = [n.attrs['href'] for n in node.elements() if n.tag == 'a']
                assert links and len(links) == len(set(links)), target
                for href in links:
                    path, _, identifier = href.partition('#')
                    assert path == RELATIVE_PAGE and identifier in doc.ids, href
                    reverse.add((identifier, target))
    assert all(2 <= page <= 17 for page in headings.values())

    forward = set()
    uncovered = set()
    partial = set()
    curated = set().union(*CURATED.values())
    for identifier in question_ids(unit):
        solution = next(n for n in doc.ids[identifier].elements() if n.has_class('study-example-solution'))
        footer = solution.children[-1]
        assert footer.tag == 'p' and 'data-unit-4-notes' in footer.attrs, identifier
        label = footer.text()
        links = [n for n in footer.elements() if n.tag == 'a']
        if label == "Not covered in Teacher's pdf Unit 4.":
            assert not links, identifier
            uncovered.add(identifier)
            continue
        assert label.startswith('Teacher Notes: ') and links, identifier
        if label.endswith(' (Partially covered)'):
            partial.add(identifier)
        if identifier in curated:
            supplement = any(n.tag == 'h5' and n.text() == 'Suggested supplementary answer' for n in solution.elements())
            assert supplement == (identifier in partial), identifier
        for link in links:
            path, _, target = link.attrs['href'].partition('#')
            assert path == str(NOTES_PAGE.relative_to(ROOT)) and target in headings, identifier
            assert link.text().endswith(f' (p. {headings[target]})'), identifier
            assert (identifier, target) not in forward, (identifier, target)
            forward.add((identifier, target))
    assert uncovered == {f'u4-qbank-q{i}' for i in (1, 5, 7, 9, 12, 13, 16, 30, 31, 33, 35)}
    assert len(question_ids(unit)) == 120 and len(partial) == 33
    assert forward == reverse and len(forward) == 266
    print('PASS: 266 reciprocal heading links across 109 Unit 4 answers; 11 uncovered answers are labelled.')


def verify_faq_occurrences(doc):
    revision = SUBJECT / 'revision'
    audit = json.loads((revision / 'teacher-unit-4-faq-occurrences.json').read_text())
    paper_ids = set()
    paper_for = {}
    for name in audit['paper_sources']:
        data = json.loads((revision / name).read_text())
        for paper in data['papers']:
            paper_ids.add(paper['id'])
            for question in paper['part_a'] + paper['part_b']:
                for item in [question, *question.get('parts', [])]:
                    paper_for[item['id']] = paper['id']
    matches = audit['topic_matches']
    assert len(paper_ids) == 8
    assert set(matches) == question_ids(doc.ids['u4-faqs'])
    practice = doc.ids['u4-additional-practice'].parent
    assert question_ids(practice) == {identifier for identifier, ids in matches.items() if not ids}
    for identifier, ids in matches.items():
        assert len(ids) == len(set(ids)), identifier
        count = len({paper_for[id_] for id_ in ids})
        label = next(n for n in doc.ids[identifier].elements() if n.has_class('study-example-title'))
        suffix = f' · {count} of {len(paper_ids)} papers'
        assert label.text().endswith(suffix), identifier
        if not count:
            assert label.text().removesuffix(suffix) in {'Short practice', 'Long practice'}, identifier
    print('PASS: Unit 4 FAQ frequencies and additional practice grouping match the eight supplied papers.')


def normal(text):
    return re.sub(r'\s+', ' ', text).strip()


def flattened(blocks):
    words = []
    for block in blocks:
        if block['type'] in ('paragraph', 'heading'):
            words.extend(block['text'].split())
        elif block['type'] == 'question':
            words.extend(block['question'].split())
            words.extend(flattened(block['answer']))
        elif block['type'] == 'figure':
            words.extend(' '.join(block['source_text']).split())
        elif block['type'] == 'table':
            words.extend(' '.join(block['headers'] + sum(block['rows'], [])).split())
    return words


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-dir', type=Path)
    parser.add_argument('--baseline-ref', help='Compare Units 3 and 5 with an inspected Git ref')
    args = parser.parse_args()
    data = json.loads((SUBJECT / 'revision/teacher-unit-4.json').read_text())
    manifest = json.loads((SUBJECT / 'teacher-notes-unit-wise-manifest.json').read_text())
    text = (ROOT / RELATIVE_PAGE).read_text()
    doc = Document(text)
    ids = [n.attrs['id'] for n in doc.nodes if 'id' in n.attrs]
    assert len(ids) == len(set(ids)), 'Duplicate anchors'
    assert text.index('id="unit-3"') < text.index('id="unit-4"') < text.index('id="unit-5"')
    assert text.index('#unit-3') < text.index('#unit-4') < text.index('#unit-5')
    assert build(text, data) == text, 'Unit 4 rebuild must preserve the reviewed page'
    assert hashlib.sha256(TEACHER_PDF.read_bytes()).hexdigest() == TEACHER_PDF_SHA256
    for category, expected in CURATED.items():
        assert question_ids(doc.ids[f'u4-{category}']) == expected
    verify_provenance(doc, Document(NOTES_PAGE.read_text()))
    verify_faq_occurrences(doc)
    assert question_ids(doc.ids['u3-mid2']) == RELOCATED | {f'u3-mid2-q{i}' for i in range(1, 13)}
    curated_ids = set().union(*CURATED.values())
    archived_mid2 = next(d for d in data['documents'] if d['category'] == 'mid2')
    start = next(i for i, e in enumerate(archived_mid2['events']) if e.get('text') == '4 July 2024 - R22')
    history = '\n'.join(render_question(e) if e['type'] == 'question' else render_block(e)
                        for e in archived_mid2['events'][start:])
    unit3_mid2 = text.split('id="u3-mid2"', 1)[1].split('</section>', 1)[0]
    # Unit 3 adds provenance labels around these preserved historical answers.
    unit3_mid2 = unit3_mid2.replace(
        '<h5 class="teacher-notes-group">Suggested supplementary answer</h5>', ''
    ).replace(
        '<p class="collection-status"><small>Not covered in Teacher\'s pdf Unit 3.</small></p>', ''
    )
    assert history in unit3_mid2
    questions = [e for d in data['documents'] for e in d['events'] if e['type'] == 'question']
    assert len(questions) == 126
    assert [d['question_count'] for d in data['documents']] == [44, 18, 12, 19, 33]
    assert [d['page_count'] for d in data['documents']] == [12, 10, 8, 7, 6]
    for document in data['documents']:
        assert manifest['question_counts'][f'unit-4-{document["category"]}'] == document['question_count']
        for page in document['page_transcripts']:
            assert hashlib.sha256(page['text'].encode()).hexdigest() == page['text_sha256']
        for event in document['events']:
            if event['type'] != 'question':
                continue
            question = doc.ids[event['id']]
            visible = next(n for n in question.elements() if n.has_class('study-example-question'))
            assert normal(visible.text()) == normal(event['question']), event['id']
            solution = next(n for n in question.elements() if n.has_class('study-example-solution'))
            if event['id'] in curated_ids:
                assert source_text(event['question']) in text.split(f'id="{event["id"]}"', 1)[1].split('</summary>', 1)[0]
                assert solution.text().strip(), event['id']
                continue
            # Compare every supplied prose block, not just titles or answer length.
            rendered = normal(solution.text())
            for block in event['answer']:
                if block['type'] == 'paragraph' and not block['text'].startswith('Teacher notes · PDF'):
                    assert normal(block['text']) in rendered, (event['id'], block['text'])
                elif block['type'] == 'table':
                    for cell in block['headers'] + sum(block['rows'], []):
                        assert normal(cell) in rendered, (event['id'], cell)
            assert solution.text().strip(), event['id']
    class_test = doc.ids['u4-class-test']
    class_questions = [n for n in class_test.elements() if n.has_class('collection-question')]
    assert [n.attrs['id'] for n in class_questions] == [f'u4-class-test-q{i}' for i in range(1, 34)]
    unit_sections = [n.attrs['id'] for n in doc.ids['unit-4'].children
                     if getattr(n, 'tag', None) == 'section']
    assert unit_sections == ['u4-qbank', 'u4-mid2', 'u4-endsem', 'u4-faqs', 'u4-class-test']
    assert '#u4-class-test' in text.split('</aside>', 1)[0]
    assert 'CF₂=CF₂ → [–CF₂–CF₂–]ₙ' in doc.ids['u4-class-test-q30'].text()
    gaps = [q['id'] for q in questions if q.get('source_gap')]
    assert gaps == ['u4-qbank-q9', 'u4-qbank-q16']
    assert all('Source gap:' in doc.ids[q].text() for q in gaps)
    unit = list(doc.ids['unit-4'].elements())
    figures = manifest['unit_4_intake']['figures']
    assert len(figures) == 24
    for figure in figures:
        assert hashlib.sha256((ROOT / figure['src']).read_bytes()).hexdigest() == figure['sha256']
    for node in unit:
        for key in ('href', 'src'):
            value = node.attrs.get(key)
            if value:
                path, _, anchor = value.partition('#')
                assert (ROOT / path).is_file(), value
                if anchor and path == RELATIVE_PAGE:
                    assert anchor in doc.ids
    if args.baseline_ref:
        baseline = subprocess.check_output(['git', 'show', f'{args.baseline_ref}:{RELATIVE_PAGE}'], cwd=ROOT).decode()
        old3 = baseline.split('id="unit-3"', 1)[1].split('id="unit-4"', 1)[0]
        new3 = text.split('id="unit-3"', 1)[1].split('id="unit-4"', 1)[0]
        relocation = re.search(r'<h4 class="teacher-notes-group">Historical R22 papers · Corrosion</h4>.*?(?=</section>)',
                               new3, re.S)[0]
        assert old3 in (new3, new3.replace(relocation, '', 1)), 'Changes outside the Unit 3 relocation'
        assert text.split('id="unit-5"', 1)[1] == baseline.split('id="unit-5"', 1)[1]
        for category in ('qbank', 'mid2', 'faqs', 'class-test'):
            assert unit4_section(text, category)[0] == unit4_section(baseline, category)[0], category
        print('PASS: protected sections unchanged and historical corrosion answers preserved')
    if args.source_dir:
        import fitz  # optional original-source audit; ordinary checkout checks are stdlib-only
        for document in data['documents']:
            pdf = args.source_dir / document['source_filename']
            assert hashlib.sha256(pdf.read_bytes()).hexdigest() == document['sha256']
            original = fitz.open(pdf)
            words = []
            for index, page in enumerate(original):
                assert page.get_text() == document['page_transcripts'][index]['text']
                for block in page.get_text('dict')['blocks']:
                    if block['type'] != 0 or block['bbox'][1] > document.get('footer_top', 740):
                        continue
                    spans = [span for line in block['lines'] for span in line['spans']]
                    if spans[0]['size'] >= 15:
                        continue  # source title, represented by the Unit 4 shell
                    words.extend(' '.join(span['text'] for span in spans).split())
            assert Counter(words) == Counter(flattened(document['events'])), document['source_filename']
            for figure in figures:
                if f'-{document["category"]}-' not in figure['src']:
                    continue
                pix = original[figure['page'] - 1].get_pixmap(matrix=fitz.Matrix(2, 2), clip=fitz.Rect(figure['bbox']))
                saved = fitz.Pixmap(str(ROOT / figure['src']))
                assert pix.width == saved.width and pix.height == saved.height and pix.samples == saved.samples, figure['src']
        print('PASS: 5 PDF identities, all 43 page texts, complete native-word accounting and all 24 source-rendered crops')
    else:
        print('Original-PDF comparison not run; supply --source-dir to repeat source and pixel checks.')
    print('CHEMISTRY TEACHER UNIT 4 VERIFY: PASS — 6 Mid 2 questions, 12 End Sem questions, 25 FAQs, 12 relocated corrosion entries, PDF provenance and archived source checks.')


if __name__ == '__main__':
    main()
