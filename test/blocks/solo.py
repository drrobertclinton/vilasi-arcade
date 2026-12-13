import http.server, socketserver, threading, functools, os, sys, json
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','blocks','out');os.makedirs(OUT,exist_ok=True)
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
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    ctx=b.new_context(viewport={"width":1100,"height":680});pg=ctx.new_page();errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append("C "+m.text) if m.type=="error" else None)
    url="http://127.0.0.1:%d/blocks/index.html"%port
    pg.goto(url);pg.wait_for_timeout(6000);title=pg.evaluate("()=>({up:titleUp,menu:menuOpen,font:document.fonts.check('700 16px \"VB Pixel\"')})");print("title",title);pg.screenshot(path=OUT+"/title.png");pg.click("#mres");pg.wait_for_timeout(400)
    st=pg.evaluate("()=>({cows:cows.length,kinds:[...new Set(cows.map(c=>c.k))],y:P.y,ground:P.ground,hp,dim,meshes:Object.keys(meshes).length})");print(st)
    check(st["meshes"]>=100 and "pig" in st["kinds"] and "chick" in st["kinds"],"world builds and has cows, pigs and chickens")
    pg.screenshot(path=OUT+"/s1.png")
    # a plain click must never leave the game mining by itself
    n0=pg.evaluate("()=>{P.pitch=-0.9;return 0}");pg.wait_for_timeout(400)
    cnt=pg.evaluate("()=>{let n=0;for(let i=0;i<B.length;i+=1)if(B[i])n++;return n}")
    pg.mouse.click(550,340);pg.wait_for_timeout(300);pg.mouse.click(560,345);pg.wait_for_timeout(2500)
    st2=pg.evaluate("()=>{let n=0;for(let i=0;i<B.length;i+=1)if(B[i])n++;return {n,auto:mine.auto,down:mine.down}}");print("after clicks",cnt,st2)
    check(not st2["auto"] and not st2["down"] and cnt-st2["n"]<=2,"clicking does not start mining on its own")
    pg.mouse.move(550,340);pg.mouse.down();pg.wait_for_timeout(2600);held=pg.evaluate("()=>{let n=0;for(let i=0;i<B.length;i+=1)if(B[i])n++;return n}");pg.mouse.up();pg.wait_for_timeout(1500)
    after=pg.evaluate("()=>{let n=0;for(let i=0;i<B.length;i+=1)if(B[i])n++;return {n,down:mine.down}}");print("hold",st2["n"],held,after)
    check(held<st2["n"] and after["n"]==held and not after["down"],"holding the button mines, and letting go stops it")
    # creative: place a block, hatch a pig, break a block
    r=pg.evaluate("""()=>{creative=true;P.x=80.5;P.z=70.5;P.y=groundAt(80.5,70.5,95)+.1;P.vy=0;P.pitch=-0.9;return 1}""");pg.wait_for_timeout(900)
    r=pg.evaluate("""()=>{const t=target;if(!t)return {err:'no target'};hsel=sel=3;const before=get(t.x+t.nx,t.y+t.ny,t.z+t.nz);act(2);const placed=get(t.x+t.nx,t.y+t.ny,t.z+t.nz);
      hsel=sel=8;const n0=cows.length;return {before,placed,want:CRS[2].id,t:[t.x+t.nx,t.y+t.ny,t.z+t.nz],n0}}""");print(r)
    check(r.get("placed")==r.get("want"),"placing a block works")
    pg.wait_for_timeout(400)
    r2=pg.evaluate("""()=>{const n0=cows.length;act(2);return {n0,n1:cows.length,k:cows[cows.length-1].k}}""");print(r2)
    check(r2["n1"]==r2["n0"]+1 and r2["k"]=="pig","the Pig Egg hatches a pig")
    pg.evaluate("()=>{saveGame()}")
    sz=pg.evaluate("()=>localStorage.getItem(SAVE_KEY).length");print("save size",sz)
    pg.reload();pg.wait_for_timeout(6000);pg.evaluate("()=>hideMenu(false)");pg.wait_for_timeout(300)
    r3=pg.evaluate("([x,y,z])=>({b:get(x,y,z),creative,pigs:cows.filter(c=>c.k==='pig').length,n:cows.length,msg:document.getElementById('msg').textContent})",r["t"]);print(r3)
    check(r3["b"]==r["want"] and r3["creative"] and r3["n"]==r2["n1"],"after reloading, the block, the mode and the animals are still there")
    pg.evaluate("()=>{creative=false;document.getElementById('hearts').style.display='flex';document.getElementById('food').style.display='block';hp=13;food=15;showHearts();renderFood();addItem(1010,1);addItem(6,20);addItem(1041,2);addItem(1006,3);hsel=sel=1;renderHB();P.pitch=-0.25;worldT=.2}")
    pg.wait_for_timeout(700);pg.screenshot(path=OUT+"/s2.png")
    pg.evaluate("()=>{openUI('bench')}");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"/s3.png")
    pg.evaluate("()=>{closeUI();showMenu()}");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"/s4.png")
    for e in errs[:10]:print("ERR",e)
    check(not errs,"no page errors")
    # touch device
    ctx2=b.new_context(viewport={"width":1024,"height":700},has_touch=True,is_mobile=True);tp=ctx2.new_page();e2=[]
    tp.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
    tp.on("pageerror",lambda e:e2.append(str(e)))
    tp.goto(url);tp.wait_for_timeout(6000);tp.evaluate("()=>hideMenu(false)");tp.wait_for_timeout(300)
    cdp=ctx2.new_cdp_session(tp)
    def touch(kind,pts):cdp.send("Input.dispatchTouchEvent",{"type":kind,"touchPoints":[{"x":x,"y":y,"id":i} for (x,y,i) in pts]})
    x0=tp.evaluate("()=>[P.x,P.z,P.yaw]")
    touch("touchStart",[(150,520,1)]);touch("touchMove",[(150,460,1)]);tp.wait_for_timeout(1200)
    x1=tp.evaluate("()=>[P.x,P.z,P.yaw,joy.f]");touch("touchEnd",[])
    print(x0,x1);check(abs(x1[0]-x0[0])+abs(x1[1]-x0[1])>0.8,"the touch joystick walks the player")
    touch("touchStart",[(700,300,2)]);touch("touchMove",[(760,300,2)]);touch("touchMove",[(820,300,2)]);touch("touchEnd",[])
    x2=tp.evaluate("()=>P.yaw");check(abs(x2-x1[2])>0.1,"dragging on the right looks around")
    tp.evaluate("()=>{creative=true;P.pitch=-0.9}");tp.wait_for_timeout(500)
    n0=tp.evaluate("()=>{const t=target;window.__t=t&&[t.x,t.y,t.z];return t?get(t.x,t.y,t.z):0}")
    touch("touchStart",[(700,300,3)]);tp.wait_for_timeout(900);touch("touchEnd",[]);tp.wait_for_timeout(200)
    n1=tp.evaluate("()=>window.__t?get(window.__t[0],window.__t[1],window.__t[2]):-1");print("hold mine",n0,n1);check(n0>0 and n1==0,"holding a finger down mines the block")
    tp.wait_for_timeout(300)
    r=tp.evaluate("()=>{const t=target;window.__p=t&&[t.x+t.nx,t.y+t.ny,t.z+t.nz];hsel=sel=3;return t?1:0}")
    touch("touchStart",[(700,300,4)]);tp.wait_for_timeout(80);touch("touchEnd",[]);tp.wait_for_timeout(200)
    n2=tp.evaluate("()=>window.__p?get(window.__p[0],window.__p[1],window.__p[2]):-1");print("tap place",n2);check(n2==3,"a quick tap places a block")
    tp.tap("#tInv");tp.wait_for_timeout(300);check(tp.evaluate("()=>invOpen"),"the Items button opens the block list")
    tp.screenshot(path=OUT+"/s5.png")
    for e in e2[:10]:print("ERR touch",e)
    check(not e2,"no page errors on touch")
    b.close()
print("RESULT","OK" if ok else "FAILED")
