import os
import http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));THREE=ROOT+'/test/node_modules/three/build/three.min.js'
OUT=os.path.join(ROOT,'test','blocks','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":900,"height":560});errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("http://127.0.0.1:%d/blocks/index.html"%port);pg.wait_for_timeout(5000)
    pg.click("#mres");pg.wait_for_timeout(400)  # leave the title screen
    # measure speed from the velocity the game sets, on flat open ground
    pg.evaluate("()=>{creative=true;flying=true;P.y=110;P.yaw=0}")
    pg.keyboard.down("KeyW");pg.wait_for_timeout(700);walk=pg.evaluate("()=>[Math.hypot(P.vx,P.vz),sprint,cam.fov]")
    pg.keyboard.up("KeyW");pg.wait_for_timeout(450);pg.keyboard.down("KeyW");pg.wait_for_timeout(60);pg.keyboard.up("KeyW");pg.wait_for_timeout(80);pg.keyboard.down("KeyW");pg.wait_for_timeout(700);run=pg.evaluate("()=>[Math.hypot(P.vx,P.vz),sprint,cam.fov]")
    pg.keyboard.up("KeyW");pg.wait_for_timeout(500);pg.keyboard.down("KeyW");pg.wait_for_timeout(500);again=pg.evaluate("()=>[Math.hypot(P.vx,P.vz),sprint]");pg.keyboard.up("KeyW")
    print("walk",walk,"double-tap",run,"single press after a pause",again,"errors",errs)
    ok=abs(walk[0]-4.6)<.1 and not walk[1] and abs(run[0]-6.9)<.1 and run[1] and abs(again[0]-4.6)<.1 and not errs
    print("RESULT","OK" if ok else "FAILED");b.close()
