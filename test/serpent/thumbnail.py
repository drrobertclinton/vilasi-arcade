"""Remakes the Serpent.io home page tile picture. Run from the repository root: python3 test/serpent/thumbnail.py"""
import os, http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','serpent','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":640,"height":400},device_scale_factor=2)
    pg.goto("http://127.0.0.1:%d/serpent/"%port);pg.wait_for_timeout(900)
    pg.evaluate("""()=>{SG.manual(true);SG.start();const S=SG.snakes,me=SG.player;S.splice(0,S.length,me);
      const shape=(s,x,y,ang,m,skin,curl)=>{s.x=x;s.y=y;s.ang=ang;s.tgt=ang;s.m=m;s.r=SG.radOf(m);s.skin=skin;s.inv=0;s.think=99;s.name='';const n=Math.ceil((80+m*3.1)/5);s.X.length=n;s.Y.length=n;let a=ang+Math.PI,px=x,py=y;for(let i=n-1;i>=0;i--){a+=curl*Math.sin(i*0.045+skin);px+=Math.cos(a)*5;py+=Math.sin(a)*5;s.X[i]=px;s.Y[i]=py;}};
      const mk=(x,y,ang,m,skin,curl)=>{const s=SG.make({x:x,y:y,ang:ang,m:m,skin:skin,name:'',bot:true});shape(s,x,y,ang,m,skin,curl);S.push(s);};
      shape(me,0,0,-0.5,150,0,0.05);SG.input.ang=-0.5;mk(250,-140,2.6,90,1,0.06);mk(-260,110,0.4,60,3,-0.07);mk(170,180,-2.4,40,2,0.08);mk(-150,-180,1.2,30,6,-0.06);
      for(let i=0;i<70;i++)SG.addFood((Math.random()-.5)*900,(Math.random()-.5)*560,Math.random()<.3?3:1);
      for(const id of ['bar','score','board','map','toast','boost','edge'])document.getElementById(id).style.display='none';
      SG.run(1);SG.cam.x=me.x+10;SG.cam.y=me.y;SG.cam.z=0.74;SG.run(0);}""")
    pg.screenshot(path=OUT+"/thumb.png")
    im=Image.open(OUT+"/thumb.png").convert("RGB").resize((640,400),Image.LANCZOS)
    im.save(ROOT+"/thumbs/serpent-io.jpg",quality=84,optimize=True,progressive=True);im.save(ROOT+"/thumbs/serpent-io.webp",quality=80,method=6)
    b.close()
print("saved",os.path.getsize(ROOT+"/thumbs/serpent-io.jpg"),os.path.getsize(ROOT+"/thumbs/serpent-io.webp"))
