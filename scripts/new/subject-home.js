(function () {
'use strict';
const esc = value => String(value ?? '').replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
async function json(path) {
 const response = await fetch(new URL(path, document.baseURI));
 if (!response.ok) throw new Error(`Resource metadata returned ${response.status}`);
 return response.json();
}
function card(resource, root) {
 const href = resource.href ? new URL(resource.href, root).href : '';
 return `<article class="study-tool-card"${resource.id ? ` id="${esc(resource.id)}"` : ''}><div class="tool-label">${esc(resource.label || 'Study resource')}</div><h3>${href ? `<a class="subject-card-link" href="${esc(href)}">${esc(resource.title)}</a>` : esc(resource.title)}</h3><p>${esc(resource.description)}</p>${resource.state ? `<span class="tool-state">${esc(resource.state)}</span>` : ''}${resource.links || ''}${resource.items ? `<ul class="subject-resource-links">${resource.items.map(item => `<li><a href="${esc(new URL(item.href,root))}">${esc(item.title)}</a></li>`).join('')}</ul>` : ''}${href ? `<span class="tool-action" aria-hidden="true">${esc(resource.action || 'Open resource')} →</span>` : ''}</article>`;
}
function unitLinks(config, subject, root) {
 return (config.availableUnits || []).map(number => {
  const unit = subject.units.find(item => Number(item.number) === Number(number));
  const href = new URL(config.hrefPattern.replace('{unit}', number), root);
  return `<li><a href="${esc(href)}">Unit ${number} · ${esc(unit?.title || '')}</a></li>`;
 }).join('');
}
function renderUnitResources(page, extra, subject, root) {
 const worksheet = subject.studyResources.find(item => extra.visibleStudyResources.includes(item.title));
 const questionGrid = page.querySelector('[data-question-units]');
 if (questionGrid) {
  questionGrid.innerHTML = extra.questionUnits.map(({unit, worksheetAnchor, mids}) => {
   const {title} = subject.units.find(item => item.number === unit);
   const categories = [...mids.map(mid => `Mid ${mid}`), 'End-Sem', 'FAQs'];
   return card({
    id: `unit-${unit}`, label: `Unit ${unit}`, title, description: 'QBank',
    links: `<ul class="subject-resource-links">
     <li><a href="${esc(new URL(extra.textbookQuestionsPage, root))}?unit=${unit}">Textbook Questions</a></li>
     <li><a href="${esc(new URL(worksheet.href, root))}#${esc(worksheetAnchor)}">${esc(worksheet.title)}</a></li>
     ${categories.map(name => `<li>${esc(name)} <small>Unavailable</small></li>`).join('')}
    </ul>`
   }, root);
  }).join('');
  return;
 }

 const bank = {
  label:'Practice', title:'Existing Question Bank', description:'Textbook questions and worked worksheet solutions.',
  href:extra.textbookQuestionsPage, action:'Open textbook questions',
  items:[{title:worksheet.title, href:worksheet.href}]
 };
 page.querySelector('[data-questions]').innerHTML = [...extra.questions, bank].map(item => card(item, root)).join('');
 page.querySelector('[data-class-units]').innerHTML = subject.units.map(({number, title}) => {
  const available = subject.classNotes.availableUnits.includes(number);
  const supplement = extra.notes.find(item => item.unit === number);
  return card({
   id:supplement?.id, label:`Unit ${number}`, title,
   description:available ? '' : 'Class notes unavailable',
   href:available ? `${extra.classNotesPage}?unit=${number}` : '', action:'Open class notes',
   items:supplement ? [{title:supplement.label, href:supplement.href}] : null
  }, root);
 }).join('');
 page.querySelector('[data-notes]').innerHTML = card(textbookCard(extra), root);
}

function textbookCard(extra) {
 return {title:'Textbook Notes',description:'Existing textbook-led notes, organised by unit.',label:'Textbook reference',href:extra.textbookNotesPage,action:'Open textbook notes'};
}

function renderExamHome(page, extra, subject, root) {
 const link = (href, title) => `<a href="${esc(new URL(href, root))}">${esc(title)}</a>`;
 const row = (title, actions, detail = '') => `<div class="resource-row"><div><strong>${esc(title)}</strong>${detail ? `<small>${esc(detail)}</small>` : ''}</div><div class="resource-actions">${actions}</div></div>`;
 const {units, practice, classNotes} = subject;
 const short = extra.notes[0];
 const questions = [
  ...extra.questions,
  {label:'Previous papers', title:'End Sem Papers & Solutions', description:'R25 · 2025–26 opens first. Includes R22 papers from 2024–25 and 2023–24.', href:practice.pyqs.href, action:'Open solved papers'},
  {label:'SE 1', title:'School-recommended Questions', description:'Assigned problems by unit with worked textbook solutions.', href:subject.studyResources.find(item => item.practiceKey === 'schoolGuidance').href, action:'Open SE 1 questions'}
 ];
 page.querySelector('[data-questions]').innerHTML = questions.map(item => card(item, root)).join('');
 page.querySelector('[data-notes]').innerHTML = units.map(({number,title}) => {
  const href = extra.teacherUnitPages?.[number];
  return card({label:`Unit ${number}`, title, description:href ? extra.teacherUnits[number] : 'Teacher’s notes unavailable',
   href, action:'Open teacher’s notes'}, root);
 }).join('');
 page.querySelector('[data-textbooks]').innerHTML = units.map(({number,title}) =>
  row(`Unit ${number} · ${title}`, link(`unit-${number}.html`, 'Notes') + link(practice.unitQuestions.hrefPattern.replace('{unit}',number), 'Exercises'))
 ).join('');
 page.querySelector('[data-other]').innerHTML = [
  row(short.title, short.items.map(item => link(item.href,item.title)).join(''), short.description),
  ...subject.studyResources.filter(item => !item.practiceKey).map(item => row(item.title, link(item.href,item.state))),
  row(classNotes.label, classNotes.availableUnits.map(n => link(classNotes.hrefPattern.replace('{unit}',n),`Unit ${n}`)).join('')),
  row('Class Log', link(extra.classLogPage,'Browse by date'))
 ].join('');
}
document.addEventListener('DOMContentLoaded', async () => {
 const page = document.querySelector('.subject-home');
 if (!page) return;
 const targets = page.querySelectorAll('[data-questions], [data-notes], [data-class-units], [data-question-units], [data-textbooks], [data-other]');
 try {
  const [extra, subject] = await Promise.all([json(page.dataset.indexResourcesJson), page.dataset.subjectJson ? json(page.dataset.subjectJson) : Promise.resolve(null)]);
  const root = new URL(page.dataset.indexResourcesJson, document.baseURI);
  const questions = [...extra.questions], notes = [...extra.notes];
  if (subject) {
   const identity = document.createElement('p');
   identity.className = 'subject-identity';
   identity.textContent = `${subject.code} · ${subject.credits} credits`;
   page.querySelector('h1').after(identity);
  }
  if (extra.questionUnits) {
   page.classList.add('subject-home--note-cards');
   renderUnitResources(page, extra, subject, root);
   page.dataset.homeReady = 'true';
   const hash = decodeURIComponent(location.hash.slice(1));
   const target = ['textbook-study', 'subject-unit-grid'].includes(hash) ? 'notes' : hash;
   document.getElementById(target)?.scrollIntoView();
   return;
  }
  if (extra.teacherUnits) {
   renderExamHome(page, extra, subject, root);
   page.dataset.homeReady = 'true';
   document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
   return;
  }
  if (subject) {
   for (const entry of subject.studyResources || []) {
    if (extra.visibleStudyResources && !extra.visibleStudyResources.includes(entry.title)) continue;
    const resource = {...subject.practice?.[entry.practiceKey], ...entry};
    if (entry.unitResources) {
     notes.push({...resource, links:`<ul class="subject-resource-links">${entry.unitResources.filter(unit => unit.href).map(unit => `<li><a href="${esc(new URL(unit.href, root))}">Unit ${unit.number} · ${esc(subject.units.find(item => item.number === unit.number)?.title || unit.title || '')}</a>${unit.state ? ` <small>${esc(unit.state)}</small>` : ''}</li>`).join('')}</ul>`});
    } else if (resource.href || resource.state) {
     const isQuestion = !!entry.practiceKey || /worksheet/i.test(entry.title);
     (isQuestion ? questions : notes).push(resource);
    }
   }
   const classes = subject.classNotes;
   if (classes?.availableUnits?.length) {
    if (extra.classNotesPage) notes.push({title:classes.label,description:classes.description,label:'Class notes',href:extra.classNotesPage,action:'Open class notes'});
    else notes.unshift({title:classes.label,description:classes.description,label:'Class notes',links:`<ul class="subject-resource-links">${unitLinks(classes,subject,root)}</ul>`});
   }
   const bookQuestions = subject.practice?.unitQuestions;
   if (bookQuestions?.availableUnits?.length) {
    if (extra.textbookQuestionsPage) {
     questions.push({title:'Textbook Questions',description:bookQuestions.description,label:'Textbook practice',href:extra.textbookQuestionsPage,action:'Open textbook questions'});
    } else {
     questions.push({title:'Textbook Questions',description:bookQuestions.description,label:'Textbook practice',links:`<ul class="subject-resource-links">${unitLinks(bookQuestions,subject,root)}</ul>`});
    }
   }
   if (extra.noteUnitCards) page.classList.add('subject-home--note-cards');
   if (extra.textbookNotesPage) {
    notes.push(textbookCard(extra));
   } else {
   notes.push({title:'Textbook Notes',label:'Textbook reference',description:'Existing textbook-led pages, organised by unit. Publication states are shown as recorded; draft and scaffold pages are still in progress.',links:`<ul class="subject-resource-links" id="subject-unit-grid">${subject.units.filter(unit => !extra.textbookNoteUnits || extra.textbookNoteUnits.includes(unit.number)).map(unit => `<li><a href="${esc(new URL(`unit-${unit.number}.html`,root))}">Unit ${unit.number} · ${esc(unit.title)}</a> <small>${esc(unit.publicationStatus)}</small></li>`).join('')}</ul>`});
   }
  }
  const visibleQuestions = extra.visibleQuestionIds
   ? questions.filter(resource => extra.visibleQuestionIds.includes(resource.id))
   : questions;
  for (const [key,resources] of [['questions',visibleQuestions],['notes',notes]]) {
   page.querySelector(`[data-${key}]`).innerHTML = resources.length ? resources.map(resource => card(resource,root)).join('') : `<p class="subject-empty">No ${key} have been added for this subject yet.</p>`;
  }
  page.dataset.homeReady = 'true';
  const aliases = {'school-guidance-title':'questions','textbook-study':extra.noteUnitCards ? 'notes' : 'subject-unit-grid','subject-unit-grid':extra.noteUnitCards ? 'notes' : 'subject-unit-grid'};
  const hash = decodeURIComponent(location.hash.slice(1));
  document.getElementById(aliases[hash] || hash)?.scrollIntoView();
 } catch (error) {
  console.error('Subject resources could not be loaded:',error);
  for (const target of targets) target.innerHTML = '<p class="unit-error">Resources could not be loaded. Please reload this page or try again later.</p>';
 }
});
})();
