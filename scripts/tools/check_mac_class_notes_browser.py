#!/usr/bin/env python3
"""Run with Python Playwright against a served checkout or --base-url preview origin."""
import argparse
from urllib.parse import urljoin

from playwright.sync_api import expect, sync_playwright


def open_notes(page, url):
    page.goto(url)
    page.wait_for_selector('[data-document-ready="true"], .class-notes-error', state='attached')
    expect(page.locator('.class-notes-error')).to_have_count(0)
    expect(page.locator('main')).to_have_attribute('data-document-ready', 'true')


def check_unit(page, home, number, available):
    url = urljoin(home, f'unit-{number}-class-notes.html')
    open_notes(page, url)
    links = page.locator('[data-topic-nav] a')
    targets = links.evaluate_all("""links => links.map(link => {
        const id = decodeURIComponent(link.hash.slice(1));
        const target = document.getElementById(id);
        if (!id || link.origin !== location.origin || link.pathname !== location.pathname ||
            !target?.matches('.document-body > .document-page') ||
            target.querySelector(':scope > h2')?.textContent.trim() !== link.textContent.trim())
            throw Error('Invalid topic link: ' + link.href);
        return id;
    })""")
    assert targets and len(set(targets)) == len(targets), targets
    assert targets == page.locator('.document-body > :is(section, article)').evaluate_all(
        'entries => entries.map(entry => entry.id)'), targets
    if number in (1, 2, 3, 4, 5):
        count = {1: 6, 2: 7, 3: 8, 4: 8, 5: 8}[number]
        assert targets == [f'topic{i}' for i in range(1, count + 1)], targets

    if available:
        assert 'availability' not in targets
        body = page.locator('.document-body')
        math = body.locator('mjx-container mjx-math')
        assert math.count() > 0, f'Unit {number} has no rendered equations'
        expect(body.locator('mjx-merror, [data-mjx-error]')).to_have_count(0)
        assert body.locator('.formula:not(:has(mjx-math))').count() == 0
        images = body.locator('img')
        sources = images.evaluate_all("""async images => Promise.all(images.map(async image => {
            const details = image.closest('details');
            if (details) details.open = true;
            image.loading = 'eager';
            await image.decode();
            if (!image.naturalWidth) throw Error(image.src);
            return image.src;
        }))""")
        if page.locator('main.topic-notes').count():
            assert sources, f'Unit {number} has no scans'
        if number in (1, 2):
            assert len(set(sources)) == {1: 31, 2: 26}[number]
        if number == 3:
            scans = body.locator('details img').evaluate_all('imgs => imgs.map(img => img.src)')
            graphs = body.locator('figure img').evaluate_all('imgs => imgs.map(img => img.src)')
            assert len(set(scans)) == 36 and len(set(graphs)) == 12
            expect(body.locator('aside')).to_have_count(18)
        if number == 4:
            expect(body.locator('article.class-notes-page-block')).to_have_count(46)
            expect(body.locator('aside')).to_have_count(30)
            scans = body.locator('details img').evaluate_all('imgs => imgs.map(img => img.src.split("/").pop())')
            assert set(scans) == {f'page-{i:02}.jpg' for i in range(1, 52)}
            expect(body.locator('figure img[src$="/limit-paths.png"]')).to_have_count(1)
        if number == 5:
            # Preserve the original academic equation count independently of added question links.
            expect(body.locator('mjx-container mjx-math:not(.related-questions mjx-math)')).to_have_count(230)
            expect(body.locator('article.class-notes-page-block')).to_have_count(71)
            expect(body.locator('aside')).to_have_count(18)
            scans = body.locator('details img').evaluate_all('imgs => imgs.map(img => img.src.split("/").pop())')
            assert set(scans) == {f'page-{i:02}.jpg' for i in range(1, 47)}
            graphs = body.locator('figure img[src$=".png"]').evaluate_all('imgs => imgs.map(img => img.src)')
            assert len(set(graphs)) == 14
        print(f'Unit {number}: {len(targets)} links, {math.count()} equations, {len(sources)} images')
    else:
        assert targets == ['availability']
        print(f'Unit {number}: availability notice')

    page.get_by_role('link', name='↑ Back to MAC homepage').click()
    page.wait_for_url(home)
    expect(page.locator('a[href*="unit-2-class-notes.html"]')).to_be_visible()
    if number in (4, 5):
        page.locator(f'a[href*="unit-{number}-class-notes.html"]').click()
        page.wait_for_url(url)
        expect(links).to_have_count(8)
        for width in (390, 768, 1280):
            page.set_viewport_size({'width': width, 'height': 800})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
            assert body.locator('mjx-container').evaluate_all(
                'nodes => nodes.every(node => !node.clientWidth || node.scrollWidth <= node.clientWidth + 2)'
            ), width
        links.last.click()
        expect(links.last).to_have_attribute('aria-current', 'location')


def check_extra_siblings(page, home):
    # Exercise the formerly fatal case separately from the unmodified pages.
    def append_siblings(route):
        response = route.fetch()
        route.fulfill(response=response, body=response.text() +
                      '<script data-preview-test></script><aside id="extra">Additional working</aside>')

    page.route('**/unit-2-class.html', append_siblings)
    open_notes(page, urljoin(home, 'unit-2-class-notes.html'))
    expect(page.locator('[data-topic-nav] a')).to_have_count(7)
    expect(page.locator('.document-body > #extra')).to_have_text('Additional working')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:8000/')
    parser.add_argument('--chromium')
    parser.add_argument('--ignore-https-errors', action='store_true')
    args = parser.parse_args()
    home = urljoin(args.base_url.rstrip('/') + '/', 'college/1-1/matrices-calculus/index.html')
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium)
        page = browser.new_page(ignore_https_errors=args.ignore_https_errors)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        subject = page.request.get(urljoin(home, 'subject.json')).json()
        available = set(subject['classNotes']['availableUnits'])
        assert 5 in available
        for unit in subject['units']:
            number = unit['number']
            check_unit(page, home, number, number in available or bool(unit.get('classNotesFragment')))
            assert not errors, errors
        check_extra_siblings(page, home)
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    main()
