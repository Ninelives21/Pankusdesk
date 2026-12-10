(() => {
  const contents = document.querySelector('.document-contents nav');
  const indicator = document.querySelector('.document-current-page');
  const body = document.querySelector('.document-body');
  const links = new Map([...contents.querySelectorAll('a')].map(link =>
    [new URL(link.href).hash.slice(1), link]));
  const targets = [...body.querySelectorAll('[id]')].filter(target => links.has(target.id));
  const pages = targets.filter(target => target.matches('.source-page'));
  const topics = targets.filter(target => !target.matches('.source-page'));
  let activePage, activeTopic, frame;

  function current(items) {
    const line = Math.min(135, innerHeight * .3);
    const atBottom = scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 3;
    if (atBottom) {
      // A deep link near the end may be unable to reach the usual reading line.
      const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      const top = target?.getBoundingClientRect().top;
      if (top >= 0 && top < innerHeight) {
        const linked = items.find(item => item === target || item.contains(target));
        if (linked) return linked;
      }
      return items.at(-1);
    }
    return items.findLast(target => target.getBoundingClientRect().top <= line) || items[0];
  }

  function mark(previous, target) {
    if (target === previous) return;
    links.get(previous?.id)?.removeAttribute('aria-current');
    links.get(target.id).setAttribute('aria-current', 'location');
  }

  function update() {
    frame = null;
    const page = current(pages), topic = current(topics);
    if (page !== activePage) {
      mark(activePage, page);
      indicator.textContent = 'Currently viewing: PDF p. ' + page.dataset.sourcePage;
      activePage = page;
    }
    const focus = contents.contains(document.activeElement) ? document.activeElement : null;
    if (topic !== activeTopic) {
      mark(activeTopic, topic);
      activeTopic = topic;
    }
    const link = focus || links.get(topic.id);
    if (!link.getClientRects().length) return;
    const bounds = link.getBoundingClientRect(), menu = contents.getBoundingClientRect();
    if (bounds.top < menu.top) contents.scrollTop += bounds.top - menu.top - 8;
    else if (bounds.bottom > menu.bottom) contents.scrollTop += bounds.bottom - menu.bottom + 8;
  }

  function schedule() {
    if (frame == null) frame = requestAnimationFrame(update);
  }

  addEventListener('scroll', schedule, {passive: true});
  addEventListener('resize', schedule);
  addEventListener('hashchange', schedule);
  addEventListener('popstate', schedule);
  addEventListener('load', schedule);
  contents.closest('details').addEventListener('toggle', schedule);
  new ResizeObserver(schedule).observe(body);
  schedule();
})();
