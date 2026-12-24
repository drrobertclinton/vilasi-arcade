"""Serpent.io play checks. Run from the repository root: python3 test/serpent/play.py"""
import os, http.server, socketserver, threading, functools, json
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','serpent','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL="http://127.0.0.1:%d/serpent/"%port
res=[]
def check(name,ok,extra=""):
    res.append(ok);print(("PASS " if ok else "FAIL ")+name+((" ("+str(extra)+")") if extra!="" else ""))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1100,"height":680});errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(URL);pg.wait_for_timeout(1500)
    st=pg.evaluate("()=>({mode:SG.mode,bots:SG.snakes.filter(s=>s.alive).length,food:SG.foodCount,title:!document.getElementById('title').hidden,font:document.fonts.check('400 20px Bungee')})")
    check("the title screen shows, with 16 computer serpents and food on the field",st["mode"]=="title" and st["bots"]==16 and st["food"]>700 and st["title"],st)
    pg.screenshot(path=OUT+"/title.png")
    pg.fill("#name","Knox");pg.click("#skins button:nth-child(3)");pg.click("#play");pg.wait_for_timeout(300)
    st=pg.evaluate("()=>({mode:SG.mode,m:SG.player.m,name:SG.player.name,skin:SG.player.skin,hud:!document.getElementById('score').hidden,title:document.getElementById('title').hidden})")
    check("Play starts a run with the chosen name and look",st["mode"]=="play" and st["m"]==10 and st["name"]=="Knox" and st["skin"]==2 and st["hud"] and st["title"],st)
    pg.evaluate("()=>SG.manual(true)")
    # clear space around the player so checks are not disturbed
    clear="()=>{const p=SG.player;p.x=0;p.y=0;p.ang=0;p.tgt=0;p.inv=0;p.X.length=0;p.Y.length=0;for(let i=20;i>=1;i--){p.X.push(-i*5);p.Y.push(0);}for(const s of SG.snakes){if(s!==p&&s.alive){const a=Math.random()*6.28;const dx=Math.cos(a)*1900-s.x,dy=Math.sin(a)*1900-s.y;s.x+=dx;s.y+=dy;for(let i=0;i<s.X.length;i++){s.X[i]+=dx;s.Y[i]+=dy;}s.ang=a+3.14;s.tgt=s.ang;}}}"
    pg.evaluate(clear)
    r=pg.evaluate("()=>{SG.input.ang=1.5;SG.input.has=true;SG.run(60);return SG.player.ang}")
    check("the serpent turns toward where you point",abs(r-1.5)<0.05,round(r,3))
    r=pg.evaluate("()=>{const p=SG.player;const m0=p.m;for(let i=1;i<=6;i++)SG.addFood(p.x+Math.cos(p.ang)*i*25,p.y+Math.sin(p.ang)*i*25,2);SG.run(80);return [m0,p.m,p.X.length]}")
    check("eating pellets makes it longer",r[1]>=r[0]+12,r)
    r=pg.evaluate("()=>{const p=SG.player;p.m=60;SG.run(5);let x0=p.x,y0=p.y;SG.run(30);const walk=Math.hypot(p.x-x0,p.y-y0)*2;SG.input.boost=true;x0=p.x;y0=p.y;const m0=p.m;SG.run(30);const run=Math.hypot(p.x-x0,p.y-y0)*2;SG.input.boost=false;return [Math.round(walk),Math.round(run),m0-p.m]}")
    check("boost is faster and costs length",r[1]>r[0]*1.6 and r[2]>2,r)
    r=pg.evaluate("()=>{const p=SG.player;p.m=10;SG.input.boost=true;SG.run(30);const b=p.boosting;SG.input.boost=false;return [b,p.m]}")
    check("a tiny serpent can't boost itself away to nothing",r[0]==False or r[1]>=10,r)
    # a computer serpent runs into the player's body
    pg.evaluate(clear)
    r=pg.evaluate("()=>{const p=SG.player;p.m=200;p.x=0;p.y=0;p.ang=0;p.tgt=0;SG.input.ang=0;p.X.length=0;p.Y.length=0;for(let i=140;i>=1;i--){p.X.push(-i*5);p.Y.push(0);}const o=SG.snakes.find(s=>s!==p&&s.alive);const dx=-300-o.x,dy=-120-o.y;o.x+=dx;o.y+=dy;for(let i=0;i<o.X.length;i++){o.X[i]=o.x;o.Y[i]=o.y-5*(o.X.length-i);}o.ang=Math.PI/2;o.tgt=o.ang;o.skill=0;o.hunter=false;o.inv=0;o.think=99;const f0=SG.foodCount;SG.run(70);return [o.alive,SG.stats.ko,SG.foodCount-f0,SG.player.alive,document.getElementById('toast').textContent]}")
    check("a serpent that runs into you is knocked out, turns into pellets, and you get credit",r[0]==False and r[1]==1 and r[2]>3 and r[3],r)
    # the player runs into a computer serpent
    pg.evaluate(clear)
    r=pg.evaluate("()=>{const p=SG.player;const o=SG.snakes.find(s=>s!==p&&s.alive);o.m=150;const n=o.X.length;o.x=200;o.y=300;o.ang=Math.PI/2;o.tgt=o.ang;o.think=99;o.inv=0;for(let i=0;i<n;i++){o.X[i]=200;o.Y[i]=300-5*(n-i);}p.x=0;p.y=120;p.ang=0;p.tgt=0;SG.input.ang=0;p.inv=0;for(let i=0;i<p.X.length;i++){p.X[i]=-5*(p.X.length-i);p.Y[i]=120;}SG.run(120);return [p.alive,SG.mode,o.alive]}")
    check("running into another serpent ends your run, not theirs",r[0]==False and r[1] in("dying","over") and r[2],r)
    pg.evaluate("()=>SG.run(120)")
    st=pg.evaluate("()=>({mode:SG.mode,over:!document.getElementById('over').hidden,len:document.getElementById('olen').textContent,ko:document.getElementById('oko').textContent,best:JSON.parse(localStorage.getItem('vilasi_serpent_v1')).best})")
    check("the end screen shows your length and knockouts and saves your best",st["mode"]=="over" and st["over"] and int(st["len"])>=200 and st["ko"]=="1" and st["best"]>=200,st)
    pg.evaluate("()=>SG.manual(false)");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"/over.png")
    pg.click("#again");pg.wait_for_timeout(200);pg.evaluate("()=>SG.manual(true)")
    pg.evaluate(clear)
    r=pg.evaluate("()=>{const p=SG.player;p.x=SG.R-60;p.y=0;p.ang=0;p.tgt=0;SG.input.ang=0;SG.run(40);return [p.alive,SG.mode]}")
    check("Play again starts fresh, and the red wall ends a run",r[0]==False,r)
    pg.evaluate("()=>SG.run(120)")
    # long unattended run: computer serpents play on their own
    r=pg.evaluate("""()=>{const t0=performance.now();let wall=0,hit=0,nan=0;const d0=SG.die;
      const seen=new Set();for(let k=0;k<5400;k++){SG.run(1);for(const s of SG.snakes){if(!s.alive&&!seen.has(s)){seen.add(s);if(Math.hypot(s.x,s.y)>SG.R-40)wall++;else hit++;}if(s.alive&&!(isFinite(s.x)&&isFinite(s.m)))nan++;}}
      const live=SG.snakes.filter(s=>s.alive);return {ms:Math.round(performance.now()-t0),wall,hit,nan,alive:live.length,top:Math.round(Math.max(...live.map(s=>s.m))),food:SG.foodCount}}""")
    check("90 seconds of computer play: serpents grow, bump each other out, rarely hit the wall, numbers stay sane",r["nan"]==0 and r["top"]>150 and r["hit"]>=1 and r["wall"]<=r["hit"]+3 and r["alive"]>=10 and r["food"]<4000,r)
    check("fast enough: one game step with drawing well under a frame",r["ms"]/5400<8,"%.2f ms per step"%(r["ms"]/5400))
    check("no page errors",not errs,errs[:3])
    # reload keeps name, look and best
    pg.reload();pg.wait_for_timeout(800)
    st=pg.evaluate("()=>({name:document.getElementById('name').value,best:document.getElementById('best').textContent,sk:document.querySelector('#skins button[aria-pressed=true]')===document.querySelectorAll('#skins button')[2]})")
    check("your name, look and best length are remembered",st["name"]=="Knox" and "Your best length" in st["best"] and st["sk"],st)
    pg.click("#play");pg.wait_for_timeout(2500);pg.screenshot(path=OUT+"/play.png")
    # phone
    ph=b.new_context(viewport={"width":844,"height":390},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();perr=[]
    ph.on("pageerror",lambda e:perr.append(str(e)))
    ph.goto(URL);ph.wait_for_timeout(1200);ph.screenshot(path=OUT+"/phone-title.png")
    fits=ph.evaluate("()=>{const r=document.getElementById('play').getBoundingClientRect();return r.bottom<=innerHeight&&r.top>=0}")
    check("on a phone held sideways the Play button is on screen without scrolling",fits)
    ph.tap("#play");ph.wait_for_timeout(300)
    cdp=ph.context.new_cdp_session(ph)
    def touch(t,pts): cdp.send("Input.dispatchTouchEvent",{"type":t,"touchPoints":[{"x":x,"y":y,"id":i} for (x,y,i) in pts]})
    touch("touchStart",[(200,200,1)]);touch("touchMove",[(200,260,1)]);ph.wait_for_timeout(700)
    a=ph.evaluate("()=>[SG.player.tgt,document.body.classList.contains('touch'),getComputedStyle(document.getElementById('boost')).display]")
    check("dragging a finger steers (dragged down, serpent heads down) and the BOOST button shows",abs(a[0]-1.5708)<0.05 and a[1] and a[2]=="block",a)
    bx=ph.evaluate("()=>{const r=document.getElementById('boost').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
    touch("touchStart",[(200,260,1),(bx[0],bx[1],2)]);ph.wait_for_timeout(150)
    on=ph.evaluate("()=>SG.input.boost");touch("touchEnd",[(bx[0],bx[1],2)]);ph.wait_for_timeout(100);off=ph.evaluate("()=>SG.input.boost")
    check("holding BOOST with a second finger boosts, letting go stops",on and not off,[on,off])
    ph.screenshot(path=OUT+"/phone-play.png")
    check("no page errors on the phone",not perr,perr[:3])
    b.close()
print("RESULT","OK" if all(res) else "FAILED")
