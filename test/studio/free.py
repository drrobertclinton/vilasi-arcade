"""Vilasi Studio: free resize and free rotate. Run from the repository root: python3 test/studio/free.py"""
import os, http.server, socketserver, threading, functools, json
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','studio','out');os.makedirs(OUT,exist_ok=True)
THREE=open(ROOT+'/test/node_modules/three/build/three.min.js').read()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL="http://127.0.0.1:%d/studio/"%port
res=[]
def check(name,ok,extra=""):
    res.append(bool(ok));print(("PASS " if ok else "FAIL ")+name+((" ("+str(extra)+")") if extra!="" else ""))
FLOOR={"t":0,"x":-6,"y":0,"z":-4,"w":12,"h":1,"d":10,"c":7}
START={"t":8,"x":-1,"y":1,"z":2,"w":3,"h":1,"d":3}
RUN="""(a)=>{VS.load(a.g);VS.manual(true);VS.play();VS.pc.yaw=0;let n=0;while(VS.mode==='play'&&n<a.n){VS.inp.y=1;VS.step(1);n++;}VS.inp.y=0;
  const p=VS.pl,r={mode:VS.mode,n,y:p.y,z:p.z,x:p.x,deaths:p.deaths,rot:!!(p.ground&&p.ground.rot),gt:p.ground?p.ground.t:-1,boost:p.boost>0};if(VS.mode!=='edit')VS.stop();VS.manual(false);return r}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=b.new_context(viewport={"width":1100,"height":700});pg=ctx.new_page();errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(body=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(URL);pg.wait_for_timeout(1500);pg.click("#phelp [data-close]");pg.add_script_tag(url="pack.js")
    # data
    g={"name":"Free Test","sky":0,"grav":0,"parts":[FLOOR,START,{"t":0,"x":1.37,"y":2.5,"z":-3.25,"w":2.75,"h":0.5,"d":6.13,"c":3,"rx":20,"ry":-47,"rz":400},{"t":7,"x":0,"y":3,"z":0,"rx":30},{"t":4,"x":0,"y":5,"z":0,"w":3,"h":1,"d":3,"c":2,"ax":1,"dist":4,"spd":2,"ry":10}]}
    st=pg.evaluate("(g)=>{VS.load(g);const a=VS.game.parts;return VS.encode(VS.game).then(s=>Promise.all([VS.decode(s),StudioPack.decode(s)]).then(r=>({p:a[2],coin:a[3],mv:a[4],same:JSON.stringify(r[0])===JSON.stringify(VS.game),pack:JSON.stringify(r[1])===JSON.stringify(VS.game),len:s.length})))}",g)
    check("a game keeps part sizes like 2.75 and angles, and a coin stays unturned",st["p"]["w"]==2.75 and st["p"]["h"]==0.5 and st["p"]["x"]==1.37 and st["p"]["rx"]==20 and st["p"]["ry"]==-47 and st["p"]["rz"]==40 and st["coin"]["rx"]==0 and st["mv"]["ry"]==10 and st["mv"]["dist"]==4,st)
    check("the share link carries sizes and angles, and the review page's copy of the rules reads it the same",st["same"] and st["pack"],st["len"])
    old=pg.evaluate("()=>VS.decode('j'+btoa(JSON.stringify([1,'Old',0,0,[0,-6,0,-6,12,1,12,7],[8,-1,1,2,3,1,3,0],[4,0,2,0,3,1,3,2,1,5,2]])).replace(/=+$/,'')).then(g=>g.parts)")
    check("a link made before this change still opens the same",len(old)==3 and old[0]["w"]==12 and old[0]["rx"]==0 and old[2]["dist"]==5,old)
    th=pg.evaluate("(g)=>{const c=document.createElement('canvas');c.width=320;c.height=200;return StudioPack.thumb(c,StudioPack.clean(g)).then(()=>{const d=c.getContext('2d').getImageData(0,0,320,200).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]!==0x5d||d[i+1]!==0xb9)n++;return n})}",g)
    check("the small picture of a game draws turned parts",th>500,th)
    # play on turned parts
    ramp={"t":0,"x":-2,"y":2,"z":-16,"w":4,"h":1,"d":12,"c":4,"rx":20}
    fin={"t":6,"x":-2,"y":4,"z":-20,"w":4,"h":1,"d":4}
    r=pg.evaluate(RUN,{"g":{"name":"Ramp","parts":[FLOOR,START,ramp,fin]},"n":900})
    check("the player walks up a tilted block (a ramp) to a Finish at the top",r["mode"]=="won" and r["deaths"]==0,r)
    r=pg.evaluate(RUN,{"g":{"name":"Spun","parts":[FLOOR,START,{"t":0,"x":-6,"y":0,"z":-16,"w":12,"h":1,"d":12,"c":2,"ry":30}]},"n":70})
    check("the player can stand and walk on a block that is spun sideways",r["rot"] and abs(r["y"]-1)<0.03 and r["z"]<-5 and r["deaths"]==0,r)
    r=pg.evaluate(RUN,{"g":{"name":"Wall","parts":[FLOOR,START,{"t":0,"x":-6,"y":1,"z":-3,"w":12,"h":5,"d":1,"c":2,"ry":20}]},"n":120})
    check("a spun wall stops the player",r["z"]>-3.6 and r["deaths"]==0 and r["y"]<1.2,r)
    r=pg.evaluate(RUN,{"g":{"name":"Lava","parts":[FLOOR,START,{"t":1,"x":-6,"y":0.5,"z":-3,"w":12,"h":1,"d":3,"rx":10,"ry":15}]},"n":120})
    check("turned lava still sends the player back",r["deaths"]>=1,r)
    r=pg.evaluate(RUN,{"g":{"name":"Fin","parts":[FLOOR,START,{"t":6,"x":-3,"y":0.2,"z":-3,"w":6,"h":1,"d":4,"ry":25,"rz":8}]},"n":200})
    check("a turned and tilted Finish still wins the game",r["mode"]=="won",r)
    r=pg.evaluate(RUN,{"g":{"name":"Half","parts":[FLOOR,START,{"t":6,"x":-2,"y":0,"z":-7.5,"w":4,"h":0.75,"d":2.5}]},"n":300})
    check("parts with in-between sizes work in play",r["mode"]=="won",r)
    # editor: drag to stretch and turn
    pg.evaluate("()=>{VS.load(VS.starter());}");pg.click("#tedit");pg.wait_for_timeout(150)
    idx=pg.evaluate("()=>VS.add({t:0,x:4,y:1,z:-2,w:3,h:2,d:3,c:3})");pg.wait_for_timeout(150)
    def at(fx,fy,fz):
        return pg.evaluate("(a)=>{const p=VS.game.parts[a[0]];VS.render();return VS.project(p.x+p.w*a[1],p.y+p.h*a[2],p.z+p.d*a[3])}",[idx,fx,fy,fz])
    xy=at(.5,1,.5);pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(120)
    check("clicking the new block selects it and shows Move, Stretch and Turn",pg.evaluate("()=>VS.sel")==idx and pg.locator('#sel button:text-is("Stretch")').count()==1 and pg.locator('#sel button:text-is("Turn")').count()==1)
    pg.click('#sel button:text-is("Stretch")');b0=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    xy=at(.5,1,.5);pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0],xy[1]-30,steps=4);pg.mouse.move(xy[0],xy[1]-67,steps=6);pg.mouse.up();pg.wait_for_timeout(120)
    a=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Stretch: dragging the top face up makes the block taller by a free amount and keeps its bottom where it was",a["h"]>b0["h"]+0.5 and abs(a["y"]-b0["y"])<0.011 and a["w"]==b0["w"] and a["d"]==b0["d"],[b0["h"],a["h"],a["y"]])
    xy=pg.evaluate("(i)=>{const p=VS.game.parts[i];VS.render();const c=VS.project(p.x+p.w/2,p.y+p.h/2,p.z+p.d);const e=VS.project(p.x+p.w/2,p.y+p.h/2,p.z+p.d+1);return [c[0],c[1],e[0]-c[0],e[1]-c[1]]}",idx)
    pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0]+xy[2]*1.6,xy[1]+xy[3]*1.6,steps=8);pg.mouse.up();pg.wait_for_timeout(120)
    a2=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Stretch: dragging the front face toward you makes it deeper and leaves the back face in place",a2["d"]>a["d"]+0.5 and abs(a2["z"]-a["z"])<0.011 and (a2["d"]*4)%1==0,[a["d"],a2["d"],a["z"],a2["z"]])
    pg.click('#sel button:text-is("Turn")');xy=at(.5,1,.5);pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0]+40,xy[1],steps=4);pg.mouse.move(xy[0]+74,xy[1],steps=5);pg.mouse.up();pg.wait_for_timeout(120)
    a3=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Turn: dragging sideways spins the block to any angle",a3["ry"]==37 and a3["rx"]==0 and a3["rz"]==0,[a3["rx"],a3["ry"],a3["rz"]])
    xy=pg.evaluate("(i)=>{const p=VS.game.parts[i];VS.render();return VS.project(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2)}",idx);pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0],xy[1]+20,steps=4);pg.mouse.move(xy[0],xy[1]+46,steps=5);pg.mouse.up();pg.wait_for_timeout(120)
    a4=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Turn: dragging up and down tilts it",(a4["rx"]!=0 or a4["rz"]!=0) and a4["ry"]==37,[a4["rx"],a4["ry"],a4["rz"]])
    pg.screenshot(path=OUT+"/free.png")
    pg.click('#sel button[aria-label="Roll more"]');pg.click('#sel button[aria-label="Less wide"]')
    a5=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("the Turn and Size buttons still step the part",a5["rz"]==a4["rz"]+15 and a5["w"]==a4["w"]-1,[a5["rz"],a5["w"]])
    pg.click('#sel button:text-is("Straight")');a6=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Straight puts a turned part back flat",a6["rx"]==0 and a6["ry"]==0 and a6["rz"]==0)
    pg.click("#undo");a7=pg.evaluate("(i)=>VS.game.parts[i]",idx);check("undo brings the turn back",a7["ry"]==37 and a7["rz"]==a5["rz"],a7)
    # building on a turned part and moving it
    pg.evaluate("(i)=>{VS.sel=i;VS.change(q=>{q.rx=0;q.rz=0;q.ry=45;});}",idx);pg.click("#tbuild");pg.click("#types .chip:nth-child(1)");n0=pg.evaluate("()=>VS.game.parts.length")
    xy=at(.5,1,.5);pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(120)
    q=pg.evaluate("(i)=>{const a=VS.game.parts,p=a[a.length-1],b=a[i];return [a.length,p.y,b.y+b.h]}",idx)
    check("building on top of a turned block puts the new part on top of it",q[0]==n0+1 and abs(q[1]-q[2])<0.01,q)
    pg.evaluate('()=>VS.undo()')
    pg.click("#tedit");pg.evaluate("(i)=>{VS.sel=i;VS.dragMode='move'}",idx);b1=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    xy=pg.evaluate("(i)=>{const p=VS.game.parts[i];VS.render();return VS.project(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2+0.2)}",idx);pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0]-60,xy[1],steps=6);pg.mouse.up();pg.wait_for_timeout(120)
    a8=pg.evaluate("(i)=>VS.game.parts[i]",idx)
    check("Move still slides a turned part and keeps its size and angle",a8["x"]<b1["x"] and a8["ry"]==45 and a8["w"]==b1["w"],[b1["x"],a8["x"]])
    check("no page errors",not errs,errs)
    # phone: touch drag stretches too
    c2=b.new_context(viewport={"width":740,"height":360},has_touch=True,is_mobile=True,device_scale_factor=2);pg2=c2.new_page();e2=[]
    pg2.route("**/three.min.js",lambda r:r.fulfill(body=THREE,content_type="application/javascript"));pg2.on("pageerror",lambda e:e2.append(str(e)))
    pg2.goto(URL);pg2.wait_for_timeout(1500);pg2.click("#phelp [data-close]");pg2.click("#tedit")
    i2=pg2.evaluate("()=>{const i=VS.add({t:0,x:3,y:1,z:-2,w:3,h:2,d:3,c:3});VS.sel=i;VS.dragMode='size';VS.ec.tz+=7;VS.render();return i}")
    fits=pg2.evaluate("()=>{const r=document.getElementById('sel').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1&&r.top>=0}")
    xy=pg2.evaluate("(i)=>{const p=VS.game.parts[i];return VS.project(p.x+p.w/2,p.y+p.h,p.z+p.d/2)}",i2)
    cdp=c2.new_cdp_session(pg2)
    def touch(t,x,y):cdp.send("Input.dispatchTouchEvent",{"type":t,"touchPoints":[] if t=="touchEnd" else [{"x":x,"y":y,"id":1}]})
    touch("touchStart",xy[0],xy[1])
    for k in range(1,9):touch("touchMove",xy[0],xy[1]-k*6)
    touch("touchEnd",0,0);pg2.wait_for_timeout(150)
    h2=pg2.evaluate("(i)=>VS.game.parts[i].h",i2);pg2.screenshot(path=OUT+"/free_phone.png")
    check("on a phone the part controls fit the screen and a finger drag stretches the part",fits and h2>2.4 and not e2,[fits,h2,e2])
    b.close()
print("RESULT "+("OK" if all(res) else "FAILED %d of %d"%(res.count(False),len(res))))
