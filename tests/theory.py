import http.server
import threading
from pathlib import Path
from urllib.parse import unquote
from playwright.sync_api import sync_playwright, expect

# docs の中の場所、言語、答えの変数、画面に出る言葉。
EDITIONS=[
    ('','ja-JP','答え','34通り','　受理','ゼロ除算',['字句エラー','構文エラー','名前エラー','型エラー']),
    ('en/','en-US','answer','34 ways',': accepted','Division by zero',['Lexical error','Syntax error','Name error','Type error'])]
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for folder,locale,answer_name,ways,accepted,zero,errors in EDITIONS:
        page=browser.new_page(locale=locale)
        for width in (320,1366):
            page.set_viewport_size({'width':width,'height':850})
            page.goto('http://127.0.0.1:%d/docs/%stheory.html' % (server.server_port,folder))
            for name,expected in [('stairs',ways),('dfa',accepted),('expr','14')]:
                page.click('#'+name+' button')
                expect(page.locator('#'+name+' output')).to_contain_text(expected)
            for i,result in enumerate(['14','12',zero,*errors]):
                page.select_option('#cases',index=i)
                page.click('#expr button')
                expect(page.locator('#expr output')).to_contain_text(result)
            assert page.evaluate('document.documentElement.scrollWidth')<=width
        editor=page.locator('a.go').get_attribute('href')
        url=unquote(editor.split('project_url=')[1])
        page.route(url+'*',lambda r:r.fulfill(path=Path('docs/'+folder+'theory/examples.sb3').resolve(),content_type='application/octet-stream'))
        page.goto(editor,wait_until='domcontentloaded',timeout=90000)
        page.wait_for_function("name=>window.vm?.runtime?.getTargetForStage()?.variables[name]",arg=answer_name,timeout=90000)
        page.evaluate('window.vm.greenFlag()')
        idle='()=>!window.vm.runtime.threads.some(t=>!t.updateMonitor)'
        page.wait_for_function(idle)
        for key,expected in [('1',14),('2',12),('3',zero),('4',34),('1',14)]:
            page.evaluate("key=>{window.vm.runtime.startHats('event_whenkeypressed',{KEY_OPTION:key})}",key)
            page.wait_for_function(idle)
            answer=page.evaluate("name=>window.vm.runtime.getTargetForStage().variables[name].value",answer_name)
            print(key,answer,flush=True)
            assert str(answer)==str(expected)
        page.close()
    browser.close()
