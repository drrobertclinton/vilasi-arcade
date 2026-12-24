"""Backflip Bobby play checks. Run from the repository root: python3 test/backflip-bobby/play.py"""
import os, http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','backflip-bobby','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL="http://127.0.0.1:%d/backflip-bobby/"%port
res=[]
def check(name,ok,extra=""):
    res.append(bool(ok));print(("PASS " if ok else "FAIL ")+name+((" ("+str(extra)+")") if extra!="" else ""))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1100,"height":680});errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(URL);pg.wait_for_timeout(1200)
    st=pg.evaluate("()=>({mode:BB.mode,n:document.querySelectorAll('#grid .lv').length,open:document.querySelectorAll('#grid .lv:not([disabled])').length,font:document.fonts.check('400 20px Bungee')})")
    check("the level screen shows 12 levels with only the first one open",st["mode"]=="menu" and st["n"]==12 and st["open"]==1,st)
    pg.screenshot(path=OUT+"/menu.png")
    best=pg.evaluate("()=>BB.LEVELS.map((L,i)=>{const r=BB.best(i);return r?[r.stars,r.score,r.flips,+r.p.toFixed(2)]:null})")
    check("every level can be beaten with 3 stars",all(x and x[0]==3 for x in best),best)
    easy=pg.evaluate("()=>BB.LEVELS.map((L,i)=>{let n=0;for(let p=0.06;p<=1;p+=0.01){if(BB.auto(i,p,L.need).win)n++}return n})")
    check("each level has a fair range of jump strengths that work (out of 95)",min(easy)>=8,easy)
    pg.click("#grid .lv");pg.wait_for_timeout(300)
    pg.evaluate("()=>BB.manual(true)")
    check("picking a level puts Bobby on the roof, ready",pg.evaluate("()=>BB.mode")=="ready")
    # a real jump using the same press and release the player uses
    p1=best[0][3]
    r=pg.evaluate("""(p)=>{BB.press();let n=0;while(Math.abs(BB.power-p)>0.012&&n<2000){BB.run(1);n++}const pw=BB.power;BB.release();const L=BB.LEVELS[0];
      let held=false,steps=0;while(BB.mode==='air'&&steps<3000){const want=BB.wantTuck(2);if(want&&!held){BB.press();held=true}else if(!want&&held){BB.release();held=false}BB.run(1);steps++}
      BB.run(200);return {pw,mode:BB.mode,res:BB.res,shown:!document.getElementById('res').hidden,title:document.getElementById('rt').textContent,stars:BB.save.stars[0],next:!document.getElementById('rnext').hidden}}""",p1)
    check("holding to crouch, letting go to jump, then tucking and opening lands a clean double flip on level 1",r["res"]["win"] and r["res"]["flips"]==2 and r["res"]["perfect"] and r["stars"]==3 and r["shown"] and r["next"],r)
    pg.evaluate("()=>BB.manual(false)");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"/win.png")
    pg.click("#rnext");pg.wait_for_timeout(200)
    check("Next level moves on to level 2",pg.evaluate("()=>BB.level")==1)
    pg.evaluate("()=>BB.manual(true)")
    r=pg.evaluate("()=>{BB.press();BB.run(60);BB.release();BB.press();BB.run(3000);BB.run(400);return {mode:BB.mode,res:BB.res,msg:document.getElementById('flips').textContent,panel:document.getElementById('res').hidden,st:BB.save.stars[1]|0}}")
    check("holding the tuck all the way down is a wipeout: a message shows, no stars, no result card",r["res"]["win"]==False and r["res"]["why"]=="crash" and r["msg"]=="Wipeout!" and r["panel"] and r["st"]==0,r)
    pg.evaluate("()=>BB.manual(false)");pg.wait_for_timeout(350);pg.screenshot(path=OUT+"/wipeout.png");pg.wait_for_timeout(1200)
    st=pg.evaluate("()=>({mode:BB.mode,level:BB.level,hint:document.getElementById('hintt').textContent,panel:document.getElementById('res').hidden})")
    check("after a wipeout the level restarts by itself, with a tip on what to change",st["mode"]=="ready" and st["level"]==1 and st["panel"] and "sooner" in st["hint"],st)
    pg.evaluate("()=>BB.manual(true)")
    r=pg.evaluate("()=>{BB.press();BB.run(60);BB.release();BB.run(3000);BB.run(400);return {res:BB.res,title:document.getElementById('flips').textContent}}")
    check("never tucking means no flip, so the level is not passed",r["res"]["win"]==False,r["title"])
    pg.evaluate("()=>{BB.manual(false);BB.menu()}");pg.wait_for_timeout(200)
    check("back on the level screen, level 2 is open and level 3 is still locked",pg.evaluate("()=>[...document.querySelectorAll('#grid .lv')].slice(0,3).map(e=>e.disabled)")==[False,False,True])
    pg.reload();pg.wait_for_timeout(700)
    check("stars are remembered after reloading",pg.evaluate("()=>BB.save.stars[0]")==3)
    # charging view
    pg.evaluate("()=>{BB.load(7);BB.manual(true);BB.press();BB.run(70)}");pg.screenshot(path=OUT+"/charge.png")
    pg.evaluate("()=>{BB.release();BB.press();BB.run(70)}");pg.screenshot(path=OUT+"/air.png")
    check("no page errors",not errs,errs[:3])
    ph=b.new_context(viewport={"width":844,"height":390},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();perr=[]
    ph.on("pageerror",lambda e:perr.append(str(e)))
    ph.goto(URL);ph.wait_for_timeout(1000);ph.screenshot(path=OUT+"/phone-menu.png")
    fits=ph.evaluate("()=>{const r=document.querySelector('#grid').getBoundingClientRect();return r.bottom<=innerHeight&&r.top>=0}")
    check("on a phone held sideways all the level buttons fit on screen",fits)
    ph.tap("#grid .lv");ph.wait_for_timeout(300)
    cdp=ph.context.new_cdp_session(ph)
    cdp.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":400,"y":200,"id":1}]});ph.wait_for_timeout(350)
    m1=ph.evaluate("()=>BB.mode");ph.screenshot(path=OUT+"/phone-charge.png")
    cdp.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]});ph.wait_for_timeout(150);m2=ph.evaluate("()=>BB.mode")
    check("touch works: holding the screen crouches, letting go jumps",m1=="charge" and m2=="air",[m1,m2])
    check("no page errors on the phone",not perr,perr[:3])
    b.close()
print("RESULT","OK" if all(res) else "FAILED")
