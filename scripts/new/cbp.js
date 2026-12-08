(() => {
    'use strict';

    const storageKey = 'pankusdesk.cbp.v1';
    const checklist = document.querySelector('#cbp-checklist');
    const records = document.querySelector('#cbp-records');
    const recordTemplate = document.querySelector('#cbp-record-template');
    const addButton = document.querySelector('#cbp-add-record');
    const storageNote = document.querySelector('#cbp-storage-note');
    const checkboxes = [...checklist.querySelectorAll('input[type="checkbox"]')];

    function showStorageNotice() {
        storageNote.textContent = 'Browser storage is unavailable. Changes will last until you leave or reload this page.';
    }

    function loadProgress() {
        try {
            return JSON.parse(localStorage.getItem(storageKey)) || {};
        } catch {
            showStorageNotice();
            return {};
        }
    }

    function recordFields(record) {
        return [...record.querySelectorAll('input, select')];
    }

    function saveProgress() {
        const checked = checkboxes.filter(checkbox => checkbox.checked).map(checkbox => checkbox.name);
        const subjects = [...records.children].map(record =>
            Object.fromEntries(recordFields(record).map(field => [field.name, field.value]))
        );
        try {
            localStorage.setItem(storageKey, JSON.stringify({ checked, subjects }));
        } catch {
            showStorageNotice();
        }
    }

    function addSubject(values = {}) {
        const record = recordTemplate.content.firstElementChild.cloneNode(true);
        for (const field of recordFields(record)) {
            if (typeof values[field.name] === 'string') field.value = values[field.name];
        }
        record.querySelector('[data-remove]').addEventListener('click', () => {
            if (!window.confirm('Remove this subject from the tracker?')) return;
            record.remove();
            saveProgress();
            addButton.focus();
        });
        records.append(record);
        return record;
    }

    const saved = loadProgress();
    const checked = new Set(Array.isArray(saved.checked) ? saved.checked : []);
    for (const checkbox of checkboxes) checkbox.checked = checked.has(checkbox.name);
    if (Array.isArray(saved.subjects)) {
        for (const subject of saved.subjects) {
            if (subject && typeof subject === 'object') addSubject(subject);
        }
    }

    checklist.addEventListener('change', saveProgress);
    checklist.addEventListener('reset', event => {
        event.preventDefault();
        if (!window.confirm('Clear the project checklist?')) return;
        for (const checkbox of checkboxes) checkbox.checked = false;
        saveProgress();
    });
    records.addEventListener('input', saveProgress);
    addButton.addEventListener('click', () => {
        addSubject().querySelector('[name="semester"]').focus();
        saveProgress();
    });
    addButton.hidden = false;
})();
