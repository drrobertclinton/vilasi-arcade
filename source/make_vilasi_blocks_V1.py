import re,sys
s=open('source/Knox_Voxel_World_V1.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)

# ---------- head
rep('<title>Voxel World</title>','<title>Vilasi Blocks</title>')
s=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Vilasi Blocks: explore a block world, mine, craft, build and survive. Free to play on Vilasi Arcade.">\n<link rel="icon" href="../favicon.svg">',s,1)
CSS='''
/* ---- Vilasi Blocks look: square, chunky, pixel-style interface ---- */
html,body{font-family:"Courier New",ui-monospace,Menlo,monospace;font-weight:700;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
canvas{touch-action:none;image-rendering:pixelated}
#help{border-radius:0;border:3px solid #1b1b1b;background:rgba(0,0,0,.55);font-size:12px;max-width:min(430px,70vw)}
#name{text-shadow:2px 2px 0 #3f3f3f;font-size:15px}
#msg{text-shadow:3px 3px 0 #3f3f3f;font-size:26px;padding:0 12px}
#hb{gap:0;padding:3px;background:#8b8b8b;border:3px solid #1b1b1b;border-radius:0;box-shadow:inset 3px 3px 0 #c6c6c6,inset -3px -3px 0 #555}
.hs{border:3px solid #373737;border-radius:0;box-shadow:inset 2px 2px 0 #555,inset -2px -2px 0 #a9a9a9}
.hs.on{border-color:#fff;transform:none;outline:3px solid #1b1b1b;z-index:1}
.cnt{text-shadow:2px 2px 0 #3f3f3f;font-size:13px}
#hearts{letter-spacing:0;font-size:0;display:flex;gap:1px}
#hearts i,#food i{display:inline-block;width:18px;height:18px;background-size:cover;image-rendering:pixelated}
#food{font-size:12px;letter-spacing:0;line-height:1}
#sinv,#inv,#mmenu{z-index:30}
#spanel,#invp{background:#c6c6c6;color:#3f3f3f;border-radius:0;border:3px solid #1b1b1b;box-shadow:inset 3px 3px 0 #fff,inset -3px -3px 0 #555;touch-action:pan-y;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}
.sl,.it{border-radius:0;border:2px solid #373737;background-color:#8b8b8b;box-shadow:inset 2px 2px 0 #555,inset -2px -2px 0 #dcdcdc}
.sl:hover,.it:hover{border-color:#fff}
#mpanel{background:rgba(22,18,14,.92);border-radius:0;border:3px solid #1b1b1b;box-shadow:inset 3px 3px 0 #5a4a3a,inset -3px -3px 0 #0c0a08}
#mpanel h2{font-size:26px;text-shadow:3px 3px 0 #3f3f3f;letter-spacing:1px}
#mpanel button{border-radius:0;background:#7d7d7d;border:3px solid #1b1b1b;box-shadow:inset 3px 3px 0 #b4b4b4,inset -3px -3px 0 #555;color:#fff;font:700 16px "Courier New",ui-monospace,monospace;text-shadow:2px 2px 0 #3a3a3a}
#mpanel button:hover{background:#8d97c4}
#mpanel button.sm{font-size:13px;padding:9px;background:#6a6a6a}
/* ---- touch controls ---- */
#tc{display:none}
.touch #tc{display:block}
.touch #help{display:none}
#joy{position:fixed;left:calc(22px + env(safe-area-inset-left,0px));bottom:calc(86px + env(safe-area-inset-bottom,0px));width:120px;height:120px;border:3px solid rgba(255,255,255,.45);background:rgba(0,0,0,.25);border-radius:50%;pointer-events:none;z-index:4}
#joyk{position:absolute;left:35px;top:35px;width:50px;height:50px;border-radius:50%;background:rgba(255,255,255,.55)}
.tb{position:fixed;z-index:6;min-width:64px;height:54px;padding:0 10px;border:3px solid #1b1b1b;background:rgba(125,125,125,.82);box-shadow:inset 3px 3px 0 rgba(255,255,255,.35),inset -3px -3px 0 rgba(0,0,0,.35);color:#fff;font:700 14px "Courier New",ui-monospace,monospace;text-shadow:2px 2px 0 #3a3a3a;touch-action:none}
.tb.on{background:rgba(141,151,196,.95)}
#tJump{right:calc(18px + env(safe-area-inset-right,0px));bottom:calc(96px + env(safe-area-inset-bottom,0px));width:84px;height:70px}
#tDown{right:calc(18px + env(safe-area-inset-right,0px));bottom:calc(176px + env(safe-area-inset-bottom,0px));width:84px;display:none}
#tBow{right:calc(112px + env(safe-area-inset-right,0px));bottom:calc(96px + env(safe-area-inset-bottom,0px))}
#tInv{right:calc(12px + env(safe-area-inset-right,0px));top:calc(12px + env(safe-area-inset-top,0px))}
#tMenu{right:calc(86px + env(safe-area-inset-right,0px));top:calc(12px + env(safe-area-inset-top,0px))}
#tTip{position:fixed;left:0;right:0;top:calc(72px + env(safe-area-inset-top,0px));text-align:center;font-size:12px;text-shadow:2px 2px 0 #3f3f3f;pointer-events:none;z-index:4}
'''
rep('</style>',CSS+'</style>')
rep('<div id="help"><b>Click to play</b>','<div id="help"><b>Vilasi Blocks · click to play</b>')
rep('<div id="mmenu"><div id="mpanel"><h2>Game Menu</h2><p id="mcur"></p><button id="msurv">Play in Survival</button><button id="mcre">Play in Creative</button><button id="mres">Resume</button></div></div>',
    '<div id="mmenu"><div id="mpanel"><h2>Vilasi Blocks</h2><p id="mcur"></p><button id="mres">Back to Game</button><button id="msurv">Play in Survival</button><button id="mcre">Play in Creative</button><button id="msave" class="sm">Save now</button><button id="mnew" class="sm">Start a new world</button><button id="mback" class="sm">Back to Vilasi Arcade</button></div></div>\n'
    '<div id="tc"><div id="joy"><div id="joyk"></div></div><button class="tb" id="tJump">Jump</button><button class="tb" id="tDown">Down</button><button class="tb" id="tBow">Bow</button><button class="tb" id="tInv">Items</button><button class="tb" id="tMenu">Menu</button><div id="tTip">Left side: move · Drag: look · Tap: place or use · Hold: mine or attack</div></div>')

# ---------- saved world: load before the meshes are built
rep("const worlds={over:B,end:E,nether:N};","""const worlds={over:B,end:E,nether:N};
// ---- saved world: only the blocks that differ from the freshly made world are stored, per 16x16 column ----
const SAVE_KEY='vilasi_blocks_world_v2',PRIS={over:B.slice(),end:E.slice(),nether:N.slice()},dirtyCh=new Set();
let SAVED=null,noSave=false;try{SAVED=JSON.parse(localStorage.getItem(SAVE_KEY)||'null')}catch(_){SAVED=null}
if(!SAVED||typeof SAVED!=='object')SAVED=null;
const CHD=(SAVED&&SAVED.ch&&typeof SAVED.ch==='object')?SAVED.ch:{};
for(const k in CHD){const A=worlds[k.split(':')[0]],a=CHD[k];if(!A||!Array.isArray(a))continue;for(let i=0;i+1<a.length;i+=2)if(a[i]>=0&&a[i]<A.length)A[a[i]]=a[i+1]}""")
rep("function rebuildAround(x,z){\n const cx=Math.floor(x/CS),cz=Math.floor(z/CS);build(cx,cz);","function rebuildAround(x,z){\n const cx=Math.floor(x/CS),cz=Math.floor(z/CS);dirtyCh.add(dim+':'+cx+','+cz);build(cx,cz);")

# ---------- look: crisp pixels, soft corner shadows
rep("new THREE.WebGLRenderer({canvas,antialias:true});","new THREE.WebGLRenderer({canvas,antialias:false});")
rep("""   F.c.forEach((q,j)=>{p.push(x+q[0],y+q[1],z+q[2]);c.push(s,s,s);u.push(UV[j][0],UV[j][1])});
   ix.push(n,n+1,n+2,n,n+2,n+3);n+=4;}""",
"""   // soft shadow where blocks meet in a corner
   const lit=s===1||TRN[t],bx0=x+d[0],by0=y+d[1],bz0=z+d[2],ao=[0,0,0,0];
   F.c.forEach((q,j)=>{let sv=s;
    if(!lit){let ax=0,ay=0,az=0,cx2=0,cy2=0,cz2=0;
     if(d[0]){ay=q[1]?1:-1;cz2=q[2]?1:-1}else if(d[1]){ax=q[0]?1:-1;cz2=q[2]?1:-1}else{ax=q[0]?1:-1;cy2=q[1]?1:-1}
     const s1=occ(bx0+ax,by0+ay,bz0+az),s2=occ(bx0+cx2,by0+cy2,bz0+cz2),cr=occ(bx0+ax+cx2,by0+ay+cy2,bz0+az+cz2),a=(s1&&s2)?0:3-(s1+s2+cr);
     ao[j]=a;sv=s*(.52+.16*a)}else ao[j]=3;
    p.push(x+q[0],y+q[1],z+q[2]);c.push(sv,sv,sv);u.push(UV[j][0],UV[j][1])});
   if(ao[0]+ao[2]>=ao[1]+ao[3])ix.push(n,n+1,n+2,n,n+2,n+3);else ix.push(n+1,n+2,n+3,n+1,n+3,n);n+=4;}""")
rep("const sets={over:{},end:{},nether:{}};let meshes=sets.over;","const sets={over:{},end:{},nether:{}};let meshes=sets.over;\nconst occ=(x,y,z)=>{const b=get(x,y,z);return(b&&!TRN[b]&&!PASS[b]&&!(b>=327&&b<=341))?1:0};")

# ---------- sky: blocky clouds, square sun and moon
rep("function setDim(d){","""// ---- sky: drifting blocky clouds, a square sun and a square moon ----
const cloudTex=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.clearRect(0,0,64,64);
 for(let y=0;y<64;y++)for(let x=0;x<64;x++){const v=vn(x/5+31,y/5+17)*.65+vn(x/2.2+7,y/2.2+3)*.35;if(v>.6){g.fillStyle='rgba(255,255,255,'+(v>.68?.95:.8)+')';g.fillRect(x,y,1,1)}}
 const t=new THREE.CanvasTexture(c);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t})();
const clouds=new THREE.Mesh(new THREE.PlaneGeometry(900,900),new THREE.MeshBasicMaterial({map:cloudTex,transparent:true,opacity:.9,fog:false,depthWrite:false,side:THREE.DoubleSide}));
clouds.rotation.x=-Math.PI/2;clouds.renderOrder=-1;clouds.frustumCulled=false;scene.add(clouds);
const skyQ=(col,sz)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(sz,sz),new THREE.MeshBasicMaterial({color:col,fog:false,depthWrite:false,depthTest:false}));m.renderOrder=-2;m.frustumCulled=false;scene.add(m);return m};
const sunQ=skyQ(0xfff3b0,22),moonQ=skyQ(0xdfe6f5,16);let cloudT=0;
function updateSky(dt){
 const on=dim==='over';clouds.visible=sunQ.visible=moonQ.visible=on;if(!on)return;
 cloudT+=dt;clouds.position.set(cam.position.x,OY+58,cam.position.z);
 cloudTex.offset.set(cam.position.x/900+cloudT*.0012,-cam.position.z/900);
 const a=6.2832*worldT,cx=Math.cos(a)*150,cy=Math.sin(a)*150;
 sunQ.position.set(cam.position.x+cx,cam.position.y+cy,cam.position.z+30);sunQ.lookAt(cam.position);
 moonQ.position.set(cam.position.x-cx,cam.position.y-cy,cam.position.z-30);moonQ.lookAt(cam.position);
 const k=(lightLvl()-.2)/.8;clouds.material.color.setScalar(.35+.65*k);
}
function setDim(d){""")

# ---------- animals: pigs and chickens join the cows; eggs hatch them
rep("// ================= SURVIVAL MODE =================","""// ---- pigs and chickens (original blocky designs), and eggs that hatch each animal ----
const pgm={b:new THREE.MeshLambertMaterial({color:0xf2a0b5}),d:new THREE.MeshLambertMaterial({color:0xdc7f9c}),s:new THREE.MeshLambertMaterial({color:0xf7c3d1})};
function mkPig(){
 const g=new THREE.Group(),legs=[],bx=(w,h,l,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,l),m);o.position.set(x,y,z);g.add(o);return o};
 bx(.72,.58,1.05,pgm.b,0,.62,0);bx(.46,.07,.56,pgm.s,0,.94,-.05);bx(.56,.5,.46,pgm.b,0,.74,.7);bx(.3,.2,.12,pgm.s,0,.66,.98);
 bx(.06,.08,.02,cm.k,-.07,.66,1.045);bx(.06,.08,.02,cm.k,.07,.66,1.045);bx(.08,.1,.02,cm.k,-.17,.84,.935);bx(.08,.1,.02,cm.k,.17,.84,.935);
 bx(.18,.2,.06,pgm.d,-.24,1.02,.6).rotation.z=.5;bx(.18,.2,.06,pgm.d,.24,1.02,.6).rotation.z=-.5;bx(.09,.09,.18,pgm.d,0,.78,-.58).rotation.x=-.6;
 for(const [lx,lz] of [[.22,.34],[-.22,.34],[.22,-.34],[-.22,-.34]]){const pv=new THREE.Group();pv.position.set(lx,.36,lz);g.add(pv);const o=new THREE.Mesh(new THREE.BoxGeometry(.2,.36,.2),pgm.d);o.position.y=-.18;pv.add(o);legs.push(pv)}
 return{g,legs};
}
const ckm={b:new THREE.MeshLambertMaterial({color:0xffffff}),w:new THREE.MeshLambertMaterial({color:0xe6e6ec}),k:new THREE.MeshLambertMaterial({color:0xf2a23a}),r:new THREE.MeshLambertMaterial({color:0xe0483e})};
function mkChick(){
 const g=new THREE.Group(),legs=[],bx=(w,h,l,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,l),m);o.position.set(x,y,z);g.add(o);return o};
 bx(.4,.38,.52,ckm.b,0,.5,0);bx(.06,.24,.34,ckm.w,-.23,.52,0);bx(.06,.24,.34,ckm.w,.23,.52,0);bx(.24,.22,.12,ckm.w,0,.68,-.3).rotation.x=-.5;
 bx(.26,.3,.24,ckm.b,0,.84,.26);bx(.14,.08,.14,ckm.k,0,.82,.44);bx(.08,.12,.06,ckm.r,0,.72,.4);bx(.07,.1,.18,ckm.r,0,1.03,.26);
 bx(.02,.06,.05,cm.k,-.135,.88,.3);bx(.02,.06,.05,cm.k,.135,.88,.3);
 for(const lx of[.1,-.1]){const pv=new THREE.Group();pv.position.set(lx,.3,0);g.add(pv);const o=new THREE.Mesh(new THREE.BoxGeometry(.06,.3,.06),ckm.k);o.position.y=-.15;pv.add(o);const f=new THREE.Mesh(new THREE.BoxGeometry(.14,.03,.18),ckm.k);f.position.set(0,-.285,.05);pv.add(f);legs.push(pv)}
 return{g,legs};
}
const AKIND={cow:{mk:mkCow,hp:10,drop:1005,snd:[150,95,.7]},pig:{mk:mkPig,hp:10,drop:1008,snd:[330,210,.3]},chick:{mk:mkChick,hp:4,drop:1034,snd:[1100,800,.16]}};
function spawnAnimal(k,x,y,z,a){
 if(!AKIND[k])k='cow';while(cows.length>=40){const o=cows.shift();scene.remove(o.g)}
 const o=AKIND[k].mk();scene.add(o.g);const c={k,g:o.g,legs:o.legs,x,y,z,a:a==null?Math.random()*6.283:a,tt:Math.random()*3,walk:false,flee:0,ph:0,hp:AKIND[k].hp,cd:0};cows.push(c);return c;
}
cows.forEach(c=>c.k='cow');
for(const [k,want,salt] of [['pig',7,40],['chick',8,80]]){let made=0;
 for(let tries=0;made<want&&tries<400;tries++){
  const a=hash(tries+salt,7)*6.283,r=made<3?8+hash(tries+salt,3)*10:22+hash(tries+salt,5)*48;
  const x=Math.floor(Math.min(W-6,Math.max(5,W/2+Math.cos(a)*r))),z=Math.floor(Math.min(D-6,Math.max(5,D/2+Math.sin(a)*r)));
  if(PRIS.over[I(x,heights[x][z],z)]!==1||B[I(x,heights[x][z]+1,z)])continue;
  spawnAnimal(k,x+.5,heights[x][z]+1,z+.5,hash(tries+salt,11)*6.283);made++}}
function animalSound(c){const q=AKIND[c.k||'cow'].snd;try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type=c.k==='chick'?'square':'sawtooth';o.frequency.setValueAtTime(q[0],t);o.frequency.linearRampToValueAtTime(q[1],t+q[2]*.85);g.gain.setValueAtTime(.001,t);g.gain.linearRampToValueAtTime(c.k==='chick'?.05:.12,t+.04);g.gain.linearRampToValueAtTime(.001,t+q[2]);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+q[2]+.05)}catch(_){}}
// ================= SURVIVAL MODE =================""")
rep("const ITEMN={1000:'Stick',","const ITEMN={1008:'Raw Pork',1009:'Cooked Pork',1034:'Raw Chicken',1035:'Cooked Chicken',1040:'Cow Egg',1041:'Pig Egg',1042:'Chicken Egg',1000:'Stick',")
rep("FOOD={1005:[3,1.8],1006:[8,12.8],1007:[4,2.4]};","FOOD={1005:[3,1.8],1006:[8,12.8],1007:[4,2.4],1008:[3,1.8],1009:[8,12.8],1034:[2,1.2],1035:[6,7.2]};")
rep("const SM={24:1002,25:1003,23:1001,26:1004,14:22,19:3,1005:1006};","const SM={24:1002,25:1003,23:1001,26:1004,14:22,19:3,1005:1006,1008:1009,1034:1035};")
rep(" else if(isTool(id)){\n  const k=(id-1010)%4,",""" else if(id===1008||id===1009){const c=id===1008?['#e58a9a','#f8c9d2']:['#b8733f','#dca070'];R(3,5,10,6,c[0]);R(2,6,12,4,c[0]);L([[5,7],[8,6],[10,8],[6,9]],c[1]);R(4,10,8,1,'#f4ead8')}
 else if(id===1034||id===1035){const c=id===1034?['#f0c8a8','#fbe3cf']:['#c98a45','#e6b272'];for(let y=3;y<=10;y++)for(let x=3;x<=11;x++)if(Math.hypot(x-7,y-6.5)<4.2)p(x,y,c[0]);L([[5,5],[6,4],[5,6]],c[1]);R(10,10,2,2,'#efe6d6');R(11,11,3,2,'#efe6d6');p(13,10,'#efe6d6')}
 else if(id>=1040&&id<=1042){const c=[['#f4efe6','#5a3d2b'],['#f7b6c8','#d9668c'],['#ffffff','#f2a23a']][id-1040];for(let y=2;y<=14;y++)for(let x=2;x<=13;x++){const dx=(x-7.5)/5.2,dy=(y-8.5)/(y<8.5?6.6:5.4);if(dx*dx+dy*dy<1)p(x,y,c[0])}L([[5,6],[6,6],[5,7],[9,5],[10,5],[10,9],[11,9],[10,10],[6,11],[7,11],[8,8]],c[1])}
 else if(isTool(id)){
  const k=(id-1010)%4,""")
rep(" else if(kind==='cow'){best.hp-=dmg;best.flee=3;best.a=Math.atan2(best.x-P.x,best.z-P.z);moo();\n  if(best.hp<=0){scene.remove(best.g);cows.splice(cows.indexOf(best),1);addItem(1005,1+((Math.random()*2)|0))}}",
    " else if(kind==='cow'){best.hp-=dmg;best.flee=3;best.a=Math.atan2(best.x-P.x,best.z-P.z);animalSound(best);\n  if(best.hp<=0){scene.remove(best.g);cows.splice(cows.indexOf(best),1);if(!creative)addItem(AKIND[best.k||'cow'].drop,best.k==='chick'?1:1+((Math.random()*2)|0))}}")
rep("for(const c of cows)test(c.x,c.y+.9,c.z,.9,c,'cow');","for(const c of cows)test(c.x,c.y+(c.k==='chick'?.5:c.k==='pig'?.6:.9),c.z,c.k==='chick'?.5:c.k==='pig'?.7:.9,c,'cow');")
rep(" const c=cur();\n if(c&&FOOD[c.id]){tryEat();return}\n if(!c||c.id>=1000)return;",
    """ const c=cur();
 if(c&&FOOD[c.id]){tryEat();return}
 if(c&&c.id>=1040&&c.id<=1042){
  if(dim!=='over'){msg('Animals only hatch in the overworld');return}
  const ex=x+nx,ey=y+ny,ez=z+nz;if(!inb(ex,ey,ez)||solid(ex,ey,ez))return;
  animalSound(spawnAnimal(['cow','pig','chick'][c.id-1040],ex+.5,ey,ez+.5,P.yaw+Math.PI));swingT=.25;
  if(!creative){c.n--;if(!c.n)SI[hsel-1]=null}renderHB();return}
 if(!c||c.id>=1000)return;""")
rep("PAL.push(357,358,9,11);","PAL.push(357,358,9,11,1040,1041,1042);")
rep("const CRS=[1,2,3,4,5,6,22,86,38].map(id=>({id,n:64,u:0}));","const CRS=[1,2,3,4,6,22,1040,1041,1042].map(id=>({id,n:64,u:0}));")

# ---------- pixel hearts and food
rep("function showHearts(){const h=Math.ceil(hp/2);heartsEl.textContent='♥'.repeat(h)+'♡'.repeat(10-h)}",
"""const pixIcon=(rows,cols)=>{const c=document.createElement('canvas');c.width=c.height=9;const g=c.getContext('2d');rows.forEach((r,y)=>{for(let x=0;x<r.length;x++){const k=cols[r[x]];if(k){g.fillStyle=k;g.fillRect(x,y,1,1)}}});return c.toDataURL()};
const HEARTR=['.oo...oo.','oxxo.oxxo','oxwxoxxxo','oxxxxxxxo','oxxxxxxxo','.oxxxxxo.','..oxxxo..','...oxo...','....o....'];
const HFULL=pixIcon(HEARTR,{o:'#1b1b1b',x:'#e0242e',w:'#ffb3b8'}),HEMP=pixIcon(HEARTR,{o:'#1b1b1b',x:'#4a2226',w:'#4a2226'});
const HHALF=pixIcon(HEARTR.map(r=>r.split('').map((ch,i)=>(i>4&&(ch==='x'||ch==='w'))?'e':ch).join('')),{o:'#1b1b1b',x:'#e0242e',w:'#ffb3b8',e:'#4a2226'});
const FOODR=['.....oo..','....obbo.','...obbbbo','..obbbbbo','.oobbbbo.','owwobbo..','owwwoo...','.oww.....','..o......'];
const FFULL=pixIcon(FOODR,{o:'#1b1b1b',b:'#b9722f',w:'#f4ead8'}),FEMP=pixIcon(FOODR,{o:'#1b1b1b',b:'#4a3a2a',w:'#55504a'});
function showHearts(){let h='';for(let i=0;i<10;i++){const v=hp-i*2;h+="<i style='background-image:url("+(v>=2?HFULL:v>=1?HHALF:HEMP)+")'></i>"}heartsEl.innerHTML=h}""")
rep("let h='';for(let i=0;i<10;i++){const v=food-i*2;h+=`<span style='opacity:${v>=2?1:(v>=1?.6:.25)}'>🍗</span>`}",
    "let h='';for(let i=9;i>=0;i--){const v=food-i*2;h+=\"<i style='background-image:url(\"+(v>=1?FFULL:FEMP)+\")\"+(v===1?\";opacity:.6\":\"\")+\"'></i>\"}")

# ---------- hand, view bob, sky, touch, saving: hooked into the frame loop
rep("let last=performance.now();\nfunction tick(now){","""// ---- the block or item in your hand ----
scene.add(cam);
const handG=new THREE.Group();cam.add(handG);let handId=-1,swingT=0,bobPh=0,bobAmt=0;
const handMat=new THREE.MeshBasicMaterial({map:atlasTex,vertexColors:true,alphaTest:.5}),armMat=new THREE.MeshBasicMaterial({color:0xd9a273});
const itemTexCache={};
function setHand(id){
 while(handG.children.length){const o=handG.children.pop();if(o.geometry)o.geometry.dispose()}
 if(!id){const m=new THREE.Mesh(new THREE.BoxGeometry(.3,.3,.9),armMat);m.position.set(0,-.1,.1);handG.add(m);return}
 if(id>=1000){let t=itemTexCache[id];if(!t){const im=new Image();t=itemTexCache[id]=new THREE.Texture(im);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;im.onload=()=>{t.needsUpdate=true};im.src=ico(id)}
  const m=new THREE.Mesh(new THREE.PlaneGeometry(.9,.9),new THREE.MeshBasicMaterial({map:t,transparent:true,alphaTest:.3,side:THREE.DoubleSide}));m.rotation.y=-.5;handG.add(m);return}
 const p=[],c=[],u=[],ix=[];let n=0;
 for(let f=0;f<6;f++){const F=FACES[f],ti=tile(id,f),tc=ti%32,tr=Math.floor(ti/32),u0=tc/32+.0003,u1=(tc+1)/32-.0003,v1=1-tr/32-.0003,v0=1-(tr+1)/32+.0003,UV=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]];
  F.c.forEach((q,j)=>{p.push(q[0]-.5,q[1]-.5,q[2]-.5);c.push(F.s,F.s,F.s);u.push(UV[j][0],UV[j][1])});ix.push(n,n+1,n+2,n,n+2,n+3);n+=4}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);
 const m=new THREE.Mesh(g,handMat);m.scale.setScalar(.62);m.rotation.set(.12,.75,0);handG.add(m);
}
function updateHand(dt){
 const c=cur(),id=c?c.id:0;if(id!==handId){handId=id;setHand(id)}
 const moving=P.ground&&(Math.abs(P.vx)+Math.abs(P.vz)>.5);bobAmt+=((moving?1:0)-bobAmt)*Math.min(1,dt*8);if(moving)bobPh+=dt*9;
 if((mine.down||mine.auto)&&mine.p>0&&swingT<=0)swingT=.25;swingT=Math.max(0,swingT-dt);
 const sw=Math.sin((swingT/.25)*Math.PI),asp=Math.min(1,cam.aspect/1.4);
 handG.scale.setScalar(.34);handG.position.set(.42*asp+.06+Math.sin(bobPh)*.012*bobAmt,-.34-Math.abs(Math.cos(bobPh))*.014*bobAmt-sw*.06,-.62+sw*.1);handG.rotation.set(-sw*.9,0,0);
 handG.visible=!invOpen;handMat.color.copy(mat.color);
 cam.position.y+=Math.abs(Math.sin(bobPh))*.045*bobAmt;
}
// ---- saving: the world's changed blocks, your items and where you are ----
function saveGame(){
 if(noSave)return;
 try{
  for(const k of dirtyCh){const sp=k.split(':'),cc=sp[1].split(','),cx=+cc[0],cz=+cc[1],A=worlds[sp[0]],Pz=PRIS[sp[0]],out=[];
   for(let x=cx*CS;x<Math.min(W,(cx+1)*CS);x++)for(let z=cz*CS;z<Math.min(D,(cz+1)*CS);z++)for(let y=0;y<H;y++){const i=I(x,y,z);if(A[i]!==Pz[i])out.push(i,A[i])}
   if(out.length)CHD[k]=out;else delete CHD[k]}
  dirtyCh.clear();
  localStorage.setItem(SAVE_KEY,JSON.stringify({v:1,ch:CHD,si:SI,crs:CRS,p:[+P.x.toFixed(2),+P.y.toFixed(2),+P.z.toFixed(2),+P.yaw.toFixed(3),+P.pitch.toFixed(3)],dim,hp,food,sat,creative,worldT:+worldT.toFixed(4),hsel,fur:FUR,dr:[dr.hp,dr.dead,dr.gone],
   an:cows.map(c=>[c.k||'cow',+c.x.toFixed(1),+c.y.toFixed(1),+c.z.toFixed(1)])}));
 }catch(_){}
}
if(SAVED){try{
 const okItem=s=>s&&typeof s.id==='number'&&(NAMES[s.id]||ITEMN[s.id])?{id:s.id,n:Math.max(1,Math.min(64,s.n|0)),u:s.u|0}:null;
 if(Array.isArray(SAVED.si))for(let i=0;i<36;i++)SI[i]=okItem(SAVED.si[i]);
 if(Array.isArray(SAVED.crs))for(let i=0;i<9;i++){const q=okItem(SAVED.crs[i]);if(q)CRS[i]=q}
 if(typeof SAVED.hp==='number')hp=Math.max(1,Math.min(20,SAVED.hp));if(typeof SAVED.food==='number')food=Math.max(0,Math.min(20,SAVED.food));if(typeof SAVED.sat==='number')sat=SAVED.sat;
 if(typeof SAVED.worldT==='number')worldT=SAVED.worldT;if(SAVED.hsel>=1&&SAVED.hsel<=9)hsel=sel=SAVED.hsel;
 if(SAVED.fur&&typeof SAVED.fur==='object')Object.assign(FUR,SAVED.fur);
 if(Array.isArray(SAVED.dr)){dr.hp=+SAVED.dr[0]||0;dr.dead=!!SAVED.dr[1];dr.gone=!!SAVED.dr[2];bossF.style.width=Math.max(0,dr.hp/dr.max*100)+'%'}
 if(Array.isArray(SAVED.an)){while(cows.length){scene.remove(cows.pop().g)}SAVED.an.slice(0,40).forEach(a=>{if(Array.isArray(a))spawnAnimal(a[0],+a[1]||0,+a[2]||0,+a[3]||0)})}
 creative=!!SAVED.creative;document.getElementById('hearts').style.display=creative?'none':'flex';document.getElementById('food').style.display=creative?'none':'block';
 if(SAVED.dim&&worlds[SAVED.dim]&&SAVED.dim!=='over')setDim(SAVED.dim);
 if(Array.isArray(SAVED.p)&&SAVED.p.length>=5&&SAVED.p[1]>-10&&SAVED.p[1]<H+20){P.x=+SAVED.p[0];P.y=+SAVED.p[1]+.05;P.z=+SAVED.p[2];P.yaw=+SAVED.p[3]||0;P.pitch=+SAVED.p[4]||0;if(hits(P.x,P.y,P.z))respawn()}
 fallTop=P.y;wasAir=false;safe=[P.x,P.y,P.z,dim];lx=P.x;lz=P.z;inv=2;
 showHearts();renderFood();renderHB();msg('Welcome back · your world was saved');
}catch(_){}}
setInterval(saveGame,8000);addEventListener('pagehide',saveGame);document.addEventListener('visibilitychange',()=>{if(document.hidden)saveGame()});
document.getElementById('msave').onclick=()=>{saveGame();msg('World saved');hideMenu(true)};
let newAsk=0;
document.getElementById('mnew').onclick=e=>{if(performance.now()-newAsk>4000){newAsk=performance.now();e.target.textContent='Tap again to erase this world';return}noSave=true;try{localStorage.removeItem(SAVE_KEY)}catch(_){}location.reload()};
document.getElementById('mback').onclick=()=>{saveGame();location.href='../'};
// ---- touch controls (phones and tablets) ----
const joy={f:0,s:0,id:null,cx:0,cy:0},lookT={id:null,x:0,y:0,t0:0,moved:0,hold:false,timer:0};
const TOUCH=('ontouchstart' in window)||navigator.maxTouchPoints>0;
if(TOUCH){
 const joyEl=document.getElementById('joy'),joyK=document.getElementById('joyk'),tDown=document.getElementById('tDown'),tTip=document.getElementById('tTip');
 const first=()=>{document.body.classList.add('touch');setTimeout(()=>{tTip.style.display='none'},9000)};
 const setKnob=(dx,dy)=>{joyK.style.transform='translate('+dx+'px,'+dy+'px)'};
 canvas.addEventListener('touchstart',e=>{e.preventDefault();first();
  for(const t of e.changedTouches){
   if(joy.id===null&&t.clientX<innerWidth*.42&&t.clientY>innerHeight*.35){joy.id=t.identifier;joy.cx=t.clientX;joy.cy=t.clientY;joyEl.style.left=(t.clientX-60)+'px';joyEl.style.top=(t.clientY-60)+'px';joyEl.style.bottom='auto';setKnob(0,0)}
   else if(lookT.id===null){lookT.id=t.identifier;lookT.x=t.clientX;lookT.y=t.clientY;lookT.t0=performance.now();lookT.moved=0;lookT.hold=false;
    clearTimeout(lookT.timer);lookT.timer=setTimeout(()=>{if(lookT.id!==null&&lookT.moved<14){lookT.hold=true;if(!attack())mine.down=true}},260)}
  }},{passive:false});
 canvas.addEventListener('touchmove',e=>{e.preventDefault();
  for(const t of e.changedTouches){
   if(t.identifier===joy.id){let dx=t.clientX-joy.cx,dy=t.clientY-joy.cy;const l=Math.hypot(dx,dy);if(l>50){dx*=50/l;dy*=50/l}setKnob(dx,dy);joy.s=Math.abs(dx)>12?dx/50:0;joy.f=Math.abs(dy)>12?-dy/50:0}
   else if(t.identifier===lookT.id){const dx=t.clientX-lookT.x,dy=t.clientY-lookT.y;lookT.x=t.clientX;lookT.y=t.clientY;lookT.moved+=Math.abs(dx)+Math.abs(dy);look(dx*2.2,dy*2.2)}
  }},{passive:false});
 const tEnd=e=>{e.preventDefault();
  for(const t of e.changedTouches){
   if(t.identifier===joy.id){joy.id=null;joy.f=joy.s=0;setKnob(0,0)}
   else if(t.identifier===lookT.id){clearTimeout(lookT.timer);
    if(lookT.hold){mine.down=false}
    else if(lookT.moved<14&&performance.now()-lookT.t0<260&&!invOpen&&!menuOpen){if(!attack()){swingT=.25;act(2)}}
    lookT.id=null;lookT.hold=false}
  }};
 canvas.addEventListener('touchend',tEnd,{passive:false});canvas.addEventListener('touchcancel',tEnd,{passive:false});
 const tb=(id,dn,up)=>{const el=document.getElementById(id);el.addEventListener('touchstart',e=>{e.preventDefault();e.stopPropagation();first();el.classList.add('on');dn()},{passive:false});
  const u=e=>{e.preventDefault();el.classList.remove('on');if(up)up()};el.addEventListener('touchend',u,{passive:false});el.addEventListener('touchcancel',u,{passive:false});return el};
 tb('tJump',()=>{keys.Space=true;if(creative&&!invOpen){const n=performance.now();if(n-lastSpace<320){flying=!flying;msg(flying?'Flying · Jump goes up, Down goes down':'Walking')}lastSpace=n}},()=>{keys.Space=false});
 tb('tDown',()=>{keys.ShiftLeft=true},()=>{keys.ShiftLeft=false});
 tb('tBow',()=>shoot());
 tb('tInv',()=>toggleInv());
 tb('tMenu',()=>{if(menuOpen)hideMenu(false);else{if(invOpen)closeUI();showMenu()}});
 setInterval(()=>{tDown.style.display=(creative&&flying)?'block':'none'},300);
 document.getElementById('sinv').addEventListener('touchend',e=>{if(e.target.id==='sinv')closeUI()});
 document.getElementById('inv').addEventListener('touchend',e=>{if(e.target.id==='inv')closeUI()});
}
let last=performance.now();
function tick(now){""")
rep(" const f=(keys.KeyW?1:0)-(keys.KeyS?1:0),s=(keys.KeyD?1:0)-(keys.KeyA?1:0);\n const sp=4.6,",
    " const f=(keys.KeyW?1:0)-(keys.KeyS?1:0)+joy.f,s=(keys.KeyD?1:0)-(keys.KeyA?1:0)+joy.s;\n const sp=4.6,")
rep(" const mf=(keys.KeyW?1:0)-(keys.KeyS?1:0),ms=(keys.KeyD?1:0)-(keys.KeyA?1:0);"," const mf=(keys.KeyW?1:0)-(keys.KeyS?1:0)+joy.f,ms=(keys.KeyD?1:0)-(keys.KeyA?1:0)+joy.s;")
rep(" stars.position.copy(cam.position);portalCd-=dt;updateCombat(dt);updateCows(dt);survUpdate(dt);",
    " stars.position.copy(cam.position);portalCd-=dt;updateCombat(dt);updateCows(dt);survUpdate(dt);updateSky(dt);")
rep(" renderer.render(scene,cam);requestAnimationFrame(tick);"," updateHand(dt);\n renderer.render(scene,cam);requestAnimationFrame(tick);")
# place swing
rep(" rebuildAround(px,pz);if(!creative){c.n--;if(!c.n)SI[hsel-1]=null}renderHB();"," rebuildAround(px,pz);swingT=.25;if(!creative){c.n--;if(!c.n)SI[hsel-1]=null}renderHB();")
rep("msg('Survival: hold left click to mine · Esc opens the game menu');","if(!SAVED)msg(('ontouchstart' in window)?'Welcome to Vilasi Blocks':'Survival: hold left click to mine · Esc opens the menu');")
rep(" document.getElementById('hearts').style.display=c?'none':'block';"," document.getElementById('hearts').style.display=c?'none':'flex';")

# ---------- no auto-mining: blocks break only while the button or finger is held
rep(" if(b===0){if(!attack()&&!locked)mine.auto=!mine.auto;return}"," if(b===0){attack();return}")
rep("canvas.addEventListener('mousedown',e=>{if(e.button===0)mine.down=locked&&!mine.justHit});","canvas.addEventListener('mousedown',e=>{mine.auto=false;if(e.button===0){if(!locked)attack();mine.down=!mine.justHit}});\naddEventListener('blur',()=>{mine.down=false;mine.auto=false;for(const k in keys)keys[k]=false});")
rep(" if(dragging&&!locked&&dragDist<5)act(btn);\n dragging=false;"," if(dragging&&!locked&&dragDist<5&&btn!==0)act(btn);\n dragging=false;")
rep(" else if(dragging){dragDist+=Math.abs(e.movementX)+Math.abs(e.movementY);look(e.movementX,e.movementY)}"," else if(dragging){dragDist+=Math.abs(e.movementX)+Math.abs(e.movementY);if(dragDist>8)mine.down=false;look(e.movementX,e.movementY)}")
rep("    lookT.id=null;lookT.hold=false}\n  }};","    lookT.id=null;lookT.hold=false}\n  }\n  if(!e.touches.length){mine.down=false;mine.auto=false;clearTimeout(lookT.timer);lookT.id=null;lookT.hold=false;joy.id=null;joy.f=joy.s=0;setKnob(0,0)}};")
rep(" const it=cur();\n if(!invOpen&&(mine.down||mine.auto)&&target&&target.y>=1){"," const it=cur();mine.auto=false;\n if(!invOpen&&!menuOpen&&mine.down&&target&&target.y>=1){")

# ---------- sprint: double-tap W (or push the touch stick all the way forward)
rep("let last=performance.now();\nfunction tick(now){","let sprint=false,lastW=0;\naddEventListener('keydown',e=>{if(e.code==='KeyW'&&!e.repeat){const n=performance.now();if(n-lastW<300)sprint=true;lastW=n}});\naddEventListener('keyup',e=>{if(e.code==='KeyW')sprint=false});\naddEventListener('blur',()=>{sprint=false});\nlet last=performance.now();\nfunction tick(now){")
rep(" const sp=4.6,sn=Math.sin(P.yaw),cs=Math.cos(P.yaw);"," const running=(sprint||joy.f>.95)&&f>0&&!invOpen,sp=running?6.9:4.6,sn=Math.sin(P.yaw),cs=Math.cos(P.yaw);\n {const want=running?80:70;if(Math.abs(cam.fov-want)>.05){cam.fov+=(want-cam.fov)*Math.min(1,dt*10);cam.updateProjectionMatrix()}}\n if(running&&!creative&&P.ground)exh+=dt*.06;")
rep("WASD move · Space jump","WASD move · Double-tap W to sprint · Space jump")

# ---------- phones and tablets: sharp picture, a layout that fits small screens, and a Sprint button
rep("canvas{touch-action:none;image-rendering:pixelated}","canvas{touch-action:none}")
rep("renderer.setPixelRatio(Math.min(devicePixelRatio,2));","renderer.setPixelRatio(Math.min(devicePixelRatio||1,(('ontouchstart' in window)&&Math.min(screen.width,screen.height)<500)?2.5:2));")
rep("</style>","""/* small screens */
.touch #hearts{left:calc(10px + env(safe-area-inset-left,0px));right:auto;top:calc(10px + env(safe-area-inset-top,0px));bottom:auto}
.touch #food{left:calc(10px + env(safe-area-inset-left,0px));top:calc(32px + env(safe-area-inset-top,0px));bottom:auto}
.touch #hearts i,.touch #food i{width:16px;height:16px}
.touch #name{bottom:calc(74px + env(safe-area-inset-bottom,0px));font-size:13px}
.touch #msg{font-size:18px;top:22%}
.touch #boss{top:calc(58px + env(safe-area-inset-top,0px))}
.touch #hb{bottom:calc(8px + env(safe-area-inset-bottom,0px))}
.touch .hs{width:min(46px,9.6vw,11vh);height:min(46px,9.6vw,11vh)}
.touch #tTip{top:calc(74px + env(safe-area-inset-top,0px));font-size:11px;padding:0 8px}
#tSprint{right:calc(18px + env(safe-area-inset-right,0px));bottom:calc(176px + env(safe-area-inset-bottom,0px));width:84px}
#tDown{right:calc(112px + env(safe-area-inset-right,0px));bottom:calc(160px + env(safe-area-inset-bottom,0px));width:auto}
@media(max-height:460px){
 #tJump{bottom:calc(70px + env(safe-area-inset-bottom,0px));height:58px}#tBow{bottom:calc(70px + env(safe-area-inset-bottom,0px))}
 #tSprint{bottom:calc(136px + env(safe-area-inset-bottom,0px));height:46px}#tDown{bottom:calc(132px + env(safe-area-inset-bottom,0px));height:46px}
 #joy{bottom:calc(70px + env(safe-area-inset-bottom,0px));width:104px;height:104px}#joyk{left:27px;top:27px}
 .tb{height:46px}#spanel,#invp{padding:8px}.sl{width:min(38px,8.5vw,9.4vh)}
}
@media(max-width:520px){.sl{width:min(42px,9.2vw)}#spanel{padding:8px}.sg{gap:2px}#invgrid{grid-template-columns:repeat(auto-fill,minmax(38px,1fr))}}
</style>""")
rep('<button class="tb" id="tDown">Down</button>','<button class="tb" id="tSprint">Sprint</button><button class="tb" id="tDown">Down</button>')
rep("const TOUCH=('ontouchstart' in window)||navigator.maxTouchPoints>0;\nif(TOUCH){","const TOUCH=('ontouchstart' in window)||navigator.maxTouchPoints>0;\nlet touchSprint=false;\nif(TOUCH&&window.matchMedia&&matchMedia('(pointer:coarse)').matches)document.body.classList.add('touch');\nif(TOUCH){")
rep(" tb('tDown',()=>{keys.ShiftLeft=true},()=>{keys.ShiftLeft=false});"," tb('tDown',()=>{keys.ShiftLeft=true},()=>{keys.ShiftLeft=false});\n const spB=document.getElementById('tSprint');spB.addEventListener('touchstart',e=>{e.preventDefault();e.stopPropagation();first();touchSprint=!touchSprint;spB.classList.toggle('on',touchSprint)},{passive:false});\n setInterval(()=>{spB.classList.toggle('on',touchSprint)},400);")
rep("const running=(sprint||joy.f>.95)&&f>0&&!invOpen,","const running=(sprint||touchSprint)&&f>0&&!invOpen,")
rep("Left side: move · Drag: look · Tap: place or use · Hold: mine or attack","Left side: move · Drag: look · Tap: place or use · Hold: mine or attack · Sprint: tap to switch on or off")

# ---------- R key also sprints
rep("const running=(sprint||touchSprint)&&f>0&&!invOpen,","const running=(sprint||touchSprint||keys.KeyR)&&f>0&&!invOpen,")

# ---------- play with friends
rep("let SAVED=null,noSave=false;try{SAVED=JSON.parse(localStorage.getItem(SAVE_KEY)||'null')}catch(_){SAVED=null}",
    "let SAVED=null,noSave=false,NET=null;try{SAVED=JSON.parse(localStorage.getItem(SAVE_KEY)||'null')}catch(_){SAVED=null}\n"
    "// joining a friend's party: start from the fresh world (the host sends theirs) and leave your own saved world untouched\n"
    "const PARTY=((location.search.match(/[?&]party=([A-Za-z0-9]{4})/)||[])[1]||'').toUpperCase(),GUEST=!!PARTY;if(GUEST){SAVED=null;noSave=true}")
rep("dirtyCh.add(dim+':'+cx+','+cz);build(cx,cz);","dirtyCh.add(dim+':'+cx+','+cz);if(NET&&NET.on)NET.nd.add(dim+':'+cx+','+cz);build(cx,cz);")
rep(" scene.fog.near=end?20:nth?12:35;scene.fog.far=end?90:nth?65:95;stars.visible=end;dragonG.visible=end&&!dr.gone;\n}",
    " scene.fog.near=end?20:nth?12:35;scene.fog.far=end?90:nth?65:95;stars.visible=end;dragonG.visible=end&&!dr.gone;\n"
    " if(NET&&NET.stale[d]&&NET.stale[d].size){for(const k of NET.stale[d]){const q=k.split(',');build(+q[0],+q[1])}NET.stale[d].clear()}\n}")
rep('<button id="mback" class="sm">Back to Vilasi Arcade</button></div></div>','<div id="mparty"></div><button id="mback" class="sm">Back to Vilasi Arcade</button></div></div>\n<div id="pchip"></div>')
rep("#tc{display:none}","""#mparty{margin:10px auto 4px;padding:10px 8px;border-top:3px solid #5a4a3a;border-bottom:3px solid #5a4a3a;width:min(280px,76vw);font-size:13px;line-height:1.5}
#mparty b{font-size:22px;letter-spacing:3px;color:#ffd24a}
#mparty input{width:92px;height:40px;box-sizing:border-box;border:3px solid #1b1b1b;border-radius:0;background:#fff;color:#1b1b1b;font:700 20px "Courier New",ui-monospace,monospace;text-align:center;text-transform:uppercase;letter-spacing:2px;vertical-align:middle;-webkit-user-select:text;user-select:text}
#mparty .row{display:flex;gap:8px;justify-content:center;align-items:center;margin-top:8px}
#mparty .row button{display:inline-block;width:auto;margin:0;padding:9px 16px}
#pchip{position:fixed;left:50%;top:calc(8px + env(safe-area-inset-top,0px));transform:translateX(-50%);padding:4px 10px;background:rgba(0,0,0,.55);border:3px solid #1b1b1b;font-size:12px;display:none;pointer-events:none;z-index:3;white-space:nowrap}
#tc{display:none}""")
NETJS = r"""// ---- play with friends: everyone builds in the party starter's world ----
const DIMS=['over','end','nether'],FB_URL='https://vilasi-arcade-default-rtdb.firebaseio.com',FB_SDK='https://www.gstatic.com/firebasejs/10.12.2/';
NET={on:false,host:false,code:'',tr:null,nd:new Set(),rb:new Set(),stale:{over:new Set(),end:new Set(),nether:new Set()},shadow:null,q:0,ev:[],last:{},av:new Map(),sendAt:0,need:GUEST,have:new Set(),total:-1,bulk:null,bring:[],status:'',hostSeen:0,modeSet:false,warned:false,count:1,lastKey:'',lastSend:0,joinedAt:0,name:''};
function netFake(code){
 const ch=new BroadcastChannel('vb-fakenet-'+code),id='t'+Math.random().toString(36).slice(2,10),others=new Map();
 ch.onmessage=e=>{const m=e.data;if(!m||m.id===id)return;if(m.bye)others.delete(m.id);else others.set(m.id,{p:m.p,t:performance.now()})};
 addEventListener('pagehide',()=>{try{ch.postMessage({id,bye:1})}catch(_){}});
 return{id,others,set(p){ch.postMessage({id,p:JSON.parse(JSON.stringify(p))});return true},leave(){try{ch.postMessage({id,bye:1});ch.close()}catch(_){}}};
}
function loadScript(src){return new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.async=false;s.onload=ok;s.onerror=()=>no(new Error('load '+src));document.head.appendChild(s)})}
function netFb(code){
 return Promise.all([loadScript(FB_SDK+'firebase-app-compat.js'),loadScript(FB_SDK+'firebase-database-compat.js')]).then(()=>{
  const app=window.firebase.apps.length?window.firebase.app():window.firebase.initializeApp({databaseURL:FB_URL}),db=app.database();
  let id='b';for(let i=0;i<11;i++)id+='abcdefghijklmnopqrstuvwxyz0123456789'[(Math.random()*36)|0];
  const room=db.ref('p/'+code),ref=room.child(id),others=new Map(),TS=window.firebase.database.ServerValue.TIMESTAMP;let lastD=null;
  ref.onDisconnect().remove();
  db.ref('.info/connected').on('value',s=>{if(s.val()){ref.onDisconnect().remove();if(lastD)ref.set({t:TS,d:lastD}).catch(()=>{})}});
  const up=s=>{if(s.key===id)return;const v=s.val();if(!v||typeof v.d!=='string')return;let p;try{p=JSON.parse(v.d)}catch(_){return}if(p&&typeof p==='object')others.set(s.key,{p,t:performance.now()})};
  room.on('child_added',up);room.on('child_changed',up);room.on('child_removed',s=>others.delete(s.key));
  addEventListener('pagehide',()=>{try{ref.remove()}catch(_){}});
  return{id,others,set(p){let d;try{d=JSON.stringify(p)}catch(_){return false}if(d.length>=6900)return false;lastD=d;ref.set({t:TS,d}).catch(()=>{});return true},
   leave(){try{room.off();ref.onDisconnect().cancel();ref.remove()}catch(_){}}};
 });
}
const FAKENET=/[?&]fakenet/.test(location.search)&&typeof BroadcastChannel!=='undefined';
function netStart(code,host){
 if(NET.on||NET.status==='Connecting...')return;NET.status='Connecting...';renderParty();
 (FAKENET?Promise.resolve(netFake(code)):Promise.race([netFb(code),new Promise((_,no)=>setTimeout(()=>no(new Error('timeout')),12000))])).then(tr=>{
  NET.tr=tr;NET.host=host;NET.code=code;NET.shadow={over:worlds.over.slice(),end:worlds.end.slice(),nether:worlds.nether.slice()};
  let hsh=0;for(let i=0;i<tr.id.length;i++)hsh=(hsh*31+tr.id.charCodeAt(i))>>>0;NET.name='Player '+(10+hsh%90);
  NET.status='';NET.joinedAt=performance.now();NET.on=true;renderParty();
  msg(host?'Party started · the code is '+code:'Joined party '+code+' · loading the world');
 }).catch(()=>{NET.status='Could not connect. Check the internet and try again.';renderParty()});
}
function netLeave(){
 if(GUEST){location.href=location.pathname+(FAKENET?'?fakenet=1':'');return}
 if(NET.tr)NET.tr.leave();NET.on=false;NET.tr=null;NET.bulk=null;NET.bring=[];NET.ev=[];NET.nd.clear();
 for(const [,a] of NET.av)scene.remove(a.g);NET.av.clear();NET.shadow=null;NET.count=1;renderParty();msg('Party ended');
}
function netApply(di,i,v){
 const dn=DIMS[di],A=worlds[dn];i|=0;v|=0;if(!A||i<0||i>=A.length||!(v===0||NAMES[v]!==undefined))return;
 NET.shadow[dn][i]=v;if(A[i]===v)return;A[i]=v;
 const x=i%W,z=Math.floor(i/W)%D,cx=Math.floor(x/CS),cz=Math.floor(z/CS),lx=x-cx*CS,lz=z-cz*CS,NX=Math.ceil(W/CS),NZ=Math.ceil(D/CS);
 NET.rb.add(dn+':'+cx+','+cz);
 if(lx===0&&cx>0)NET.rb.add(dn+':'+(cx-1)+','+cz);if(lx===CS-1&&cx<NX-1)NET.rb.add(dn+':'+(cx+1)+','+cz);
 if(lz===0&&cz>0)NET.rb.add(dn+':'+cx+','+(cz-1));if(lz===CS-1&&cz<NZ-1)NET.rb.add(dn+':'+cx+','+(cz+1));
 dirtyCh.add(dn+':'+cx+','+cz);
}
// other players: a simple blocky figure in their own colour, with a name tag
function netAvatar(id,p){
 let a=NET.av.get(id);
 if(!a){
  let hsh=0;for(let i=0;i<id.length;i++)hsh=(hsh*31+id.charCodeAt(i))>>>0;
  const col=new THREE.Color().setHSL((hsh%360)/360,.62,.5),mt=new THREE.MeshLambertMaterial({color:col}),dk=new THREE.MeshLambertMaterial({color:0x2b2f3a}),sk=new THREE.MeshLambertMaterial({color:0xd9a273}),hr=new THREE.MeshLambertMaterial({color:col.clone().multiplyScalar(.45)});
  const g=new THREE.Group(),limbs=[],bx=(w,h,l,m,x,y,z,par)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,l),m);o.position.set(x,y,z);(par||g).add(o);return o};
  bx(.52,.72,.28,mt,0,1.1,0);bx(.48,.48,.48,sk,0,1.7,0);bx(.52,.14,.52,hr,0,1.98,0);bx(.08,.08,.02,dk,-.12,1.72,.25);bx(.08,.08,.02,dk,.12,1.72,.25);
  for(const [sx,y0,m,h] of [[-.14,.74,dk,.74],[.14,.74,dk,.74],[-.37,1.44,mt,.7],[.37,1.44,mt,.7]]){const pv=new THREE.Group();pv.position.set(sx,y0,0);g.add(pv);bx(.22,h,.22,m,0,-h/2,0,pv);limbs.push(pv)}
  const cv=document.createElement('canvas');cv.width=256;cv.height=64;const c2=cv.getContext('2d');c2.fillStyle='rgba(0,0,0,.55)';c2.fillRect(0,8,256,48);c2.fillStyle='#fff';c2.font='700 30px "Courier New",monospace';c2.textAlign='center';c2.textBaseline='middle';
  c2.fillText(String(p.n||'Player').replace(/[^A-Za-z0-9 ]/g,'').slice(0,12),128,33);
  const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(cv),depthTest:false}));sp.scale.set(1.6,.4,1);sp.position.y=2.45;g.add(sp);
  scene.add(g);a={g,limbs,x:+p.p[0],y:+p.p[1],z:+p.p[2],yaw:+p.p[3]||0,ph:0};NET.av.set(id,a);
 }
 a.tx=+p.p[0];a.ty=+p.p[1];a.tz=+p.p[2];a.tyaw=+p.p[3]||0;a.d=p.d|0;
}
let netLast=performance.now();
function netUpdate(){
 if(!NET.on)return;const now=performance.now(),dt=Math.min(.1,(now-netLast)/1000),tr=NET.tr;netLast=now;
 let hostP=null,count=1,wants=false;
 for(const [id,o] of tr.others){
  if(now-o.t>12000){tr.others.delete(id);continue}
  const p=o.p;if(!p||p.v!==1||!Array.isArray(p.p))continue;count++;if(p.h)hostP=p;if(p.nd)wants=true;
  if(o.done!==o.t){o.done=o.t;
   let lq=NET.last[id]||0;if(Array.isArray(p.ev))for(const e of p.ev){if(!Array.isArray(e)||!(e[0]>lq))continue;lq=e[0];if(e[1]==='b')netApply(e[2],e[3],e[4])}NET.last[id]=lq;
   if(NET.need&&p.h&&typeof p.bn==='number'){NET.total=p.bn;
    if(Array.isArray(p.bk))for(const c of p.bk){if(!Array.isArray(c)||NET.have.has(c[0])||!Array.isArray(c[1]))continue;NET.have.add(c[0]);const q=c[1];for(let k=0;k+2<q.length;k+=3)netApply(q[k],q[k+1],q[k+2])}
    if(NET.have.size>=NET.total){NET.need=false;msg('World loaded · build together!')}}
   netAvatar(id,p)}
 }
 for(const [id,a] of NET.av){
  if(!tr.others.has(id)){scene.remove(a.g);NET.av.delete(id);continue}
  const k=Math.min(1,dt*10),ox=a.x,oz=a.z;a.x+=(a.tx-a.x)*k;a.y+=(a.ty-a.y)*k;a.z+=(a.tz-a.z)*k;
  let dy=a.tyaw-a.yaw;dy=((dy+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;a.yaw+=dy*k;
  const mv=Math.hypot(a.x-ox,a.z-oz)/Math.max(dt,.001);if(mv>.4)a.ph+=dt*9;const sw=mv>.4?Math.sin(a.ph)*.7:0;
  a.limbs[0].rotation.x=sw;a.limbs[1].rotation.x=-sw;a.limbs[2].rotation.x=-sw;a.limbs[3].rotation.x=sw;
  a.g.position.set(a.x,a.y,a.z);a.g.rotation.y=a.yaw+Math.PI;a.g.visible=DIMS[a.d]===dim;
 }
 NET.count=count;
 if(hostP){NET.hostSeen=now;NET.warned=false;
  if(!NET.host){if(typeof hostP.w==='number'&&Math.abs(worldT-hostP.w)>.01)worldT=hostP.w;
   if(!NET.modeSet){NET.modeSet=true;creative=!!hostP.c;document.getElementById('hearts').style.display=creative?'none':'flex';document.getElementById('food').style.display=creative?'none':'block';renderHB()}}
 }else if(!NET.host&&!NET.warned&&now-(NET.hostSeen||NET.joinedAt)>13000){NET.warned=true;
  msg(NET.hostSeen?'The party starter left. You can keep building, but it will not be saved.':'Nobody is in a party with the code '+NET.code)}
 // redraw the parts of the world that changed (a few per frame keeps it smooth)
 let nb=0;for(const k of NET.rb){if(nb>=4)break;NET.rb.delete(k);const sp=k.split(':'),q=sp[1].split(',');if(sp[0]===dim){build(+q[0],+q[1]);nb++}else NET.stale[sp[0]].add(sp[1])}
 if(now<NET.sendAt)return;NET.sendAt=now+(count>4?200:120);
 // blocks changed on this device since the last send
 let made=0;
 scan:for(const k of NET.nd){
  const sp=k.split(':'),cc=sp[1].split(','),cx=+cc[0],cz=+cc[1],A=worlds[sp[0]],S=NET.shadow[sp[0]],di=DIMS.indexOf(sp[0]);
  for(let x=cx*CS;x<Math.min(W,(cx+1)*CS);x++)for(let z=cz*CS;z<Math.min(D,(cz+1)*CS);z++)for(let y=0;y<H;y++){const i=I(x,y,z);
   if(A[i]!==S[i]){if(made>=80)break scan;S[i]=A[i];NET.ev.push([++NET.q,'b',di,i,A[i],now]);made++}}
  NET.nd.delete(k);
 }
 NET.ev=NET.ev.filter(e=>now-e[5]<3000).slice(NET.bulk?-60:-120);
 // the party starter sends their whole world to anyone who has just joined
 if(NET.host){
  if(wants&&!NET.bulk){saveGame();const L=[];for(const k in CHD){const di=DIMS.indexOf(k.split(':')[0]),q=CHD[k];if(di<0||!Array.isArray(q))continue;for(let j=0;j+1<q.length;j+=2)L.push(di,q[j])}NET.bulk={L,pos:0,seq:0,n:Math.ceil(L.length/2/100)};NET.bring=[]}
  if(NET.bulk&&!wants){NET.bulk=null;NET.bring=[]}
  if(NET.bulk&&NET.bulk.n>0){const b=NET.bulk,out=[];for(let j=0;j<100&&b.pos<b.L.length;j++,b.pos+=2){const di=b.L[b.pos],i=b.L[b.pos+1];out.push(di,i,worlds[DIMS[di]][i])}
   NET.bring.push([b.seq++,out]);NET.bring=NET.bring.slice(-2);if(b.pos>=b.L.length){b.pos=0;b.seq=0}}
 }
 const st={v:1,h:NET.host?1:0,n:NET.name,p:[+P.x.toFixed(2),+P.y.toFixed(2),+P.z.toFixed(2),+P.yaw.toFixed(2)],d:DIMS.indexOf(dim),ev:NET.ev.map(e=>e.slice(0,5))};
 if(NET.host){st.w=+worldT.toFixed(2);st.c=creative?1:0;if(NET.bulk){st.bn=NET.bulk.n;st.bk=NET.bring}}
 if(NET.need)st.nd=1;
 const key=JSON.stringify(st);if(key===NET.lastKey&&now-NET.lastSend<3000)return;NET.lastKey=key;NET.lastSend=now;
 if(tr.set(st)===false){NET.bring=NET.bring.slice(-1);NET.ev=NET.ev.slice(-30)}
}
const mparty=document.getElementById('mparty'),pchip=document.getElementById('pchip');
function renderParty(){
 let h='';
 if(NET.on)h='Party code<br><b>'+NET.code+'</b><br>'+NET.count+(NET.count===1?' player':' players')+(NET.host?'<br>Friends type this code to join your world.':(NET.need?'<br>Loading the world...':''))+"<div class='row'><button class='sm' data-p='leave'>Leave party</button></div>";
 else h="Play with friends"+(NET.status?'<br>'+NET.status:'')+"<div class='row'><button class='sm' data-p='start'>Start a party</button></div><div class='row'><input id='pcode' maxlength='4' placeholder='CODE' autocomplete='off' autocapitalize='characters' spellcheck='false'><button class='sm' data-p='join'>Join</button></div>";
 mparty.innerHTML=h;
 const inp=document.getElementById('pcode');if(inp){for(const ev of['keydown','keyup','keypress'])inp.addEventListener(ev,e=>{e.stopPropagation();if(ev==='keydown'&&e.key==='Enter')netJoin()})}
}
function netJoin(){const inp=document.getElementById('pcode'),code=String(inp&&inp.value||'').toUpperCase().replace(/[^A-Z0-9]/g,'');
 if(code.length!==4){NET.status='Type the 4-character code.';renderParty();return}
 saveGame();location.href=location.pathname+'?party='+code+(FAKENET?'&fakenet=1':'')}
mparty.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const a=b.getAttribute('data-p');
 if(a==='start'){const L='ABCDEFGHJKLMNPQRSTUVWXYZ',N2='23456789',r=s=>s[(Math.random()*s.length)|0];netStart(r(L)+r(N2)+r(L)+r(L),true)}
 else if(a==='join')netJoin();else if(a==='leave')netLeave()});
setInterval(()=>{if(NET.on){pchip.style.display='block';pchip.textContent='Party '+NET.code+' · '+NET.count+(NET.count===1?' player':' players')+(NET.need?' · loading':'');if(menuOpen)renderPartyIfChanged()}else pchip.style.display='none'},1000);
let partyShown='';function renderPartyIfChanged(){const k=NET.code+NET.count+NET.need;if(k!==partyShown&&!document.getElementById('pcode')){partyShown=k;renderParty()}}
renderParty();if(GUEST)netStart(PARTY,false);
"""
rep("let sprint=false,lastW=0;",NETJS+"let sprint=false,lastW=0;")
rep("survUpdate(dt);updateSky(dt);","survUpdate(dt);updateSky(dt);netUpdate();")
rep("document.getElementById('mback').onclick=()=>{saveGame();location.href='../'};","document.getElementById('mback').onclick=()=>{saveGame();if(NET&&NET.tr)NET.tr.leave();location.href='../'};")

# ================= 100 more blocks (ids 361-460): 5 new patterns x 20 colours =================
rep("const atlasTex=new THREE.CanvasTexture(AT);","""// 100 more blocks (ids 361-460 use tiles id+16): 5 new patterns x 20 colours
const CN2=CN.concat([['Coral',[240,128,110]],['Mint',[150,225,190]],['Dune',[214,190,140]],['Plum',[110,50,100]],['Storm',[84,96,116]]]),PN2=['Planks','Shingles','Pillar','Mosaic','Polished'];
const PF2=[
 b=>(x,y,n,j)=>sh(b,((y%4===3)?.62:(((x+((y>>2)%2)*8)%16===0)?.72:1))+j*.06),
 b=>(x,y,n,j)=>{const o=((y>>2)%2)*4,e=(y%4===3)||((x+o)%8===0);return sh(b,(e?.58:1-(y%4)*.07)+j*.05)},
 b=>(x,y,n,j)=>sh(b,((x%8===0||x%8===7)?.6:(x%8===3||x%8===4)?1.15:.92)+((y===0||y===15)?-.25:0)+j*.04),
 b=>(x,y,n,j)=>{const c=rn(90,x>>2,y>>2),e=(x%4===0||y%4===0);return sh(b,(e?.5:.7+c*.6)+j*.04)},
 b=>(x,y,n,j)=>{const e=(x===0||y===0||x===15||y===15),g=(x+y===6||x+y===7||x+y===22);return sh(b,(e?.7:g?1.25:1)+j*.025)}
];
PN2.forEach((p,pi)=>CN2.forEach((c,ci)=>{const id=361+pi*20+ci;NAMES[id]=c[0]+' '+p;tx(id+16,PF2[pi](c[1]))}));
const atlasTex=new THREE.CanvasTexture(AT);""")
rep("PAL.push(357,358,9,11,1040,1041,1042);","PAL.push(357,358,9,11,1040,1041,1042);for(let b=361;b<=460;b++)PAL.push(b);")

# ================= look: leaves you can see through, crack marks, break particles, pixel font, title screen =================
rep("else if(t===6){if(n>.82){r=22;g=70;b=24}else{","else if(t===6){if(n>.87){continue}else if(n>.74){r=22;g=70;b=24}else{")
rep("const leafT=(t,c,d)=>tx(t,(x,y,n,j)=>n>.82?d:[c[0]+j*18,c[1]+j*26,c[2]+j*16]);","const leafT=(t,c,d)=>tx(t,(x,y,n,j)=>n>.87?null:n>.74?d:[c[0]+j*18,c[1]+j*26,c[2]+j*16]);")
rep("const TRN={9:1,11:1,12:1,22:1,41:1,","const TRN={5:1,165:1,166:1,167:1,168:1,9:1,11:1,12:1,22:1,41:1,")
rep("const crackM=new THREE.Mesh(new THREE.BoxGeometry(1.01,1.01,1.01),new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:0,depthWrite:false}));",
"""const crackTex=(()=>{const out=[],pts=[];let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 for(let k=0;k<5;k++){for(let w=0;w<3;w++){let x=7+((rnd()*3)|0),y=7+((rnd()*3)|0);for(let st=0;st<5+k*2;st++){pts.push([x,y]);const a=rnd();if(a<.25)x++;else if(a<.5)x--;else if(a<.75)y++;else y--;x=Math.max(0,Math.min(15,x));y=Math.max(0,Math.min(15,y))}}
  const c=document.createElement('canvas');c.width=c.height=16;const g=c.getContext('2d');g.fillStyle='rgba(0,0,0,.78)';pts.forEach(q=>g.fillRect(q[0],q[1],1,1));
  const t=new THREE.CanvasTexture(c);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;out.push(t)}
 return out})();
const crackM=new THREE.Mesh(new THREE.BoxGeometry(1.012,1.012,1.012),new THREE.MeshBasicMaterial({map:crackTex[0],transparent:true,opacity:1,depthWrite:false,alphaTest:.05}));
// little chips that fly off a block when it breaks
const chips=[],chipGeo=new THREE.BoxGeometry(.11,.11,.11),chipCol={};
function chipColor(id){if(chipCol[id])return chipCol[id];const ti=tile(id,0),d=actx.getImageData((ti%32)*16,Math.floor(ti/32)*16,16,16).data;let r=0,g=0,b=0,n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>10){r+=d[i];g+=d[i+1];b+=d[i+2];n++}n=n||1;return chipCol[id]=new THREE.MeshBasicMaterial({color:new THREE.Color(r/n/255,g/n/255,b/n/255)})}
function burst(x,y,z,id){if(!id)return;const m=chipColor(id);for(let i=0;i<9&&chips.length<70;i++){const o=new THREE.Mesh(chipGeo,m);o.position.set(x+.2+Math.random()*.6,y+.2+Math.random()*.6,z+.2+Math.random()*.6);scene.add(o);chips.push({o,vx:(Math.random()-.5)*3,vy:1.5+Math.random()*2.5,vz:(Math.random()-.5)*3,t:.55+Math.random()*.25})}}
function updateChips(dt){for(let i=chips.length-1;i>=0;i--){const c=chips[i];c.t-=dt;c.vy-=14*dt;c.o.position.x+=c.vx*dt;c.o.position.y+=c.vy*dt;c.o.position.z+=c.vz*dt;if(c.t<=0){scene.remove(c.o);chips.splice(i,1)}}}""")
rep("crackM.material.opacity=mine.p*.65}","crackM.material.map=crackTex[Math.max(0,Math.min(4,(mine.p*5)|0))]}")
rep(" const id=get(x,y,z),it=cur(),ok=canHarvest(id,it);\n B[I(x,y,z)]=0;"," const id=get(x,y,z),it=cur(),ok=canHarvest(id,it);\n B[I(x,y,z)]=0;burst(x,y,z,id);")
rep(" updateHand(dt);\n renderer.render(scene,cam);"," updateHand(dt);updateChips(dt);\n renderer.render(scene,cam);")
rep("/* ---- Vilasi Blocks look: square, chunky, pixel-style interface ---- */","""@font-face{font-family:"VB Pixel";font-weight:400;font-display:swap;src:url(../fonts/silkscreen-400.woff2) format("woff2")}
@font-face{font-family:"VB Pixel";font-weight:700;font-display:swap;src:url(../fonts/silkscreen-700.woff2) format("woff2")}
/* ---- Vilasi Blocks look: square, chunky, pixel-style interface ---- */""")
s=s.replace('"Courier New",ui-monospace,Menlo,monospace','"VB Pixel","Courier New",ui-monospace,Menlo,monospace').replace('"Courier New",ui-monospace,monospace','"VB Pixel","Courier New",ui-monospace,monospace')
rep("#tc{display:none}\n.touch #tc{display:block}","""#mmenu.title{background-size:64px 64px;image-rendering:pixelated}
#mmenu.title #mpanel{background:none;border:0;box-shadow:none}
#mmenu.title #mpanel h2{font-size:clamp(30px,7vw,58px);line-height:1;margin:0 0 18px;color:#f1f1f1;letter-spacing:2px;text-shadow:0 4px 0 #6b6b6b,0 8px 0 #1b1b1b,0 12px 14px rgba(0,0,0,.6)}
#mmenu.title #mcur{font-size:14px;opacity:.9;margin-bottom:16px}
#help,#name,.lbl,.cnt,#pchip,#tTip,#mparty{letter-spacing:.3px}
#tc{display:none}
.touch #tc{display:block}""")
# title screen: the menu opens first, over a tiled dirt background
rep("renderParty();if(GUEST)netStart(PARTY,false);","""renderParty();if(GUEST)netStart(PARTY,false);
// title screen: shown first, over a tiled background made from the dirt block
mm.style.backgroundImage='linear-gradient(rgba(0,0,0,.6),rgba(0,0,0,.6)),url('+tileURL(2)+')';mm.style.backgroundSize='64px 64px';
let titleUp=false;
if(!GUEST){titleUp=true;mm.classList.add('title');menuOpen=true;menuAt=performance.now();mm.style.display='flex';document.getElementById('mres').textContent='Play';document.getElementById('mcur').textContent=SAVED?'Your world is saved on this device':'A new world is ready';help.style.display='none'}
else mm.style.backgroundImage='none';""")
rep("function hideMenu(lock){menuOpen=false;mm.style.display='none';","function hideMenu(lock){menuOpen=false;mm.style.display='none';if(titleUp){titleUp=false;mm.classList.remove('title');mm.style.backgroundImage='none';document.getElementById('mres').textContent='Back to Game';if(!document.body.classList.contains('touch'))help.style.display='block'}")
rep("function showMenu(){menuOpen=true;","function showMenu(){if(titleUp)return;menuOpen=true;")

# ================= saving: the list of changed blocks is kept up to date even when nothing is written to this device =================
rep("function saveGame(){\n if(noSave)return;\n try{\n  for(const k of dirtyCh){","function diffChunks(){\n  for(const k of dirtyCh){")
rep("  dirtyCh.clear();\n  localStorage.setItem(SAVE_KEY,","  dirtyCh.clear();\n}\nfunction saveGame(){\n try{diffChunks();if(noSave)return;\n  localStorage.setItem(SAVE_KEY,")

# ================= party: public server, and animals and night monsters shared by everyone =================
rep("NET.ev.push([++NET.q,'b',di,i,A[i],now]);","NET.ev.push({t:now,d:[++NET.q,'b',di,i,A[i]]});")
rep("NET.ev=NET.ev.filter(e=>now-e[5]<3000)","NET.ev=NET.ev.filter(e=>now-e.t<3000)")
rep("ev:NET.ev.map(e=>e.slice(0,5))};","ev:NET.ev.map(e=>e.d)};")
rep("if(e[1]==='b')netApply(e[2],e[3],e[4])}NET.last[id]=lq;","if(e[1]==='b')netApply(e[2],e[3],e[4]);else netEvent(id,e)}NET.last[id]=lq;\n   if(!NET.host&&p.h&&Array.isArray(p.en))netEntities(p.en);")
rep("let netLast=performance.now();","""const PUBCODE='PUB1';let entGuest=false;NET.pub=PARTY===PUBCODE;NET.eidN=0;NET.enAt=0;NET.enL=[];
function netEmit(d){if(NET.on)NET.ev.push({t:performance.now(),d:[++NET.q].concat(d)})}
// things other players ask the host to do: hit an animal or monster, hatch an egg; and item drops handed to whoever earned them
function netEvent(from,e){
 const t=e[1];
 if(t==='g'){if(e[2]===NET.tr.id&&(NAMES[e[3]]||ITEMN[e[3]]))addItem(e[3]|0,Math.max(1,Math.min(8,e[4]|0)))}
 else if(NET.host&&dim==='over'){
  if(t==='h'){const id=e[2],dmg=Math.max(0,Math.min(20,+e[3]||0)),av=NET.av.get(from),ax=av?av.x:P.x,az=av?av.z:P.z,c=cows.find(o=>o.eid===id);
   if(c){c.hp-=dmg;c.flee=3;c.a=Math.atan2(c.x-ax,c.z-az);if(c.hp<=0){scene.remove(c.g);cows.splice(cows.indexOf(c),1);if(!e[4])netEmit(['g',from,AKIND[c.k||'cow'].drop,c.k==='chick'?1:1+((Math.random()*2)|0)])}}
   else{const m=mobs.find(o=>o.eid===id);if(m){m.hp-=dmg;m.killer=from;const a=Math.atan2(m.x-ax,m.z-az);m.kx=Math.sin(a)*7;m.kz=Math.cos(a)*7}}}
  else if(t==='s'){const k=['cow','pig','chick'][e[2]|0],x=+e[3],y=+e[4],z=+e[5];if(k&&inb(Math.floor(x),Math.floor(y),Math.floor(z)))spawnAnimal(k,x,y,z)}
 }
}
// everyone except the host draws the host's animals and monsters instead of running their own
function netEntities(L){
 const seen=new Set();
 for(const q of L){if(!Array.isArray(q))continue;const kind=q[0]|0,id=q[1];seen.add(id);
  let c=(kind===3?mobs:cows).find(o=>o.eid===id);
  if(!c){
   if(kind===3){const o=mkMob();scene.add(o.g);c={g:o.g,legs:o.legs,x:+q[2],y:+q[3],z:+q[4],a:+q[5]||0,hp:20,kx:0,kz:0,atk:1,ph:0,burned:false};mobs.push(c)}
   else c=spawnAnimal(['cow','pig','chick'][kind]||'cow',+q[2],+q[3],+q[4],+q[5]||0);
   c.eid=id}
  c.tx=+q[2];c.ty=+q[3];c.tz=+q[4];c.ta=+q[5]||0}
 for(let i=cows.length-1;i>=0;i--)if(!seen.has(cows[i].eid)){scene.remove(cows[i].g);cows.splice(i,1)}
 for(let i=mobs.length-1;i>=0;i--)if(!seen.has(mobs[i].eid)){scene.remove(mobs[i].g);mobs.splice(i,1)}
}
let netLast=performance.now();""")
rep(" NET.count=count;\n if(hostP){"," NET.count=count;\n"
""" if(NET.pub){ // public server: no fixed owner; the loaded player with the lowest id runs the world, and the next one takes over if they leave
  let best=NET.need?null:tr.id;for(const [id,o] of tr.others){const p=o.p;if(p&&p.v===1&&!p.nd&&(best===null||id<best))best=id}
  const was=NET.host;NET.host=best===tr.id;
  if(NET.host&&!was){let mx=0;for(const c of cows)mx=Math.max(mx,c.eid||0);for(const m of mobs)mx=Math.max(mx,m.eid||0);NET.eidN=mx;for(const c of cows){c.tt=c.tt||1;c.flee=0}}
  if(NET.need&&best===null&&now-NET.joinedAt>3500){NET.need=false;NET.modeSet=true;msg('You are the first one here · build something!')}
  if(count>9&&now-NET.joinedAt<6000&&!NET.full){NET.full=true;msg('The public server is full right now');setTimeout(netLeave,2500)}
  hostP=null;if(best&&best!==tr.id){const o=tr.others.get(best);if(o)hostP=o.p}
 }
 entGuest=!NET.host;
 if(hostP){""")
rep("}else if(!NET.host&&!NET.warned&&now-(NET.hostSeen||NET.joinedAt)>13000){NET.warned=true;","}else if(!NET.pub&&!NET.host&&!NET.warned&&now-(NET.hostSeen||NET.joinedAt)>13000){NET.warned=true;")
rep(" if(NET.host){st.w=+worldT.toFixed(2);st.c=creative?1:0;if(NET.bulk){st.bn=NET.bulk.n;st.bk=NET.bring}}",
""" if(NET.host){st.w=+worldT.toFixed(2);st.c=creative?1:0;if(NET.bulk){st.bn=NET.bulk.n;st.bk=NET.bring}
  if(dim==='over'&&now>NET.enAt){NET.enAt=now+330;for(const c of cows)if(!c.eid)c.eid=++NET.eidN;for(const m of mobs)if(!m.eid)m.eid=++NET.eidN;
   NET.enL=cows.map(c=>[c.k==='pig'?1:c.k==='chick'?2:0,c.eid,+c.x.toFixed(1),+c.y.toFixed(1),+c.z.toFixed(1),+(c.a%6.2832).toFixed(1)]).concat(mobs.map(m=>[3,m.eid,+m.x.toFixed(1),+m.y.toFixed(1),+m.z.toFixed(1),+(m.a%6.2832).toFixed(1)]))}
  st.en=NET.enL}""")
rep("NET.bring.push([b.seq++,out]);","NET.bring.push([b.seq++,out]);") 
rep("for(let j=0;j<100&&b.pos<b.L.length;j++,b.pos+=2)","for(let j=0;j<80&&b.pos<b.L.length;j++,b.pos+=2)")
rep("n:Math.ceil(L.length/2/100)};","n:Math.ceil(L.length/2/80)};")
rep(" if(NET.tr)NET.tr.leave();NET.on=false;NET.tr=null;"," if(NET.tr)NET.tr.leave();NET.on=false;entGuest=false;NET.tr=null;")
rep("  NET.status='';NET.joinedAt=performance.now();NET.on=true;renderParty();\n  msg(host?'Party started · the code is '+code:'Joined party '+code+' · loading the world');",
    "  NET.status='';NET.joinedAt=performance.now();NET.on=true;renderParty();\n  if(NET.pub){creative=true;document.getElementById('hearts').style.display='none';document.getElementById('food').style.display='none';renderHB()}\n  msg(NET.pub?'Public server · everyone builds here':host?'Party started · the code is '+code:'Joined party '+code+' · loading the world');")
rep(" if(NET.on)h='Party code<br><b>'+NET.code+'</b><br>'+NET.count+(NET.count===1?' player':' players')+(NET.host?'<br>Friends type this code to join your world.':(NET.need?'<br>Loading the world...':''))+",
    " if(NET.on&&NET.pub)h='<b>PUBLIC</b><br>'+NET.count+(NET.count===1?' player':' players')+(NET.need?'<br>Loading the world...':'<br>Anyone can join. No chat. Names are hidden.')+\"<div class='row'><button class='sm' data-p='leave'>Leave the public server</button></div>\";\n"
    " else if(NET.on)h='Party code<br><b>'+NET.code+'</b><br>'+NET.count+(NET.count===1?' player':' players')+(NET.host?'<br>Friends type this code to join your world.':(NET.need?'<br>Loading the world...':''))+")
rep("<button class='sm' data-p='join'>Join</button></div>\";","<button class='sm' data-p='join'>Join</button></div><div class='row'><button class='sm' data-p='pub'>Public server</button></div>\";")
rep(" else if(a==='join')netJoin();else if(a==='leave')netLeave()});"," else if(a==='join')netJoin();else if(a==='pub'){saveGame();location.href=location.pathname+'?party='+PUBCODE+(FAKENET?'&fakenet=1':'')}else if(a==='leave')netLeave()});")
rep("pchip.textContent='Party '+NET.code+' · '","pchip.textContent=(NET.pub?'Public server':'Party '+NET.code)+' · '")
# animals: guests follow the host's animals
rep("  c.g.visible=dim==='over';if(dim!=='over')continue;\n  c.cd-=dt;c.tt-=dt;c.flee-=dt;",
"""  c.g.visible=dim==='over';if(dim!=='over')continue;
  if(entGuest){const k=Math.min(1,dt*8),ox=c.x,oz=c.z;
   if(c.tx!=null){c.x+=(c.tx-c.x)*k;c.y+=(c.ty-c.y)*k;c.z+=(c.tz-c.z)*k;let da=c.ta-c.a;da=((da+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;c.a+=da*k}
   const v=Math.hypot(c.x-ox,c.z-oz)/Math.max(dt,.001);c.ph+=Math.min(v,4)*dt*4;c.legs.forEach((l,i)=>l.rotation.x=v>.3?Math.sin(c.ph+((i===0||i===3)?0:Math.PI))*.6:0);
   c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=c.a;continue}
  c.cd-=dt;c.tt-=dt;c.flee-=dt;""")
# monsters: no local spawning for guests; the host's monsters chase the nearest player
rep("function updateMobs(dt,L){\n if(dim==='over'){","function updateMobs(dt,L){\n if(dim==='over'&&!entGuest){")
rep("  if(L>.6){m.hp-=4*dt;m.burned=true}\n  const dx=P.x-m.x,dz=P.z-m.z,dist=Math.hypot(dx,dz);",
"""  if(entGuest){const k=Math.min(1,dt*8),ox=m.x,oz=m.z;
   if(m.tx!=null){m.x+=(m.tx-m.x)*k;m.y+=(m.ty-m.y)*k;m.z+=(m.tz-m.z)*k;let da=m.ta-m.a;da=((da+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;m.a+=da*k}
   const v=Math.hypot(m.x-ox,m.z-oz)/Math.max(dt,.001);m.ph+=Math.min(v,4)*dt*4;m.legs.forEach((l,j)=>l.rotation.x=v>.3?Math.sin(m.ph+(j?Math.PI:0))*.6:0);
   if(Math.hypot(P.x-m.x,P.z-m.z)<1.4&&Math.abs(P.y-m.y)<1.6){m.atk-=dt;if(m.atk<=0){m.atk=1;damageP(3,m.x,m.z)}}else m.atk=Math.min(m.atk,.5);
   m.g.position.set(m.x,m.y,m.z);m.g.rotation.y=m.a;continue}
  if(L>.6){m.hp-=4*dt;m.burned=true}
  let dx=P.x-m.x,dz=P.z-m.z,dist=Math.hypot(dx,dz);const dMe=dist,dyMe=Math.abs(P.y-m.y);
  if(NET&&NET.on)for(const [,a] of NET.av){if(a.d!==0)continue;const ex=a.x-m.x,ez=a.z-m.z,ed=Math.hypot(ex,ez);if(ed<dist){dx=ex;dz=ez;dist=ed}}""")
rep("if(m.hp<=0&&!m.burned){if(Math.random()<.35)addItem(1001,1);if(Math.random()<.2)addItem(1032,1)}continue}","if(m.hp<=0&&!m.burned){const gv=(id,n)=>{if(m.killer&&NET&&NET.on)netEmit(['g',m.killer,id,n]);else addItem(id,n)};if(Math.random()<.35)gv(1001,1);if(Math.random()<.2)gv(1032,1)}continue}")
rep("  if(dist<1.4&&Math.abs(P.y-m.y)<1.6){m.atk-=dt;if(m.atk<=0){m.atk=1;damageP(3,m.x,m.z)}}else m.atk=Math.min(m.atk,.5);\n  m.ph+=sp*dt*4;","  if(dMe<1.4&&dyMe<1.6){m.atk-=dt;if(m.atk<=0){m.atk=1;damageP(3,m.x,m.z)}}else m.atk=Math.min(m.atk,.5);\n  m.ph+=sp*dt*4;")
rep(" else if(kind==='cow'){best.hp-=dmg;best.flee=3;"," else if(entGuest&&dim==='over'){if(best.eid)netEmit(['h',best.eid,dmg,creative?1:0]);if(kind==='cow')animalSound(best)}\n else if(kind==='cow'){best.hp-=dmg;best.flee=3;")
rep("  animalSound(spawnAnimal(['cow','pig','chick'][c.id-1040],ex+.5,ey,ez+.5,P.yaw+Math.PI));swingT=.25;","  if(entGuest)netEmit(['s',c.id-1040,ex+.5,ey,ez+.5]);else animalSound(spawnAnimal(['cow','pig','chick'][c.id-1040],ex+.5,ey,ez+.5,P.yaw+Math.PI));swingT=.25;")

# public server: the player who has been there longest runs the world (not simply the lowest id), so the host does not change every time someone joins
rep("  let best=NET.need?null:tr.id;for(const [id,o] of tr.others){const p=o.p;if(p&&p.v===1&&!p.nd&&(best===null||id<best))best=id}",
    "  let best=NET.need?null:tr.id,bj=NET.need?Infinity:NET.jt;for(const [id,o] of tr.others){const p=o.p;if(!p||p.v!==1||p.nd)continue;const j=+p.j||0;if(best===null||j<bj||(j===bj&&id<best)){best=id;bj=j}}")
rep(" if(NET.need)st.nd=1;"," if(NET.need)st.nd=1;if(NET.pub)st.j=NET.jt;")
rep("const PUBCODE='PUB1';let entGuest=false;","const PUBCODE='PUB1';let entGuest=false;NET.jt=Date.now();")

# ================= Q drops the held item; players can hit each other in parties and servers =================
DROPJS = r"""// ---- dropped items: Q throws the held item on the ground; walk over it to pick it up ----
const drops=[];let dropN=0;
function itemMesh(id){
 if(id>=1000){let t=itemTexCache[id];if(!t){const im=new Image();t=itemTexCache[id]=new THREE.Texture(im);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;im.onload=()=>{t.needsUpdate=true};im.src=ico(id)}
  return new THREE.Mesh(new THREE.PlaneGeometry(.42,.42),new THREE.MeshBasicMaterial({map:t,transparent:true,alphaTest:.3,side:THREE.DoubleSide}))}
 const p=[],c=[],u=[],ix=[];let n=0;
 for(let f=0;f<6;f++){const F=FACES[f],ti=tile(id,f),tc=ti%32,tr=Math.floor(ti/32),u0=tc/32+.0003,u1=(tc+1)/32-.0003,v1=1-tr/32-.0003,v0=1-(tr+1)/32+.0003,UV=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]];
  F.c.forEach((q,j)=>{p.push(q[0]-.5,q[1]-.5,q[2]-.5);c.push(F.s,F.s,F.s);u.push(UV[j][0],UV[j][1])});ix.push(n,n+1,n+2,n,n+2,n+3);n+=4}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);
 const m=new THREE.Mesh(g,handMat);m.scale.setScalar(.28);return m;
}
function spawnDrop(key,id,n,x,y,z,vx,vz,dn,u,mineD){
 id|=0;n=Math.max(1,Math.min(64,n|0));if(!(NAMES[id]||ITEMN[id])||drops.some(d=>d.key===key))return;
 while(drops.length>=60){const o=drops.shift();scene.remove(o.m)}
 const m=itemMesh(id);scene.add(m);drops.push({key,id,n,u:u|0,x:+x,y:+y,z:+z,vx:+vx||0,vy:2.5,vz:+vz||0,t:0,dim:dn,m,mine:!!mineD});
}
function removeDrop(key){const i=drops.findIndex(d=>d.key===key);if(i<0)return;const d=drops[i];scene.remove(d.m);if(d.id<1000)d.m.geometry.dispose();drops.splice(i,1)}
function dropHeld(all){
 if(invOpen||menuOpen)return;const c=cur();if(!c)return;const n=all?c.n:1,id=c.id,u=c.u||0;
 if(!creative){c.n-=n;if(c.n<=0)SI[hsel-1]=null}renderHB();swingT=.25;
 const d=new THREE.Vector3(0,0,-1).applyEuler(cam.rotation),key=((NET&&NET.tr)?NET.tr.id:'me')+':'+(++dropN),x=P.x+d.x*.5,y=P.y+1.3,z=P.z+d.z*.5,vx=d.x*4.5,vz=d.z*4.5;
 spawnDrop(key,id,n,x,y,z,vx,vz,dim,u,true);
 netEmit(['d',key,id,n,+x.toFixed(2),+y.toFixed(2),+z.toFixed(2),+vx.toFixed(1),+vz.toFixed(1),DIMS.indexOf(dim),u]);
}
function updateDrops(dt){
 for(let i=drops.length-1;i>=0;i--){const d=drops[i];d.t+=dt;d.m.visible=d.dim===dim;
  if(d.t>300||d.y<-30){removeDrop(d.key);continue}
  if(d.dim!==dim)continue;
  d.vy-=18*dt;let ny=d.y+d.vy*dt;
  if(d.vy<=0&&solid(Math.floor(d.x),Math.floor(ny-.2),Math.floor(d.z))){ny=Math.floor(ny-.2)+1.2;d.vy=0;d.vx*=Math.pow(.02,dt);d.vz*=Math.pow(.02,dt)}
  const nx=d.x+d.vx*dt,nz=d.z+d.vz*dt;if(!solid(Math.floor(nx),Math.floor(ny),Math.floor(nz))){d.x=nx;d.z=nz}else d.vx=d.vz=0;d.y=ny;
  d.m.position.set(d.x,d.y+Math.sin(d.t*3)*.05,d.z);d.m.rotation.y+=dt*1.6;
  if(d.t>(d.mine?1.5:.5)&&!invOpen&&Math.hypot(P.x-d.x,P.y+.7-d.y,P.z-d.z)<1.4){
   const left=creative?0:addItem(d.id,d.n,d.u);
   if(left<d.n){if(left>0)d.n=left;else{netEmit(['u',d.key]);removeDrop(d.key)}}}
 }
}
addEventListener('keydown',e=>{if(e.code==='KeyQ'&&!e.repeat)dropHeld(e.shiftKey)});
"""
rep("let sprint=false,lastW=0;",DROPJS+"let sprint=false,lastW=0;")
rep(" updateHand(dt);updateChips(dt);"," updateHand(dt);updateChips(dt);updateDrops(dt);")
rep("<br>E: inventory & crafting","<br>E: inventory & crafting · Q: drop the item in your hand")
rep('<button class="tb" id="tInv">Items</button>','<button class="tb" id="tInv">Items</button><button class="tb" id="tDrop">Drop</button>')
rep("#tMenu{right:calc(86px + env(safe-area-inset-right,0px));top:calc(12px + env(safe-area-inset-top,0px))}","#tMenu{right:calc(86px + env(safe-area-inset-right,0px));top:calc(12px + env(safe-area-inset-top,0px))}\n#tDrop{right:calc(160px + env(safe-area-inset-right,0px));top:calc(12px + env(safe-area-inset-top,0px))}")
rep(" tb('tInv',()=>toggleInv());"," tb('tInv',()=>toggleInv());\n tb('tDrop',()=>dropHeld(false));")
# shared drops and player-versus-player hits travel as party events
rep("function netEvent(from,e){\n const t=e[1];","""function netEvent(from,e){
 const t=e[1];
 if(t==='d'){spawnDrop(String(e[2]),e[3],e[4],e[5],e[6],e[7],e[8],e[9],DIMS[e[10]|0]||'over',e[11],false);return}
 if(t==='u'){removeDrop(String(e[2]));return}
 if(t==='p'){if(e[2]===NET.tr.id){const av=NET.av.get(from);if(av&&DIMS[av.d]===dim)damageP(Math.max(1,Math.min(10,+e[3]||1)),av.x,av.z)}return}""")
rep(" if(dim==='end'&&!dr.dead)for(const s of segs)test(s.p.x,s.p.y,s.p.z,s.r+.4,s,'dr');\n if(!best)return false;",
    " if(dim==='end'&&!dr.dead)for(const s of segs)test(s.p.x,s.p.y,s.p.z,s.r+.4,s,'dr');\n"
    " if(NET&&NET.on)for(const [pid,av] of NET.av){if(DIMS[av.d]===dim)test(av.x,av.y+1,av.z,.75,{pid,av},'pl')}\n if(!best)return false;")
rep(" if(kind==='dr')hitDragon(dmg*1.2);\n"," if(kind==='pl'){netEmit(['p',best.pid,Math.min(10,dmg)]);best.av.hurt=.3}\n else if(kind==='dr')hitDragon(dmg*1.2);\n")
rep("  let gone=a.life<=0||solid(Math.floor(q.x),Math.floor(q.y),Math.floor(q.z));\n  if(!gone&&end&&!dr.dead)for(const s of segs)",
    "  let gone=a.life<=0||solid(Math.floor(q.x),Math.floor(q.y),Math.floor(q.z));\n"
    "  if(!gone&&NET&&NET.on)for(const [pid,av] of NET.av){if(DIMS[av.d]===dim&&Math.hypot(q.x-av.x,q.y-(av.y+1),q.z-av.z)<.85){netEmit(['p',pid,4]);av.hurt=.3;gone=true;break}}\n"
    "  if(!gone&&end&&!dr.dead)for(const s of segs)")
rep("  a.g.position.set(a.x,a.y,a.z);a.g.rotation.y=a.yaw+Math.PI;a.g.visible=DIMS[a.d]===dim;","  a.hurt=Math.max(0,(a.hurt||0)-dt);a.g.position.set(a.x,a.y+(a.hurt>0?Math.sin(a.hurt/.3*Math.PI)*.25:0),a.z);a.g.rotation.y=a.yaw+Math.PI+(a.hurt>0?Math.sin(a.hurt*40)*.25:0);a.g.visible=DIMS[a.d]===dim;")

# ================= upgraded animals and night monsters (our own designs) =================
CREATJS = r"""// ---- upgraded animals and night monsters (original designs): heads that nod, tails that wag, babies, and two kinds of monster ----
const lam=c=>new THREE.MeshLambertMaterial({color:c});
const PART=(par,w,h,l,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,l),m);o.position.set(x,y,z);par.add(o);return o};
function legsOf(g,list,w,h,m,hoof){const legs=[];for(const [lx,lz] of list){const pv=new THREE.Group();pv.position.set(lx,h,lz);g.add(pv);PART(pv,w,h,w,m,0,-h/2,0);if(hoof)PART(pv,w+.02,.1,w+.02,hoof,0,-h+.05,0);legs.push(pv)}return legs}
function mkCow2(){
 const g=new THREE.Group();
 PART(g,.9,.8,1.5,cm.w,0,1.02,0);PART(g,.94,.42,.5,cm.b,0,1.16,-.35);PART(g,.6,.06,.5,cm.b,.1,1.44,.25);PART(g,.05,.36,.4,cm.b,.46,.95,.3);PART(g,.05,.3,.4,cm.b,-.46,1.1,.05);PART(g,.36,.12,.3,cm.p,0,.58,-.3);
 const head=new THREE.Group();head.position.set(0,1.3,.78);g.add(head);
 PART(head,.62,.6,.56,cm.w,0,0,.2);PART(head,.66,.22,.34,cm.b,0,.2,.12);PART(head,.46,.26,.14,cm.p,0,-.16,.52);
 PART(head,.07,.08,.02,cm.k,-.1,-.16,.595);PART(head,.07,.08,.02,cm.k,.1,-.16,.595);PART(head,.1,.12,.02,cm.k,-.2,.04,.485);PART(head,.1,.12,.02,cm.k,.2,.04,.485);
 PART(head,.1,.26,.1,cm.h,-.29,.42,.12).rotation.z=.45;PART(head,.1,.26,.1,cm.h,.29,.42,.12).rotation.z=-.45;PART(head,.24,.12,.07,cm.b,-.42,.16,.08).rotation.z=.25;PART(head,.24,.12,.07,cm.b,.42,.16,.08).rotation.z=-.25;
 const tail=new THREE.Group();tail.position.set(0,1.3,-.76);g.add(tail);PART(tail,.08,.6,.08,cm.b,0,-.3,0);PART(tail,.14,.14,.14,cm.b,0,-.62,0);tail.rotation.x=.25;
 const legs=legsOf(g,[[.3,.52],[-.3,.52],[.3,-.52],[-.3,-.52]],.24,.62,cm.w,cm.k);
 g.userData={head,tail};return{g,legs};
}
function mkPig2(){
 const g=new THREE.Group();
 PART(g,.72,.58,1.05,pgm.b,0,.62,0);PART(g,.46,.07,.56,pgm.s,0,.945,-.05);
 const head=new THREE.Group();head.position.set(0,.74,.52);g.add(head);
 PART(head,.56,.5,.46,pgm.b,0,0,.18);PART(head,.3,.2,.12,pgm.s,0,-.08,.46);PART(head,.06,.08,.02,cm.k,-.07,-.08,.525);PART(head,.06,.08,.02,cm.k,.07,-.08,.525);
 PART(head,.08,.1,.02,cm.k,-.17,.1,.415);PART(head,.08,.1,.02,cm.k,.17,.1,.415);PART(head,.18,.2,.06,pgm.d,-.24,.28,.08).rotation.z=.5;PART(head,.18,.2,.06,pgm.d,.24,.28,.08).rotation.z=-.5;
 const tail=new THREE.Group();tail.position.set(0,.8,-.53);g.add(tail);PART(tail,.09,.09,.16,pgm.d,0,.02,-.06);PART(tail,.09,.14,.09,pgm.d,0,.1,-.12);
 const legs=legsOf(g,[[.22,.34],[-.22,.34],[.22,-.34],[-.22,-.34]],.2,.36,pgm.d);
 g.userData={head,tail};return{g,legs};
}
function mkChick2(){
 const g=new THREE.Group();
 PART(g,.4,.38,.52,ckm.b,0,.5,0);const w1=PART(g,.06,.24,.34,ckm.w,-.23,.52,0),w2=PART(g,.06,.24,.34,ckm.w,.23,.52,0);
 const tail=new THREE.Group();tail.position.set(0,.62,-.26);g.add(tail);PART(tail,.24,.22,.12,ckm.w,0,.06,-.04).rotation.x=-.5;
 const head=new THREE.Group();head.position.set(0,.74,.2);g.add(head);
 PART(head,.26,.3,.24,ckm.b,0,.1,.06);PART(head,.14,.08,.14,ckm.k,0,.08,.24);PART(head,.08,.12,.06,ckm.r,0,-.02,.2);PART(head,.07,.1,.18,ckm.r,0,.29,.06);
 PART(head,.02,.06,.05,cm.k,-.135,.14,.1);PART(head,.02,.06,.05,cm.k,.135,.14,.1);
 const legs=[];for(const lx of[.1,-.1]){const pv=new THREE.Group();pv.position.set(lx,.3,0);g.add(pv);PART(pv,.06,.3,.06,ckm.k,0,-.15,0);PART(pv,.14,.03,.18,ckm.k,0,-.285,.05);legs.push(pv)}
 g.userData={head,tail,wings:[w1,w2]};return{g,legs};
}
// night monster 1: a zombie (our own design) - a shambling, rotting grey-green walker in a torn rust-red shirt and ragged trousers, both arms held out in front, sunken eyes with an ember glow
const zm={s:lam(0x6f9a52),d:lam(0x4b6e37),t:lam(0x7e4330),u:lam(0x63291c),p:lam(0x3d3a35),f:lam(0x24221f),b:lam(0xd9d2b4),h:lam(0x2a2a22),k:lam(0x14170f),e:new THREE.MeshBasicMaterial({color:0xff8a3a})};
function mkZombie(){
 const g=new THREE.Group(),body=new THREE.Group();body.position.set(0,.74,0);body.rotation.x=.1;g.add(body);
 // torn shirt, a gap at the belly showing ribs, ragged strips hanging from the hem, one bare shoulder
 PART(body,.62,.78,.34,zm.t,0,.39,0);PART(body,.64,.14,.36,zm.u,0,.05,0);PART(body,.26,.22,.02,zm.s,.1,.3,.171);
 for(const y of[.25,.31,.37])PART(body,.2,.03,.02,zm.b,.1,y,.178);
 for(const [x,h] of[[-.24,.16],[-.1,.1],[.06,.2],[.22,.12]])PART(body,.1,h,.02,zm.u,x,-h/2,.16);
 PART(body,.16,.16,.35,zm.s,.24,.72,0);PART(body,.12,.1,.02,zm.d,-.18,.56,.171);
 const head=new THREE.Group();head.position.set(0,.78,.02);body.add(head);
 PART(head,.56,.56,.56,zm.s,0,.28,0);PART(head,.58,.1,.58,zm.h,0,.55,0);PART(head,.12,.12,.58,zm.h,-.24,.46,0);PART(head,.2,.06,.4,zm.h,.18,.48,-.08);
 PART(head,.14,.16,.02,zm.d,.2,.08,.282);PART(head,.02,.2,.2,zm.d,-.282,.22,.1);
 PART(head,.15,.12,.03,zm.k,-.13,.32,.28);PART(head,.15,.12,.03,zm.k,.13,.32,.28);PART(head,.05,.05,.035,zm.e,-.12,.31,.29);PART(head,.05,.05,.035,zm.e,.12,.31,.29);
 PART(head,.08,.06,.04,zm.d,0,.22,.29);PART(head,.26,.12,.03,zm.k,0,.08,.28);PART(head,.05,.05,.035,zm.b,-.07,.12,.285);PART(head,.05,.05,.035,zm.b,.06,.12,.285);
 // both arms held straight out in front: torn sleeve, bare rotting forearm, dark hand
 const arms=[];for(const sx of[-1,1]){const pv=new THREE.Group();pv.position.set(sx*.41,.68,0);pv.rotation.x=-1.45;body.add(pv);
  PART(pv,.21,.3,.21,sx<0?zm.t:zm.s,0,-.15,0);PART(pv,.19,.42,.19,zm.s,0,-.5,0);PART(pv,.2,.1,.2,zm.d,0,-.38,0);PART(pv,.21,.14,.21,zm.d,0,-.76,0);arms.push({pv,rx:-1.45})}
 // ragged trousers, one leg torn off at the knee, worn shoes
 const legs=[];for(const sx of[-1,1]){const pv=new THREE.Group();pv.position.set(sx*.16,.74,0);g.add(pv);
  if(sx<0){PART(pv,.27,.42,.27,zm.p,0,-.21,0);PART(pv,.24,.3,.24,zm.s,0,-.55,0)}else PART(pv,.27,.7,.27,zm.p,0,-.35,0);
  PART(pv,.28,.08,.32,zm.f,0,-.7,.03);legs.push(pv)}
 g.userData={head,arms,body};return{g,legs};
}
// night monster 2: a low, quick crawler with a plated back and glowing eyes
const cwm={b:lam(0x2f3b52),s:lam(0x4a5f86),e:new THREE.MeshBasicMaterial({color:0x7dffb0}),k:lam(0x161b28)};
function mkCrawler(){
 const g=new THREE.Group();
 PART(g,.8,.34,1.0,cwm.b,0,.42,0);PART(g,.6,.12,.7,cwm.s,0,.64,-.05);for(let i=0;i<3;i++)PART(g,.12,.16,.12,cwm.s,0,.76,-.3+i*.3);
 const head=new THREE.Group();head.position.set(0,.44,.52);g.add(head);PART(head,.56,.3,.36,cwm.b,0,0,.16);PART(head,.12,.08,.03,cwm.e,-.15,.04,.345);PART(head,.12,.08,.03,cwm.e,.15,.04,.345);PART(head,.08,.08,.2,cwm.k,-.2,-.1,.4);PART(head,.08,.08,.2,cwm.k,.2,-.1,.4);
 const legs=[];for(const [lx,lz] of [[.46,.32],[-.46,-.32],[-.46,.32],[.46,-.32]]){const pv=new THREE.Group();pv.position.set(lx,.42,lz);g.add(pv);PART(pv,.12,.44,.12,cwm.k,lx>0?.08:-.08,-.2,0).rotation.z=lx>0?-.5:.5;legs.push(pv)}
 g.userData={head};return{g,legs};
}
function mkMonster(k){return k?mkCrawler():mkZombie()}
function animAnimal(c,moving){const ud=c.g.userData,t=performance.now()/1000+c.x*.7;
 if(ud.head)ud.head.rotation.x=moving?0:(c.k==='chick'?Math.max(0,Math.sin(t*2.2))*.7:Math.sin(t*1.1)*.1+(Math.sin(t*.35)>.6?.45:0));
 if(ud.tail)ud.tail.rotation.y=Math.sin(t*5)*.35;
 if(ud.wings){const f=moving?Math.sin(t*14)*.25:0;ud.wings[0].rotation.z=-f;ud.wings[1].rotation.z=f}}
function animMob(m){const ud=m.g.userData,t=performance.now()/1000+m.x;if(ud.arms)ud.arms.forEach((a,i)=>{a.pv.rotation.x=a.rx+Math.sin(t*2.2+i*1.7)*.18});if(ud.head)ud.head.rotation.z=Math.sin(t*1.3)*.08;if(ud.body)ud.body.rotation.z=Math.sin(t*2.6)*.06}
"""
rep("const AKIND={cow:{mk:mkCow,",CREATJS+"const AKIND={cow:{mk:mkCow2,")
rep("pig:{mk:mkPig,","pig:{mk:mkPig2,")
rep("chick:{mk:mkChick,","chick:{mk:mkChick2,")
rep("function spawnAnimal(k,x,y,z,a){","function spawnAnimal(k,x,y,z,a,baby){")
rep("cows.push(c);return c;\n}","if(baby===undefined)baby=Math.random()<.2;if(baby){c.baby=true;c.age=0;c.hp=Math.ceil(c.hp/2);o.g.scale.setScalar(.55)}cows.push(c);return c;\n}")
rep("cows.forEach(c=>c.k='cow');","cows.forEach(c=>{c.k='cow';scene.remove(c.g);const o=mkCow2();scene.add(o.g);c.g=o.g;c.legs=o.legs});")
rep("   c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=c.a;continue}","   c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=c.a;animAnimal(c,v>.3);continue}")
rep("  c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=c.a;\n }\n}","  c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=c.a;animAnimal(c,sp>0);\n  if(c.baby){c.age=(c.age||0)+dt;if(c.age>150){c.baby=false;c.g.scale.setScalar(1);c.hp=AKIND[c.k||'cow'].hp}}\n }\n}")
rep("const o=mkMob();scene.add(o.g);mobs.push({g:o.g,legs:o.legs,x,y:gy,z,a:0,hp:20,kx:0,kz:0,atk:1,ph:0,burned:false})}","const k=Math.random()<.3?1:0,o=mkMonster(k);scene.add(o.g);mobs.push({k,g:o.g,legs:o.legs,x,y:gy,z,a:0,hp:k?10:20,kx:0,kz:0,atk:1,ph:0,burned:false})}")
rep("let c=(kind===3?mobs:cows).find(o=>o.eid===id);","let c=(kind>=3?mobs:cows).find(o=>o.eid===id);")
rep("   if(kind===3){const o=mkMob();scene.add(o.g);c={g:o.g,legs:o.legs,x:+q[2],y:+q[3],z:+q[4],a:+q[5]||0,hp:20,kx:0,kz:0,atk:1,ph:0,burned:false};mobs.push(c)}","   if(kind>=3){const k=kind===4?1:0,o=mkMonster(k);scene.add(o.g);c={k,g:o.g,legs:o.legs,x:+q[2],y:+q[3],z:+q[4],a:+q[5]||0,hp:k?10:20,kx:0,kz:0,atk:1,ph:0,burned:false};mobs.push(c)}")
rep("   else c=spawnAnimal(['cow','pig','chick'][kind]||'cow',+q[2],+q[3],+q[4],+q[5]||0);","   else c=spawnAnimal(['cow','pig','chick'][kind]||'cow',+q[2],+q[3],+q[4],+q[5]||0,!!q[6]);")
rep("  c.tx=+q[2];c.ty=+q[3];c.tz=+q[4];c.ta=+q[5]||0}","  c.tx=+q[2];c.ty=+q[3];c.tz=+q[4];c.ta=+q[5]||0;if(kind<3&&!!c.baby!==!!q[6]){c.baby=!!q[6];c.g.scale.setScalar(c.baby?.55:1)}}")
rep("+(c.a%6.2832).toFixed(1)]).concat(mobs.map(m=>[3,m.eid,","+(c.a%6.2832).toFixed(1),c.baby?1:0]).concat(mobs.map(m=>[m.k?4:3,m.eid,")
rep("let sp=0;if(dist<26){m.a=Math.atan2(dx,dz);sp=2.5}","let sp=0;if(dist<26){m.a=Math.atan2(dx,dz);sp=m.k?3.7:2.5}")
rep("damageP(3,m.x,m.z)","damageP(m.k?2:3,m.x,m.z)",2)
rep("m.g.position.set(m.x,m.y,m.z);m.g.rotation.y=m.a;","m.g.position.set(m.x,m.y,m.z);m.g.rotation.y=m.a;animMob(m);",2)
rep("for(const m of mobs)test(m.x,m.y+1,m.z,.8,m,'mob')","for(const m of mobs)test(m.x,m.y+(m.k?.5:1),m.z,.8,m,'mob')")
rep("else animalSound(spawnAnimal(['cow','pig','chick'][c.id-1040],ex+.5,ey,ez+.5,P.yaw+Math.PI));","else animalSound(spawnAnimal(['cow','pig','chick'][c.id-1040],ex+.5,ey,ez+.5,P.yaw+Math.PI,true));")
rep("spawnAnimal(k,x,y,z)}","spawnAnimal(k,x,y,z,undefined,true)}")
rep("an:cows.map(c=>[c.k||'cow',+c.x.toFixed(1),+c.y.toFixed(1),+c.z.toFixed(1)])","an:cows.map(c=>[c.k||'cow',+c.x.toFixed(1),+c.y.toFixed(1),+c.z.toFixed(1),c.baby?1:0])")
rep("spawnAnimal(a[0],+a[1]||0,+a[2]||0,+a[3]||0)","spawnAnimal(a[0],+a[1]||0,+a[2]||0,+a[3]||0,undefined,!!a[4])")
# ================= original names in place of Minecraft-coined ones (player-visible text only) =================
for a,b in [("'End Stone'","'Void Stone'"),("'End Bricks'","'Void Bricks'"),("'Netherrack'","'Cinderrock'"),
            ("'Nether Portal'","'Underrealm Portal'"),("'Nether Bricks'","'Cinder Bricks'"),
            ("'Crimson Planks'","'Scarlet Planks'"),("'Crimson Stem'","'Scarlet Stalk'"),
            ("'Warped Planks'","'Twisted Planks'"),("'Warped Stem'","'Twisted Stalk'"),("'Sea Lantern'","'Tide Lantern'"),
            ("'The Nether — mind the lava!","'The Underrealm — mind the lava!"),("'The portal to the End opens!'","'The portal to the Void opens!'")]:
    rep(a,b)
# ================= creative menu: every block and every item =================
rep("const icoCache={};","""const icoCache={};
// the creative menu lists every block and every item the game knows, blocks first, then items
function fillCreative(){
 const ids=[];for(let b=1;b<NAMES.length;b++)if(NAMES[b])ids.push(b);
 Object.keys(ITEMN).map(Number).sort((a,b)=>a-b).forEach(k=>{if(ITEMN[k])ids.push(k)});
 PAL.length=0;ids.forEach(id=>PAL.push(id));invGrid.innerHTML='';
 PAL.forEach(id=>{const d=document.createElement('div');d.className='it';d.title=nm(id);d.style.background='url('+ico(id)+') center/cover';d.style.imageRendering='pixelated';d.onclick=()=>{CRS[hsel-1]={id,n:isTool(id)?1:64,u:0};renderHB();msg(nm(id))};invGrid.appendChild(d)});
}""")
rep("All blocks — click one to put it in your selected hotbar slot · E closes","Every block and item · tap one to put it in your selected hotbar slot · E closes")

# ================= a 500 x 500 world =================
# The old 150 x 150 world sits unchanged in the middle (the terrain noise is shifted by OFF), so saved worlds still fit.
rep("const W=150,H=96,D=150,CS=16;","const W=500,H=96,D=500,CS=16,OFF=175;")
a=s.index("const OY=60;");b=s.index("const worlds={over:B,end:E,nether:N};")
gen=s[a:b]
def shift(g):
    out=[];i=0
    while True:
        m=re.search(r'\b(hash|vn)\(',g[i:])
        if not m: out.append(g[i:]);break
        st=i+m.end();out.append(g[i:st]);depth=1;j=st
        while depth:
            if g[j]=='(':depth+=1
            elif g[j]==')':depth-=1
            j+=1
        args=g[st:j-1]
        args=re.sub(r'\bx\b','(x-OFF)',args);args=re.sub(r'\bz\b','(z-OFF)',args)
        args=re.sub(r'\bSX\b','(SX-OFF)',args);args=re.sub(r'\bSZ\b','(SZ-OFF)',args)
        out.append(args+')');i=j
    return ''.join(out)
s=s[:a]+shift(gen)+s[b:]

# the untouched world is kept packed (runs of blocks per column) instead of as full copies: saves about 140 MB
rep("const SAVE_KEY='vilasi_blocks_world_v2',PRIS={over:B.slice(),end:E.slice(),nether:N.slice()},dirtyCh=new Set();",
"""function packWorld(A){const C=W*D,off=new Uint32Array(C+1);let n=0;
 for(let c=0;c<C;c++){off[c]=n;let p=-1;for(let k=c,y=0;y<H;y++,k+=C){const v=A[k];if(v!==p){n++;p=v}}}off[C]=n;
 const val=new Uint16Array(n),top=new Uint8Array(n);n=0;
 for(let c=0;c<C;c++){let p=-1;for(let k=c,y=0;y<H;y++,k+=C){const v=A[k];if(v!==p){val[n++]=v;p=v}top[n-1]=y}}
 return{at(i){const c=i%C,y=(i/C)|0;for(let r=off[c],e=off[c+1];r<e;r++)if(y<=top[r])return val[r];return 0}}}
const SAVE_KEY='vilasi_blocks_world_v3',PRIS={over:packWorld(B),end:packWorld(E),nether:packWorld(N)},dirtyCh=new Set();""")
rep("if(A[i]!==Pz[i])out.push(i,A[i])","if(A[i]!==Pz.at(i))out.push(i,A[i])")
rep("if(PRIS.over[I(x,heights[x][z],z)]!==1","if(PRIS.over.at(I(x,heights[x][z],z))!==1")
# worlds saved on the old 150 x 150 map are moved into the middle of the new one (the old save is left in place as a backup)
rep("if(!SAVED||typeof SAVED!=='object')SAVED=null;","""if(!SAVED&&!GUEST){try{const o=JSON.parse(localStorage.getItem('vilasi_blocks_world_v2')||'null');
 if(o&&typeof o==='object'){const OW=150,ch={};
  if(o.ch&&typeof o.ch==='object')for(const k in o.ch){const dn=k.split(':')[0],a=o.ch[k];if(!Array.isArray(a))continue;
   for(let j=0;j+1<a.length;j+=2){const i=a[j];if(!(i>=0&&i<OW*OW*H))continue;const nx=i%OW+OFF,nz=((i/OW)|0)%OW+OFF,y=(i/(OW*OW))|0,ck=dn+':'+Math.floor(nx/CS)+','+Math.floor(nz/CS);(ch[ck]=ch[ck]||[]).push(I(nx,y,nz),a[j+1])}}
  o.ch=ch;if(Array.isArray(o.p)){o.p[0]=+o.p[0]+OFF;o.p[2]=+o.p[2]+OFF}
  if(o.fur&&typeof o.fur==='object'){const f={};for(const k in o.fur){const q=k.split(',');f[(+q[0]+OFF)+','+q[1]+','+(+q[2]+OFF)]=o.fur[k]}o.fur=f}
  if(Array.isArray(o.an))o.an.forEach(q=>{if(Array.isArray(q)){q[1]=+q[1]+OFF;q[3]=+q[3]+OFF}});
  SAVED=o}}catch(_){}}
if(!SAVED||typeof SAVED!=='object')SAVED=null;""")

# only the chunks near the player get drawn; more are drawn as you walk and far ones are let go
rep("for(let i=0;i<Math.ceil(W/CS);i++)for(let j=0;j<Math.ceil(D/CS);j++)build(i,j);\nfunction rebuildAround(x,z){","""const VR=7;
function dropMesh(k){scene.remove(meshes[k]);meshes[k].geometry.dispose();delete meshes[k];if(NET&&NET.shadow){const sk=dim+':'+k;if(!NET.nd.has(sk))NET.shadow.delete(sk)}}
function stream(){
 const pcx=Math.floor(P.x/CS),pcz=Math.floor(P.z/CS),NX=Math.ceil(W/CS),NZ=Math.ceil(D/CS),far=(VR+2)*(VR+2),need=[];
 for(const k in meshes){const q=k.split(','),dx=+q[0]-pcx,dz=+q[1]-pcz;if(dx*dx+dz*dz>far)dropMesh(k)}
 for(let dx=-VR;dx<=VR;dx++)for(let dz=-VR;dz<=VR;dz++){const r=dx*dx+dz*dz,cx=pcx+dx,cz=pcz+dz;if(r>VR*VR||cx<0||cz<0||cx>=NX||cz>=NZ||meshes[cx+','+cz])continue;need.push([r,cx,cz])}
 need.sort((a,b)=>a[0]-b[0]);let n=0;for(const q of need){if(n>=2&&q[0]>4)break;build(q[1],q[2]);n++}
}
const rbl=(cx,cz)=>{if(meshes[cx+','+cz])build(cx,cz)};
function rebuildAround(x,z){""")
a=s.index("function rebuildAround(x,z){");b=s.index("\n}",a)
s=s[:a]+s[a:b].replace("build(","rbl(")+s[b:]
rep("function build(cx,cz){","function build(cx,cz){\n if(NET&&NET.shadow&&!NET.shadow.has(dim+':'+cx+','+cz))snapChunk(dim,cx+','+cz);")
rep(" for(const k in meshes)scene.remove(meshes[k]);\n dim=d;B=worlds[d];meshes=sets[d];\n if(Object.keys(meshes).length){for(const k in meshes)scene.add(meshes[k])}\n else{for(let i=0;i<Math.ceil(W/CS);i++)for(let j=0;j<Math.ceil(D/CS);j++)build(i,j)}",
    " for(const k in meshes)dropMesh(k);\n dim=d;B=worlds[d];meshes=sets[d];")
rep("if(NET&&NET.stale[d]&&NET.stale[d].size){for(const k of NET.stale[d]){const q=k.split(',');build(+q[0],+q[1])}NET.stale[d].clear()}",
    "if(NET&&NET.stale[d]&&NET.stale[d].size){for(const k of NET.stale[d]){const q=k.split(',');rbl(+q[0],+q[1])}NET.stale[d].clear()}")
rep("function tick(now){","function tick(now){\n stream();")

# party: the "what everyone has seen" copy is kept per chunk instead of three whole-world copies
rep("NET.shadow={over:worlds.over.slice(),end:worlds.end.slice(),nether:worlds.nether.slice()};","NET.shadow=new Map();for(const k in meshes)snapChunk(dim,k);")
rep("let netLast=performance.now();","""function snapChunk(dn,k){const q=k.split(','),cx=+q[0],cz=+q[1],A=worlds[dn],S=new Uint16Array(CS*CS*H);
 for(let x=cx*CS;x<Math.min(W,(cx+1)*CS);x++)for(let z=cz*CS;z<Math.min(D,(cz+1)*CS);z++)for(let y=0;y<H;y++)S[((x-cx*CS)*CS+(z-cz*CS))*H+y]=A[I(x,y,z)];
 NET.shadow.set(dn+':'+k,S);return S}
let netLast=performance.now();""")
rep(" NET.shadow[dn][i]=v;if(A[i]===v)return;A[i]=v;",
    " {const x=i%W,z=Math.floor(i/W)%D,y=Math.floor(i/(W*D)),cx=Math.floor(x/CS),cz=Math.floor(z/CS),S=NET.shadow&&NET.shadow.get(dn+':'+cx+','+cz);if(S)S[((x-cx*CS)*CS+(z-cz*CS))*H+y]=v}\n if(A[i]===v)return;A[i]=v;")
rep("S=NET.shadow[sp[0]],di=DIMS.indexOf(sp[0]);","S=NET.shadow.get(k)||snapChunk(sp[0],sp[1]),di=DIMS.indexOf(sp[0]);")
rep("const i=I(x,y,z);\n   if(A[i]!==S[i]){if(made>=80)break scan;S[i]=A[i];","const i=I(x,y,z),si=((x-cx*CS)*CS+(z-cz*CS))*H+y;\n   if(A[i]!==S[si]){if(made>=80)break scan;S[si]=A[i];")
rep("if(sp[0]===dim){build(+q[0],+q[1]);nb++}","if(sp[0]===dim){rbl(+q[0],+q[1]);nb++}")
# players on the old small map and the new big map cannot mix (their block numbers differ)
rep("p.v!==1","p.v!==2",2)
rep("const st={v:1,","const st={v:2,")

# ---------- Void Pearl: right click (or tap) throws it; you teleport to where it lands
rep(" if(eyeUse())return;if(!target){tryEat();return}"," if(eyeUse())return;if(pearlUse())return;if(!target){tryEat();return}")
rep("Right click: place, eat, use","Right click: place, eat, use, throw a Void Pearl")
rep(" updateEyes(dt);"," updateEyes(dt);updatePearls(dt);")
rep("function eyeUse(){","""const pearlGeo=new THREE.SphereGeometry(.16,8,6),pearlMat=new THREE.MeshBasicMaterial({color:0x2fd3c4}),sparkMat=new THREE.MeshBasicMaterial({color:0xb48cff,transparent:true}),pearls=[],sparks=[];let pearlCd=0;
function pearlSound(up){try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type='triangle';o.frequency.setValueAtTime(up?260:620,t);o.frequency.exponentialRampToValueAtTime(up?820:300,t+.25);g.gain.setValueAtTime(.001,t);g.gain.linearRampToValueAtTime(.09,t+.03);g.gain.linearRampToValueAtTime(.001,t+.3);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+.32)}catch(_){}}
function pearlBurst(x,y,z){for(let i=0;i<14;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.09,.09,.09),sparkMat.clone());m.position.set(x,y,z);scene.add(m);sparks.push({m,vx:(Math.random()-.5)*4,vy:Math.random()*3,vz:(Math.random()-.5)*4,t:.6})}}
function pearlUse(){
 const c=cur();if(!c||c.id!==1032)return false;
 if(pearlCd>0)return true;pearlCd=1;
 const d=new THREE.Vector3(0,0,-1).applyEuler(cam.rotation),m=new THREE.Mesh(pearlGeo,pearlMat);
 m.position.copy(cam.position).addScaledVector(d,.5);scene.add(m);
 pearls.push({m,v:d.multiplyScalar(22),life:8,dim,prev:m.position.clone()});pearlSound(false);
 if(!creative){c.n--;if(!c.n)SI[hsel-1]=null;renderHB()}
 return true;
}
function pearlLand(q){
 const bx=Math.floor(q.x),bz=Math.floor(q.z);let y=Math.floor(q.y);
 for(let k=0;k<4&&hits(bx+.5,y,bz+.5);k++)y++;
 if(hits(bx+.5,y,bz+.5)||!inb(bx,Math.max(0,y),bz)){msg('The pearl was lost');return}
 pearlBurst(P.x,P.y+1,P.z);
 P.x=bx+.5;P.y=y;P.z=bz+.5;P.vx=0;P.vy=0;P.vz=0;fallTop=P.y;wasAir=false;
 pearlBurst(P.x,P.y+1,P.z);pearlSound(true);
}
function updatePearls(dt){
 pearlCd=Math.max(0,pearlCd-dt);
 for(let i=sparks.length-1;i>=0;i--){const s=sparks[i];s.t-=dt;s.vy-=6*dt;s.m.position.x+=s.vx*dt;s.m.position.y+=s.vy*dt;s.m.position.z+=s.vz*dt;s.m.material.opacity=Math.max(0,s.t/.6);
  if(s.t<=0){scene.remove(s.m);s.m.material.dispose();sparks.splice(i,1)}}
 for(let i=pearls.length-1;i>=0;i--){const p=pearls[i],q=p.m.position;
  if(p.dim!==dim){scene.remove(p.m);pearls.splice(i,1);continue}
  p.life-=dt;let land=null;
  // small steps so a fast pearl cannot pass through a thin wall
  const n=Math.max(1,Math.ceil(p.v.length()*dt/.25));
  for(let k=0;k<n&&!land;k++){p.v.y-=18*dt/n;p.prev.copy(q);q.addScaledVector(p.v,dt/n);
   const x=Math.floor(q.x),y=Math.floor(q.y),z=Math.floor(q.z);
   if(y<0||!inb(x,Math.min(y,H-1),z)){p.life=0;break}
   if(solid(x,y,z)){land=p.prev.clone();break}
   for(const o of mobs.concat(cows))if(Math.hypot(q.x-o.x,q.y-(o.y+1),q.z-o.z)<.8){land=q.clone();break}
   if(!land&&NET&&NET.on)for(const [,av] of NET.av)if(DIMS[av.d]===dim&&Math.hypot(q.x-av.x,q.y-(av.y+1),q.z-av.z)<.8){land=q.clone();break}
  }
  if(land){scene.remove(p.m);pearls.splice(i,1);pearlLand(land);continue}
  if(p.life<=0){scene.remove(p.m);pearls.splice(i,1)}
 }
}
function eyeUse(){""")
# other players see a pearl jump at once instead of gliding across the map
rep("const k=Math.min(1,dt*10),ox=a.x,oz=a.z;","if(Math.hypot(a.tx-a.x,a.ty-a.y,a.tz-a.z)>6){a.x=a.tx;a.y=a.ty;a.z=a.tz}\n  const k=Math.min(1,dt*10),ox=a.x,oz=a.z;")

# ================= portals never hurt: arriving in another world is not a fall =================
# The fall counter still held the height of the portal you left (about y 72 in the overworld), so landing at y 15
# in the Underrealm or the Void counted as a 57-block fall and killed you. Every trip now starts a fresh fall,
# remembers the arrival spot as the safe spot, and gives two seconds of protection. Cinders also hold fire for
# six seconds after you step into the Underrealm, so you can look around before the first fireball.
rep(" else{P.x=OPX+2;P.z=OPZ+3.5;P.y=heights[OPX][OPZ]+1.2}\n}",
    " else{P.x=OPX+2;P.z=OPZ+3.5;P.y=heights[OPX][OPZ]+1.2}\n P.kx=P.kz=0;P.ground=false;fallTop=P.y;wasAir=false;safe=[P.x,P.y,P.z,dim];inv=Math.max(inv,2);\n if(d==='nether'){cdT=Math.max(cdT,6);for(const m of cinders)m.sh=Math.max(m.sh,6)}\n}")

# creative list is filled once every name exists
rep("</script>\n</body>","fillCreative();\n</script>\n</body>")
open('blocks/index.html','w').write(s)
print('ok',len(s))
