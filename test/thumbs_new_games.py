"""Remakes the home page tile pictures for Backflip Bobby and 2048. Run from the repository root."""
import os, http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'test','blocks','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
def save(png,name):
    im=Image.open(png).convert("RGB").resize((640,400),Image.LANCZOS)
    im.save(ROOT+"/thumbs/"+name+".jpg",quality=84,optimize=True,progressive=True);im.save(ROOT+"/thumbs/"+name+".webp",quality=80,method=6)
    print(name,os.path.getsize(ROOT+"/thumbs/"+name+".jpg"),os.path.getsize(ROOT+"/thumbs/"+name+".webp"))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":640,"height":400},device_scale_factor=4)
    pg.goto("http://127.0.0.1:%d/backflip-bobby/"%port);pg.wait_for_timeout(800)
    pg.evaluate("()=>{BB.load(0);BB.manual(true);for(const id of ['bar','goal','hint','flips'])document.getElementById(id).style.display='none';BB.press();BB.setPower(0.5);BB.run(1);BB.setPower(0.5);BB.release();BB.press();BB.run(52);for(let i=0;i<60;i++)BB.run(0);}")
    c=pg.evaluate("()=>[(BB.body.x-BB.cam.x)*BB.cam.s+320,(BB.body.y-BB.cam.y)*BB.cam.s+200]")
    pg.screenshot(path=OUT+"/bb0.png");im=Image.open(OUT+"/bb0.png");k=im.size[0]/640;x0=max(0,c[0]-150);y0=max(0,c[1]-60)
    im.crop((int(x0*k),int(y0*k),int((x0+256)*k),int((y0+160)*k))).save(OUT+"/bb.png");save(OUT+"/bb.png","backflip-bobby")
    pg.goto("http://127.0.0.1:%d/2048/"%port);pg.wait_for_timeout(800)
    pg.evaluate("()=>{G2048.set([[2,4,8,16],[4,32,64,128],[2,256,512,1024],[0,2,4,2048]],0);G2048.flush();document.body.style.cssText='display:flex;align-items:center;justify-content:center;padding:0;height:100vh';for(const e of document.querySelectorAll('.top,.row2,.tip'))e.style.display='none';document.getElementById('board').style.setProperty('--s','372px');}")
    pg.wait_for_timeout(300);pg.screenshot(path=OUT+"/2048.png");save(OUT+"/2048.png","2048")
    b.close()
