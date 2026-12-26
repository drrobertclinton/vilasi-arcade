"""Checks the studio still opens after another 3D arcade game was played first (the site keeps a saved copy of the 3D library). Needs internet. Run from the repository root: python3 test/studio/after_other_game.py ."""
import os,sys,http.server,socketserver,threading,functools
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
with sync_playwright() as p:
    kw={}
    if px: kw['proxy']={'server':px,'bypass':'127.0.0.1,localhost'}
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-gl=swiftshader","--enable-unsafe-swiftshader","--ignore-certificate-errors"],**kw)
    ctx=b.new_context();pg=ctx.new_page();errs=[];pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    base="http://127.0.0.1:%d/"%port
    pg.goto(base);pg.wait_for_timeout(2500)
    print("sw controls page:",pg.evaluate("()=>!!navigator.serviceWorker.controller"))
    pg.goto(base+"blocks/");pg.wait_for_timeout(4000)   # loads three.js with a plain script tag, like Knox playing a 3D game first
    print("three cached:",pg.evaluate("()=>caches.open('va-v1').then(c=>c.match('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js')).then(r=>r?r.type:null)"))
    pg.goto(base+"studio/");pg.wait_for_timeout(4000)
    print("studio:",pg.evaluate("()=>({vs:!!window.VS,err:!document.getElementById('err').hidden,msg:document.getElementById('errm').textContent})"),errs[-2:])
    b.close()
