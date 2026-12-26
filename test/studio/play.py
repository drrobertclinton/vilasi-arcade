"""Vilasi Studio checks. Run from the repository root: python3 test/studio/play.py"""
import os, http.server, socketserver, threading, functools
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
def page(b,**kw):
    ctx=b.new_context(**kw);pg=ctx.new_page();errs=[]
    pg.route("**/three.min.js",lambda r:r.fulfill(body=THREE,content_type="application/javascript"))
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    return pg,errs
# a simple player: walks toward the next part on the route and jumps at edges
BOT="""(maxSteps)=>{const g=VS.game,route=g.parts.map((p,i)=>({p,i})).filter(o=>o.p.t!==1&&o.p.t!==7).sort((a,b)=>(b.p.z+b.p.d)-(a.p.z+a.p.d));
  let steps=0,tgt=null,lastG=null;VS.pc.yaw=0;
  while(VS.mode==='play'&&steps<maxSteps){const pl=VS.pl,S=VS.solids;const gs=pl.ground;
    // next part: first on the route that lies beyond the one we stand on (or beyond our position)
    if(gs&&gs!==lastG){lastG=gs;tgt=null;for(const o of route){const s=S.find(q=>q.i===o.i);if(!s||s===gs)continue;if(s.z+s.d<=gs.z+0.01){tgt=s;break;}}}
    if(tgt&&tgt.t===2&&!gs&&pl.x>tgt.x&&pl.x<tgt.x+tgt.w&&pl.z>tgt.z&&pl.z<tgt.z+tgt.d&&pl.vy>5){const b=tgt;tgt=null;for(const o of route){const s=S.find(q=>q.i===o.i);if(s&&s.z+s.d<=b.z+0.01){tgt=s;break;}}}
    if(!tgt)tgt=S.find(q=>q.t===6);
    const cx=tgt.x+tgt.w/2,cz=tgt.z+tgt.d/2;let dx=cx-pl.x,dz=cz-pl.z;const m=Math.hypot(dx,dz)||1;dx/=m;dz/=m;
    let go=true;
    if(gs&&tgt.t===4&&tgt!==gs){const gapZ=(gs.z)-(tgt.z+tgt.d),gapY=(tgt.y+tgt.h)-(gs.y+gs.h);if(gapZ>3.2||gapY>1.6||gapY<-3)go=false;}
    if(gs&&gs.t===4&&tgt!==gs){const gapZ=(gs.z)-(tgt.z+tgt.d),gapY=(tgt.y+tgt.h)-(gs.y+gs.h);if(gapZ>3.2||gapY>1.6)go=false;}
    VS.inp.x=go?dx:0;VS.inp.y=go?-dz:0;
    if(!go&&gs){const ex=gs.x+gs.w/2-pl.x,ez=gs.z+gs.d/2-pl.z;VS.inp.x=Math.max(-1,Math.min(1,ex));VS.inp.y=Math.max(-1,Math.min(1,-ez));}
    if(go&&gs){const nearEdge=pl.z-gs.z<0.75||pl.x-gs.x<0.5&&dx<0||gs.x+gs.w-pl.x<0.5&&dx>0;if(nearEdge&&gs.t!==2)VS.inp.jumpQ=0.14;}
    VS.step(1);steps++;}
  VS.inp.x=VS.inp.y=0;return {mode:VS.mode,steps,t:VS.pl.t,deaths:VS.pl.deaths,coins:VS.pl.coins,z:VS.pl.z}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    pg,errs=page(b,viewport={"width":1100,"height":700})
    pg.goto(URL);pg.wait_for_timeout(1500)
    st=pg.evaluate("()=>window.VS?{mode:VS.mode,parts:VS.game.parts.length,help:!document.getElementById('phelp').hidden,name:document.getElementById('name').value}:null")
    check("opens in the editor with a starter game and the how-to panel",bool(st) and st["mode"]=="edit" and st["parts"]==5 and st["help"],st)
    pg.click("#phelp [data-close]");pg.wait_for_timeout(200);pg.screenshot(path=OUT+"/edit.png")
    check("the editor shows its own buttons and hides the play-only one",pg.evaluate("()=>getComputedStyle(document.getElementById('bcopy')).display==='none'&&getComputedStyle(document.getElementById('bshare')).display!=='none'&&getComputedStyle(document.getElementById('jump')).display==='none'"))
    # build by clicking: on the ground, then on top of a part
    xy=pg.evaluate("()=>VS.project(8.5,0,3.5)");pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(120)
    st=pg.evaluate("()=>{const p=VS.game.parts[VS.game.parts.length-1];return [VS.game.parts.length,p.t,p.x,p.y,p.z,p.w,p.h,p.d]}")
    check("clicking the ground places a block there, snapped to the grid",st[0]==6 and st[1]==0 and st[3]==0 and st[2]<=8<st[2]+st[5] and st[4]<=3<st[4]+st[7],st)
    xy=pg.evaluate("()=>{const p=VS.game.parts[VS.game.parts.length-1];return VS.project(p.x+p.w/2,p.y+p.h,p.z+p.d/2)}");pg.click("#types .chip:nth-child(8)");pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(120)
    st=pg.evaluate("()=>{const p=VS.game.parts[VS.game.parts.length-1];return [VS.game.parts.length,p.t,p.y]}")
    check("picking Coin and clicking the top of that block puts a coin above it",st==[7,7,2],st)
    pg.click("#undo");pg.click("#undo");n1=pg.evaluate("()=>VS.game.parts.length");pg.click("#redo");n2=pg.evaluate("()=>VS.game.parts.length")
    check("undo and redo work",n1==5 and n2==6,[n1,n2])
    # edit: select by clicking, then move, resize, recolor, copy, delete
    pg.click("#tedit");xy=pg.evaluate("()=>{const p=VS.game.parts[5];return VS.project(p.x+p.w/2,p.y+p.h,p.z+p.d/2)}");pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(120)
    check("in Edit, clicking a part selects it and shows its controls",pg.evaluate("()=>VS.sel")==5 and pg.evaluate("()=>!document.getElementById('sel').hidden"))
    b0=pg.evaluate("()=>JSON.stringify(VS.game.parts[5])")
    pg.click('#sel button[aria-label="More wide"]');pg.click('#sel button:text-is("Up")');pg.click('#sel .sw:nth-child(4)');pg.keyboard.press("ArrowRight")
    a=pg.evaluate("()=>VS.game.parts[5]");import json;b0=json.loads(b0)
    check("size, height, color and arrow-key moves change the selected part",a["w"]==b0["w"]+1 and a["y"]==b0["y"]+1 and a["c"]==3 and (a["x"]!=b0["x"] or a["z"]!=b0["z"]),[b0,a])
    pg.click('#sel button:text-is("Copy")');n=pg.evaluate("()=>[VS.game.parts.length,VS.sel]");pg.click('#sel button:text-is("Delete")');n2=pg.evaluate("()=>[VS.game.parts.length,VS.sel]")
    check("Copy adds a twin and selects it, Delete removes it",n==[7,6] and n2==[6,-1],[n,n2])
    # dragging a selected part
    xy=pg.evaluate("()=>{VS.sel=5;const p=VS.game.parts[5];return VS.project(p.x+p.w/2,p.y+p.h,p.z+p.d/2)}");x0=pg.evaluate("()=>[VS.game.parts[5].x,VS.game.parts[5].z]")
    pg.mouse.move(xy[0],xy[1]);pg.mouse.down();pg.mouse.move(xy[0]+60,xy[1]+10,steps=6);pg.mouse.up();x1=pg.evaluate("()=>[VS.game.parts[5].x,VS.game.parts[5].z]")
    check("a selected part can be dragged across the ground",x0!=x1,[x0,x1])
    # camera
    e0=pg.evaluate("()=>[VS.ec.yaw,VS.ec.dist]");pg.mouse.move(900,200);pg.mouse.down();pg.mouse.move(820,220,steps=4);pg.mouse.up();pg.mouse.wheel(0,400);e1=pg.evaluate("()=>[VS.ec.yaw,VS.ec.dist]")
    check("dragging empty space turns the view and the wheel zooms, without placing anything",e0[0]!=e1[0] and e1[1]>e0[1] and pg.evaluate("()=>VS.game.parts.length")==6,[e0,e1])
    # play the starter game start to finish
    pg.evaluate("()=>{VS.load(VS.starter());VS.manual(true);VS.play()}")
    r=pg.evaluate(BOT,4000)
    check("the starter game can be played from Start to Finish",r["mode"]=="won" and r["deaths"]==0,r)
    st=pg.evaluate("()=>({win:!document.getElementById('pwin').hidden,t:document.getElementById('wtime').textContent})")
    check("reaching Finish shows the win card with your time",st["win"] and float(st["t"])>1,st)
    pg.click("#wback");check("Back to building returns to the editor",pg.evaluate("()=>VS.mode")=="edit")
    pg.evaluate("()=>{VS.load(VS.example());VS.play()}")
    r=pg.evaluate(BOT,20000)
    check("the example game (lava, moving platforms, bounce pad, speed pad, checkpoints) can be finished",r["mode"]=="won",r)
    if r["mode"]!="won": pg.evaluate("()=>VS.render()");pg.screenshot(path=OUT+"/stuck.png")
    pg.evaluate("()=>{if(VS.mode!=='edit')VS.stop()}")
    # each premade part does its job
    T="""(g)=>{VS.load(g);VS.play();}"""
    base=[{"t":0,"x":-3,"y":0,"z":-3,"w":6,"h":1,"d":6,"c":0},{"t":8,"x":-1,"y":1,"z":-1,"w":2,"h":1,"d":2}]
    pg.evaluate(T,{"name":"t","parts":base+[{"t":1,"x":-3,"y":1,"z":-3,"w":6,"h":1,"d":1}]})
    r=pg.evaluate("()=>{VS.pc.yaw=0;VS.inp.y=1;VS.step(120);VS.inp.y=0;return [VS.pl.deaths,Math.round(VS.pl.z*10)/10]}")
    check("touching Lava sends you back to the start",r[0]>=1,r)
    pg.evaluate("()=>VS.stop()");pg.evaluate(T,{"name":"t","parts":base+[{"t":2,"x":-1,"y":1,"z":-3,"w":2,"h":1,"d":2}]})
    r=pg.evaluate("()=>{VS.pc.yaw=0;VS.inp.y=1;let top=0;for(let i=0;i<150;i++){VS.step(1);top=Math.max(top,VS.pl.y)}VS.inp.y=0;return top}")
    check("a Bouncy pad launches you well above a normal jump",r>7,round(r,2))
    pg.evaluate("()=>VS.stop()");pg.evaluate(T,{"name":"t","parts":[{"t":0,"x":-1,"y":1,"z":-14,"w":2,"h":1,"d":14,"c":0},{"t":8,"x":-1,"y":1,"z":0,"w":2,"h":1,"d":2},{"t":3,"x":-1,"y":1,"z":-20,"w":2,"h":1,"d":6},{"t":0,"x":-1,"y":1,"z":-70,"w":2,"h":1,"d":50,"c":0}]})
    r=pg.evaluate("()=>{VS.pc.yaw=0;VS.inp.y=1;let v0=0,v1=0;for(let i=0;i<40;i++)VS.step(1);v0=Math.hypot(VS.pl.vx,VS.pl.vz);for(let i=0;i<150;i++){VS.step(1);v1=Math.max(v1,Math.hypot(VS.pl.vx,VS.pl.vz))}VS.inp.y=0;return [v0,v1]}")
    check("a Speed pad makes you run much faster",r[1]>r[0]*1.5,[round(r[0],1),round(r[1],1)])
    pg.evaluate("()=>VS.stop()");pg.evaluate(T,{"name":"t","parts":[{"t":4,"x":-2,"y":0,"z":-2,"w":4,"h":1,"d":4,"c":0,"ax":0,"dist":10,"spd":3}]})
    r=pg.evaluate("()=>{const x0=VS.pl.x;let far=0,dead=VS.pl.deaths;for(let i=0;i<400;i++){VS.step(1);far=Math.max(far,VS.pl.x-x0)}return [far,VS.pl.deaths,VS.pl.ground?VS.pl.ground.t:null]}")
    check("a Moving platform carries the player along",r[0]>6 and r[1]==0,r)
    pg.evaluate("()=>VS.stop()");pg.evaluate(T,{"name":"t","parts":[{"t":0,"x":-1,"y":1,"z":-6,"w":2,"h":1,"d":6,"c":0},{"t":8,"x":-1,"y":1,"z":0,"w":2,"h":1,"d":2},{"t":5,"x":-1,"y":1,"z":-9,"w":2,"h":1,"d":3},{"t":0,"x":-1,"y":1,"z":-14,"w":2,"h":1,"d":5,"c":0},{"t":7,"x":0,"y":3,"z":-3}]})
    r=pg.evaluate("()=>{VS.pc.yaw=0;VS.inp.y=1;for(let i=0;i<75;i++)VS.step(1);const coins=VS.pl.coins,rs=VS.pl.rs.z;VS.inp.y=0;VS.inp.x=1;VS.step(260);VS.inp.x=0;VS.step(30);return [coins,rs,VS.pl.deaths,Math.round(VS.pl.z)]}")
    check("coins are collected, and after a Checkpoint a fall brings you back to it, not to Start",r[0]==1 and r[1]<-4 and r[2]>=1 and r[3]<=-4,r)
    pg.evaluate("()=>VS.stop()");pg.evaluate(T,{"name":"t","parts":[{"t":0,"x":-3,"y":1,"z":-40,"w":6,"h":1,"d":42,"c":0},{"t":8,"x":-1,"y":1,"z":0,"w":2,"h":1,"d":2},{"t":3,"x":-1,"y":1,"z":-10,"w":2,"h":1,"d":6},{"t":6,"x":-1,"y":1,"z":-30,"w":2,"h":1,"d":3}]})
    r=pg.evaluate("()=>{VS.pc.yaw=0;VS.inp.y=1;let v=0;for(let i=0;i<400&&VS.mode==='play';i++){VS.step(1);v=Math.max(v,Math.hypot(VS.pl.vx,VS.pl.vz))}VS.inp.y=0;return [v,VS.mode]}")
    check("pads sunk into a bigger block still work (speed pad and Finish set flush in a floor)",r[0]>12 and r[1]=="won",r)
    pg.evaluate("()=>{VS.stop();VS.manual(false)}")
    # share link
    pg.evaluate("()=>VS.load(VS.example())");pg.click("#bshare");pg.wait_for_timeout(500);link=pg.input_value("#link")
    check("Share makes a link that holds the game",link.startswith(URL+"?play#") and 100<len(link)<1500,len(link))
    pg2,errs2=page(b,viewport={"width":1100,"height":700});pg2.goto(link);pg2.wait_for_timeout(1500)
    st=pg2.evaluate("()=>({mode:VS.mode,only:VS.playOnly,parts:VS.game.parts.length,name:VS.game.name,dock:getComputedStyle(document.getElementById('dock')).display==='none',edbtn:['bshare','bmenu','undo','bset'].every(i=>getComputedStyle(document.getElementById(i)).display==='none')&&getComputedStyle(document.getElementById('bcopy')).display!=='none',saved:VS.store.games.length})")
    check("opening the link on another device starts that game in play-only mode and saves nothing",st["mode"]=="play" and st["only"] and st["parts"]==23 and st["name"]=="Sky Steps" and st["dock"] and st["edbtn"] and st["saved"]==0,st)
    pg2.screenshot(path=OUT+"/play.png")
    pg2.click("#bcopy");pg2.wait_for_timeout(300);st=pg2.evaluate("()=>({mode:VS.mode,only:VS.playOnly,name:VS.game.name,saved:VS.store.games.length,url:location.href})")
    check("Edit a copy turns a shared game into your own editable copy",st["mode"]=="edit" and not st["only"] and st["saved"]==1 and "#" not in st["url"],st)
    pg3,errs3=page(b,viewport={"width":900,"height":600});pg3.goto(URL+"?play#zAAAAnotagame");pg3.wait_for_timeout(1200)
    check("a broken link shows a clear message instead of a blank page",pg3.evaluate("()=>!document.getElementById('err').hidden"))
    bad=pg.evaluate("""()=>VS.encode({name:'x',sky:0,grav:0,parts:[]}).then(()=>{const raw=JSON.stringify([1,'<img src=x onerror=alert(1)>',99,-5,[0,1e9,'a',null,-3,999,0,77],[8,0,0,0,1,1,1,0],[8,5,0,0,1,1,1,0],'junk']);return VS.decode('j'+btoa(raw).replace(/=+$/,''))}).then(g=>g)""")
    check("a tampered link is cleaned up: safe name, numbers kept in range, only one Start",'<' not in bad["name"] and bad["sky"]==3 and bad["grav"]==0 and bad["parts"][0]["x"]==120 and bad["parts"][0]["w"]==0.25 and bad["parts"][0]["h"]==40 and len([q for q in bad["parts"] if q["t"]==8])==1,bad)
    nm=pg.evaluate("()=>{const i=document.getElementById('name');i.value='shit game';i.dispatchEvent(new Event('change'));return VS.game.name}")
    check("rude words are not accepted as a game name",nm=="My Game",nm)
    # saving
    pg.evaluate("()=>{const i=document.getElementById('name');i.value='Tower Run';i.dispatchEvent(new Event('change'))}");pg.reload();pg.wait_for_timeout(1300)
    st=pg.evaluate("()=>({name:VS.game.name,parts:VS.game.parts.length,help:!document.getElementById('phelp').hidden})")
    check("the game is saved on the device and comes back after a reload",st["name"]=="Tower Run" and st["parts"]==23 and not st["help"],st)
    pg.click("#bmenu");pg.wait_for_timeout(150);rows=pg.evaluate("()=>document.querySelectorAll('#glist .gm').length");pg.click("#gnew");pg.wait_for_timeout(200)
    st=pg.evaluate("()=>[VS.game.parts.length,VS.store.games.length]")
    check("My games lists saved games and New game starts a fresh one without losing the old",rows>=1 and st[0]==5 and st[1]==rows+1,[rows,st])
    check("no page errors on desktop",not errs and not errs2,(errs+errs2)[:3])
    # phone / tablet touch
    ph,perr=page(b,viewport={"width":844,"height":390},has_touch=True,is_mobile=True,device_scale_factor=2)
    ph.goto(URL);ph.wait_for_timeout(1500);ph.tap("#phelp [data-close]");ph.wait_for_timeout(200)
    fit=ph.evaluate("()=>{const d=document.getElementById('dock').getBoundingClientRect(),t=document.getElementById('bplay').getBoundingClientRect();return d.bottom<=innerHeight+1&&t.right<=innerWidth+1&&t.left>=0}")
    xy=ph.evaluate("()=>VS.project(7.5,0,4.5)");ph.touchscreen.tap(xy[0],xy[1]);ph.wait_for_timeout(150);n=ph.evaluate("()=>VS.game.parts.length")
    check("on a phone held sideways the controls fit and a tap places a part",fit and n==6,[fit,n]);ph.screenshot(path=OUT+"/phone-edit.png")
    ph.tap("#bplay");ph.wait_for_timeout(300);st=ph.evaluate("()=>({mode:VS.mode,jump:!document.getElementById('jump').hidden,stick:!document.getElementById('stick').hidden})")
    y0=ph.evaluate("()=>VS.pl.y");ph.tap("#jump");ph.wait_for_timeout(250);y1=ph.evaluate("()=>VS.pl.y")
    cdp=ph.context.new_cdp_session(ph);z0=ph.evaluate("()=>VS.pl.z")
    cdp.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":120,"y":300,"id":1}]});cdp.send("Input.dispatchTouchEvent",{"type":"touchMove","touchPoints":[{"x":120,"y":240,"id":1}]});ph.wait_for_timeout(500)
    z1=ph.evaluate("()=>VS.pl.z");cdp.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]});ph.screenshot(path=OUT+"/phone-play.png")
    check("touch play: a joystick and JUMP button appear; JUMP jumps and the stick walks",st["mode"]=="play" and st["jump"] and st["stick"] and y1>y0+0.3 and z1<z0-0.5,[st,y0,y1,z0,z1])
    check("no page errors on the phone",not perr,perr[:3])
    b.close()
print("RESULT","OK" if all(res) else "FAILED")
