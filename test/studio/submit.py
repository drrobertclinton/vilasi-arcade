"""Checks sending a Vilasi Studio game in, approving it on the review page, and seeing it in the players' gallery.
   Needs the Firebase database emulator running with server/database.rules.json:  python3 test/studio/submit.py <emulator port>"""
import sys,os,json,base64,time,threading,http.server,socketserver,functools,urllib.request,urllib.error
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));EP=sys.argv[1];OUT=os.path.join(ROOT,'test','studio','out');os.makedirs(OUT,exist_ok=True)
THREE=open(ROOT+'/test/node_modules/three/build/three.min.js').read()
NS='ns=vilasi-arcade-default-rtdb';DB='http://127.0.0.1:'+EP
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
class S(socketserver.ThreadingMixIn,socketserver.TCPServer): daemon_threads=True
srv=S(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:%d/'%port;res=[]
def check(n,ok,x=''):
    res.append(bool(ok));print(('PASS ' if ok else 'FAIL ')+n+((' (%s)'%(x,)) if x!='' else ''))
def b64(o): return base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
def tok(uid): n=int(time.time());return b64({'alg':'none','typ':'JWT'})+'.'+b64({'iss':'https://securetoken.google.com/vilasi-arcade','aud':'vilasi-arcade','iat':n,'exp':n+3600,'auth_time':n,'sub':uid,'user_id':uid,'firebase':{'sign_in_provider':'google.com','identities':{}}})+'.'
def req(m,p,body=None,auth=None,owner=False,q=''):
    r=urllib.request.Request(DB+'/'+p+'.json?'+NS+(('&auth='+auth) if auth else '')+q,method=m,data=None if body is None else json.dumps(body).encode())
    if owner: r.add_header('Authorization','Bearer owner')
    try: return 200,json.loads(urllib.request.urlopen(r).read() or 'null')
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:120]
req('DELETE','',owner=True);req('PUT','admins',{'tester':True},owner=True)
NOW={'.sv':'timestamp'};G='j'+b64([1,'Tower Run',0,0,[0,0,0,0,4,1,4,0],[8,0,1,0,3,1,3,0],[6,0,1,-8,3,1,3,0]])
good={'t':'Tower Run','by':'Brave Otter 27','g':G,'s':'new','at':NOW};AD=tok('tester');KID=tok('someone')
# ---- server rules
check("anyone can send a new studio game in",req('PUT','subs3/aaaaaaaaaaaa',good)[0]==200)
check("nobody but a reviewer can read what was sent in",req('GET','subs3')[0]==401 and req('GET','subs3/aaaaaaaaaaaa')[0]==401 and req('GET','subs3',auth=KID)[0]==401)
check("a sent game cannot be changed or replaced by the public",req('PUT','subs3/aaaaaaaaaaaa',dict(good,t='Hacked Name'))[0]==401 and req('PUT','subs3/aaaaaaaaaaaa/s','ok')[0]==401 and req('DELETE','subs3/aaaaaaaaaaaa')[0]==401)
bads={'marked approved by the sender':dict(good,s='ok'),'a rude or odd title':dict(good,t='<b>x</b>'),'a typed-in real name as maker':dict(good,by='Knox Clinton'),'game data with other characters':dict(good,g='j<script>'),
  'game data that is too long':dict(good,g='j'+'A'*12001),'an extra field':dict(good,x=1),'a made-up time':dict(good,at=5),'no game data':{k:v for k,v in good.items() if k!='g'}}
r={k:req('PUT','subs3/bbbbbbbbbbb'+str(i),v)[0] for i,(k,v) in enumerate(bads.items())}
check("the server refuses: "+", ".join(bads.keys()),all(v==401 for v in r.values()),r)
check("a badly formed id is refused",req('PUT','subs3/short',good)[0]==401)
check("the public cannot put a game straight into the gallery or set a status",req('PUT','made3/aaaaaaaaaaaa',{'t':'x','by':'y','g':G,'at':1})[0]==401 and req('PUT','status/aaaaaaaaaaaa',{'s':'ok'})[0]==401 and req('PUT','made3/aaaaaaaaaaaa',{'t':'x','by':'y','g':G,'at':1},auth=KID)[0]==401)
check("a reviewer can read the list",req('GET','subs3',auth=AD)[0]==200)
req('DELETE','subs3',owner=True)
BOT=open(os.path.join(ROOT,'test','studio','play.py')).read().split('BOT="""')[1].split('"""')[0]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox","--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=b.new_context(viewport={"width":1100,"height":720});ctx.route("**/three.min.js",lambda r:r.fulfill(body=THREE,content_type="application/javascript"))
    pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    # switched off (the live site until the server is set up)
    pg.goto(B+"studio/");pg.wait_for_timeout(1300);pg.click("#phelp [data-close]");pg.click("#bshare");pg.wait_for_timeout(300)
    st=pg.evaluate("()=>({msg:document.getElementById('shmsg').textContent,go:getComputedStyle(document.getElementById('shgo')).display,link:document.getElementById('link').value})")
    check("while sending is switched off, Share says so and still offers the link",'not switched on' in st['msg'] and st['go']=='none' and '?play#' in st['link'],st['msg'])
    # switched on, against the test server
    pg.goto(B+"studio/?emu="+EP);pg.wait_for_timeout(1300)
    same=pg.evaluate("()=>new Promise(ok=>{const s=document.createElement('script');s.src='pack.js';s.onload=()=>VS.encode(VS.example()).then(e=>StudioPack.decode(e).then(g=>StudioPack.encode(g).then(e2=>ok(e===e2&&JSON.stringify(g)===JSON.stringify(VS.example())&&StudioPack.OKG.test(e)))));document.head.appendChild(s)})")
    check("the shared packing file reads and writes games exactly like the studio",same)
    pg.click("#bshare");pg.wait_for_timeout(200);st=pg.evaluate("()=>[document.getElementById('shneed').textContent,document.getElementById('shgo').disabled,document.getElementById('shnick').textContent]")
    check("a game still called My Game can't be sent, and a safe made-up maker name is shown",'own name' in st[0] and st[1] and len(st[2].split(' '))==3,st)
    n0=st[2];pg.click("#shnew");n1=pg.evaluate("()=>document.getElementById('shnick').textContent");pg.click("#pshare [data-close]")
    pg.evaluate("()=>{const i=document.getElementById('name');i.value='Tower Run';i.dispatchEvent(new Event('change'))}");pg.click("#bshare");pg.wait_for_timeout(200)
    st=pg.evaluate("()=>[document.getElementById('shneed').textContent,document.getElementById('shgo').disabled]")
    check("New name rolls another maker name; a named game must be beaten by its maker before sending",'beat your own game' in st[0] and st[1],[n0,n1,st]);pg.click("#pshare [data-close]")
    pg.evaluate("()=>{VS.manual(true);VS.play()}");r=pg.evaluate(BOT,4000);pg.evaluate("()=>{document.getElementById('wback').click();VS.manual(false)}")
    pg.click("#bshare");pg.wait_for_timeout(200);dis=pg.evaluate("()=>document.getElementById('shgo').disabled")
    check("after beating it, Send it in is ready",r["mode"]=="won" and not dis,[r["mode"],dis]);pg.screenshot(path=OUT+"/share.png")
    pg.click("#shgo");pg.wait_for_timeout(1200);msg=pg.evaluate("()=>document.getElementById('shmsg').textContent")
    code,subs=req('GET','subs3',auth=AD);ids=list((subs or {}).keys())
    ok=code==200 and len(ids)==1 and subs[ids[0]]['s']=='new' and subs[ids[0]]['t']=='Tower Run' and subs[ids[0]]['by']==n1
    check("Send it in stores the game for review and tells the player it is waiting",ok and 'waiting' in msg,[msg,ids])
    pg.click("#pshare [data-close]");pg.click("#bshare");pg.wait_for_timeout(500)
    check("it can't be sent twice while it waits",pg.evaluate("()=>getComputedStyle(document.getElementById('shgo')).display")=='none')
    # review page
    rv=ctx.new_page();rv.add_init_script("localStorage.setItem('va_emu_token','%s')"%AD);rv.goto(B+"review/?emu="+EP);rv.wait_for_timeout(700)
    if rv.locator("text=Sign in with Google").count(): rv.click("text=Sign in with Google")
    rv.wait_for_timeout(1500);tiles=rv.evaluate("()=>[...document.querySelectorAll('.tile')].map(t=>t.innerText.replace(/\\n+/g,' | '))")
    check("the review page lists the studio game with its name and maker",len(tiles)==1 and 'Tower Run' in tiles[0] and n1 in tiles[0] and '3D game' in tiles[0],tiles);rv.screenshot(path=OUT+"/review.png")
    with ctx.expect_page() as np: rv.click(".tile button:text-is('Play')")
    gp=np.value;gp.wait_for_timeout(1800);st=gp.evaluate("()=>window.VS?{mode:VS.mode,only:VS.playOnly,name:VS.game.name,parts:VS.game.parts.length}:null")
    check("Play on the review page opens the game so the reviewer can try it",bool(st) and st['mode']=='play' and st['only'] and st['name']=='Tower Run' and st['parts']==5,st);gp.close()
    rv.click(".tile button:text-is('Approve')");rv.wait_for_timeout(1200)
    code,made=req('GET','made3');code2,stt=req('GET','status/'+ids[0])
    check("Approve puts it in the public gallery list and marks it approved",code==200 and made and ids[0] in made and made[ids[0]]['t']=='Tower Run' and stt=={'s':'ok'},[made and list(made.keys()),stt])
    # gallery
    ga=ctx.new_page();ga.goto(B+"made/?emu="+EP);ga.wait_for_timeout(1500)
    st=ga.evaluate("()=>{const a=document.querySelector('a.tile');return a?{txt:a.innerText.replace(/\\n+/g,' | '),href:a.getAttribute('href'),drawn:(()=>{const c=a.querySelector('canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let s=new Set();for(let i=0;i<d.length;i+=4000)s.add(d[i]+','+d[i+1]+','+d[i+2]);return s.size})()}:null}")
    check("the Made by Players page shows the approved game with a picture",bool(st) and 'Tower Run' in st['txt'] and n1 in st['txt'] and st['drawn']>=2,st);ga.screenshot(path=OUT+"/gallery.png")
    ga.click("a.tile");ga.wait_for_timeout(1800);st=ga.evaluate("()=>window.VS?{mode:VS.mode,only:VS.playOnly,name:VS.game.name}:null")
    check("clicking it plays the game",bool(st) and st['mode']=='play' and st['only'] and st['name']=='Tower Run',st)
    # the maker sees the result; a changed game can go in again; send back shows the note
    pg.reload();pg.wait_for_timeout(1300);pg.click("#bshare");pg.wait_for_timeout(900);msg=pg.evaluate("()=>document.getElementById('shmsg').textContent")
    st=pg.evaluate("()=>[document.getElementById('shgo').disabled,document.getElementById('shneed').textContent]")
    check("back in the studio the maker sees Approved, and the same version can't be sent again",'Approved' in msg and st[0] and 'same version' in st[1],[msg,st]);pg.click("#pshare [data-close]")
    xy=pg.evaluate("()=>VS.project(9.5,0,3.5)");pg.mouse.click(xy[0],xy[1]);pg.wait_for_timeout(150)
    pg.evaluate("()=>{VS.manual(true);VS.play()}");pg.evaluate(BOT,4000);pg.evaluate("()=>{document.getElementById('wback').click();VS.manual(false)}")
    pg.click("#bshare");pg.wait_for_timeout(300);pg.click("#shgo");pg.wait_for_timeout(1200)
    code,subs=req('GET','subs3',auth=AD);new=[k for k in subs if k!=ids[0]]
    check("after a change (and beating it again) a new version can be sent",len(new)==1 and subs[new[0]]['s']=='new',list(subs.keys()))
    rv.click("button:text-is('Refresh')");rv.wait_for_timeout(1200);rv.click(".tile button:text-is('Send back')");rv.wait_for_timeout(200);rv.fill("textarea","Add a checkpoint in the middle");rv.click(".panel .btn:text-is('Send back')");rv.wait_for_timeout(1200)
    pg.reload();pg.wait_for_timeout(1300);pg.click("#bshare");pg.wait_for_timeout(900);msg=pg.evaluate("()=>document.getElementById('shmsg').textContent")
    check("when a reviewer sends it back, the maker sees the note",'sent back' in msg and 'Add a checkpoint in the middle' in msg,msg)
    check("no page errors",not errs,errs[:3]);b.close()
print("RESULT","OK" if all(res) else "FAILED")
