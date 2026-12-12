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
open('blocks/index.html','w').write(s)
print('ok',len(s))
