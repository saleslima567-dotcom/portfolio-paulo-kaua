from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(('127.0.0.1',0), partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
pages=['/','/projetos/learnplay/','/projetos/inventario/','/projetos/inventory-guard/']
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for width in (320, 390, 768, 1440):
            context=browser.new_context(viewport={'width':width,'height':900},reduced_motion='reduce')
            page=context.new_page()
            errors=[]
            page.on('pageerror',lambda error: errors.append(str(error)))
            for route in pages:
                r=page.goto(base+route,wait_until='domcontentloaded')
                assert r.status == 200,(width,route,r.status)
                page.locator('.theme-switch').wait_for(state='visible')
                for img in page.locator('img').all():
                    img.scroll_into_view_if_needed()
                    img.evaluate("(e) => e.decode()")
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'),(width,route,'overflow')
                page.get_by_role('button',name='Ativar tema escuro').click()
                assert page.locator('html').get_attribute('data-theme')=='dark'
                page.reload(wait_until='domcontentloaded')
                page.get_by_role('button',name='Ativar tema claro').wait_for(state='visible')
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'),(width,route,'dark overflow')
                page.get_by_role('button',name='Ativar tema claro').click()
                assert not errors, errors
                print(f'PASS {width}px {route}: images, theme, persistence, layout')
            page.goto(base+'/')
            page.locator('.detail-link').first.click()
            assert page.url.endswith('/projetos/learnplay/')
            page.get_by_role('link',name='Voltar aos projetos').click()
            assert page.url.endswith('/#projetos')
            context.close()
        browser.close()
finally:
    server.shutdown()
