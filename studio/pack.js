/* Vilasi Studio game data: cleaning, packing into a link-safe string, unpacking, and a small picture of a game.
   The same rules live in studio/studio.js; test/studio/submit.py checks that the two agree. Used by the review page and the players' gallery. */
(function(){
'use strict';
var MAXP=400,LIM=120;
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
/* a top-down picture of the game on a canvas */
function thumb(cv,src){return (typeof src==='string'?decode(src):Promise.resolve(src)).then(function(g){
  var c=cv.getContext('2d'),W=cv.width,H=cv.height,sky=['#5db9ff','#ff9a6b','#141a4a','#05060f'][g.sky]||'#5db9ff';c.fillStyle=sky;c.fillRect(0,0,W,H);
  var ps=g.parts.slice().sort(function(a,b){return (a.y+a.h)-(b.y+b.h);}),x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;if(!ps.length)return g;
  ps.forEach(function(p){var ex=p.t===T_MOVE&&p.ax===0?p.dist:0,ez=p.t===T_MOVE&&p.ax===2?p.dist:0;x0=Math.min(x0,p.x);x1=Math.max(x1,p.x+p.w+ex);z0=Math.min(z0,p.z);z1=Math.max(z1,p.z+p.d+ez);});
  /* the course usually runs along z: lay the long side across the picture */
  var flip=(z1-z0)>(x1-x0),gw=flip?z1-z0:x1-x0,gh=flip?x1-x0:z1-z0,s=Math.min((W-24)/gw,(H-24)/gh,26),ox=(W-gw*s)/2,oy=(H-gh*s)/2;
  ps.forEach(function(p){var col=p.t===T_BLOCK||p.t===T_MOVE?COLORS[p.c]:TYPES[p.t].c,px,py,pw,ph;
    if(flip){px=ox+(z1-(p.z+p.d))*s;py=oy+(p.x-x0)*s;pw=p.d*s;ph=p.w*s;}else{px=ox+(p.x-x0)*s;py=oy+(p.z-z0)*s;pw=p.w*s;ph=p.d*s;}
    if(p.t!==T_COIN&&p.ry){c.save();c.translate(px+pw/2,py+ph/2);c.rotate(-p.ry*Math.PI/180);c.fillStyle='rgba(0,0,0,.22)';c.fillRect(-pw/2+2,-ph/2+3,pw,ph);c.fillStyle=col;c.fillRect(-pw/2,-ph/2,Math.max(2,pw),Math.max(2,ph));c.restore();return;}
    c.fillStyle='rgba(0,0,0,.22)';c.fillRect(px+2,py+3,pw,ph);c.fillStyle=col;
    if(p.t===T_COIN){c.beginPath();c.arc(px+pw/2,py+ph/2,Math.max(2.5,s*0.4),0,Math.PI*2);c.fill();}else{c.fillRect(px,py,Math.max(2,pw),Math.max(2,ph));if(p.t===T_SPAWN||p.t===T_FINISH){c.strokeStyle='#fff';c.lineWidth=2;c.strokeRect(px+1,py+1,Math.max(2,pw)-2,Math.max(2,ph)-2);}}});
  return g;});}
window.StudioPack={encode:encode,decode:decode,clean:cleanGame,cleanName:cleanName,thumb:thumb,link:function(s){return '../studio/?play#'+s;},OKG:/^[jz][A-Za-z0-9_-]{10,12000}$/};
})();
