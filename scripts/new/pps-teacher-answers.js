/* Shared PPS answers and reciprocal links, keyed by permanent question and topic IDs. */
(() => {
    'use strict';

    const subject = 'college/1-1/programming-problem-solving/';
    const questionPage = subject + 'teacher-notes-unit-wise.html';
    const { escapeHtml: esc, renderAnswerBlocks } = window.PankuStudyUI;
    const examLabels = { QBank: 'QBank', Mid1: 'Mid 1', Mid2: 'Mid 2', EndSem: 'End Sem' };
    const coverageLabels = {
        full: 'Teacher-supported answer',
        partial: 'Teacher-supported answer with supplementary material',
        'not-covered': 'Suggested answer',
    };
    let pilotRequest;

    async function read(path) {
        const response = await fetch(new URL(subject + path, document.baseURI));
        if (!response.ok) throw new Error(`Unable to load ${path} (${response.status})`);
        return response.json();
    }

    function paperIdentity(record) {
        return record.paper_id || record.source;
    }

    function faqEvidence(group, byId) {
        const occurrences = group.question_ids.map(id => byId.get(id));
        const unit = occurrences[0]?.r25_unit;
        if (!unit || occurrences.some(record => record?.r25_unit !== unit)) return null;
        const papers = new Set(occurrences.filter(record => record.exam !== 'QBank')
            .map(paperIdentity)).size;
        return papers >= 2 ? { occurrences, unit, papers } : null;
    }

    async function build(recordsRequest) {
        const [{ answers }, { topics }, questions] = await Promise.all([
            read('teacher-questions/answer-pilot.json'),
            read('teacher-class-notes-topic-index.json'),
            recordsRequest || read('teacher-questions/questions.json'),
        ]);
        const byTopic = new Map(topics.map(topic => [topic.id, topic]));
        const byQuestion = new Map(questions.map(question => [question.id, question]));
        const related = new Map(), occurrences = new Map(), views = new Map();
        for (const [id, answer] of Object.entries(answers)) {
            const references = answer.references.map(reference => ({
                ...reference, topic: byTopic.get(reference.topic),
            }));
            for (const occurrence of answer.occurrences) {
                const question = byQuestion.get(occurrence.question_id);
                const entry = { id, answer, occurrence, question, references };
                occurrences.set(question.id, entry);
                for (const [view, anchor] of Object.entries(occurrence.views || {})) {
                    views.set(`${view}#${anchor}`, entry);
                }
                for (const reference of references.filter(ref => ref.related !== false)) {
                    const anchor = reference.topic.anchor;
                    if (!related.has(anchor)) related.set(anchor, []);
                    related.get(anchor).push(entry);
                }
            }
        }
        return { occurrences, views, related, byQuestion };
    }

    function load(recordsRequest) {
        pilotRequest ??= build(recordsRequest).catch(error => {
            console.warn('PPS teacher-led answers could not be loaded:', error);
            return null;
        });
        return pilotRequest;
    }

    function formatPages(pages) {
        const ranges = [];
        for (const page of pages) {
            const last = ranges.at(-1);
            if (last && last[1] + 1 === page) last[1] = page;
            else ranges.push([page, page]);
        }
        const text = ranges.map(([first, last]) => first === last ? first : `${first}–${last}`).join(', ');
        return `${pages.length === 1 ? 'Page' : 'Pages'} ${text}`;
    }

    function blocks(items) {
        return items.map(block => {
            if (block.type !== 'figure') return renderAnswerBlocks([block]);
            const src = esc(subject + block.path);
            return `<figure class="study-figure"><a href="${src}"><img src="${src}" alt="${esc(block.alt)}"></a><figcaption>${esc(block.caption)}</figcaption></figure>`;
        }).join('');
    }

    function render(entry) {
        const { answer, occurrence, references } = entry;
        const variant = answer.variants?.[occurrence.variant] || [];
        const sourceLinks = references.map(({ topic, pages }) => {
            const href = `${subject}teacher-notes-unit-${topic.unit}.html#${encodeURIComponent(topic.anchor)}`;
            return `<li><a href="${esc(href)}">Teacher’s PDF — ${formatPages(pages)}</a> · ${esc(topic.title)}</li>`;
        });
        return `<section class="pps-pilot-answer" data-pps-answer="${esc(entry.id)}">
            <div class="study-solution-label">${coverageLabels[answer.coverage]}</div>
            ${blocks([...answer.blocks, ...variant])}
            ${answer.supplementary?.length ? `<section class="study-solution-part"><h4>Supplementary material</h4>${blocks(answer.supplementary)}</section>` : ''}
            ${answer.clarification ? `<aside class="study-mismatch-note" aria-label="Technical clarification"><div class="study-mismatch-note-label">Technical clarification</div><div class="study-mismatch-note-text">${esc(answer.clarification)}</div></aside>` : ''}
            ${sourceLinks.length ? `<ul class="document-source">${sourceLinks.join('')}</ul>` : ''}
        </section>`;
    }

    function questionLink(question) {
        const href = `${questionPage}#${encodeURIComponent(question.id)}`;
        const label = [question.part && `Part ${question.part}`, `Q${question.question}`,
            question.marks != null && `${question.marks} ${question.marks === 1 ? 'mark' : 'marks'}`].filter(Boolean).join(' · ');
        const branch = question.branch || (question.source === '2026-01_R25_PPS_End_Sem.pdf' ? 'common' : '');
        const source = [question.exam_date, question.scheme, branch === 'common' ? 'Common branches' : branch,
            question.subject_code].filter(Boolean).join(' · ');
        return `<li><a href="${esc(href)}">${esc(label)} · ${esc(question.question_text)}</a>${source ? ` <small>${esc(source)}</small>` : ''}</li>`;
    }

    async function addRelatedQuestions(notes) {
        const [pilot, faqs] = await Promise.all([
            load(),
            read('teacher-questions/faqs.json').catch(error => {
                console.warn('PPS FAQ backlinks could not be loaded:', error);
                return [];
            }),
        ]);
        if (!pilot) return;
        const faqsByQuestion = new Map();
        for (const group of faqs) {
            const question = faqEvidence(group, pilot.byQuestion)?.occurrences[0];
            if (!question) continue;
            const links = faqsByQuestion.get(question.id) || [];
            const href = `${questionPage}#faq-${encodeURIComponent(group.id)}`;
            links.push(`<li><a href="${esc(href)}">${esc(question.question_text)}</a></li>`);
            faqsByQuestion.set(question.id, links);
        }
        const destination = document.getElementById(location.hash.slice(1));
        const position = destination?.getBoundingClientRect().top;
        for (const [anchor, entries] of pilot.related) {
            const topic = document.getElementById(anchor);
            if (!notes.contains(topic)) continue;
            const groups = new Map();
            for (const { question } of entries) {
                if (!groups.has(question.exam)) groups.set(question.exam, []);
                groups.get(question.exam).push(question);
            }
            const lists = [...groups].map(([exam, questions]) =>
                `<p><strong>${esc(examLabels[exam] || exam)}</strong></p><ul>${questions.map(questionLink).join('')}</ul>`);
            const faqLinks = entries.flatMap(({ question }) => faqsByQuestion.get(question.id) || []);
            if (faqLinks.length) lists.unshift(`<p><strong>FAQs</strong></p><ul>${faqLinks.join('')}</ul>`);
            topic.insertAdjacentHTML('afterend', `<details class="study-explainer related-questions">
                <summary>Related questions (${entries.length + faqLinks.length})</summary>
                <div class="study-explainer-content">${lists.join('')}</div>
            </details>`);
        }
        // Panels can arrive after the browser has already landed on a PDF or topic anchor.
        if (position >= 0 && position < innerHeight / 2) {
            const offset = destination.getBoundingClientRect().top - position;
            if (offset) scrollBy({ top: offset, behavior: 'instant' });
        }
        notes.dataset.ppsRelatedReady = 'true';
    }

    window.PankuPPSAnswers = { load, render, faqEvidence, paperIdentity };
    const notes = document.querySelector('.teacher-notes-collection .document-body:has(.source-page)');
    if (notes) addRelatedQuestions(notes);
})();
