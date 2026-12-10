"""Browser acceptance checks for Outage / رفته. Requires Python playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil, os
root = Path(__file__).resolve().parent.parent
uri = (root / 'index.html').as_uri()
WORDS = ['در ۱۸ آذر ۱۴۰۵', 'and/و', '9 Dec 2026', 'ساعت نزدیک', 'غروب', 'منزل خندان', 'من', 'mozare',
         'خ زارتشت', 'خ شریعتی', 'تهران', 'ایران', 'برق رفته', 'Power Outage', 'از حدود', 'عصر',
         'تا نزدیک', 'غروب', 'اومده و نیومده', 'مشغولم', 'به تماشای', 'بازمانده‌ی روز',
         'اینا رو نوشتم ولی', 'ایشی‌گورو نیستم']
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or None, headless=True)
    for w, h in [(1440, 900), (390, 844)]:
        page = browser.new_page(viewport={'width': w, 'height': h})
        errors, requests = [], []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('request', lambda r: requests.append(r.url))
        # 1. the whole sheet at once
        page.goto(uri + '?all'); page.wait_for_function("document.documentElement.dataset.state==='written'")
        texts = page.eval_on_selector_all('#sheet text', 'ts=>ts.filter(t=>!t.closest(".calgrid")&&!t.closest(".clockg")).map(t=>t.textContent.trim()).filter(t=>t&&t!=="–"&&t!=="/")')
        assert sorted(texts) == sorted(WORDS), set(texts) ^ set(WORDS)          # only the manuscript's words
        assert page.evaluate("() => [...document.querySelectorAll('#sheet text:not(.on)')].filter(t=>!t.closest('.calgrid')&&!t.closest('.clockg')).length") == 0
        assert page.evaluate("document.documentElement.classList.contains('off')")   # the outage left the lamp off
        assert 'past' in page.get_attribute('#ray1', 'class') and 'on' in page.get_attribute('#aggDot', 'class') and 'past' in page.get_attribute('#agg', 'class')  # rays aggregated, dot stays
        assert page.get_attribute('#aMz', 'href') == 'https://theblackbirdfield.com/' and page.get_attribute('#aMz', 'target') == '_blank'
        assert page.get_attribute('#aRem', 'target') == '_blank'
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert 'linked' in page.get_attribute('#aMz', 'class') and 'linked' in page.get_attribute('#aRem', 'class')
        page.screenshot(path=str(root / f'preview-{w}-written.png'))
        # 2. emerging by the reader's hand
        page.goto(uri); page.wait_for_function("document.querySelector('#gMe.live')", timeout=15000)
        page.screenshot(path=str(root / f'preview-{w}-home.png'))
        assert page.locator('.live').count() == 3
        assert page.evaluate("getComputedStyle(document.querySelector('#tMe')).fill") != page.evaluate("getComputedStyle(document.querySelector('#tAzar')).fill")  # touchable reads warm
        page.locator('#gMe').click(); assert 'mz' in page.evaluate('outage.done()')
        assert page.evaluate("getComputedStyle(document.querySelector('#gMe')).outlineStyle") == 'none'  # no focus box after a click
        page.wait_for_function("document.querySelector('#aMz.live')")
        page.locator('#aMz').click()                                              # sends its ray, does not navigate
        assert 'ray2' in page.evaluate('outage.done()') and len(page.context.pages) == 1
        page.locator('#gCross').focus(); page.keyboard.press('Enter')
        assert 'out' in page.evaluate('outage.done()')
        page.wait_for_timeout(3200); assert page.evaluate("document.documentElement.classList.contains('off')")
        page.evaluate('outage.begin()'); assert page.evaluate('outage.done()') == []
        assert not errors, errors
        assert not [r for r in requests if r.startswith(('http:', 'https:'))], requests
        print(f'PASS {w}x{h}: manuscript words only, full sheet, lamp off, rays to trace, links, touch/keyboard emergence, restart, no errors, no network, no overflow')
    browser.close()
