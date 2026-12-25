"""Remakes the Vilasi Studio home page tile picture. Run from the repository root."""
import os
__file__=os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__),'play.py')).read().split("# a simple player")[0])
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    pg,errs=page(b,viewport={"width":640,"height":400},device_scale_factor=2);pg.goto(URL);pg.wait_for_timeout(1500)
    pg.evaluate("()=>{document.getElementById('phelp').hidden=true;VS.load(VS.example());VS.sel=3;for(const id of ['top','dock','toast'])document.getElementById(id).style.display='none';Object.assign(VS.ec,{tx:0,ty:3,tz:-20,yaw:0.8,pitch:0.42,dist:30});}")
    pg.wait_for_timeout(500);pg.screenshot(path=OUT+"/thumb.png")
    im=Image.open(OUT+"/thumb.png").convert("RGB").resize((640,400),Image.LANCZOS)
    im.save(ROOT+"/thumbs/vilasi-studio.jpg",quality=84,optimize=True,progressive=True);im.save(ROOT+"/thumbs/vilasi-studio.webp",quality=80,method=6);b.close()
print("saved")
