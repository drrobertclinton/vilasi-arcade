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
    pg=b.new_page(viewport={"width":1200,"height":640});errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("http://127.0.0.1:%d/blocks/index.html"%port);pg.wait_for_timeout(5500)
    pg.evaluate("""()=>{localStorage.removeItem(SAVE_KEY);noSave=true;hideMenu(false);document.getElementById('help').style.display='none';creative=true;worldT=.25;
      // a flat stage so the line-up is easy to see
      for(let x=60;x<=92;x++)for(let z=56;z<=74;z++){for(let y=70;y<96;y++)B[I(x,y,z)]=0;B[I(x,69,z)]=1}
      for(let cx=3;cx<=5;cx++)for(let cz=3;cz<=4;cz++)build(cx,cz);
      while(cows.length)scene.remove(cows.pop().g);while(mobs.length)scene.remove(mobs.pop().g);
      P.x=76.5;P.z=73.5;P.y=70.05;P.yaw=0;P.pitch=-.1;
      const row=[['cow',70,false],['cow',72,true],['pig',73.6,false],['pig',75,true],['chick',76.2,false],['chick',77.2,true]];
      for(const [k,x,bb] of row){const c=spawnAnimal(k,x,70,68.5,2.6,bb);c.tt=1e9;c.walk=false}
      for(const [k,x] of [[0,79],[1,81.2]]){const o=mkMonster(k);scene.add(o.g);o.g.position.set(x,70,68.5);o.g.rotation.y=2.9;window['__m'+k]=o}
    }""")
    pg.wait_for_timeout(1200);pg.screenshot(path=OUT+"/creatures.png")
    st=pg.evaluate("()=>({n:cows.length,babies:cows.filter(c=>c.baby).length,heads:cows.every(c=>!!c.g.userData.head)})");print(st,"errors",errs)
    # monsters at night still spawn, chase and can be hit
    pg.evaluate("()=>{creative=false;worldT=.75;inv=0;hp=20}");pg.wait_for_timeout(9000)
    m=pg.evaluate("()=>({mobs:mobs.length,kinds:[...new Set(mobs.map(m=>m.k))],hp})");print("night",m,"errors",errs)
    print("RESULT","OK" if (not errs and st["n"]==6 and st["babies"]==3 and st["heads"] and m["mobs"]>0) else "FAILED");b.close()
