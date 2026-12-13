import http.server, socketserver, threading, functools, os
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));THREE=ROOT+'/test/node_modules/three/build/three.min.js'
OUT=os.path.join(ROOT,'test','blocks','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":1280,"height":800});errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("http://127.0.0.1:%d/blocks/index.html"%port);pg.wait_for_timeout(5000)
    pg.evaluate("()=>{document.getElementById('help').style.display='none';worldT=.22;P.yaw=2.2;P.pitch=-.12;P.x=70.5;P.z=80.5;P.y=groundAt(70.5,80.5,95)+.1;addItem(1010,1);addItem(6,24);addItem(1,12);addItem(3,30);addItem(1041,1);addItem(1006,3);hsel=sel=2;renderHB();document.getElementById('msg').style.display='none'}")
    pg.wait_for_timeout(1200);pg.screenshot(path=OUT+"/thumb.png")
    hub=b.new_page(viewport={"width":1100,"height":760})
    hub.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    hub.on("pageerror",lambda e:errs.append("HUB "+str(e)))
    im=Image.open(OUT+"/thumb.png").convert("RGB").resize((640,400),Image.LANCZOS)
    im.save(ROOT+"/thumbs/vilasi-blocks-world.jpg",quality=86);im.save(ROOT+"/thumbs/vilasi-blocks-world.webp",quality=82)
    hub.goto("http://127.0.0.1:%d/index.html"%port);hub.wait_for_timeout(1500);hub.screenshot(path=OUT+"/hub.png")
    tiles=hub.evaluate("()=>Array.from(document.querySelectorAll('.grid .tile strong')).map(e=>e.textContent)");print(tiles)
    hub.goto("http://127.0.0.1:%d/index.html?fakenet=1#friends"%port);hub.wait_for_timeout(900)
    try:
        hub.click("#mkParty");hub.wait_for_timeout(400);print("party picker:",hub.evaluate("()=>Array.from(document.querySelectorAll('[data-pick]')).map(e=>e.textContent)"))
    except Exception as e:print("party check failed",e)
    print("errors",errs);b.close()
