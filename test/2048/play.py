"""2048 play checks. Run from the repository root: python3 test/2048/play.py"""
import os, http.server, socketserver, threading, functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'test','2048','out');os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL="http://127.0.0.1:%d/2048/"%port
res=[]
def check(name,ok,extra=""):
    res.append(bool(ok));print(("PASS " if ok else "FAIL ")+name+((" ("+str(extra)+")") if extra!="" else ""))
def ref(line):  # reference slide-left for one row
    xs=[v for v in line if v];out=[];i=0
    while i<len(xs):
        if i+1<len(xs) and xs[i]==xs[i+1]: out.append(xs[i]*2);i+=2
        else: out.append(xs[i]);i+=1
    return out+[0]*(4-len(out))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1000,"height":760});errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(URL);pg.wait_for_timeout(900)
    g=pg.evaluate("()=>G2048.grid()");flat=[v for r in g for v in r]
    check("a new game starts with two tiles, each a 2 or a 4",sum(1 for v in flat if v)==2 and all(v in(0,2,4) for v in flat),g)
    rows=[[2,2,2,2],[2,0,2,4],[4,4,8,8],[2,2,2,0],[0,0,0,2],[2,4,2,4],[8,0,0,8],[4,2,2,0],[2,2,4,4],[0,4,4,4]]
    ok=True;bad=None
    for r in rows:
        for d in range(4):
            if d==0: grid=[r,[0]*4,[0]*4,[0]*4]
            elif d==2: grid=[r[::-1],[0]*4,[0]*4,[0]*4]
            elif d==1: grid=[[r[i],0,0,0] for i in range(4)]
            else: grid=[[r[3-i],0,0,0] for i in range(4)]
            out=pg.evaluate("([g,d])=>{G2048.set(g,0);G2048.move(d);G2048.flush();return [G2048.grid(),G2048.score]}",[grid,d])
            og=out[0]
            if d==0: got=og[0]
            elif d==2: got=og[0][::-1]
            elif d==1: got=[og[i][0] for i in range(4)]
            else: got=[og[3-i][0] for i in range(4)]
            want=ref(r)
            if want==r:  # nothing moves: no new tile, nothing changes
                if og!=grid: ok=False;bad=(r,d,og)
            else:
                # the line matches except for one new tile that may have landed in an empty spot of it
                diff=[i for i in range(4) if got[i]!=want[i]]
                if any(want[i]!=0 or got[i] not in(2,4) for i in diff) or len(diff)>1: ok=False;bad=(r,d,got,want)
    check("tiles slide and join the right way in all four directions (40 cases)",ok,bad if bad else "")
    out=pg.evaluate("()=>{G2048.set([[2,2,4,4],[0,0,0,0],[0,0,0,0],[0,0,0,0]],0);G2048.move(0);return G2048.score}")
    check("joining 2+2 and 4+4 scores 12",out==12,out)
    out=pg.evaluate("()=>{G2048.set([[2,2,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],100);G2048.move(0);G2048.flush();const s1=G2048.score;G2048.undo();return [s1,G2048.score,G2048.grid()[0],document.getElementById('undo').disabled]}")
    check("Undo takes back one move and its points",out[0]==104 and out[1]==100 and out[2]==[2,2,0,0] and out[3],out)
    pg.evaluate("()=>{G2048.set([[1024,1024,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],0);G2048.move(0)}");pg.wait_for_timeout(500)
    st=pg.evaluate("()=>[G2048.won,!document.getElementById('msg').hidden,document.getElementById('mt').textContent]")
    check("making the 2048 tile shows the win message",st[0] and st[1] and "2048" in st[2],st)
    pg.screenshot(path=OUT+"/win.png");pg.click("#mb");pg.wait_for_timeout(100)
    mv=pg.evaluate("()=>{const a=G2048.move(3);return [a,document.getElementById('msg').hidden]}")
    check("Keep going lets you play on past 2048",mv[0] and mv[1],mv)
    pg.evaluate("()=>{G2048.set([[2,4,2,4],[4,2,4,2],[2,4,2,4],[4,2,4,0]],0);G2048.move(2)}");pg.wait_for_timeout(500)
    st=pg.evaluate("()=>[G2048.over,!document.getElementById('msg').hidden,document.getElementById('mt').textContent,G2048.grid().flat().filter(v=>!v).length]")
    # after sliding right the last row becomes [0,4,2,4] plus a new tile somewhere; the game is over only if no move is left
    check("when the board fills with no joins left, the game says so; otherwise it keeps going",(st[0]==st[1]),st)
    pg.evaluate("()=>{G2048.set([[2,4,2,4],[4,2,4,2],[2,4,2,4],[4,2,4,2]],0)}")
    mv=pg.evaluate("()=>[0,1,2,3].map(d=>G2048.move(d))")
    check("a full board with no joins cannot move in any direction",mv==[False]*4,mv)
    # play a whole random game with the keyboard
    pg.evaluate("()=>G2048.newGame()")
    keys=["ArrowLeft","ArrowDown","ArrowRight","ArrowDown","ArrowLeft","ArrowUp"];n=0
    while not pg.evaluate("()=>G2048.over") and n<1500:
        pg.keyboard.press(keys[n%4] if n%17 else keys[4+(n//17)%2]);n+=1
        if pg.evaluate("()=>!document.getElementById('msg').hidden&&!G2048.over"): pg.click("#mb")
    pg.wait_for_timeout(500)
    st=pg.evaluate("()=>({over:G2048.over,score:G2048.score,max:Math.max(...G2048.grid().flat()),tiles:document.querySelectorAll('.tile').length,cells:G2048.grid().flat().filter(v=>v).length,best:+document.getElementById('best').textContent})")
    check("a whole game played with the arrow keys ends cleanly, with the picture matching the board",st["over"] and st["tiles"]==st["cells"]==16 and st["score"]>100 and st["best"]>=st["score"],st)
    pg.screenshot(path=OUT+"/over.png")
    pg.reload();pg.wait_for_timeout(600)
    st2=pg.evaluate("()=>({best:+document.getElementById('best').textContent,cells:G2048.grid().flat().filter(v=>v).length,over:G2048.over})")
    check("the board and best score are still there after reloading",st2["best"]==st["best"] and st2["cells"]==16 and st2["over"],st2)
    pg.click("#mb");pg.wait_for_timeout(200)
    check("Try again starts a fresh game",pg.evaluate("()=>G2048.grid().flat().filter(v=>v).length")==2)
    check("no page errors",not errs,errs[:3])
    for vp,name in(((390,780),"phone-tall"),((844,390),"phone-wide")):
        ph=b.new_context(viewport={"width":vp[0],"height":vp[1]},has_touch=True,is_mobile=True,device_scale_factor=2).new_page()
        ph.goto(URL);ph.wait_for_timeout(700)
        ph.evaluate("()=>G2048.set([[2,4,8,16],[32,64,128,256],[512,1024,2048,4096],[0,0,2,2]],0)")
        fit=ph.evaluate("()=>{const r=document.getElementById('board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth}")
        cdp=ph.context.new_cdp_session(ph);bx=ph.evaluate("()=>{const r=document.getElementById('board').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
        cdp.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":bx[0],"y":bx[1],"id":1}]})
        cdp.send("Input.dispatchTouchEvent",{"type":"touchMove","touchPoints":[{"x":bx[0]-80,"y":bx[1]+6,"id":1}]})
        cdp.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]});ph.wait_for_timeout(300)
        row=ph.evaluate("()=>G2048.grid()[3]")
        check(name+": the whole board fits on screen and a swipe left slides the tiles",fit and row[0]==4,[fit,row])
        ph.screenshot(path=OUT+"/"+name+".png")
    b.close()
print("RESULT","OK" if all(res) else "FAILED")
