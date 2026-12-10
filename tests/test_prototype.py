"""Browser acceptance checks. Requires Python playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil, os
root=Path(__file__).resolve().parent.parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or None,headless=True,args=['--no-sandbox'])
    for w,h in [(1440,900),(390,844)]:
        page=browser.new_page(viewport={'width':w,'height':h}, reduced_motion='reduce')
        errors=[]; requests=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.on('request',lambda r:requests.append(r.url))
        page.set_content((root/'index.html').read_text(encoding='utf-8'),wait_until='load')
        assert page.locator('.scene.active').count()==1
        assert page.locator('#back').is_disabled()
        assert page.locator('#index button').nth(1).is_disabled()
        page.locator('#date').click(); assert page.locator('#date-info').is_visible()
        page.locator('#time').click(); assert page.locator('#time-info').is_visible()
        page.screenshot(path=str(root/f'preview-{w}-01.png'),full_page=True)
        page.locator('#next').click()
        for _ in range(3):page.locator('#place').click()
        assert page.locator('#crumb').inner_text().endswith('ایران')
        page.locator('#next').click();assert page.locator('#other').is_disabled()
        page.locator('#me').click()
        # The word "mozare" inside the control is a link (new tab); clicking it must not toggle the control.
        assert page.locator('#other .word-link').get_attribute('href')=='https://theblackbirdfield.com/'
        assert page.locator('#other .word-link').get_attribute('target')=='_blank'
        try:
            with page.expect_popup(timeout=4000) as _p: page.locator('#other .word-link').click()
            _p.value.close()
        except Exception: pass
        assert page.locator('#other').get_attribute('aria-pressed')=='false'
        page.locator('#other').click(position={'x':20,'y':20});assert page.locator('#identity-line').get_attribute('class')=='connected'
        page.screenshot(path=str(root/f'preview-{w}-03.png'),full_page=True)
        page.locator('#next').click(); assert page.locator('body').get_attribute('class')=='dark'
        page.locator('#duration').focus();page.keyboard.press('End');assert page.locator('#clock').inner_text()=='17:00'
        page.screenshot(path=str(root/f'preview-{w}-04.png'),full_page=True)
        page.locator('#next').click();page.locator('#thread-a').click();assert page.locator('#light-state').inner_text()=='INCIDENCE 1 / TRACE 1'
        assert page.locator('#thread-b .word-link').get_attribute('href')=='https://theblackbirdfield.com/'
        assert page.locator('#thread-b .word-link').get_attribute('target')=='_blank'
        page.locator('#thread-b').click(position={'x':10,'y':10});assert page.locator('#light-state').inner_text()=='INCIDENCE 2 / TRACE 2'
        page.screenshot(path=str(root/f'preview-{w}-05.png'),full_page=True)
        page.locator('#extinguish').click();assert page.locator('#light-state').inner_text()=='INCIDENCE 0 / TRACE 2'
        assert page.locator('#halo-a').get_attribute('class')=='halo retained'
        page.screenshot(path=str(root/f'preview-{w}-05-afterlight.png'),full_page=True)
        page.locator('#next').click();assert page.locator('#ending-trace').get_attribute('class')=='ending-trace on';page.locator('#but').click();assert page.locator('#blank').is_visible()
        page.locator('#back').click();assert page.locator('#light-state').inner_text()=='INCIDENCE 0 / TRACE 2'
        page.locator('#index button').first.click();assert page.locator('#date-info').is_visible()
        page.locator('#about').click();assert page.locator('#dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('#dialog').is_visible()
        page.locator('#restart').click();assert not page.locator('#date-info').is_visible();assert page.locator('#index button').nth(5).is_disabled()
        assert page.locator('#light-state').inner_text()=='INCIDENCE 0 / TRACE 0'
        assert not errors,errors
        assert not [r for r in requests if r.startswith(('http:','https:'))],requests
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        print(f'PASS {w}×{h}: route, disclosure, identity, timeline, optical incidence, extinction, retained trace, ending, back, dialog, reset, no JS errors, no external requests, no horizontal overflow')
        # Linked words (checked last: hovering intentionally loads the Wikimedia cover).
        assert page.locator('a.mark').get_attribute('href')=='https://theblackbirdfield.com/'
        assert page.locator('a.mark').get_attribute('target')=='_blank'
        for _ in range(5): page.locator('#next').click()
        assert page.locator('.wiki-word').get_attribute('href')=='https://fa.wikipedia.org/wiki/%D8%A8%D8%A7%D8%B2%D9%85%D8%A7%D9%86%D8%AF%D9%87_%D8%B1%D9%88%D8%B2'
        assert page.locator('.wiki-word').get_attribute('target')=='_blank'
        page.locator('.wiki-word').hover(); page.wait_for_timeout(700)
        assert page.locator('.wiki-card').is_visible()
        assert 'ایشی‌گورو' in page.locator('.wiki-card').inner_text()
        page.screenshot(path=str(root/f'preview-{w}-06-wiki-hover.png'),full_page=True)
        page.close()
    browser.close()
