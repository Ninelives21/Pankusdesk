(function () {
'use strict';
document.addEventListener('DOMContentLoaded', async () => {
 const page = document.querySelector('.institutional-document');
 if (!page) return;
 const contents = page.querySelector('.document-contents');
 const scrollToTarget = target => target?.scrollIntoView({ behavior: 'instant', block: 'start' });
 const unitFolds = new Map();
 if (page.hasAttribute('data-fold-document-units')) {
  for (const unit of page.querySelectorAll('.document-body > .teacher-notes-unit')) {
   const heading = unit.querySelector(':scope > h2');
   if (!heading) continue;
   const fold = document.createElement('details');
   fold.className = 'document-unit-fold';
   fold.name = 'question-units';
   const summary = document.createElement('summary');
   summary.append(heading);
   summary.addEventListener('click', event => {
    if (fold.open) return;
    event.preventDefault();
    fold.open = true;
    const hash = '#' + unit.id;
    if (location.hash !== hash) history.pushState(null, '', location.pathname + location.search + hash);
    scrollToTarget(unit);
   });
   fold.append(summary, ...unit.childNodes);
   unit.append(fold);
   unitFolds.set(unit, fold);
  }
 }
 const fragmentTarget = hash => {
  try {
   return document.getElementById(decodeURIComponent(hash.slice(1)));
  } catch {
   return null;
  }
 };
 const revealUnit = target => {
  const fold = unitFolds.get(target?.closest('.teacher-notes-unit'));
  if (fold) fold.open = true;
 };
 const followFragment = () => {
  const target = fragmentTarget(location.hash);
  if (!location.hash && unitFolds.size) unitFolds.values().next().value.open = true;
  revealUnit(target);
  scrollToTarget(target);
 };
 if (unitFolds.size) {
  unitFolds.values().next().value.open = true;
  revealUnit(fragmentTarget(location.hash));
  addEventListener('hashchange', followFragment);
 }
 const narrow = matchMedia('(max-width: 800px)');
 const setContents = () => { contents.open = !narrow.matches; };
 setContents();
 narrow.addEventListener('change', setContents);
 contents.addEventListener('click', event => {
  const link = event.target.closest('a');
  if (!link) return;
  const url = new URL(link.href);
  const target = fragmentTarget(url.hash);
  if (!target) return;
  event.preventDefault();
  revealUnit(target);
  window.PankuSectionNav?.refresh();
  if (narrow.matches) contents.open = false;
  history.pushState(null, '', `${url.pathname}${url.search}${url.hash}`);
  scrollToTarget(target);
 });
 try {
  await window.PankuStudyUI?.typesetMath?.(page);
 } catch (error) {
  console.warn('Document mathematics could not be typeset:', error);
 }
 if (location.hash) followFragment();
 page.dataset.documentReady = 'true';
});
})();
