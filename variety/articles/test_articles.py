"""Browser test of the article components. Run: python3 variety/articles/test_articles.py [folder for screenshots]
Clicks through all five at 360 and 1280 px, light and dark, plus keyboard, reduced motion, no-JavaScript and bad-data checks."""
import re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent; OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else None; URL = (HERE / 'demo.html').resolve().as_uri(); bad = []
def ok(c, m):
    if not c: bad.append(m); print('FAIL', m)
with sync_playwright() as p:
    b = p.chromium.launch()
    def page(w, scheme='light', **k):
        c = b.new_context(viewport={'width': w, 'height': 800}, color_scheme=scheme, **k); g = c.new_page()
        g.on('console', lambda m: ok(m.type not in ('error', 'warning'), f'{w} {scheme} console: {m.text}')); g.on('pageerror', lambda e: ok(False, f'{w} {scheme} error: {e}'))
        g.on('request', lambda r: ok(r.url.startswith(('file:', 'data:')), f'external request {r.url}')); g.goto(URL); return g
    for w in (360, 1280):
        for s in ('light', 'dark'):
            g = page(w, s); T = f'{w}_{s}'
            def shot(tag, name):
                g.wait_for_timeout(120); fit = g.evaluate('document.documentElement.scrollWidth<=innerWidth'); ok(fit, f'{T} {name}: page scrolls sideways'); ok('[object' not in g.locator(tag).inner_text() and 'undefined' not in g.locator(tag).inner_text(), f'{T} {name}: broken text')
                over = g.evaluate('''t=>{const a=document.querySelector(t).shadowRoot.querySelector('.app'),R=a.getBoundingClientRect();return [...a.querySelectorAll('*')].filter(e=>!e.closest('svg,.sr,.cut')&&!e.matches('.n i')&&e.getClientRects().length).filter(e=>{const r=e.getBoundingClientRect();return r.right>R.right+1||r.left<R.left-1||(getComputedStyle(e).display!=='inline'&&(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+3)&&e.clientWidth&&!e.matches('.board,.side,.stage,.map,.app,.lane,input')&&![...e.children].some(c=>getComputedStyle(c).position==='absolute'))}).map(e=>e.className+':'+e.textContent.slice(0,40))}''', tag); ok(not over, f'{T} {name}: overflow {over[:4]}')
                if OUT: OUT.mkdir(exist_ok=True, parents=True); g.locator(tag).screenshot(path=str(OUT / f'{T}_{name}.png'))
            for part in ('sc-explore', 'sc-decide', 'sc-bench', 'sc-fault', 'sc-steps'): g.locator(f'{part} .app').wait_for()
            x = g.locator('sc-explore'); shot('sc-explore', 'explore0'); parts = x.locator('.part')
            for i in range(parts.count()):
                parts.nth(i).click(); ok(x.locator('.open').count() == 1, 'explore opens one panel'); t = x.get_by_role('button', name='When it fails')
                if t.count(): t.click(); ok(x.locator('.bad .flow li').count() >= 1, 'explore shows effects')
                parts.nth(i).click(); ok(x.locator('.open').count() == 0, 'explore closes')
            x.get_by_role('button', name='API gateway').click(); shot('sc-explore', 'explore1')
            x.get_by_role('button', name='Trusted certificates').click(); x.get_by_role('button', name='When it fails').click(); g.wait_for_timeout(1300); shot('sc-explore', 'explore2')
            x = g.locator('sc-decide'); shot('sc-decide', 'decide0')
            for i in (0, 1, 0, 0): x.locator('.opts button').nth(i).click()
            shot('sc-decide', 'decide1')
            for i in (0, 0, 1): x.locator('.opts button').nth(i).click()
            ok('Write an automation script' in x.locator('.res h4').inner_text(), 'decide reaches script'); shot('sc-decide', 'decide2')
            x.locator('.trail button').first.click(); x.locator('.opts button').nth(1).click(); ok('Java class' in x.locator('.res h4').inner_text(), 'decide early Java'); x.get_by_role('button', name='Start again').click()
            for i in (0, 2, 1, 1, 0, 0, 1): x.locator('.opts button').nth(i).click()
            ok('Java class' in x.locator('.res h4').inner_text(), 'decide Java by count')
            x.get_by_role('button', name='Start again').click()
            for i in (0, 1, 1, 1, 0, 0, 1): x.locator('.opts button').nth(i).click()
            ok('Split' in x.locator('.res h4').inner_text(), 'decide split')
            x = g.locator('sc-bench'); shot('sc-bench', 'bench0'); cut = x.get_by_role('slider'); r = cut.bounding_box(); cut.scroll_into_view_if_needed(); r = cut.bounding_box(); v = int(cut.get_attribute('aria-valuenow'))
            g.mouse.move(r['x'] + r['width'] / 2, r['y'] + r['height'] / 2); g.mouse.down(); g.mouse.move(r['x'] + r['width'] / 2 + (0 if w < 700 else 200), r['y'] + r['height'] / 2 + (120 if w < 700 else 0), steps=5); g.mouse.up(); ok(int(cut.get_attribute('aria-valuenow')) > v + 8, f'{T} bench drag'); shot('sc-bench', 'bench1')
            for i in range(4): x.locator('.list button').nth(i).click(); g.wait_for_timeout(200)
            x.locator('.list button').first.click(); g.wait_for_timeout(1300); shot('sc-bench', 'bench2')
            x.locator('.bar button').first.click(); g.wait_for_timeout(1400); ok(cut.get_attribute('aria-valuenow') == '100', 'bench all before'); shot('sc-bench', 'bench3')
            x = g.locator('sc-fault'); shot('sc-fault', 'fault0'); x.locator('.run').nth(1).click(); x.locator('.run').first.click(); x.locator('.cause .btn').nth(3).click(); ok('Not this one' in x.locator('.say').inner_text(), 'fault wrong pick'); shot('sc-fault', 'fault1')
            for c in (2, 0, 4):
                for i in range(6): x.locator('.run').nth(i).dispatch_event('click')
                ok(x.locator('.cause.out').count() == 4, 'fault clears four'); x.locator('.cause .btn').nth(c).click(); ok('Root cause note' in x.locator('.say').inner_text(), 'fault solved')
                if c == 2: shot('sc-fault', 'fault2')
                x.get_by_role('button', name='Same symptom').click()
            x.locator('.cause .btn').nth(2).click(); ok('guess' in x.locator('.say').inner_text(), 'fault guess is named')
            x = g.locator('sc-steps'); shot('sc-steps', 'steps0'); x.get_by_role('button', name='Play').click(); g.wait_for_timeout(1600); x.get_by_role('button', name='Pause').click(); t1 = x.locator('input').input_value(); ok(10 < float(t1) < 60, f'steps play {t1}'); shot('sc-steps', 'steps1')
            x.get_by_role('button', name='Next').click(); g.wait_for_timeout(2700); ok(x.locator('.blocks i').count() == 4, 'steps four pods'); shot('sc-steps', 'steps2')
            x.locator('input').fill('400'); ok(x.locator('.blocks i').count() == 2, 'steps scrub back to two'); x.locator('.ticks button').nth(5).click(); g.wait_for_timeout(2700); ok(x.locator('.blocks i').count() == 4, 'steps end four'); shot('sc-steps', 'steps3')
            g.locator('#mode').click(); shot('sc-steps', 'swapped')
    # keyboard only
    g = page(1280, reduced_motion='reduce'); sr = lambda q: g.evaluate(q)
    act = "(()=>{let a=document.activeElement;while(a.shadowRoot&&a.shadowRoot.activeElement)a=a.shadowRoot.activeElement;return a.textContent+'|'+getComputedStyle(a).outlineWidth})()"
    g.locator('sc-explore .part').first.focus(); g.keyboard.press('ArrowRight'); ok('Partner' in sr(act), 'arrow moves right'); ok('3px' in sr(act), 'focus is visible'); g.keyboard.press('ArrowDown'); g.keyboard.press('Enter'); ok(g.locator('sc-explore .open').count() == 1, 'enter opens'); g.keyboard.press('Escape'); ok(g.locator('sc-explore .open').count() == 0 and 'API gateway' in sr(act), 'escape closes and keeps the place')
    c = g.locator('sc-bench').get_by_role('slider'); c.focus(); g.keyboard.press('Home'); ok(c.get_attribute('aria-valuenow') == '0', 'home'); g.keyboard.press('ArrowRight'); ok(c.get_attribute('aria-valuenow') == '5', 'arrow')
    g.locator('sc-bench .list button').nth(1).click(); ok(c.get_attribute('aria-valuenow') == '27', 'reduced motion: bench jumps ' + c.get_attribute('aria-valuenow'))
    x = g.locator('sc-steps'); x.locator('input').focus(); g.keyboard.press('ArrowRight'); g.keyboard.press('ArrowRight'); ok('Step 2' in x.locator('.now').inner_text() and x.locator('.blocks i').count() == 4, 'reduced motion: steps jump to the finished picture')
    g.locator('sc-decide .opts button').first.focus(); g.keyboard.press('Enter'); g.keyboard.press('Tab'); g.keyboard.press('Enter'); ok('Question 3' in g.locator('sc-decide .q').inner_text(), 'decide by keyboard')
    # broken data keeps the fallback; markup in data stays text
    r = g.evaluate('''()=>{const o=console.error;let n=0;console.error=()=>n++;const e=document.createElement('sc-steps');e.textContent='readable';e.data={title:'x',places:[],steps:[]};document.body.append(e);const f=document.createElement('sc-decide');f.data={title:'<img src=x onerror=alert(1)>',sides:{left:{id:'a',label:'A'},right:{id:'b',label:'B'}},questions:[{id:'q',ask:'<b>q</b>',options:[{text:'t',lean:'a',why:'w'}]}],rules:[],otherwise:'r',results:[{id:'r',title:'r',text:''},{id:'s',title:'s',text:''}]};document.body.append(f);console.error=o;return [n,e.offsetHeight>0&&!e.shadowRoot,f.shadowRoot.querySelectorAll('img,b').length]}'''); ok(r == [1, True, 0], f'bad data {r}')
    for w in (360, 1280):
        c = b.new_context(java_script_enabled=False, viewport={'width': w, 'height': 800}); g = c.new_page(); g.goto(URL)
        ok(g.locator('sc-fault li').count() > 10 and g.locator('sc-bench table').is_visible(), 'fallback readable')
        if OUT: g.screenshot(path=str(OUT / f'nojs_{w}.png'), full_page=True)
    b.close()
print('all checks passed' if not bad else f'{len(bad)} failures'); sys.exit(bool(bad))
