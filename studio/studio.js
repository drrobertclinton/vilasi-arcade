/* Vilasi Studio: build a 3D obstacle game out of parts, play it, share it with a link. */
(function(){
'use strict';
var THREE_URL='https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
var MAXP=400,LIM=120,KEY='vilasi_studio_v1';
var T_BLOCK=0,T_LAVA=1,T_BOUNCE=2,T_SPEED=3,T_MOVE=4,T_CHECK=5,T_FINISH=6,T_COIN=7,T_SPAWN=8;
var TYPES=[{n:'Block',c:'#8fd3ff',s:[4,1,4],tip:'A plain block to stand on.'},{n:'Lava',c:'#ff5a2e',s:[4,1,4],tip:'Touch it and you go back to your last checkpoint.'},
  {n:'Bouncy',c:'#ff7fd0',s:[2,1,2],tip:'Launches you high into the air.'},{n:'Speed',c:'#35d7ff',s:[2,1,4],tip:'Makes you run fast for a moment.'},
  {n:'Moving',c:'#b06bff',s:[3,1,3],tip:'A platform that slides back and forth.'},{n:'Checkpoint',c:'#5ee37f',s:[3,1,3],tip:'Stand on it to save your place.'},
  {n:'Finish',c:'#ffd84a',s:[3,1,3],tip:'Reach it to win the game.'},{n:'Coin',c:'#ffc21a',s:[1,1,1],tip:'Something to collect along the way.'},
  {n:'Start',c:'#6f8bff',s:[3,1,3],tip:'Where the player begins. A game has one.'}];
var COLORS=['#f4f6ff','#8f97b8','#3b4266','#ff5a5a','#ff9a2e','#ffd84a','#5ee37f','#1f9a4b','#35d7ff','#3d7bff','#b06bff','#ff7fd0','#a8703f','#f2d6a2'];
var SKIES=[{n:'Day',top:0x5db9ff,fog:0xbfe6ff,sun:1.0,amb:0.75},{n:'Sunset',top:0xff9a6b,fog:0xffd9b0,sun:0.9,amb:0.7},{n:'Night',top:0x141a4a,fog:0x2a2f6b,sun:0.5,amb:0.6},{n:'Space',top:0x05060f,fog:0x0b0d22,sun:0.8,amb:0.55}];
var GRAVS=[{n:'Normal',g:32},{n:'Moon',g:13}];
var BAD=['fuck','shit','bitch','cunt','nigg','fag','dick','pussy','cock','slut','whore','penis','vagina','porn','sex','rape','nazi','kill yourself','kys'];
var $=function(id){return document.getElementById(id);};
function clampI(v,a,b,d){v=Math.round(+v);if(!isFinite(v))v=d;return v<a?a:v>b?b:v;}
function clampF(v,a,b,d){v=Math.round(+v*100)/100;if(!isFinite(v))v=d;return v<a?a:v>b?b:v;}
function clampA(v){v=Math.round(+v);if(!isFinite(v))return 0;v=((v%360)+360)%360;return v>180?v-360:v;}
function cleanName(s){s=String(s||'').replace(/[<>&"'`\\]/g,'').replace(/\s+/g,' ').trim().slice(0,24);var l=s.toLowerCase();for(var i=0;i<BAD.length;i++)if(l.indexOf(BAD[i])>=0)return 'My Game';return s||'My Game';}

/* ---------- game data ---------- */
function cleanPart(p){var t=clampI(p.t,0,8,0),s=TYPES[t].s;
  var q={t:t,x:clampF(p.x,-LIM,LIM,0),y:clampF(p.y,-40,200,0),z:clampF(p.z,-LIM,LIM,0),w:clampF(p.w,0.25,80,s[0]),h:clampF(p.h,0.25,40,s[1]),d:clampF(p.d,0.25,80,s[2]),c:clampI(p.c,0,COLORS.length-1,0),rx:clampA(p.rx),ry:clampA(p.ry),rz:clampA(p.rz)};
  if(t===T_COIN||t===T_SPAWN){q.rx=q.ry=q.rz=0;}
  if(t===T_COIN){q.w=q.h=q.d=1;}
  if(t===T_MOVE){q.ax=clampI(p.ax,0,2,0);q.dist=clampI(p.dist,1,40,6);q.spd=clampI(p.spd,1,10,3);}
  return q;}
function cleanGame(g){var out={v:1,name:cleanName(g&&g.name),sky:clampI(g&&g.sky,0,SKIES.length-1,0),grav:clampI(g&&g.grav,0,GRAVS.length-1,0),parts:[]};
  var ps=(g&&Array.isArray(g.parts))?g.parts:[],spawn=false;
  for(var i=0;i<ps.length&&out.parts.length<MAXP;i++){if(!ps[i]||typeof ps[i]!=='object')continue;var q=cleanPart(ps[i]);if(q.t===T_SPAWN){if(spawn)continue;spawn=true;}out.parts.push(q);}
  return out;}
function pack(g){var a=[1,g.name,g.sky,g.grav];g.parts.forEach(function(p){var r=[p.t,p.x,p.y,p.z,p.w,p.h,p.d,p.c];var rot=p.rx||p.ry||p.rz;if(p.t===T_MOVE)r.push(p.ax,p.dist,p.spd);else if(rot)r.push(0,0,0);if(rot)r.push(p.rx,p.ry,p.rz);a.push(r);});return a;}
function unpack(a){if(!Array.isArray(a)||a[0]!==1)throw new Error('bad game');var g={name:a[1],sky:a[2],grav:a[3],parts:[]};
  for(var i=4;i<a.length;i++){var r=a[i];if(!Array.isArray(r))continue;g.parts.push({t:r[0],x:r[1],y:r[2],z:r[3],w:r[4],h:r[5],d:r[6],c:r[7],ax:r[8],dist:r[9],spd:r[10],rx:r[11],ry:r[12],rz:r[13]});}return cleanGame(g);}
function b64(u8){var s='';for(var i=0;i<u8.length;i+=8192)s+=String.fromCharCode.apply(null,u8.subarray(i,i+8192));return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
function unb64(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u;}
function pipe(u8,stream){var w=stream.writable.getWriter();w.write(u8);w.close();return new Response(stream.readable).arrayBuffer().then(function(b){return new Uint8Array(b);});}
function encode(g){var raw=new TextEncoder().encode(JSON.stringify(pack(g)));
  if(typeof CompressionStream==='function'){try{return pipe(raw,new CompressionStream('deflate-raw')).then(function(z){return 'z'+b64(z);},function(){return 'j'+b64(raw);});}catch(e){}}
  return Promise.resolve('j'+b64(raw));}
function decode(s){s=String(s||'');if(s.length>200000)return Promise.reject(new Error('too long'));var kind=s.charAt(0),u;try{u=unb64(s.slice(1));}catch(e){return Promise.reject(e);}
  var done=function(bytes){return unpack(JSON.parse(new TextDecoder().decode(bytes)));};
  if(kind==='j')return Promise.resolve().then(function(){return done(u);});
  if(kind==='z'){if(typeof DecompressionStream!=='function')return Promise.reject(new Error('This browser is too old to open the link.'));return pipe(u,new DecompressionStream('deflate-raw')).then(done);}
  return Promise.reject(new Error('bad link'));}
function starter(){return cleanGame({name:'My Game',sky:0,grav:0,parts:[{t:T_BLOCK,x:-6,y:0,z:-6,w:12,h:1,d:12,c:7},{t:T_SPAWN,x:-1,y:1,z:2,w:3,h:1,d:3},
  {t:T_BLOCK,x:-2,y:1,z:-10,w:4,h:1,d:3,c:5},{t:T_BLOCK,x:-2,y:2,z:-15,w:4,h:1,d:3,c:4},{t:T_FINISH,x:-1,y:3,z:-21,w:3,h:1,d:3}]});}
function example(){var P=[{t:T_BLOCK,x:-6,y:0,z:-4,w:12,h:1,d:10,c:7},{t:T_SPAWN,x:-1,y:1,z:2,w:3,h:1,d:3},
  {t:T_BLOCK,x:-2,y:1,z:-9,w:4,h:1,d:3,c:5},{t:T_COIN,x:0,y:3,z:-8},{t:T_BLOCK,x:-2,y:2,z:-14,w:4,h:1,d:3,c:4},{t:T_BLOCK,x:-2,y:3,z:-19,w:4,h:1,d:3,c:3},
  {t:T_CHECK,x:-2,y:3,z:-26,w:4,h:1,d:4},{t:T_LAVA,x:-6,y:2,z:-40,w:12,h:1,d:13},{t:T_BLOCK,x:-1,y:3,z:-30,w:2,h:1,d:2,c:0},{t:T_BLOCK,x:2,y:3,z:-33,w:2,h:1,d:2,c:0},
  {t:T_BLOCK,x:-2,y:3,z:-36,w:2,h:1,d:2,c:0},{t:T_COIN,x:-2,y:5,z:-36},{t:T_BLOCK,x:-2,y:3,z:-45,w:4,h:1,d:4,c:8},{t:T_MOVE,x:-1,y:3,z:-59,w:3,h:1,d:3,c:10,ax:2,dist:8,spd:3},
  {t:T_CHECK,x:-2,y:3,z:-64,w:4,h:1,d:4},{t:T_BOUNCE,x:-1,y:3,z:-68,w:2,h:1,d:2},{t:T_BLOCK,x:-2,y:9,z:-76,w:4,h:1,d:5,c:9},{t:T_COIN,x:0,y:11,z:-74},
  {t:T_SPEED,x:-1,y:9,z:-82,w:2,h:1,d:6},{t:T_BLOCK,x:-2,y:9,z:-94,w:4,h:1,d:5,c:11},{t:T_MOVE,x:-1,y:9,z:-98,w:3,h:1,d:3,c:5,ax:1,dist:6,spd:2},
  {t:T_BLOCK,x:-3,y:15,z:-106,w:6,h:1,d:5,c:0},{t:T_FINISH,x:-1,y:16,z:-105,w:3,h:1,d:3}];
  return cleanGame({name:'Sky Steps',sky:0,grav:0,parts:P});}

/* ---------- storage ---------- */
var store={games:[],cur:null},playOnly=false;
function loadStore(){try{var s=JSON.parse(localStorage.getItem(KEY)||'null');if(s&&Array.isArray(s.games)){store.sent=Array.isArray(s.sent)?s.sent.filter(function(t){return typeof t==='number';}).slice(-20):[];store.games=s.games.filter(function(x){return x&&typeof x.id==='string'&&Array.isArray(x.data);}).slice(0,40);store.cur=s.cur;}}catch(e){}}
function saveStore(){try{localStorage.setItem(KEY,JSON.stringify(store));return true;}catch(e){return false;}}
function newId(){return 'g'+Date.now().toString(36)+Math.floor(Math.random()*1e6).toString(36);}
function saveCur(){if(playOnly)return;var e=store.games.filter(function(x){return x.id===store.cur;})[0];if(!e){e={id:newId()};store.cur=e.id;store.games.unshift(e);}e.name=game.name;e.data=pack(game);e.ts=Date.now();saveStore();}

/* ---------- state ---------- */
var game=starter(),mode='edit',tool='build',curType=0,curColor=5,sel=-1,undoS=[],redoS=[],lastSize={};
var R,scene,cam,cv,W=0,H=0,meshes=[],picks=[],ghost=null,selBox=null,grid=null,hemi,sun,stars=null,unitBox,mats={},coinGeo,poleGeo,coneGeo,starGeo,ray,clock=0;
var ec={tx:0,ty:2,tz:-6,yaw:0.6,pitch:0.62,dist:34};
var isTouch=false;

function mat(col,em){var k=col+'|'+(em||'');if(!mats[k]){mats[k]=new THREE.MeshLambertMaterial({color:col});if(em){mats[k].emissive=new THREE.Color(em);mats[k].emissiveIntensity=0.55;}}return mats[k];}
function partCol(p){return (p.t===T_BLOCK||p.t===T_MOVE)?COLORS[p.c]:TYPES[p.t].c;}
function box(w,h,d,m){var b=new THREE.Mesh(unitBox,m);b.scale.set(w,h,d);return b;}
var D2R=Math.PI/180;
function setRot(o,p){o.rotation.order='YXZ';o.rotation.set((p.rx||0)*D2R,(p.ry||0)*D2R,(p.rz||0)*D2R);}
function makeMesh(p,i){
  var g=new THREE.Group();g.position.set(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2);setRot(g,p);g.userData.i=i;
  var pick;
  if(p.t===T_COIN){var c=new THREE.Mesh(coinGeo,mat('#ffc21a','#b87400'));c.rotation.x=Math.PI/2;g.add(c);g.userData.spin=c;pick=box(1,1,1,new THREE.MeshBasicMaterial({transparent:true,opacity:0,depthWrite:false}));}
  else{pick=box(p.w,p.h,p.d,mat(partCol(p),p.t===T_LAVA?'#ff3a00':p.t===T_SPEED?'#0a6f8f':null));
    var top=p.h/2;
    if(p.t===T_BOUNCE){var b2=box(p.w*0.78,0.14,p.d*0.78,mat('#ffd1ee'));b2.position.y=top+0.07;g.add(b2);}
    else if(p.t===T_SPEED){for(var k=-1;k<=1;k++){var ch=box(Math.min(p.w,p.d)*0.5,0.06,0.28,mat('#eaffff'));ch.position.set(0,top+0.03,k*Math.max(0.6,p.d*0.25));if(p.w>p.d){ch.rotation.y=Math.PI/2;ch.position.set(k*Math.max(0.6,p.w*0.25),top+0.03,0);}g.add(ch);}}
    else if(p.t===T_MOVE){var fr=box(p.w*0.6,0.08,p.d*0.6,mat('#ffd84a'));fr.position.y=top+0.04;g.add(fr);}
    else if(p.t===T_CHECK){var po=new THREE.Mesh(poleGeo,mat('#f4f6ff'));po.position.set(-p.w/2+0.35,top+1.1,-p.d/2+0.35);g.add(po);var fl=box(0.9,0.55,0.08,mat('#1f9a4b'));fl.position.set(-p.w/2+0.82,top+1.85,-p.d/2+0.35);g.add(fl);}
    else if(p.t===T_FINISH){var st=new THREE.Mesh(starGeo,mat('#fff3a8','#ffb400'));st.position.y=top+1.5;g.add(st);g.userData.spin=st;g.userData.bob=top+1.5;}
    else if(p.t===T_SPAWN){var co=new THREE.Mesh(coneGeo,mat('#f4f6ff'));co.position.y=top+0.9;co.rotation.x=Math.PI;g.add(co);g.userData.bobm=co;g.userData.bob=top+0.9;}
  }
  pick.userData.i=i;g.add(pick);g.userData.pick=pick;return g;}
function syncAll(){for(var i=0;i<meshes.length;i++)scene.remove(meshes[i]);meshes=[];picks=[];
  for(i=0;i<game.parts.length;i++){var m=makeMesh(game.parts[i],i);meshes.push(m);picks.push(m.userData.pick);scene.add(m);}
  if(sel>=game.parts.length)sel=-1;syncSel();applySky();}
function syncOne(i){scene.remove(meshes[i]);var m=makeMesh(game.parts[i],i);meshes[i]=m;picks[i]=m.userData.pick;scene.add(m);syncSel();}
function syncSel(){if(selBox){scene.remove(selBox);selBox=null;}if(ghost){scene.remove(ghost);ghost=null;}
  if(mode==='edit'&&sel>=0&&game.parts[sel]){var p=game.parts[sel];selBox=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(p.w+0.12,p.h+0.12,p.d+0.12)),new THREE.LineBasicMaterial({color:0xffd84a}));
    selBox.position.set(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2);setRot(selBox,p);scene.add(selBox);
    if(p.t===T_MOVE){ghost=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(p.w,p.h,p.d)),new THREE.LineBasicMaterial({color:0xb06bff}));var o=[0,0,0];o[p.ax===0?0:p.ax===1?1:2]=p.dist;ghost.position.set(p.x+p.w/2+o[0],p.y+p.h/2+o[1],p.z+p.d/2+o[2]);setRot(ghost,p);scene.add(ghost);}}
  drawSel();}
function applySky(){var s=SKIES[game.sky];scene.background=new THREE.Color(s.top);scene.fog=new THREE.Fog(s.fog,90,330);sun.intensity=s.sun;hemi.intensity=s.amb;if(stars)stars.visible=game.sky>=2;}

/* ---------- undo ---------- */
function snap(){return JSON.stringify(pack(game));}
function curEntry(){return store.games.filter(function(x){return x.id===store.cur;})[0]||null;}
function commit(before){if(before===undefined)return;undoS.push(before);if(undoS.length>60)undoS.shift();redoS=[];saveCur();var e=curEntry();if(e&&e.beat){e.beat=false;saveStore();}ui();}
function restore(s){var n=game.name;game=unpack(JSON.parse(s));sel=-1;syncAll();saveCur();ui();$('name').value=game.name;}
function undo(){if(!undoS.length)return;redoS.push(snap());restore(undoS.pop());}
function redo(){if(!redoS.length)return;undoS.push(snap());restore(redoS.pop());}

/* ---------- editing ---------- */
function toast(t){var e=$('toast');e.textContent=t;e.classList.add('on');toastT=clock+1.6;}
var toastT=0;
function addPart(p,quiet){if(game.parts.length>=MAXP){toast('That is the most parts a game can have');return -1;}
  var before=snap();p=cleanPart(p);
  if(p.t===T_SPAWN){for(var i=0;i<game.parts.length;i++)if(game.parts[i].t===T_SPAWN){game.parts.splice(i,1);break;}}
  game.parts.push(p);syncAll();commit(before);return game.parts.length-1;}
function delSel(){if(sel<0)return;var before=snap();game.parts.splice(sel,1);sel=-1;syncAll();commit(before);}
function dupSel(){if(sel<0)return;var p=game.parts[sel];if(p.t===T_SPAWN){toast('A game has one Start');return;}var q=JSON.parse(JSON.stringify(p));q.x+=p.w;if(q.x+q.w>LIM)q.x=p.x-p.w;var i=addPart(q);if(i>=0){sel=i;syncSel();ui();}}
function change(fn){if(sel<0)return;var before=snap(),p=game.parts[sel];fn(p);game.parts[sel]=cleanPart(p);syncOne(sel);commit(before);}
function camAxes(){var fx=-Math.sin(ec.yaw),fz=-Math.cos(ec.yaw);var f=Math.abs(fx)>Math.abs(fz)?[fx>0?1:-1,0]:[0,fz>0?1:-1];return {f:f,r:[-f[1],f[0]]};}
function nudge(dr,df,dy){var a=camAxes();change(function(p){p.x+=a.r[0]*dr+a.f[0]*df;p.z+=a.r[1]*dr+a.f[1]*df;p.y+=dy;});}
function pointerRay(x,y){ray.setFromCamera({x:x/W*2-1,y:-(y/H)*2+1},cam);return ray;}
function hitAt(x,y){pointerRay(x,y);scene.updateMatrixWorld();var h=ray.intersectObjects(picks,false);if(h.length){var ln=h[0].face.normal.clone();return {i:h[0].object.userData.i,p:h[0].point,ln:ln,n:ln.clone().applyQuaternion(h[0].object.parent.quaternion)};}
  var o=ray.ray.origin,d=ray.ray.direction;if(d.y<-0.001){var t=-o.y/d.y;if(t>0&&t<600)return {i:-1,p:new THREE.Vector3(o.x+d.x*t,0,o.z+d.z*t),n:new THREE.Vector3(0,1,0)};}return null;}
function placeAt(h){var s=lastSize[curType]||TYPES[curType].s,sz=[s[0],s[1],s[2]],pos=[0,0,0],pt=[h.p.x,h.p.y,h.p.z],hn=[h.n.x,h.n.y,h.n.z],ma=0,n=[0,0,0];
  for(var a=1;a<3;a++)if(Math.abs(hn[a])>Math.abs(hn[ma]))ma=a;n[ma]=hn[ma]>0?1:-1;
  for(a=0;a<3;a++){if(n[a]>0)pos[a]=Math.round(pt[a]*4)/4;else if(n[a]<0)pos[a]=Math.round(pt[a]*4)/4-sz[a];else pos[a]=Math.floor(pt[a])-Math.floor((sz[a]-1)/2);}
  if(curType===T_COIN&&n[1]>0)pos[1]+=1;
  var i=addPart({t:curType,x:pos[0],y:pos[1],z:pos[2],w:sz[0],h:sz[1],d:sz[2],c:curColor,ax:0,dist:6,spd:3});if(i>=0)sfx('pop');}

/* ---------- play ---------- */
var pl=null,solids=[],coins=[],inp={x:0,y:0,jump:false,jumpQ:0,keys:{}},pc={yaw:0,pitch:0.42,dist:10},avatar=null,FIX=1/60,pacc=0,won=false;
function movOff(p,t){var tt=p.dist/(p.spd*1.2),ph=(t/tt)%2,u=ph<1?ph:2-ph;u=u*u*(3-2*u);return p.dist*u;}
function startPlay(){if(!game.parts.length){toast('Add some parts first');return;}
  mode='play';sel=-1;syncSel();solids=[];rsol=[];coins=[];won=false;
  var sp=null,minY=1e9;
  game.parts.forEach(function(p,i){if(p.t===T_COIN){coins.push({i:i,x:p.x+0.5,y:p.y+0.5,z:p.z+0.5,got:false});meshes[i].visible=true;return;}
    var s={i:i,t:p.t,x:p.x,y:p.y,z:p.z,w:p.w,h:p.h,d:p.d,bx:p.x,by:p.y,bz:p.z,ox:0,oy:0,oz:0,dx:0,dy:0,dz:0,p:p};
    if(p.rx||p.ry||p.rz){s.rot=true;s.q=new THREE.Quaternion().setFromEuler(new THREE.Euler(p.rx*D2R,p.ry*D2R,p.rz*D2R,'YXZ'));s.qi=s.q.clone().invert();s.br=Math.sqrt(p.w*p.w+p.h*p.h+p.d*p.d)/2+1.6;rsol.push(s);var lo=p.y+p.h/2-s.br;if(lo<minY)minY=lo;}
    else{solids.push(s);if(p.y<minY)minY=p.y;}if(p.t===T_SPAWN)sp=p;});
  allS=solids.concat(rsol);
  var start=sp?{x:sp.x+sp.w/2,y:sp.y+sp.h+0.02,z:sp.z+sp.d/2}:(function(){var b=allS[0];return {x:b.x+b.w/2,y:b.y+b.h+0.02,z:b.z+b.d/2};})();
  pl={x:start.x,y:start.y,z:start.z,vx:0,vy:0,vz:0,yaw:Math.PI,ground:null,coy:0,boost:0,rs:start,t:0,coins:0,deaths:0,kill:minY-30,walk:0,cps:{}};
  pc.yaw=0;pc.pitch=0.42;pacc=0;inp.x=inp.y=0;inp.jump=false;inp.jumpQ=0;inp.keys={};
  if(!avatar){avatar=makeAvatar();scene.add(avatar);}avatar.visible=true;grid.visible=false;
  for(var mi=0;mi<meshes.length;mi++)if(meshes[mi].userData.bobm)meshes[mi].userData.bobm.visible=false;
  ui();hud();}
function stopPlay(){mode='edit';if(avatar)avatar.visible=false;grid.visible=true;$('pwin').hidden=true;
  for(var i=0;i<meshes.length;i++){meshes[i].visible=true;if(meshes[i].userData.bobm)meshes[i].userData.bobm.visible=true;var p=game.parts[i];meshes[i].position.set(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2);}ui();}
/* the same player character the Vilasi Arcade games use (engine.js makeAvatar), at 0.75 size to fit this game's jumps */
function makeAvatar(){
  var g=new THREE.Group(),c=new THREE.Color(0x3d8bff),SPH=new THREE.SphereGeometry(1,16,12),CYL=new THREE.CylinderGeometry(1,1,1,8);
  var mb=new THREE.MeshPhongMaterial({color:c,shininess:70,specular:0x555555}),md=new THREE.MeshPhongMaterial({color:c.clone().multiplyScalar(0.6),shininess:40,specular:0x333333}),mw=new THREE.MeshPhongMaterial({color:0xf4f1ea,shininess:90,specular:0x666666}),
    mv=new THREE.MeshBasicMaterial({color:0x10131c}),me=new THREE.MeshBasicMaterial({color:0x8dfcff}),mt=new THREE.MeshBasicMaterial({color:c.clone().lerp(new THREE.Color(1,1,1),0.35)});
  function part(geo,m,sx,sy,sz,x,y,z){var o=new THREE.Mesh(geo,m);o.scale.set(sx,sy,sz);o.position.set(x,y,z);return o;}
  var body=part(SPH,mb,0.62,0.78,0.58,0,1.0,0),head=part(SPH,mw,0.52,0.48,0.5,0,1.98,0);
  var visor=part(SPH,mv,0.4,0.2,0.26,0,1.99,0.3),e1=part(SPH,me,0.07,0.09,0.05,-0.15,2.0,0.53),e2=part(SPH,me,0.07,0.09,0.05,0.15,2.0,0.53);
  var stalk=part(CYL,md,0.035,0.42,0.035,0,2.62,0),tip=part(SPH,mt,0.12,0.12,0.12,0,2.88,0);
  var hl=part(SPH,md,0.2,0.2,0.2,-0.84,1.05,0.1),hr=part(SPH,md,0.2,0.2,0.2,0.84,1.05,0.1);
  var fl=part(SPH,md,0.24,0.16,0.32,-0.28,0.16,0.05),fr=part(SPH,md,0.24,0.16,0.32,0.28,0.16,0.05);
  var belt=part(CYL,md,0.6,0.1,0.56,0,0.86,0),chest=part(SPH,mt,0.13,0.13,0.06,0,1.22,0.54),neck=part(CYL,md,0.2,0.16,0.2,0,1.62,0);
  var inner=new THREE.Group();[body,head,visor,e1,e2,stalk,tip,hl,hr,fl,fr,belt,chest,neck].forEach(function(o){inner.add(o);});inner.scale.setScalar(0.75);g.add(inner);
  g.userData={body:body,head:head,hl:hl,hr:hr,fl:fl,fr:fr,tip:tip};return g;}
var rsol=[],allS=[],_v=null,_n=null;
/* parts that are turned or tilted: the player is three balls stacked up, pushed out of each turned box */
function rotPass(){var p=pl;if(!_v){_v=new THREE.Vector3();_n=new THREE.Vector3();}
  for(var it=0;it<3;it++){var hit=false;
    for(var i=0;i<rsol.length;i++){var s=rsol[i],hw=s.w/2,hh=s.h/2,hd=s.d/2,cx=s.x+hw,cy=s.y+hh,cz=s.z+hd,ax=p.x-cx,ay=p.y+0.9-cy,az=p.z-cz;if(ax*ax+ay*ay+az*az>s.br*s.br)continue;
      for(var k=0;k<3;k++){var r=0.4;_v.set(p.x-cx,p.y+0.4+k*0.5-cy,p.z-cz).applyQuaternion(s.qi);
        var lx=Math.max(-hw,Math.min(hw,_v.x)),ly=Math.max(-hh,Math.min(hh,_v.y)),lz=Math.max(-hd,Math.min(hd,_v.z)),ex=_v.x-lx,ey=_v.y-ly,ez=_v.z-lz,d2=ex*ex+ey*ey+ez*ez,pen;
        if(s.t===T_LAVA&&d2<0.1936)return true;
        if(d2>=r*r)continue;
        if(d2>1e-8){var dd=Math.sqrt(d2);_n.set(ex/dd,ey/dd,ez/dd);pen=r-dd;}
        else{var qx=hw-Math.abs(_v.x),qy=hh-Math.abs(_v.y),qz=hd-Math.abs(_v.z);
          if(qy<=qx&&qy<=qz){_n.set(0,_v.y<0?-1:1,0);pen=qy+r;}else if(qx<=qz){_n.set(_v.x<0?-1:1,0,0);pen=qx+r;}else{_n.set(0,0,_v.z<0?-1:1);pen=qz+r;}}
        _n.applyQuaternion(s.q);hit=true;
        if(_n.y>0.7){p.y+=pen/_n.y;if(p.vy<=0){if(s.t===T_BOUNCE){p.vy=22;p.ground=null;sfx('jump');}else{p.vy=0;p.ground=s;}}}
        else{p.x+=_n.x*pen;p.y+=_n.y*pen;p.z+=_n.z*pen;var vn=p.vx*_n.x+p.vy*_n.y+p.vz*_n.z;if(vn<0){p.vx-=_n.x*vn;p.vy-=_n.y*vn;p.vz-=_n.z*vn;}}}}
    if(!hit)break;}
  return false;}
function overlap(s,x,y,z,pad){return x+0.4+pad>s.x&&x-0.4-pad<s.x+s.w&&y+1.8+pad>s.y&&y-pad<s.y+s.h&&z+0.4+pad>s.z&&z-0.4-pad<s.z+s.d;}
function topOf(t){var p=pl;for(var i=0;i<solids.length;i++){var s=solids[i];if(s.t===t&&Math.abs(s.y+s.h-p.y)<0.03&&p.x+0.4>s.x&&p.x-0.4<s.x+s.w&&p.z+0.4>s.z&&p.z-0.4<s.z+s.d)return s;}return null;}
function die(){pl.x=pl.rs.x;pl.y=pl.rs.y;pl.z=pl.rs.z;pl.vx=pl.vy=pl.vz=0;pl.ground=null;pl.deaths++;sfx('bad');}
function stepPlay(dt){
  var i,s,p=pl;p.t+=dt;
  for(i=0;i<allS.length;i++){s=allS[i];if(s.t!==T_MOVE)continue;var o=movOff(s.p,p.t),nx=s.bx+(s.p.ax===0?o:0),ny=s.by+(s.p.ax===1?o:0),nz=s.bz+(s.p.ax===2?o:0);s.dx=nx-s.x;s.dy=ny-s.y;s.dz=nz-s.z;s.x=nx;s.y=ny;s.z=nz;}
  if(p.ground&&p.ground.t===T_MOVE){p.x+=p.ground.dx;p.y+=p.ground.dy;p.z+=p.ground.dz;}
  /* a moving part that slides into the player pushes them out the short way */
  for(i=0;i<solids.length;i++){s=solids[i];if(s.t!==T_MOVE||s===p.ground||!overlap(s,p.x,p.y,p.z,0))continue;
    var px=Math.min(p.x+0.4-s.x,s.x+s.w-(p.x-0.4)),py=Math.min(p.y+1.8-s.y,s.y+s.h-p.y),pz=Math.min(p.z+0.4-s.z,s.z+s.d-(p.z-0.4));
    if(py<=px&&py<=pz){if(p.y+0.9>s.y+s.h/2){p.y=s.y+s.h;p.ground=s;if(p.vy<0)p.vy=0;}else{p.y=s.y-1.8;if(p.vy>0)p.vy=0;}}
    else if(px<=pz)p.x+=(p.x>s.x+s.w/2?px:-px);else p.z+=(p.z>s.z+s.d/2?pz:-pz);}
  var ix=inp.x+((inp.keys.KeyD||inp.keys.ArrowRight)?1:0)-((inp.keys.KeyA||inp.keys.ArrowLeft)?1:0),iy=inp.y+((inp.keys.KeyW||inp.keys.ArrowUp)?1:0)-((inp.keys.KeyS||inp.keys.ArrowDown)?1:0);
  var m=Math.hypot(ix,iy);if(m>1){ix/=m;iy/=m;}
  var fx=-Math.sin(pc.yaw),fz=-Math.cos(pc.yaw),rx=Math.cos(pc.yaw),rz=-Math.sin(pc.yaw),sp=8*(p.boost>0?1.9:1),wx=(fx*iy+rx*ix)*sp,wz=(fz*iy+rz*ix)*sp,k=Math.min(1,dt*(p.ground?14:5));
  p.vx+=(wx-p.vx)*k;p.vz+=(wz-p.vz)*k;if(p.boost>0)p.boost-=dt;
  var G=GRAVS[game.grav].g;p.vy-=G*dt;if(p.vy<-60)p.vy=-60;
  p.coy=p.ground?0.1:p.coy-dt;if(inp.jumpQ>0)inp.jumpQ-=dt;
  if(inp.jumpQ>0&&p.coy>0){p.vy=13;p.coy=0;inp.jumpQ=0;p.ground=null;sfx('jump');}
  p.x+=p.vx*dt;for(i=0;i<solids.length;i++){s=solids[i];if(overlap(s,p.x,p.y+0.02,p.z,0)){if(p.vx>0)p.x=s.x-0.4;else if(p.vx<0)p.x=s.x+s.w+0.4;else p.x=(p.x<s.x+s.w/2)?s.x-0.4:s.x+s.w+0.4;p.vx=0;}}
  p.z+=p.vz*dt;for(i=0;i<solids.length;i++){s=solids[i];if(overlap(s,p.x,p.y+0.02,p.z,0)){if(p.vz>0)p.z=s.z-0.4;else if(p.vz<0)p.z=s.z+s.d+0.4;else p.z=(p.z<s.z+s.d/2)?s.z-0.4:s.z+s.d+0.4;p.vz=0;}}
  var was=p.ground;p.ground=null;p.y+=p.vy*dt;
  for(i=0;i<solids.length;i++){s=solids[i];if(!overlap(s,p.x,p.y,p.z,0))continue;
    if(p.vy<=0){p.y=s.y+s.h;p.ground=s;if(s.t===T_BOUNCE){p.vy=22;p.ground=null;sfx('jump');}else p.vy=0;}else{p.y=s.y-1.8;p.vy=0;}}
  if(p.ground&&topOf(T_BOUNCE)){p.vy=22;p.ground=null;sfx('jump');}
  if(!p.ground&&was&&p.vy<=0&&was.t===T_MOVE&&overlap(was,p.x,p.y-0.25,p.z,0)){p.y=was.y+was.h;p.ground=was;p.vy=0;}
  if(rsol.length&&rotPass()){die();return;}
  for(i=0;i<solids.length;i++){s=solids[i];if(s.t===T_LAVA&&overlap(s,p.x,p.y,p.z,0.04)){die();return;}}
  if(p.y<p.kill){die();return;}
  if(p.ground){var gr=p.ground.rot?p.ground.t:-1;if(topOf(T_SPEED)||gr===T_SPEED)p.boost=0.45;var cq=topOf(T_CHECK)||(gr===T_CHECK?p.ground:null);
    if(cq&&!p.cps[cq.i]){p.cps={};p.cps[cq.i]=1;p.rs=cq.rot?{x:p.x,y:p.y+0.02,z:p.z}:{x:cq.bx+cq.w/2,y:cq.by+cq.h+0.02,z:cq.bz+cq.d/2};toast('Checkpoint!');sfx('good');}
    if(!won&&(topOf(T_FINISH)||gr===T_FINISH)){win();return;}}
  for(i=0;i<coins.length;i++){var c=coins[i];if(c.got)continue;var dx=c.x-p.x,dy=c.y-(p.y+0.9),dz=c.z-p.z;if(dx*dx+dy*dy+dz*dz<1.3){c.got=true;p.coins++;meshes[c.i].visible=false;sfx('good');}}
  var hs=Math.hypot(p.vx,p.vz);if(hs>0.6){var ty=Math.atan2(p.vx,p.vz),d=ty-p.yaw;while(d>Math.PI)d-=Math.PI*2;while(d<-Math.PI)d+=Math.PI*2;p.yaw+=d*Math.min(1,dt*12);p.walk+=dt*hs*1.4;}
}
function win(){won=true;mode='won';sfx('win');if(!playOnly){var be=curEntry();if(be&&!be.beat){be.beat=true;saveStore();}}$('wtime').textContent=pl.t.toFixed(1);$('wcoin').textContent=pl.coins+(coins.length?' / '+coins.length:'');$('wdie').textContent=pl.deaths;
  $('wm').textContent=playOnly?'You beat '+game.name+'.':'Your game works from start to finish.';$('wback').textContent=playOnly?'Make your own game':'Back to building';$('pwin').hidden=false;ui();}
function hud(){if(mode!=='play'){$('phud').hidden=true;return;}$('phud').hidden=false;$('phud').innerHTML='Time<b>'+pl.t.toFixed(1)+'</b>'+(coins.length?' Coins<b>'+pl.coins+'/'+coins.length+'</b>':'');}

/* ---------- sound ---------- */
var AC=null;
function sfx(n){try{if(!AC){var A=window.AudioContext||window.webkitAudioContext;if(!A)return;AC=new A();}if(AC.state==='suspended')AC.resume();
  var c={pop:['square',340,200,0.04,0.07],good:['triangle',520,880,0.08,0.14],bad:['sawtooth',260,70,0.09,0.3],win:['triangle',520,1040,0.1,0.4],jump:['triangle',300,620,0.06,0.12]}[n];
  var now=AC.currentTime,o=AC.createOscillator(),v=AC.createGain();o.connect(v);v.connect(AC.destination);o.type=c[0];o.frequency.setValueAtTime(c[1],now);o.frequency.exponentialRampToValueAtTime(c[2],now+c[4]);v.gain.setValueAtTime(c[3],now);v.gain.exponentialRampToValueAtTime(0.001,now+c[4]);o.start(now);o.stop(now+c[4]+0.02);}catch(e){}}

/* ---------- UI ---------- */
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;}
function btn(txt,fn,cls,label){var b=el('button','ib'+(cls?' '+cls:''),txt);b.type='button';if(label)b.setAttribute('aria-label',label);b.addEventListener('click',function(){fn();b.blur();});return b;}
function ui(){
  var ed=mode==='edit';
  [].forEach.call(document.querySelectorAll('.ed'),function(e){e.hidden=!ed||playOnly;});
  $('name').hidden=!ed&&!playOnly;$('name').readOnly=playOnly;$('bcopy').hidden=!playOnly;
  $('dock').hidden=!ed;$('undo').disabled=!undoS.length;$('redo').disabled=!redoS.length;
  var bp=$('bplay');bp.hidden=playOnly&&mode!=='won'&&false;bp.textContent=ed?'\u25B6 Play':(playOnly?'\u21BB Restart':'\u25A0 Stop');bp.className='ib '+(ed||playOnly?'go':'stop');
  $('jump').hidden=!(mode==='play'&&isTouch);$('stick').hidden=!(mode==='play'&&isTouch);
  $('tbuild').classList.toggle('on',tool==='build');$('tedit').classList.toggle('on',tool==='edit');
  [].forEach.call($('types').children,function(c,i){c.setAttribute('aria-pressed',tool==='build'&&i===curType?'true':'false');});
  $('colors').style.display=(tool==='build'&&(curType===T_BLOCK||curType===T_MOVE))?'flex':'none';
  [].forEach.call($('colors').children,function(c,i){c.setAttribute('aria-pressed',i===curColor?'true':'false');});
  $('hint').textContent=tool==='build'?TYPES[curType].n+': '+TYPES[curType].tip+' Tap to place it.':(sel<0?'Tap a part to change it.':dragMode==='size'?'Drag any side of the part to stretch it.':dragMode==='turn'?'Drag sideways to spin the part, up and down to tilt it.':'Drag the part to slide it.');
  drawSel();hud();}
function drawSel(){var s=$('sel');if(!s)return;if(mode!=='edit'||sel<0||!game.parts[sel]){s.hidden=true;return;}
  var p=game.parts[sel];s.hidden=false;s.innerHTML='';
  var small=H<460,dm=p.t===T_COIN?'move':dragMode,r; /* on a short screen only the rows for the chosen drag are shown, so the part stays in view */
  function modes(row){[['move','Move'],['size','Stretch'],['turn','Turn']].forEach(function(a){if(a[0]==='turn'&&p.t===T_SPAWN)return;var b=btn(a[1],function(){dragMode=a[0];ui();},dragMode===a[0]?'on':'');b.setAttribute('aria-pressed',dragMode===a[0]?'true':'false');row.appendChild(b);});}
  function arrows(row){row.appendChild(btn('\u25C0',function(){nudge(-1,0,0);},'','Move left'));row.appendChild(btn('\u25B6',function(){nudge(1,0,0);},'','Move right'));
    row.appendChild(btn('\u25B2',function(){nudge(0,1,0);},'','Move away'));row.appendChild(btn('\u25BC',function(){nudge(0,-1,0);},'','Move closer'));
    row.appendChild(btn('Up',function(){nudge(0,0,1);}));row.appendChild(btn('Down',function(){nudge(0,0,-1);}));}
  function ends(row){if(p.t!==T_SPAWN)row.appendChild(btn('Copy',dupSel));row.appendChild(btn('Delete',delSel,'del'));}
  r=el('div','rowx');r.appendChild(el('span','lab',TYPES[p.t].n));
  if(small&&p.t!==T_COIN){modes(r);ends(r);s.appendChild(r);if(dm==='move'){r=el('div','rowx');r.appendChild(el('span','lab','Move'));arrows(r);s.appendChild(r);}}
  else{arrows(r);ends(r);s.appendChild(r);if(p.t!==T_COIN){r=el('div','rowx');r.appendChild(el('span','lab','Drag to'));modes(r);s.appendChild(r);}}
  if(p.t!==T_COIN&&(!small||dm==='size')){r=el('div','rowx');r.appendChild(el('span','lab','Size'));
    [['w','Wide'],['h','Tall'],['d','Deep']].forEach(function(a){r.appendChild(el('span','lab',a[1]));r.appendChild(btn('\u2212',function(){change(function(q){q[a[0]]-=1;});lastSize[p.t]=[game.parts[sel].w,game.parts[sel].h,game.parts[sel].d];},'','Less '+a[1].toLowerCase()));
      r.appendChild(el('span','val',fmt(p[a[0]])));r.appendChild(btn('+',function(){change(function(q){q[a[0]]+=1;});lastSize[p.t]=[game.parts[sel].w,game.parts[sel].h,game.parts[sel].d];},'','More '+a[1].toLowerCase()));});s.appendChild(r);}
  if(p.t!==T_COIN&&p.t!==T_SPAWN&&(!small||dm==='turn')){r=el('div','rowx');r.appendChild(el('span','lab','Turn'));
    [['ry','Spin'],['rx','Tilt'],['rz','Roll']].forEach(function(a){r.appendChild(el('span','lab',a[1]));r.appendChild(btn('\u2212',function(){change(function(q){q[a[0]]-=15;});},'',a[1]+' back'));
      r.appendChild(el('span','val',p[a[0]]+'\u00B0'));r.appendChild(btn('+',function(){change(function(q){q[a[0]]+=15;});},'',a[1]+' more'));});
    if(p.rx||p.ry||p.rz)r.appendChild(btn('Straight',function(){change(function(q){q.rx=q.ry=q.rz=0;});}));s.appendChild(r);}
  if(p.t===T_MOVE&&(!small||dm==='move')){r=el('div','rowx');r.appendChild(el('span','lab','Moves'));r.appendChild(btn(['Side to side','Up and down','Forward and back'][p.ax],function(){change(function(q){q.ax=(q.ax+1)%3;});}));
    r.appendChild(el('span','lab','Far'));r.appendChild(btn('\u2212',function(){change(function(q){q.dist-=1;});},'','Less far'));r.appendChild(el('span','val',String(p.dist)));r.appendChild(btn('+',function(){change(function(q){q.dist+=1;});},'','Farther'));
    r.appendChild(el('span','lab','Speed'));r.appendChild(btn('\u2212',function(){change(function(q){q.spd-=1;});},'','Slower'));r.appendChild(el('span','val',String(p.spd)));r.appendChild(btn('+',function(){change(function(q){q.spd+=1;});},'','Faster'));s.appendChild(r);}
  if((p.t===T_BLOCK||p.t===T_MOVE)&&(!small||dm==='move')){r=el('div','rowx');COLORS.forEach(function(c,i){var b=el('button','sw');b.type='button';b.style.background=c;b.setAttribute('aria-label','Color '+(i+1));b.setAttribute('aria-pressed',i===p.c?'true':'false');
      b.addEventListener('click',function(){curColor=i;change(function(q){q.c=i;});});r.appendChild(b);});s.appendChild(r);}
}
function openPanel(id){$(id).hidden=false;}
function listGames(){var L=$('glist');L.innerHTML='';if(!store.games.length){L.appendChild(el('p','tag','No saved games yet.'));return;}
  store.games.forEach(function(e){var row=el('div','gm');row.appendChild(el('b','',e.name||'My Game'));row.appendChild(el('small','',e.id===store.cur?'open now':((e.data.length-4)+' parts')));
    if(e.id!==store.cur)row.appendChild(btn('Open',function(){try{game=unpack(e.data);}catch(x){toast('That game could not be opened');return;}store.cur=e.id;resetEditor();$('pmenu').hidden=true;saveStore();}));
    var del=btn('Delete',function(){if(del.textContent!=='Sure?'){del.textContent='Sure?';return;}store.games=store.games.filter(function(x){return x!==e;});
      if(e.id===store.cur){if(store.games.length){store.cur=store.games[0].id;game=unpack(store.games[0].data);}else{store.cur=null;game=starter();saveCur();}resetEditor();}saveStore();listGames();});row.appendChild(del);L.appendChild(row);});}
function resetEditor(){sel=-1;undoS=[];redoS=[];$('name').value=game.name;frameCam();syncAll();ui();}
function frameCam(){var sp=game.parts.filter(function(p){return p.t===T_SPAWN;})[0]||game.parts[0];if(sp){ec.tx=sp.x+sp.w/2;ec.ty=sp.y+2;ec.tz=sp.z+sp.d/2-6;}ec.yaw=0.6;ec.pitch=0.62;ec.dist=34;}
function seg(id,names,get,set){var box=$(id);box.innerHTML='';names.forEach(function(n,i){var b=btn(n,function(){var before=snap();set(i);applySky();commit(before);seg(id,names,get,set);},get()===i?'on':'');box.appendChild(b);});}
/* ---------- sending a game in for approval ---------- */
var W1='Happy Brave Speedy Clever Sunny Mighty Jolly Lucky Zippy Cosmic Bouncy Turbo Super Swift Merry Golden'.split(' '),W2='Otter Falcon Panda Comet Tiger Rocket Turtle Dolphin Badger Puffin Gecko Koala Wizard Pirate Robot Yeti'.split(' '),NICK=/^[A-Z][a-z]{2,9} [A-Z][a-z]{2,9} [0-9]{1,2}$/,TITLE=/^[A-Za-z0-9 '!?&-]{3,24}$/;
function rollNick(){var r=function(n){return Math.floor(Math.random()*n);};return W1[r(W1.length)]+' '+W2[r(W2.length)]+' '+(1+r(99));}
function nickname(fresh){var n=null;try{n=JSON.parse(localStorage.getItem('va_nick')||'null');}catch(e){}if(fresh||typeof n!=='string'||!NICK.test(n)){n=rollNick();try{localStorage.setItem('va_nick',JSON.stringify(n));}catch(e){}}return n;}
function sendNeed(){var e=curEntry();
  if(!game.parts.some(function(p){return p.t===T_FINISH;}))return 'First add a Finish pad, so the game can be won.';
  if(!TITLE.test(game.name)||game.name==='My Game'||game.name==='Sky Steps')return 'First give your game its own name, 3 to 24 letters or numbers. Type it in the box at the top.';
  if(!(e&&e.beat))return 'First beat your own game: press Play and reach the Finish. That shows it can be done.';
  return '';}
var statusAsked={};
function paintSend(){var A=window.ArcadeAPI,e=curEntry(),m=$('shmsg'),go=$('shgo'),need=$('shneed'),sub=e&&e.sub;$('shnick').textContent=nickname();go.hidden=false;go.disabled=false;go.textContent='Send it in';$('shnickrow').hidden=false;need.hidden=true;
  if(!A||!A.ready){m.textContent='Sending games in to go on the website is not switched on yet. For now you can share with a link.';go.hidden=true;$('shnickrow').hidden=true;return;}
  if(sub&&sub.s==='new'){m.textContent='Sent! Your game is waiting for a grown-up at Vilasi Arcade to approve it. Check back here later.';go.hidden=true;$('shnickrow').hidden=true;
    if(!statusAsked[sub.id]){statusAsked[sub.id]=1;A.status(sub.id).then(function(v){if(v&&v.s&&curEntry()===e){sub.s=v.s;sub.note=String(v.note||'').slice(0,300);saveStore();paintSend();}},function(){});}return;}
  if(sub&&sub.s==='ok'){m.textContent='Approved! Your game is on the website under Made by Players. If you change it, you can send in the new version.';go.textContent='Send in a new version';}
  else if(sub&&sub.s){m.textContent=({back:'Your game was sent back',no:'Your game was not approved',down:'Your game was taken off the website'}[sub.s]||'Your game was sent back')+(sub.note?': "'+sub.note+'"':'.')+' Change it, then send it in again.';go.textContent='Send it in again';}
  else m.textContent='Send your game in to Vilasi Arcade. When a grown-up there approves it, it goes on the website for everyone to play.';
  var n=sendNeed();if(n){need.textContent=n;need.hidden=false;go.disabled=true;}
  else if(sub&&sub.s&&sub.sent&&sub.sent===JSON.stringify(e.data)){need.textContent='This is the same version you already sent. Change something first.';need.hidden=false;go.disabled=true;}}
function sendIn(){var A=window.ArcadeAPI,e=curEntry(),m=$('shmsg'),go=$('shgo');if(!A||!A.ready||!e||sendNeed())return;
  var day=Date.now()-864e5;store.sent=(store.sent||[]).filter(function(t){return t>day;});if(store.sent.length>=6){m.textContent='You have sent in a lot of games today. Try again tomorrow.';return;}
  go.disabled=true;go.textContent='Sending...';
  encode(game).then(function(g){if(g.length>12000)throw new Error('big');return A.submit3(g,game.name,nickname());}).then(function(id){e.sub={id:id,s:'new',sent:JSON.stringify(e.data)};store.sent.push(Date.now());saveStore();sfx('good');paintSend();},
    function(err){go.disabled=false;go.textContent='Send it in';m.textContent=err&&err.message==='big'?'This game is too big to send. Take out some parts and try again.':'That did not send. Check your internet and try again.';});}
function share(){openPanel('pshare');paintSend();$('link').value='Making the link...';encode(game).then(function(s){$('link').value=location.origin+location.pathname+'?play#'+s;});}

/* ---------- pointer input ---------- */
var dragMode='move';
function fmt(v){return String(Math.round(v*100)/100);}
var ptr={},drag=null,pinch=null,look=null,stickId=null;
function onDown(e){if(e.pointerType==='touch'&&!isTouch){isTouch=true;ui();}
  try{cv.setPointerCapture(e.pointerId);}catch(x){}
  ptr[e.pointerId]={x:e.clientX,y:e.clientY,sx:e.clientX,sy:e.clientY,moved:false,btn:e.button,shift:e.shiftKey};
  var ids=Object.keys(ptr);
  if(mode==='play'){if(e.pointerType==='touch'&&e.clientX<W*0.45&&e.clientY>H*0.35&&stickId===null){stickId=e.pointerId;ptr[e.pointerId].stick=true;var st=$('stick');st.style.left=(e.clientX-60)+'px';st.style.top=(e.clientY-60)+'px';st.style.bottom='auto';}return;}
  if(mode!=='edit')return;
  if(ids.length===2){var a=ptr[ids[0]],b=ptr[ids[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),mx:(a.x+b.x)/2,my:(a.y+b.y)/2};drag=null;a.moved=b.moved=true;return;}
  if(tool==='edit'&&sel>=0&&e.button===0){var h=hitAt(e.clientX,e.clientY);if(h&&h.i===sel){var p=game.parts[sel],dm=(p.t===T_COIN||(p.t===T_SPAWN&&dragMode==='turn'))?'move':dragMode;
      if(dm==='size'){var l=[h.ln.x,h.ln.y,h.ln.z],ai=0;for(var k=1;k<3;k++)if(Math.abs(l[k])>Math.abs(l[ai]))ai=k;var sg=l[ai]>0?1:-1,u=new THREE.Vector3(ai===0?sg:0,ai===1?sg:0,ai===2?sg:0).applyQuaternion(meshes[sel].quaternion);
        var c0=new THREE.Vector3(p.x+p.w/2,p.y+p.h/2,p.z+p.d/2),a2=c0.clone().project(cam),b2=c0.clone().add(u).project(cam),sx=(b2.x-a2.x)*W/2,sy=-(b2.y-a2.y)*H/2;
        if(sx*sx+sy*sy<4){var m2=Math.hypot(sx,sy)||1;sx=sx/m2*2;sy=sy/m2*2;if(!isFinite(sx)||(!sx&&!sy)){sx=0;sy=-2;}}
        drag={k:'size',a:ai,u:u,sx:sx,sy:sy,x0:e.clientX,y0:e.clientY,s0:[p.w,p.h,p.d],c0:c0,before:snap(),did:false};}
      else if(dm==='turn')drag={k:'turn',x0:e.clientX,y0:e.clientY,r0:[p.rx,p.ry,p.rz],f:camAxes().f,before:snap(),did:false};
      else drag={k:'move',y:h.p.y,ox:h.p.x-p.x,oz:h.p.z-p.z,before:snap(),did:false};}}}
function onMove(e){var q=ptr[e.pointerId];if(!q)return;var dx=e.clientX-q.x,dy=e.clientY-q.y;q.x=e.clientX;q.y=e.clientY;
  if(Math.hypot(q.x-q.sx,q.y-q.sy)>7)q.moved=true;
  if(mode==='play'){if(q.stick){var vx=(q.x-q.sx)/50,vy=(q.y-q.sy)/50,m=Math.hypot(vx,vy);if(m>1){vx/=m;vy/=m;}inp.x=vx;inp.y=-vy;$('stick').firstChild.style.transform='translate('+vx*34+'px,'+vy*34+'px)';}
    else{pc.yaw-=dx*0.006;pc.pitch=Math.max(-0.2,Math.min(1.35,pc.pitch+dy*0.005));}return;}
  if(mode!=='edit')return;var ids=Object.keys(ptr);
  if(pinch&&ids.length>=2){var a=ptr[ids[0]],b=ptr[ids[1]],d=Math.hypot(a.x-b.x,a.y-b.y),mx=(a.x+b.x)/2,my=(a.y+b.y)/2;
    if(pinch.d>0)ec.dist=Math.max(6,Math.min(200,ec.dist*pinch.d/Math.max(1,d)));pan(mx-pinch.mx,my-pinch.my);pinch.d=d;pinch.mx=mx;pinch.my=my;return;}
  if(drag&&q.moved&&drag.k==='size'){var pp=game.parts[sel],K=['w','h','d'][drag.a],tt=((q.x-drag.x0)*drag.sx+(q.y-drag.y0)*drag.sy)/(drag.sx*drag.sx+drag.sy*drag.sy),nv=Math.max(0.25,Math.min(drag.a===1?40:80,Math.round((drag.s0[drag.a]+tt)*4)/4));
    if(nv!==pp[K]){var dl=nv-drag.s0[drag.a],cc=drag.c0.clone().addScaledVector(drag.u,dl/2);pp[K]=nv;pp.x=cc.x-pp.w/2;pp.y=cc.y-pp.h/2;pp.z=cc.z-pp.d/2;game.parts[sel]=cleanPart(pp);drag.did=true;syncOne(sel);}return;}
  if(drag&&q.moved&&drag.k==='turn'){var pt=game.parts[sel],yy=clampA(drag.r0[1]+(q.x-drag.x0)*0.5),tl=(q.y-drag.y0)*0.5,nx2=drag.r0[0],nz2=drag.r0[2];
    if(Math.abs(q.y-drag.y0)>Math.abs(q.x-drag.x0)*0.5||drag.tilting){drag.tilting=true;if(drag.f[0])nz2=clampA(nz2+tl*drag.f[0]);else nx2=clampA(nx2-tl*drag.f[1]);}
    if(yy!==pt.ry||nx2!==pt.rx||nz2!==pt.rz){pt.ry=yy;pt.rx=nx2;pt.rz=nz2;drag.did=true;syncOne(sel);}return;}
  if(drag&&q.moved){pointerRay(q.x,q.y);var o=ray.ray.origin,dr=ray.ray.direction;if(Math.abs(dr.y)>0.001){var t=(drag.y-o.y)/dr.y;if(t>0&&t<600){var p=game.parts[sel],nx=Math.round(o.x+dr.x*t-drag.ox),nz=Math.round(o.z+dr.z*t-drag.oz);
        nx=Math.max(-LIM,Math.min(LIM,nx));nz=Math.max(-LIM,Math.min(LIM,nz));if(nx!==p.x||nz!==p.z){p.x=nx;p.z=nz;drag.did=true;syncOne(sel);}}}return;}
  if(q.moved){if(q.btn===2||q.shift)pan(dx,dy);else{ec.yaw-=dx*0.006;ec.pitch=Math.max(0.08,Math.min(1.5,ec.pitch+dy*0.005));}}}
function pan(dx,dy){var k=ec.dist*0.0016,rx=Math.cos(ec.yaw),rz=-Math.sin(ec.yaw),fx=-Math.sin(ec.yaw),fz=-Math.cos(ec.yaw);ec.tx-=(rx*dx-fx*dy)*k;ec.tz-=(rz*dx-fz*dy)*k;ec.tx=Math.max(-LIM,Math.min(LIM,ec.tx));ec.tz=Math.max(-LIM,Math.min(LIM,ec.tz));}
function onUp(e){var q=ptr[e.pointerId];if(!q)return;delete ptr[e.pointerId];
  if(q.stick){stickId=null;inp.x=inp.y=0;$('stick').firstChild.style.transform='';var st=$('stick');st.style.left='';st.style.top='';st.style.bottom='';}
  if(Object.keys(ptr).length<2)pinch=null;
  if(mode!=='edit')return;
  if(drag){var d=drag;drag=null;if(d.did){var dp=game.parts[sel];if(dp&&d.k==='size')lastSize[dp.t]=[dp.w,dp.h,dp.d];commit(d.before);return;}}
  if(q.moved||q.btn!==0||e.type==='pointercancel')return;
  var h=hitAt(e.clientX,e.clientY);
  if(tool==='build'){if(h)placeAt(h);}
  else{sel=h&&h.i>=0?h.i:-1;syncSel();ui();}}

/* ---------- boot ---------- */
function fail(msg){$('errm').textContent=msg;$('err').hidden=false;}
function boot(){
  cv=$('c');
  try{R=new THREE.WebGLRenderer({canvas:cv,antialias:true,powerPreference:'high-performance'});}catch(e){fail('This device could not start 3D graphics.');return;}
  scene=new THREE.Scene();cam=new THREE.PerspectiveCamera(58,1,0.1,700);ray=new THREE.Raycaster();
  hemi=new THREE.HemisphereLight(0xffffff,0x5a6a8a,0.75);scene.add(hemi);sun=new THREE.DirectionalLight(0xffffff,1);sun.position.set(40,80,30);scene.add(sun);
  unitBox=new THREE.BoxGeometry(1,1,1);coinGeo=new THREE.CylinderGeometry(0.42,0.42,0.14,20);poleGeo=new THREE.CylinderGeometry(0.06,0.06,2.2,8);coneGeo=new THREE.ConeGeometry(0.42,0.8,12);starGeo=new THREE.OctahedronGeometry(0.62);
  grid=new THREE.GridHelper(LIM*2,LIM*2,0x8fa0ff,0x4a559a);grid.material.transparent=true;grid.material.opacity=0.35;grid.position.y=-0.01;scene.add(grid);
  var sg=new THREE.BufferGeometry(),sp=[];for(var i=0;i<500;i++){var a=Math.random()*6.283,b=Math.acos(Math.random()*1.6-0.6),r=420;sp.push(Math.sin(b)*Math.cos(a)*r,Math.cos(b)*r,Math.sin(b)*Math.sin(a)*r);}
  sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));stars=new THREE.Points(sg,new THREE.PointsMaterial({color:0xffffff,size:1.6,sizeAttenuation:false,fog:false}));scene.add(stars);
  isTouch=!!(window.matchMedia&&matchMedia('(pointer:coarse)').matches);
  TYPES.forEach(function(t,i){var b=el('button','chip');b.type='button';var sw=el('i');sw.style.background=t.c;b.appendChild(sw);b.appendChild(document.createTextNode(t.n));
    b.addEventListener('click',function(){curType=i;tool='build';sel=-1;syncSel();ui();});$('types').appendChild(b);});
  COLORS.forEach(function(c,i){var b=el('button','sw');b.type='button';b.style.background=c;b.setAttribute('aria-label','Color '+(i+1));b.addEventListener('click',function(){curColor=i;ui();});$('colors').appendChild(b);});
  $('tbuild').addEventListener('click',function(){tool='build';sel=-1;syncSel();ui();});$('tedit').addEventListener('click',function(){tool='edit';ui();});
  $('undo').addEventListener('click',undo);$('redo').addEventListener('click',redo);
  $('bmenu').addEventListener('click',function(){listGames();openPanel('pmenu');});$('bset').addEventListener('click',function(){
    seg('skyseg',SKIES.map(function(s){return s.n;}),function(){return game.sky;},function(i){game.sky=i;});seg('gravseg',GRAVS.map(function(s){return s.n;}),function(){return game.grav;},function(i){game.grav=i;});openPanel('pset');});
  $('bshare').addEventListener('click',share);$('shgo').addEventListener('click',sendIn);$('shnew').addEventListener('click',function(){nickname(true);paintSend();});$('bhelp').addEventListener('click',function(){openPanel('phelp');});
  $('lcopy').addEventListener('click',function(){var t=$('link').value,ok=function(){$('lcopy').textContent='Copied!';},no=function(){$('link').select();$('lcopy').textContent='Press and hold the link to copy';};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,no);else no();});
  [].forEach.call(document.querySelectorAll('[data-close]'),function(b){b.addEventListener('click',function(){b.closest('.panel').hidden=true;$('lcopy').textContent='Copy link';});});
  $('gnew').addEventListener('click',function(){store.cur=null;game=starter();saveCur();resetEditor();$('pmenu').hidden=true;});
  $('gex').addEventListener('click',function(){store.cur=null;game=example();saveCur();resetEditor();$('pmenu').hidden=true;});
  $('bplay').addEventListener('click',function(){if(mode==='edit')startPlay();else if(playOnly){stopPlay();startPlay();}else stopPlay();$('bplay').blur();});
  $('wagain').addEventListener('click',function(){stopPlay();startPlay();});
  $('wback').addEventListener('click',function(){if(playOnly){location.href=location.pathname;return;}stopPlay();});
  $('bcopy').addEventListener('click',function(){playOnly=false;store.cur=null;game.name=cleanName(game.name+' copy');saveCur();history.replaceState(null,'',location.pathname);stopPlay();resetEditor();toast('This copy is yours to change');});
  $('name').addEventListener('change',function(){if(playOnly)return;var before=snap();game.name=cleanName($('name').value);$('name').value=game.name;commit(before);});
  $('name').addEventListener('keydown',function(e){e.stopPropagation();if(e.key==='Enter')$('name').blur();});
  cv.addEventListener('pointerdown',onDown);cv.addEventListener('pointermove',onMove);cv.addEventListener('pointerup',onUp);cv.addEventListener('pointercancel',onUp);
  cv.addEventListener('contextmenu',function(e){e.preventDefault();});
  cv.addEventListener('wheel',function(e){e.preventDefault();if(mode==='edit')ec.dist=Math.max(6,Math.min(200,ec.dist*Math.exp(e.deltaY*0.0012)));else pc.dist=Math.max(4,Math.min(22,pc.dist*Math.exp(e.deltaY*0.0012)));},{passive:false});
  var jb=$('jump');jb.addEventListener('pointerdown',function(e){e.preventDefault();inp.jumpQ=0.14;});jb.addEventListener('contextmenu',function(e){e.preventDefault();});
  window.addEventListener('keydown',function(e){var c=e.code;if(e.target&&e.target.tagName==='INPUT')return;
    if(mode==='play'){if(c==='Space'){e.preventDefault();if(!e.repeat)inp.jumpQ=0.14;}else if(c==='Escape'&&!playOnly)stopPlay();else if(c==='KeyR'){die();}else{inp.keys[c]=true;if(c.indexOf('Arrow')===0)e.preventDefault();}return;}
    if(mode!=='edit')return;
    if((e.ctrlKey||e.metaKey)&&c==='KeyZ'){e.preventDefault();if(e.shiftKey)redo();else undo();return;}
    if((e.ctrlKey||e.metaKey)&&c==='KeyY'){e.preventDefault();redo();return;}
    if(sel>=0){var mv={ArrowLeft:[-1,0,0],ArrowRight:[1,0,0],ArrowUp:[0,1,0],ArrowDown:[0,-1,0],KeyR:[0,0,1],KeyF:[0,0,-1],PageUp:[0,0,1],PageDown:[0,0,-1]}[c];
      if(mv){e.preventDefault();nudge(mv[0],mv[1],mv[2]);return;}if(c==='Delete'||c==='Backspace'){e.preventDefault();delSel();return;}if(c==='KeyC'&&!e.ctrlKey&&!e.metaKey){dupSel();return;}if(c==='Escape'){sel=-1;syncSel();ui();return;}}
    else{var pv={ArrowLeft:[40,0],ArrowRight:[-40,0],ArrowUp:[0,40],ArrowDown:[0,-40],KeyA:[40,0],KeyD:[-40,0],KeyW:[0,40],KeyS:[0,-40]}[c];if(pv){e.preventDefault();pan(pv[0],pv[1]);}}
    if(c==='KeyP')startPlay();});
  window.addEventListener('keyup',function(e){inp.keys[e.code]=false;});
  window.addEventListener('blur',function(){inp.keys={};inp.x=inp.y=0;});
  window.addEventListener('resize',resize);window.addEventListener('orientationchange',function(){setTimeout(resize,200);});
  document.addEventListener('gesturestart',function(e){e.preventDefault();});
  resize();loadStore();
  var hash=location.hash.slice(1),wantPlay=/[?&]play\b/.test(location.search)||hash.length>8;
  var go=function(){$('name').value=game.name;frameCam();syncAll();ui();requestAnimationFrame(frame);
    if(playOnly)startPlay();else if(!store.games.length||!localStorage.getItem(KEY+'_seen')){openPanel('phelp');try{localStorage.setItem(KEY+'_seen','1');}catch(e){}}};
  if(wantPlay&&hash){decode(hash).then(function(g){game=g;playOnly=true;go();},function(){fail('That game link is broken or was cut short. Ask for a new link.');});}
  else{var cur=store.games.filter(function(x){return x.id===store.cur;})[0]||store.games[0];
    if(cur){try{game=unpack(cur.data);store.cur=cur.id;}catch(e){game=starter();}}else{game=starter();saveCur();}go();}
  window.VS={get game(){return game;},get mode(){return mode;},get pl(){return pl;},get sel(){return sel;},set sel(v){sel=v;syncSel();ui();},inp:inp,pc:pc,ec:ec,get solids(){return solids;},get rsol(){return rsol;},get dragMode(){return dragMode;},set dragMode(v){dragMode=v;ui();},
    add:addPart,change:change,del:delSel,dup:dupSel,undo:undo,redo:redo,play:startPlay,stop:stopPlay,step:function(n){for(var i=0;i<n&&mode==='play';i++)stepPlay(FIX);hud();},
    encode:encode,decode:decode,load:function(g){game=cleanGame(g);resetEditor();},starter:starter,example:example,setTool:function(t,ty){tool=t;if(ty!==undefined)curType=ty;ui();},
    hitAt:hitAt,placeAt:placeAt,manual:function(v){manual=!!v;},render:function(){draw(0);},project:function(x,y,z){var v=new THREE.Vector3(x,y,z).project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H];},get store(){return store;},get playOnly(){return playOnly;}};
}
function resize(){W=window.innerWidth;H=window.innerHeight;R.setPixelRatio(Math.min(2,window.devicePixelRatio||1));R.setSize(W,H,false);cam.aspect=W/H;cam.updateProjectionMatrix();drawSel();}
var last=0,manual=false;
function draw(dt){
  clock+=dt;if(toastT&&clock>toastT){toastT=0;$('toast').classList.remove('on');}
  for(var i=0;i<meshes.length;i++){var u=meshes[i].userData;if(u.spin){if(u.spin.geometry===coinGeo)u.spin.rotation.z=clock*2.4;else{u.spin.rotation.y=clock*1.6;u.spin.position.y=u.bob+Math.sin(clock*2.2)*0.18;}}if(u.bobm)u.bobm.position.y=u.bob+Math.sin(clock*2.6)*0.14;}
  if(mode==='edit'){var cp=Math.cos(ec.pitch);cam.position.set(ec.tx+Math.sin(ec.yaw)*cp*ec.dist,ec.ty+Math.sin(ec.pitch)*ec.dist,ec.tz+Math.cos(ec.yaw)*cp*ec.dist);cam.lookAt(ec.tx,ec.ty,ec.tz);}
  else if(pl){for(i=0;i<allS.length;i++){var s=allS[i];if(s.t===T_MOVE)meshes[s.i].position.set(s.x+s.w/2,s.y+s.h/2,s.z+s.d/2);}
    avatar.position.set(pl.x,pl.y,pl.z);avatar.rotation.y=pl.yaw;var u=avatar.userData,w=pl.walk*0.64,k=Math.min(1,Math.hypot(pl.vx,pl.vz)/6),air=pl.ground?0:0.45;
    u.fl.position.y=0.16+Math.max(0,Math.sin(w))*0.28*k;u.fr.position.y=0.16+Math.max(0,-Math.sin(w))*0.28*k;u.fl.position.z=0.05+Math.cos(w)*0.3*k;u.fr.position.z=0.05-Math.cos(w)*0.3*k;
    u.body.position.y=1.0+Math.abs(Math.sin(w))*0.06*k;u.head.rotation.z=Math.sin(w*0.5)*0.04*k;
    u.hl.position.set(-0.84,1.05+air+Math.sin(w)*0.12*k,0.1-Math.sin(w)*0.3*k);u.hr.position.set(0.84,1.05+air-Math.sin(w)*0.12*k,0.1+Math.sin(w)*0.3*k);u.tip.scale.setScalar(0.12+Math.sin(clock*6+pl.walk)*0.015);
    var c2=Math.cos(pc.pitch),tx=pl.x,ty=pl.y+1.5,tz=pl.z;cam.position.set(tx+Math.sin(pc.yaw)*c2*pc.dist,ty+Math.sin(pc.pitch)*pc.dist,tz+Math.cos(pc.yaw)*c2*pc.dist);cam.lookAt(tx,ty,tz);}
  stars.position.copy(cam.position);R.render(scene,cam);}
function frame(ts){if(!manual){var dt=Math.min(0.05,(ts-last)/1000||0);last=ts;if(mode==='play'){pacc+=dt;var n=0;while(pacc>=FIX&&n<5&&mode==='play'){stepPlay(FIX);pacc-=FIX;n++;}if(n===5)pacc=0;hud();}draw(dt);}requestAnimationFrame(frame);}
document.addEventListener('visibilitychange',function(){last=performance.now();pacc=0;});
/* load the 3D library the same way the other arcade games do (a plain script tag, so the site's saved copy can be used); if that fails, try once more straight from the network */
function loadThree(url,again){var sc=document.createElement('script');sc.src=url;sc.onload=boot;
  sc.onerror=function(){if(again)loadThree(THREE_URL+'?fresh=1',false);else fail('The 3D engine could not load. Check your connection and try again.');};document.head.appendChild(sc);}
loadThree(THREE_URL,true);
})();
