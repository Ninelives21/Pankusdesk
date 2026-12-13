(async function () {
    'use strict';

    const page = document.querySelector('.pps-teacher-questions');
    const subjectPath = 'college/1-1/programming-problem-solving';
    const sections = [
        ['qbank', 'QBank', 'QBank'],
        ['mid1', 'Mid1', 'Mid 1'],
        ['mid2', 'Mid2', 'Mid 2'],
        ['endsem', 'EndSem', 'End Sem'],
    ];

    function node(tag, className, text) {
        const element = document.createElement(tag);
        if (className) element.className = className;
        if (text !== undefined) element.textContent = text;
        return element;
    }

    function questionText(text) {
        const wrapper = node('span', 'study-example-question');
        const parts = text.split(/^```[^\n]*\n([\s\S]*?)\n^```[ \t]*(?=\n|$)/gm);
        for (const [index, part] of parts.entries()) {
            if (index % 2) {
                wrapper.append(node('code', 'question-code', part));
            } else if (part.trim()) {
                wrapper.append(node('span', 'question-prose', part.trim()));
            }
        }
        return wrapper;
    }

    function occurrenceLabel(record) {
        const parts = [record.part && `Part ${record.part}`, `Q${record.question}`];
        if (record.marks != null) parts.push(`${record.marks} ${record.marks === 1 ? 'mark' : 'marks'}`);
        return parts.filter(Boolean).join(' · ');
    }

    function paperMetadata(record) {
        const commonPaper = record.source === '2026-01_R25_PPS_End_Sem.pdf';
        const branch = record.branch || (commonPaper ? 'common' : '');
        return [
            record.exam_date,
            record.scheme,
            branch === 'common' ? 'Common branches' : branch,
        ];
    }

    function sourceLabel(record) {
        const code = record.subject_code || (record.source === '2026-01_R25_PPS_End_Sem.pdf' ? '25ES1CS101' : '');
        const pages = record.source_pages ?? (record.page == null ? [] : [record.page]);
        return [code, record.source, pages.length && `${pages.length === 1 ? 'p.' : 'pp.'} ${pages.join(', ')}`]
            .filter(Boolean).join(' · ');
    }

    function accordion(id, record, answer, frequency) {
        const details = node('details', 'study-accordion-item study-accordion-item--example collection-question');
        details.id = id;
        const summary = node('summary');
        const copy = node('span', 'study-example-summary-copy');
        if (frequency) copy.append(node('span', 'study-example-title question-frequency', frequency));
        copy.append(questionText(record.question_text));
        if (!frequency) {
            const metadata = [occurrenceLabel(record), ...paperMetadata(record)].filter(Boolean).join(' · ');
            copy.append(node('small', 'question-source', metadata));
        }
        const toggle = node('span', 'study-accordion-toggle', '+');
        toggle.setAttribute('aria-hidden', 'true');
        summary.append(copy, toggle);
        const content = node('div', 'study-accordion-content study-example-solution');
        if (answer) {
            content.insertAdjacentHTML('beforeend', window.PankuPPSAnswers.render(answer));
        } else {
            content.append(node('p', 'collection-status', 'Answer pending.'));
        }
        details.append(summary, content);
        return { details, content };
    }

    function renderExam(list, label, records, pilot) {
        if (!records.length) {
            list.replaceChildren(node('p', 'collection-status', `No ${label} questions in the imported batch for this unit.`));
            return;
        }

        const items = document.createDocumentFragment();
        let previousPart;
        for (const record of records) {
            if (record.part && record.part !== previousPart) {
                items.append(node('h4', 'teacher-notes-group', `Part ${record.part}`));
            }
            previousPart = record.part;
            const { details, content } = accordion(record.id, record, pilot?.occurrences.get(record.id));
            content.append(node('p', 'question-source', `Source: ${sourceLabel(record)}`));
            if (record.cross_reference?.length) {
                content.append(node('p', 'collection-status',
                    `R25 cross-reference · ${record.cross_reference.map(number => `Unit ${number}`).join(', ')}`));
            }
            items.append(details);
        }
        list.replaceChildren(items);
    }

    function renderFaqs(list, unit, groups, byId, pilot, totalPapers) {
        const notice = node('p', 'collection-status', 'Frequency counts distinct imported exam papers containing a related question.');
        list.replaceChildren(notice);
        for (const group of groups) {
            const evidence = window.PankuPPSAnswers.faqEvidence(group, byId);
            if (evidence?.unit !== unit) continue;
            const { occurrences, papers } = evidence;

            const { details, content } = accordion(`faq-${group.id}`, occurrences[0],
                pilot?.occurrences.get(occurrences[0].id), window.PankuStudyUI.paperFrequency(papers, totalPapers));
            const sources = node('ul');
            for (const record of occurrences) {
                const item = node('li');
                const section = sections.find(([, exam]) => exam === record.exam);
                const label = [section?.[2], occurrenceLabel(record), ...paperMetadata(record)].filter(Boolean).join(' · ');
                const link = node('a', null, label);
                link.href = `${location.pathname}#${encodeURIComponent(record.id)}`;
                item.append(link, node('small', 'question-source', sourceLabel(record)));
                sources.append(item);
            }
            content.append(node('h4', null, 'Source occurrences'), sources);
            list.append(details);
        }
        if (list.childElementCount === 1) {
            list.append(node('p', 'collection-status', 'No repeated questions verified for this unit in the imported papers.'));
        }
    }

    async function readData(file) {
        const response = await fetch(`${subjectPath}/teacher-questions/${file}.json`);
        if (!response.ok) throw new Error(`Unable to load ${file} (${response.status})`);
        return response.json();
    }

    try {
        const recordsRequest = readData('questions');
        const [records, groups, pilot] = await Promise.all([
            recordsRequest, readData('faqs'), window.PankuPPSAnswers?.load(recordsRequest),
        ]);
        const byId = new Map(records.map(record => [record.id, record]));
        const paperCount = new Set(records.filter(record => record.exam !== 'QBank').map(window.PankuPPSAnswers.paperIdentity)).size;
        const coveredUnits = new Set(records.map(record => record.r25_unit)).size;
        const coverage = page.querySelector('[data-question-coverage]');
        if (coverage) {
            coverage.textContent = `${records.length} question occurrences · ${paperCount} examination papers · ${coveredUnits} R25 units`;
        }
        for (const unitSection of page.querySelectorAll('[data-pps-unit]')) {
            const unit = Number(unitSection.dataset.ppsUnit);
            const unitRecords = records.filter(record => record.r25_unit === unit);
            if (pilot && unitRecords.length) {
                const answered = unitRecords.filter(record => pilot.occurrences.has(record.id)).length;
                const completion = node('p', 'collection-status', `${answered} of ${unitRecords.length} question occurrences answered`);
                completion.dataset.unitAnswerCoverage = '';
                unitSection.querySelector('h2').after(completion);
            }
            for (const [section, exam, label] of sections) {
                const list = unitSection.querySelector(`#u${unit}-${section} [data-question-list]`);
                renderExam(list, label, unitRecords.filter(record => record.exam === exam), pilot);
            }
            renderFaqs(unitSection.querySelector(`#u${unit}-faqs [data-question-list]`), unit, groups, byId, pilot, paperCount);
        }
        function revealQuestion() {
            let id;
            try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
            const target = document.getElementById(id);
            if (!target?.matches('.collection-question')) return;
            if (target.closest('[id$="-faqs"]') || target.querySelector('[data-pps-answer]')) target.open = true;
            target.scrollIntoView({ behavior: 'instant', block: 'start' });
        }
        window.addEventListener('hashchange', revealQuestion);
        page.dataset.ppsQuestionsReady = 'true';
        revealQuestion();
    } catch (error) {
        console.error(error);
        for (const list of page.querySelectorAll('[data-question-list]')) {
            list.replaceChildren(node('p', 'collection-status', 'The question database could not be loaded. Reload the page to try again.'));
        }
    }
})();
