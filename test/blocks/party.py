import os
import http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));THREE=ROOT+'/test/node_modules/three/build/three.min.js'
OUT=os.path.join(ROOT,'test','blocks','out');os.makedirs(OUT,exist_ok=True)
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
    ctx=b.new_context(viewport={"width":800,"height":500});errs={"H":[],"G":[],"L":[]}
    def mk(tag,url):
        pg=ctx.new_page();pg.route("**/three.min.js",lambda r:r.fulfill(path=THREE,content_type="application/javascript"))
        pg.on("pageerror",lambda e:errs[tag].append(str(e)));pg.goto(url);pg.wait_for_timeout(5500);pg.evaluate("()=>hideMenu(false)");return pg
    base="http://127.0.0.1:%d/blocks/index.html"%port
    H=mk("H",base+"?fakenet=1")
    H.evaluate("()=>{localStorage.removeItem(SAVE_KEY);creative=true;for(let k=0;k<260;k++){const x=40+(k%20),z=40+((k/20)|0);B[I(x,90,z)]=21;rebuildAround(x,z)}B[I(60,91,60)]=3;rebuildAround(60,60);saveGame();netStart('B4KQ',true)}")
    H.wait_for_timeout(600)
    check(H.evaluate("()=>NET.on&&NET.host&&NET.code==='B4KQ'"),"the host can start a party and gets a code")
    G=mk("G",base+"?party=B4KQ&fakenet=1");G.wait_for_timeout(4000)
    g=G.evaluate("()=>({on:NET.on,need:NET.need,have:NET.have.size,total:NET.total,b1:get(60,91,60),b2:get(40,90,40),b3:get(59,90,52),av:NET.av.size,count:NET.count,creative,noSave})");print("guest",g)
    check(g["on"] and not g["need"] and g["b1"]==3 and g["b2"]==21 and g["b3"]==21,"a friend who joins gets everything the host already built (261 blocks)")
    check(g["av"]==1 and g["count"]==2 and g["creative"] and g["noSave"],"the friend sees the host, matches the host's mode, and their own world is left alone")
    H.evaluate("()=>{B[I(61,91,60)]=22;rebuildAround(61,60)}");G.evaluate("()=>{B[I(62,91,60)]=38;rebuildAround(62,60);B[I(60,91,60)]=0;rebuildAround(60,60)}")
    H.wait_for_timeout(1500)
    h=H.evaluate("()=>({a:get(62,91,60),b:get(60,91,60),av:NET.av.size})");g2=G.evaluate("()=>get(61,91,60)");print("host",h,"guest sees",g2)
    check(h["a"]==38 and h["b"]==0 and g2==22 and h["av"]==1,"blocks placed or broken by either player show up for the other")
    L=mk("L",base+"?party=B4KQ&fakenet=1");L.wait_for_timeout(4000)
    l=L.evaluate("()=>({need:NET.need,a:get(62,91,60),b:get(60,91,60),c:get(61,91,60),d:get(45,90,45),av:NET.av.size})");print("late",l)
    check(not l["need"] and l["a"]==38 and l["b"]==0 and l["c"]==22 and l["d"]==21 and l["av"]==2,"a third player who joins later gets the whole world and sees both players")
    H.evaluate("()=>saveGame()");sv=H.evaluate("()=>{const s=JSON.parse(localStorage.getItem(SAVE_KEY));let n=0;for(const k in s.ch)n+=s.ch[k].length/2;return n}");print("host save cells",sv)
    check(sv==262,"what friends build is saved in the host's world")
    G.bring_to_front();G.evaluate("()=>{P.x+=3}");G.wait_for_timeout(700);H.bring_to_front();H.wait_for_timeout(900)
    mv=H.evaluate("()=>[...NET.av.values()].map(a=>+a.tx.toFixed(1))");print("avatars at",mv);check(78.5 in mv,"the host sees the friend move")
    # shared animals and monsters
    H.bring_to_front();H.evaluate("()=>{worldT=.75;P.x=75.5;P.z=75.5;P.y=groundAt(75.5,75.5,95)+.1}");H.wait_for_timeout(9000)
    eh=H.evaluate("()=>({cows:cows.map(c=>c.eid).sort((a,b)=>a-b),mobs:mobs.map(m=>m.eid).sort((a,b)=>a-b),c0:cows[0].eid,hp0:cows[0].hp,pos:[cows[0].x,cows[0].z]})")
    G.bring_to_front();G.wait_for_timeout(1500);eh2=H.evaluate("()=>mobs.map(m=>m.eid)");eh["mobs"]=sorted(set(eh["mobs"])|set(eh2))
    eg=G.evaluate("()=>({cows:cows.map(c=>c.eid).sort((a,b)=>a-b),mobs:mobs.map(m=>m.eid).sort((a,b)=>a-b),guest:entGuest})")
    print("host animals",len(eh["cows"]),"monsters",len(eh["mobs"]),"| guest animals",len(eg["cows"]),"monsters",len(eg["mobs"]))
    check(eg["guest"] and eg["cows"]==eh["cows"] and len(eh["cows"])>10,"everyone has the same animals")
    check(len(eh["mobs"])>0 and set(eg["mobs"])<=set(eh["mobs"]) and len(eg["mobs"])>0,"night monsters on the host show up for the friend")
    G.evaluate("(id)=>{netEmit(['h',id,4,0]);netEmit(['s',1,70.5,95,70.5])}",eh["c0"]);G.wait_for_timeout(700);H.bring_to_front();H.wait_for_timeout(1200)
    e2=H.evaluate("(id)=>{const c=cows.find(o=>o.eid===id);return {hp:c?c.hp:-1,n:cows.length,flee:c?c.flee>0:false}}",eh["c0"]);print("after friend hits and hatches:",e2)
    check(e2["hp"]==eh["hp0"]-4 and e2["n"]==len(eh["cows"])+1,"a friend can hit an animal and hatch an egg, and it happens in the shared world")
    G.bring_to_front();G.wait_for_timeout(1500);check(G.evaluate("()=>cows.length")==e2["n"],"the hatched animal appears for the friend too")
    H.bring_to_front()
    H.evaluate("()=>showMenu()");H.wait_for_timeout(1300);H.screenshot(path=OUT+"/p1.png")
    H.evaluate("()=>{hideMenu(false);const a=[...NET.av.values()];P.x=a[0].x;P.z=a[0].z+3.2;P.y=a[0].y;P.yaw=0;P.pitch=-.05;worldT=.25}");H.wait_for_timeout(900);H.screenshot(path=OUT+"/p2.png")
    # dropping items and hitting other players
    H.bring_to_front();H.evaluate("()=>{creative=false;hp=20;inv=0;P.x=90.5;P.z=90.5;P.y=groundAt(90.5,90.5,95)+.1;P.pitch=0;P.yaw=0;for(let i=0;i<36;i++)SI[i]=null;addItem(6,5);hsel=sel=1;renderHB()}")
    G.bring_to_front();G.evaluate("()=>{creative=false;hp=20;inv=0;P.x=90.5;P.z=93.5;P.y=groundAt(90.5,93.5,95)+.1;P.pitch=0;P.yaw=0;for(let i=0;i<36;i++)SI[i]=null;renderHB()}");G.wait_for_timeout(600)
    H.bring_to_front();H.wait_for_timeout(600);H.keyboard.press("KeyQ");H.wait_for_timeout(700)
    d1=H.evaluate("()=>({n:SI[0]?SI[0].n:0,drops:drops.length,id:drops[0]&&drops[0].id})");G.bring_to_front();G.wait_for_timeout(900)
    d2=G.evaluate("()=>({drops:drops.length,id:drops[0]&&drops[0].id})");print("drop",d1,d2)
    check(d1["n"]==4 and d1["drops"]==1 and d2["drops"]==1 and d2["id"]==6,"Q drops one item and the other player sees it on the ground")
    G.evaluate("()=>{const d=drops[0];P.x=d.x;P.z=d.z;P.y=groundAt(d.x,d.z,95)+.1}");G.wait_for_timeout(1500);H.bring_to_front();H.wait_for_timeout(1200)
    d3=G.evaluate("()=>({has:SI.filter(Boolean).map(s=>[s.id,s.n]),drops:drops.length})");d4=H.evaluate("()=>drops.length");print("pickup",d3,d4)
    check(d3["has"]==[[6,1]] and d3["drops"]==0 and d4==0,"the other player can pick it up, and it disappears for everyone")
    G.bring_to_front();G.evaluate("()=>{P.x=90.5;P.z=92;P.y=groundAt(90.5,92,95)+.1;P.yaw=0;P.pitch=0;atkCd=0}");G.wait_for_timeout(900)
    hit=G.evaluate("()=>{const r=attack();return {r,ev:NET.ev.filter(e=>e.d[1]==='p').length}}");G.wait_for_timeout(500);H.bring_to_front();H.wait_for_timeout(900)
    hpH=H.evaluate("()=>hp");print("hit",hit,"host hearts",hpH)
    check(hit["r"] and hit["ev"]==1 and hpH<20,"one player can hit another, and it takes away hearts")
    # public server
    errs["P1"]=[];errs["P2"]=[]
    P1=mk("P1",base+"?party=PUB1&fakenet=1");P1.bring_to_front();P1.wait_for_timeout(4500)
    s1=P1.evaluate("()=>({on:NET.on,pub:NET.pub,host:NET.host,need:NET.need,creative,noSave})");print("first on public",s1)
    check(s1["on"] and s1["pub"] and s1["host"] and not s1["need"] and s1["noSave"],"the first player on the public server gets a fresh world and runs it")
    P1.evaluate("()=>{B[I(66,95,66)]=21;rebuildAround(66,66)}")
    P2=mk("P2",base+"?party=PUB1&fakenet=1");P1.bring_to_front();P1.wait_for_timeout(2500);P2.bring_to_front();P2.wait_for_timeout(2500)
    s2=P2.evaluate("()=>({need:NET.need,host:NET.host,b:get(66,95,66),count:NET.count,cows:cows.length})");print("second on public",s2)
    check(not s2["need"] and s2["b"]==21 and s2["count"]==2,"a second player joins the public server without a code and sees what was built")
    P1.close();P2.wait_for_timeout(14000)
    s3=P2.evaluate("()=>({host:NET.host,count:NET.count,b:get(66,95,66),cows:cows.length,guest:entGuest})");print("after the first leaves",s3)
    check(not s2["host"] and s3["host"] and s3["b"]==21 and s3["cows"]>5 and not s3["guest"],"when the first player leaves, the next one keeps the world going")
    for k in errs:
        for e in errs[k][:6]:print("ERR",k,e)
    check(not any(errs.values()),"no page errors")
    b.close()
print("RESULT","OK" if ok else "FAILED")
