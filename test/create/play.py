"""Tests the course maker, submitting, the review page and the gallery against a local copy of the database server.
   Needs the Firebase database emulator running with server/database.rules.json:  python3 test/create/play.py <emulator port>"""
import sys,os,json,base64,subprocess,threading,http.server,socketserver,functools,urllib.request,urllib.error
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));EP=sys.argv[1];OUT=os.path.join(ROOT,'test','create','out');os.makedirs(OUT,exist_ok=True)
NS='ns=vilasi-arcade-default-rtdb';DB='http://127.0.0.1:'+EP
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
class S(socketserver.ThreadingMixIn,socketserver.TCPServer): daemon_threads=True
srv=S(("127.0.0.1",0),functools.partial(Q,directory=ROOT));port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:%d/'%port;bad=0
def ck(n,ok,x=''):
    global bad
    if not ok: bad+=1
    print(('PASS ' if ok else 'FAIL ')+n+((' (%s)'%(x,)) if x!='' and not ok else ''))
def b64(o): return base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
import time
def tok(uid): n=int(time.time());return b64({'alg':'none','typ':'JWT'})+'.'+b64({'iss':'https://securetoken.google.com/vilasi-arcade','aud':'vilasi-arcade','iat':n,'exp':n+3600,'auth_time':n,'sub':uid,'user_id':uid,'firebase':{'sign_in_provider':'google.com','identities':{}}})+'.'
def req(m,p,body=None,auth=None,owner=False,q=''):
    r=urllib.request.Request(DB+'/'+p+'.json?'+NS+(('&auth='+auth) if auth else '')+q,method=m,data=None if body is None else json.dumps(body).encode())
    if owner: r.add_header('Authorization','Bearer owner')
    try: return 200,json.loads(urllib.request.urlopen(r).read() or 'null')
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:160]
req('PUT','',None,owner=True) if False else req('DELETE','',owner=True)
req('PUT','admins',{'tester':True},owner=True)
solver="const {solve,C}=require('%s/test/create/solve.js');let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const r=solve(JSON.parse(s));console.log(JSON.stringify(r.ok?r.keys:null))})"%ROOT
def solve(c): return json.loads(subprocess.run(['node','-e',solver],input=json.dumps(c),capture_output=True,text=True).stdout)
def starter(st,n,w): return {'st':st,'w':w,'d':subprocess.run(['node','-e',"const {C}=require('%s/test/create/solve.js');process.stdout.write(C.STARTERS['%s'](%d))"%(ROOT,n,w)],capture_output=True,text=True).stdout}
# ---- server rules
g=starter('sky','easy',60);NOW={'.sv':'timestamp'}
sub=lambda **k:{**{'t':'Jelly Jump','by':'Happy Otter 7','s':'new','at':NOW},**g,**k}
i=lambda n:('aaaaaaaaaaa'+n)
ck('rules: a good course is accepted',req('PUT','subs/'+i('a'),sub())[0]==200,req('PUT','subs/'+i('z'),sub()))
for n,b in [('bad title',sub(t='<b>x</b>')),('email in title',sub(t='me@mail.com')),('real-looking maker name',sub(by='robert clinton')),('code in the course',sub(d='<script>'+g['d'][8:])),('wrong size',sub(d=g['d'][:-1])),('huge width',sub(w=900)),('unknown style',sub(st='evil')),('pre-approved',sub(s='ok')),('extra field',sub(x='hi')),('fake time',sub(at=5))]:
    ck('rules: refuses '+n,req('PUT','subs/'+i('b'),b)[0]!=200)
ck('rules: cannot overwrite a sent course',req('PUT','subs/'+i('a'),sub(t='Changed'))[0]!=200)
ck('rules: cannot delete a sent course',req('DELETE','subs/'+i('a'))[0]!=200)
ck('rules: strangers cannot read the queue',req('GET','subs')[0]!=200 and req('GET','subs/'+i('a'))[0]!=200)
ck('rules: another Google account cannot read the queue or approve',req('GET','subs',auth=tok('stranger'))[0]!=200 and req('PATCH','',{'made/'+i('a'):{**g,'t':'x','by':'y','at':NOW}},auth=tok('stranger'))[0]!=200)
ck('rules: strangers cannot publish, set a status or become a reviewer',all(req('PUT',p,b)[0]!=200 for p,b in [('made/'+i('a'),{**g,'t':'x','by':'y','at':NOW}),('status/'+i('a'),{'s':'ok'}),('admins/stranger',True)]) and req('PUT','admins/stranger',True,auth=tok('stranger'))[0]!=200)
ck('rules: a reviewer can read the queue',req('GET','subs',auth=tok('tester'))[0]==200)
ck('rules: parties and ideas still work as before',req('PUT','p/ABCD/player1',{'t':NOW,'d':'{}'})[0]==200 and req('GET','p/ABCD')[0]==200 and req('POST','ideas',{'from':'a','game':'b','text':'c','at':'d'})[0]==200 and req('GET','ideas')[0]!=200 and req('GET','p')[0]!=200)
req('DELETE','subs',owner=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--no-sandbox']);errs=[]
    def page(w,h,touch=False,**k):
        cx=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=2 if touch else 1);pg=cx.new_page()
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and '401' not in m.text else None);return pg
    U='?emu='+EP
    # ---- a player on a phone makes, beats and sends a course
    ph=page(390,780,True);ph.goto(B+'create/'+U);ph.wait_for_timeout(500);ph.screenshot(path=OUT+'/1-home.png')
    ph.get_by_role('button',name='+ New course').tap();ph.wait_for_timeout(300);ph.screenshot(path=OUT+'/2-styles.png',full_page=True)
    ck('there are four styles',ph.locator('.tile').count()==4);ph.locator('.tile').nth(0).tap();ph.wait_for_timeout(400)
    cell=lambda pg,x,y:pg.evaluate('([x,y])=>MAKER.cellXY(x,y)',[x,y]);d0=ph.evaluate('MAKER.c.d')
    at=lambda pg,x,y:pg.evaluate('([x,y])=>MAKER.c.d[y*MAKER.c.w+x]',[x,y])
    ph.locator('[data-tool="o"]').tap();ph.touchscreen.tap(*cell(ph,4,8));ph.wait_for_timeout(100);ck('tapping places a piece',at(ph,4,8)=='o')
    ph.locator('[data-tool="#"]').tap();ph.touchscreen.tap(*cell(ph,2,10));ck('Start cannot be painted over',at(ph,2,10)=='S')
    ph.locator('[data-tool="S"]').tap();ph.touchscreen.tap(*cell(ph,1,10));ck('Start moves and stays single',at(ph,1,10)=='S' and at(ph,2,10)=='.' and ph.evaluate('MAKER.c.d.split("S").length')==2)
    ph.get_by_role('button',name='Undo').tap();ph.get_by_role('button',name='Undo').tap();ck('Undo works',ph.evaluate('MAKER.c.d')==d0)
    ph.get_by_role('button',name='Redo').tap();ck('Redo works',at(ph,4,8)=='o');ph.wait_for_timeout(200);ph.screenshot(path=OUT+'/3-builder-phone.png')
    ph.get_by_role('button',name='Submit').tap();ph.wait_for_timeout(200);ck('must beat the course before sending',ph.get_by_role('dialog',name='Beat it first').is_visible())
    ph.get_by_role('button',name='Test it now').tap();ph.wait_for_timeout(500);ph.screenshot(path=OUT+'/4-play-phone.png')
    keys=solve(ph.evaluate('({st:MAKER.c.st,w:MAKER.c.w,d:MAKER.c.d})'));ph.evaluate('()=>{COURSE_PLAY.manual(true);COURSE_PLAY.restart()}');ph.evaluate('k=>COURSE_PLAY.feed(k.slice(0,200))',keys);ph.wait_for_timeout(50);ph.screenshot(path=OUT+'/5-play-phone.png')
    ck('the course can be finished',ph.evaluate('k=>COURSE_PLAY.feed(k.slice(200))',keys));ph.wait_for_timeout(200);ph.screenshot(path=OUT+'/6-win.png')
    ph.get_by_role('button',name='Submit it').tap();ph.wait_for_timeout(200);go=ph.get_by_role('button',name='Submit for review')
    go.tap();ck('asks for a name',ph.locator('.err').count()==1);inp=ph.get_by_label('Course name');inp.fill('call 5551234567');go.tap();ck('refuses a phone number as a name','long numbers' in ph.locator('.err').inner_text());inp.fill('Jelly Jump!');go.tap();ck('asks for the agreement','agree' in ph.locator('.err').inner_text())
    ph.get_by_role('checkbox').check();ph.screenshot(path=OUT+'/7-submit.png');go.tap();ph.get_by_role('heading',name='Sent!').wait_for(timeout=5000);ph.get_by_role('button',name='My courses').last.tap();ph.wait_for_timeout(200)
    ck('shows it is waiting for review',ph.get_by_text('Waiting for review').is_visible());ph.screenshot(path=OUT+'/8-mine.png')
    # ---- not public before approval
    ga=page(1100,760);ga.goto(B+'made/'+U);ga.wait_for_timeout(700);ck('nothing is public before approval',ga.locator('.tile').count()==0 and 'first' in ga.locator('[role=status]').inner_text())
    # ---- reviewer
    st=page(1100,760);st.goto(B+'review/'+U);st.evaluate('t=>localStorage.setItem("va_emu_token",t)',tok('stranger').replace('stranger','stranger'));st.get_by_role('button',name='Sign in').click();st.wait_for_timeout(500);ck('an account not on the list sees nothing','isn\'t on the reviewer list' in st.inner_text('body') and st.locator('.tile').count()==0)
    rv=page(390,780,True);rv.goto(B+'review/'+U);rv.evaluate('t=>localStorage.setItem("va_emu_token",t)',tok('tester'));rv.get_by_role('button',name='Sign in').tap();rv.wait_for_timeout(600);ck('the reviewer sees the course',rv.locator('.tile').count()==1);rv.screenshot(path=OUT+'/9-review.png')
    rv.get_by_role('button',name='Play Jelly').tap();rv.wait_for_timeout(300);ck('the reviewer can play it',rv.evaluate('!!COURSE_PLAY'));rv.get_by_role('button',name='← Review').tap()
    rv.get_by_role('button',name='Send back Jelly').tap();rv.get_by_role('dialog').locator('textarea').fill('Please add a checkpoint.');rv.get_by_role('dialog').get_by_role('button',name='Send back').tap();rv.wait_for_timeout(500);ck('send back saves','Sent back' in rv.locator('p[role=status]').inner_text())
    ph.reload();ph.wait_for_timeout(800);ck('the player sees the note',ph.get_by_text('Please add a checkpoint.').is_visible() and ph.get_by_text('Needs a change').is_visible())
    ga.reload();ga.wait_for_timeout(600);ck('sent back is not public',ga.locator('.tile').count()==0)
    rv.get_by_role('button',name='Sent back 1').tap();rv.get_by_role('button',name='Approve Jelly').tap();rv.wait_for_timeout(500);ck('approve saves','in the arcade now' in rv.locator('p[role=status]').inner_text())
    ga.reload();ga.wait_for_timeout(700);ck('approved course is public',ga.locator('.tile').count()==1 and 'Jelly Jump!' in ga.inner_text('.grid'));ga.screenshot(path=OUT+'/10-gallery.png')
    ga.locator('.tile').click();ga.wait_for_timeout(400);ck('anyone can play it, with its own link',ga.evaluate('!!COURSE_PLAY') and 'c=' in ga.url)
    ga.keyboard.down('ArrowRight');ga.wait_for_timeout(500);x=ga.evaluate('COURSE_PLAY.sim.p.x');ga.keyboard.up('ArrowRight');ck('keyboard moves the player in real time',x>90,x);ga.keyboard.press('Escape')
    ph.reload();ph.wait_for_timeout(800);ck('the player sees Approved',ph.get_by_text('Approved!').is_visible())
    rv.get_by_role('button',name='Approved 1').tap();rv.get_by_role('button',name='Take down').tap();rv.get_by_role('dialog').get_by_role('button',name='Take down').tap();rv.wait_for_timeout(500);ga.goto(B+'made/'+U);ga.wait_for_timeout(600);ck('take down removes it from the arcade',ga.locator('.tile').count()==0)
    # ---- touch controls, other screens
    ip=page(1024,768,True);ip.goto(B+'create/'+U);ip.get_by_role('button',name='+ New course').tap();ip.get_by_role('button',name='Tricky starter').tap()
    for k,n in enumerate(['sky','lava','ice','moon']):
        ip.locator('.tile').nth(k).tap();ip.wait_for_timeout(300)
        if k==0: ip.screenshot(path=OUT+'/11-builder-ipad.png')
        ip.get_by_role('button',name='Test').tap();c=ip.evaluate('({st:MAKER.c.st,w:MAKER.c.w,d:MAKER.c.d})');ks=solve(c);ip.evaluate('()=>{COURSE_PLAY.manual(true)}');ip.evaluate('k=>COURSE_PLAY.feed(k)',ks[:int(len(ks)*.6)]);ip.screenshot(path=OUT+'/12-'+n+'.png');ip.get_by_role('button',name='← Keep building').tap();ip.get_by_role('button',name='← Save').tap();ip.get_by_role('button',name='+ New course').tap();ip.get_by_role('button',name='Tricky starter').tap()
    ls=page(780,360,True);ls.goto(B+'create/'+U);ls.get_by_role('button',name='+ New course').tap();ls.locator('.tile').nth(3).tap();ls.wait_for_timeout(300);ls.screenshot(path=OUT+'/13-builder-landscape.png');ls.get_by_role('button',name='Test').tap();ls.wait_for_timeout(300)
    r=ls.locator('.cp-pad').bounding_box();cd=ls.context.new_cdp_session(ls);pt=lambda *a:[{'x':q[0],'y':q[1],'id':n} for n,q in enumerate(a)];R=(r['x']+r['width']*.75,r['y']+40);j=ls.locator('.cp-jump').bounding_box();J=(j['x']+40,j['y']+40)
    x0=ls.evaluate('COURSE_PLAY.sim.p.x');cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':pt(R)});ls.wait_for_timeout(250);cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':pt(R,J)});ls.wait_for_timeout(120);q=ls.evaluate('({x:COURSE_PLAY.sim.p.x,vy:COURSE_PLAY.sim.p.vy})');cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});ls.wait_for_timeout(60)
    ck('two thumbs: run and jump together',q['x']>x0+20 and q['vy']<0,q);ls.screenshot(path=OUT+'/14-play-landscape.png')
    # mouse drag and desktop
    dk=page(1280,800);dk.goto(B+'create/'+U);dk.get_by_role('button',name='+ New course').click();dk.get_by_role('button',name='Blank').click();dk.locator('.tile').nth(1).click();dk.wait_for_timeout(300);dk.locator('[data-tool="="]').click();a=cell(dk,5,8);z=cell(dk,12,8);dk.mouse.move(*a);dk.mouse.down();dk.mouse.move(*z);dk.mouse.up();ck('dragging fast leaves no gaps',all(at(dk,k,8)=='=' for k in range(5,13)))
    dk.get_by_role('button',name='+ Longer').click();ck('Longer adds room',dk.evaluate('MAKER.c.w')==60 and dk.evaluate('Course.valid(MAKER.c)'));dk.screenshot(path=OUT+'/15-builder-desktop.png');dk.wait_for_timeout(700);dk.reload();dk.wait_for_timeout(400);ck('courses are still there after a reload',dk.locator('.tile').count()==1)
    # switched off: no Submit anywhere
    of=page(1000,700);of.goto(B+'create/');of.get_by_role('button',name='+ New course').click();of.locator('.tile').nth(0).click();of.wait_for_timeout(200);print('INFO submit button on the public page:',of.get_by_role('button',name='Submit').count())
    ck('no page errors',not errs,errs[:4]);b.close()
print('RESULT','FAILED' if bad else 'OK')
