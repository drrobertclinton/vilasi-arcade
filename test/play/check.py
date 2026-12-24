"""Checks one or more kit games. Run from the repository root:
   python3 test/play/check.py brick-buster [more-ids...]      (no ids = every game in play/)
   add --thumb to also write thumbs/<id>.jpg and .webp"""
import os, sys, glob, http.server, socketserver, threading, functools, random
from playwright.sync_api import sync_playwright
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','play','out');os.makedirs(OUT,exist_ok=True)
args=[a for a in sys.argv[1:] if not a.startswith('--')];THUMB='--thumb' in sys.argv
ids=args or sorted(os.path.basename(f)[:-3] for f in glob.glob(ROOT+'/play/*.js') if not f.endswith('kit.js'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
allok=True
def check(gid,name,ok,extra=""):
    global allok
    if not ok: allok=False
    print(("PASS " if ok else "FAIL ")+gid+": "+name+((" ("+str(extra)+")") if extra!="" else ""))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    for gid in ids:
        src=open(ROOT+'/play/'+gid+'.js').read()
        check(gid,"file is small and makes no outside requests",len(src)<16000 and 'http' not in src and 'fetch(' not in src and 'new Image' not in src,len(src))
        pg=b.new_page(viewport={"width":1000,"height":700});errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.goto("http://127.0.0.1:%d/play/?g=%s"%(port,gid));pg.wait_for_timeout(900)
        st=pg.evaluate("()=>window.KIT?{mode:KIT.mode,id:KIT.cfg.id,title:document.getElementById('tt').textContent,how:document.querySelectorAll('#th li').length,bot:typeof KIT.cfg.bot}:null")
        check(gid,"loads to its title screen with how-to-play lines and a bot",bool(st) and st["mode"]=="title" and st["id"]==gid and len(st["title"])>2 and st["how"]>=2 and st["bot"]=="function",st)
        if not st: pg.close();continue
        pg.click("#play");pg.wait_for_timeout(150)
        check(gid,"Play starts a run",pg.evaluate("()=>KIT.mode")=="run")
        pg.evaluate("()=>KIT.manual(true)")
        # the bot plays for two minutes of game time, restarting whenever a run ends
        r=pg.evaluate("""()=>{let top=0,overs=0,bad=0;for(let i=0;i<120;i++){KIT.run(60,true);const s=KIT.k.score;if(!(isFinite(s)))bad++;if(s>top)top=s;if(KIT.mode==='over'){overs++;KIT.start();}}return {top,overs,bad}}""")
        check(gid,"the bot can score points, and the numbers stay sane",r["top"]>0 and r["bad"]==0,r)
        pg.evaluate("()=>{KIT.start();KIT.run(240,true)}");shot=OUT+"/"+gid+".png";pg.evaluate("()=>KIT.render()");pg.screenshot(path=shot)
        # random poking
        random.seed(7);acts=[]
        for i in range(400):
            a=random.random()
            if a<0.4: acts.append(["tap",random.random(),random.random()])
            elif a<0.7: acts.append(["key",random.choice(["ArrowLeft","ArrowRight","ArrowUp","ArrowDown","Space","KeyA","KeyD"])])
            elif a<0.85: acts.append(["swipe",random.choice(["left","right","up","down"])])
            else: acts.append(["hold",random.choice(["ArrowLeft","ArrowRight","ArrowUp","ArrowDown"])])
        r=pg.evaluate("""(acts)=>{KIT.start();let overs=0;for(const a of acts){if(KIT.mode==='over'){overs++;KIT.start();}const k=KIT.k;
            if(a[0]==='tap'){k.pointer.down=true;KIT.tap(a[1]*k.w,a[2]*k.h);}else if(a[0]==='key')KIT.key(a[1]);else if(a[0]==='swipe')KIT.swipe(a[1]);else{k.keys={};k.keys[a[1]]=true;}
            KIT.run(6,false);k.pointer.down=false;}return {overs,score:KIT.k.score,ok:isFinite(KIT.k.score)}}""",acts)
        check(gid,"random taps, keys and swipes never break it",r["ok"] and not errs,[r,errs[:2]])
        # leave it alone until the run ends (or end it by hand), then restart
        r=pg.evaluate("()=>{KIT.start();KIT.k.keys={};KIT.k.pointer.down=false;for(let i=0;i<180&&KIT.mode==='run';i++)KIT.run(60,false);const idle=KIT.mode;if(KIT.mode==='run')KIT.k.over('test');return {idle,mode:KIT.mode,panel:!document.getElementById('over').hidden,os:document.getElementById('os').textContent}}")
        check(gid,"a finished run shows the score screen",r["mode"]=="over" and r["panel"],r)
        pg.evaluate("()=>KIT.manual(false)");pg.wait_for_timeout(800);pg.keyboard.press("Space");pg.wait_for_timeout(200)
        st=pg.evaluate("()=>({mode:KIT.mode,score:KIT.k.score,panel:document.getElementById('over').hidden})")
        check(gid,"Space on the score screen starts a fresh run right away",st["mode"]=="run" and st["score"]==0 and st["panel"],st)
        pg.wait_for_timeout(1200)
        check(gid,"runs in real time with no page errors",not errs,errs[:3]);pg.close()
        ph=b.new_context(viewport={"width":390,"height":780},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();perr=[]
        ph.on("pageerror",lambda e:perr.append(str(e)))
        ph.goto("http://127.0.0.1:%d/play/?g=%s"%(port,gid));ph.wait_for_timeout(800);ph.tap("#play");ph.wait_for_timeout(200)
        for i in range(12): ph.touchscreen.tap(60+i*23,300+(i%4)*90);ph.wait_for_timeout(60)
        ph.evaluate("()=>{if(KIT.mode==='over')KIT.start();KIT.manual(true);KIT.run(200,true);KIT.render()}");ph.screenshot(path=OUT+"/"+gid+"-phone.png")
        check(gid,"plays on a phone screen with touch",ph.evaluate("()=>KIT.k.touch&&isFinite(KIT.k.score)") and not perr,perr[:2]);ph.close()
        if THUMB:
            tp=b.new_page(viewport={"width":640,"height":452},device_scale_factor=2);tp.goto("http://127.0.0.1:%d/play/?g=%s"%(port,gid));tp.wait_for_timeout(700)
            dims=tp.evaluate("()=>[KIT.k.w,KIT.k.h]")
            if dims[1]>dims[0]: tp.set_viewport_size({"width":640,"height":int(640*dims[1]/dims[0])+60});tp.wait_for_timeout(200)
            tp.evaluate("()=>{KIT.start();KIT.manual(true);KIT.run(540,true);if(KIT.mode==='over'){KIT.start();KIT.run(200,true);}document.getElementById('bar').style.display='none';document.getElementById('over').hidden=true;KIT.render()}")
            tp.screenshot(path=OUT+"/"+gid+"-t.png");im=Image.open(OUT+"/"+gid+"-t.png").convert("RGB")
            vw,vh=tp.viewport_size["width"],tp.viewport_size["height"];k2=im.size[0]/vw;s2=min((vw-16)/dims[0],(vh-60)/dims[1]);fx=(vw-dims[0]*s2)/2;fy=52+(vh-60-dims[1]*s2)/2
            f=im.crop((int(fx*k2)+2,int(fy*k2)+2,int((fx+dims[0]*s2)*k2)-2,int((fy+dims[1]*s2)*k2)-2));fw,fh=f.size
            if fw>=fh: out=f.resize((640,int(640*fh/fw)),Image.LANCZOS);out=out.crop((0,(out.size[1]-400)//2,640,(out.size[1]-400)//2+400)) if out.size[1]>=400 else out.resize((640,400),Image.LANCZOS)
            else:
                bg=f.resize((640,int(640*fh/fw)),Image.BILINEAR);y0=(bg.size[1]-400)//2;bg=bg.crop((0,y0,640,y0+400)).filter(ImageFilter.GaussianBlur(14));bg=ImageEnhance.Brightness(bg).enhance(0.45)
                fg=f.resize((int(388*fw/fh),388),Image.LANCZOS);m=Image.new("L",fg.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,fg.size[0]-1,fg.size[1]-1),12,fill=255);bg.paste(fg,((640-fg.size[0])//2,6),m);out=bg
            out.save(ROOT+"/thumbs/"+gid+".jpg",quality=84,optimize=True,progressive=True);out.save(ROOT+"/thumbs/"+gid+".webp",quality=80,method=6);tp.close()
    b.close()
print("RESULT","OK" if allok else "FAILED")
