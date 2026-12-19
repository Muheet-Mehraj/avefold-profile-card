import json
import shutil
from threading import Thread
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

profile = json.load(open('profile.json'))
with ThreadingHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page(permissions=['clipboard-read','clipboard-write'], color_scheme='light')
    url = f'http://127.0.0.1:{server.server_port}'
    page.goto(url)
    assert page.locator('#email').get_attribute('href') == 'mailto:' + profile['email']
    assert page.locator('li').all_text_contents() == profile['skills']
    for width in [320,375,390,768,1366]:
        page.set_viewport_size({'width':width,'height':800})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('main').screenshot(path='light.png')
    page.locator('#theme').press('Enter')
    page.reload()
    assert page.locator('#theme').get_attribute('aria-pressed') == 'true'
    page.set_viewport_size({'width':390,'height':844})
    page.screenshot(path='dark.png')
    page.click('#copy')
    page.get_by_text('Copied!').wait_for(timeout=3000)
    assert page.evaluate('navigator.clipboard.readText()') == profile['email']
    with page.expect_download() as result:
        page.click('#save')
    lines = result.value.path().read_text().splitlines()
    assert 'EMAIL:' + profile['email'] in lines
    assert 'FN:' + profile['first'] + ' ' + profile['last'] in lines
    page.add_init_script("""Object.defineProperty(window,'localStorage',{get(){throw Error()}});
        Object.defineProperty(navigator,'clipboard',{value:undefined});""")
    page.reload()
    page.click('#theme')
    assert page.locator('html').get_attribute('data-theme') == 'dark'
    page.click('#copy')
    assert page.evaluate('getSelection().toString()') == profile['email']
    browser.close()
    server.shutdown()
