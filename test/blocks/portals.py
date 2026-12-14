# Survival portal trips: arriving in the Underrealm or the Void (and coming back) must not hurt the player.
import http.server, socketserver, threading, functools, os
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THREE=ROOT+'/test/node_modules/three/build/three.min.js'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ok=True
def check(c,m):
    global ok
    print(("PASS " if c else "FAIL ")+m); ok=ok and bool(c)
with sync_playwright() as p:
    b=p.chromium.launch(**({"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {"channel":"chrome"}),headless=True,args=["--no-sandbox","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":900,"height":600});errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("http://127.0.0.1:%d/blocks/index.html"%port);pg.wait_for_timeout(6000);pg.click("#mres");pg.wait_for_timeout(400)
    pg.evaluate("()=>{creative=false;flying=false;hp=20;showHearts();window.HL=[];const h=hurt;hurt=function(n){HL.push(n+' '+dim+' '+(new Error().stack.split('\\n').slice(2,5).join(' | ')||'').trim());return h(n)}}")
    def trip(d,label):
        # stand on the ground beside the portal we are coming from, then go through
        r=pg.evaluate("""(d)=>{P.y=Math.floor(P.y)+.01;P.ground=true;goDim(d);return {dim,x:P.x,y:P.y,z:P.z}}""",d)
        pg.wait_for_timeout(3500)
        s=pg.evaluate("()=>({dim,hp,y:P.y,ground:P.ground,stuck:hits(P.x,P.y,P.z),bag:bags.length})")
        print(label,r,s,pg.evaluate("()=>HL.splice(0)"))
        check(s["dim"]==d and s["hp"]==20 and s["ground"] and not s["stuck"],label+": arrives standing, full health, not inside a block")
    pg.evaluate("()=>{const x=NPX+2,z=OPZ+3.5;P.x=x;P.z=z;P.y=heights[NPX][OPZ]+1.01;P.vy=0}");pg.wait_for_timeout(1500)
    trip('nether','overworld -> Underrealm')
    trip('over','Underrealm -> overworld')
    trip('end','overworld -> Void')
    trip('over','Void -> overworld')
    for e in errs[:5]:print("ERR",e)
    check(not errs,"no page errors")
print("RESULT","OK" if ok else "FAILED")
