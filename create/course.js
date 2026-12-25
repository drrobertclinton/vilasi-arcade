/* Vilasi Arcade course maker: the rules of an obstacle course (Sim), how it is drawn (Draw) and the full-screen player (Player).
   A course is {st: style id, w: columns, d: string of w*14 piece letters, row by row}. Sim has no page code, so tests can run it alone. */
(function(root){
'use strict';
var T=32,H=14,MINW=30,MAXW=120,PW=20,PH=26;
/* piece letters. The server only accepts these letters, so a course can never carry text or code. */
var PIECES={
  '#':{n:'Block',drag:1},'=':{n:'Platform',drag:1},'~':{n:'Crumbler',drag:1},'h':{n:'Slider'},'v':{n:'Lift'},'j':{n:'Spring'},
  '^':{n:'Spikes',drag:1},'l':{n:'Goo',drag:1},'s':{n:'Spinner'},'z':{n:'Rover'},'o':{n:'Coin',drag:1},'c':{n:'Checkpoint'},'S':{n:'Start',one:1},'F':{n:'Finish',one:1}};
var STYLES={
  sky:{n:'Sky Park',feel:'Classic jumps',g:1500,j:565,run:190,acc:2400,fr:2600,air:1700,bg:['#3f9ff0','#c4ecff'],body:'#9a6240',dark:'#7d4c30',top:'#4cc75c',plat:'#ffb03a',goo:'#7a4be0',gooTop:'#a47bff'},
  lava:{n:'Lava Cavern',feel:'Fast feet',g:1650,j:592,run:235,acc:2800,fr:2800,air:2000,bg:['#220c24','#8f2d1c'],body:'#5c4456',dark:'#463342',top:'#a3788a',plat:'#ffd05a',goo:'#ff4a17',gooTop:'#ffb02e'},
  ice:{n:'Frozen Peak',feel:'Slippery ground',g:1500,j:565,run:205,acc:620,fr:210,air:1100,bg:['#5b9be0','#e4f4ff'],body:'#5f9fd6',dark:'#4a86bd',top:'#f6fcff',plat:'#ff8fb4',goo:'#1f5fae',gooTop:'#59a6f0'},
  moon:{n:'Moon Base',feel:'Floaty jumps',g:760,j:425,run:180,acc:2000,fr:2200,air:1300,bg:['#090b2a','#35307c'],body:'#777ca6',dark:'#5e628a',top:'#c9cef0',plat:'#35d7ff',goo:'#1f9e5a',gooTop:'#5ee37f'}};
function valid(c){
  if(!c||!STYLES[c.st]||typeof c.d!=='string')return false;var w=c.w|0;if(w!==c.w||w<MINW||w>MAXW||c.d.length!==w*H)return false;
  var s=0,f=0;for(var i=0;i<c.d.length;i++){var ch=c.d[i];if(ch==='.')continue;if(!PIECES.hasOwnProperty(ch))return false;if(ch==='S')s++;if(ch==='F')f++;}
  return s===1&&f===1;
}

/* ---------------- the rules ---------------- */
function Sim(c){
  this.c=c;this.s=STYLES[c.st];this.w=c.w;this.t=0;this.coins={};this.got=0;this.total=0;this.falls=0;this.cr={};this.movers=[];this.saws=[];this.done=false;this.dead=0;this.ev=[];
  for(var y=0;y<H;y++)for(var x=0;x<c.w;x++){var ch=c.d[y*c.w+x];
    if(ch==='h'||ch==='v')this.movers.push({k:ch,bx:x*T,by:y*T,x:x*T,y:y*T,px:x*T,py:y*T,ph:(x*7%5)*0.6});
    else if(ch==='s'||ch==='z')this.saws.push({k:ch,bx:x*T+16,by:y*T+16,x:x*T+16,y:y*T+16,ph:(x*3%5)*0.7});
    else if(ch==='o')this.total++;
    else if(ch==='S')this.sx=x*T+6,this.sy=y*T+T-PH;}
  this.cp=null;this.place();this.moveParts();
}
Sim.prototype.at=function(x,y){return x<0||x>=this.w||y<0||y>=H?'.':this.c.d[y*this.w+x];};
Sim.prototype.solid=function(x,y){return (x<0||x>=this.w)?false:this.at(x,y)==='#';};
Sim.prototype.place=function(){this.p={x:this.cp?this.cp.x:this.sx,y:this.cp?this.cp.y:this.sy,vx:0,vy:0,on:false,coy:0,buf:0,face:1,m:null,held:false,spr:false,run:0,land:0};};
Sim.prototype.moveParts=function(){var i,m;
  for(i=0;i<this.movers.length;i++){m=this.movers[i];m.px=m.x;m.py=m.y;var o=Math.sin(this.t*1.35+m.ph)*T*2;if(m.k==='h')m.x=m.bx+o;else m.y=m.by+o;}
  for(i=0;i<this.saws.length;i++){m=this.saws[i];if(m.k==='z')m.x=m.bx+Math.sin(this.t*1.7+m.ph)*T*2;}};
Sim.prototype.hitSolid=function(x,y){var x0=Math.floor(x/T),x1=Math.floor((x+PW-0.01)/T),y0=Math.floor(y/T),y1=Math.floor((y+PH-0.01)/T);
  for(var j=y0;j<=y1;j++)for(var i=x0;i<=x1;i++)if(this.solid(i,j))return {x:i,y:j};return null;};
Sim.prototype.die=function(){if(this.dead)return;this.dead=0.55;this.falls++;this.ev.push('hit');};
/* inp: {l,r,j}. dt is always 1/60 */
Sim.prototype.step=function(inp,dt){
  if(this.done)return;this.t+=dt;this.moveParts();var s=this.s,p=this.p,i,k,h;
  for(k in this.cr){this.cr[k]+=dt;if(this.cr[k]>2.8)delete this.cr[k];}
  if(this.dead){this.dead-=dt;if(this.dead<=0){this.dead=0;this.cr={};this.place();}return;}
  if(p.m){var m=p.m,nx=p.x+(m.x-m.px);if(!this.hitSolid(nx,p.y))p.x=nx;var ny=m.y-PH;if(!this.hitSolid(p.x,ny))p.y=ny;else p.m=null;}
  var dir=(inp.r?1:0)-(inp.l?1:0),want=dir*s.run,rate=p.on?(dir?s.acc:s.fr):(dir?s.air:s.air*0.5);
  if(p.vx<want)p.vx=Math.min(want,p.vx+rate*dt);else if(p.vx>want)p.vx=Math.max(want,p.vx-rate*dt);
  if(dir)p.face=dir;if(p.on)p.run+=Math.abs(p.vx)*dt;if(p.land>0)p.land-=dt;
  p.buf=inp.j&&!p.held?0.12:Math.max(0,p.buf-dt);p.held=!!inp.j;p.coy=p.on?0.09:Math.max(0,p.coy-dt);
  if(p.buf>0&&p.coy>0){p.vy=-s.j;p.buf=0;p.coy=0;p.on=false;p.m=null;p.spr=false;this.ev.push('jump');}
  p.vy+=s.g*(p.vy<0&&!p.held&&!p.spr?2.1:1)*dt;if(p.vy>720)p.vy=720;if(p.vy>=0)p.spr=false;
  p.x+=p.vx*dt;if((h=this.hitSolid(p.x,p.y))){p.x=p.vx>0?h.x*T-PW:(h.x+1)*T;p.vx=0;if(this.hitSolid(p.x,p.y))p.x-=0;}
  if(p.x<0){p.x=0;p.vx=0;}if(p.x>this.w*T-PW){p.x=this.w*T-PW;p.vx=0;}
  var pb=p.y+PH,was=p.on,vy0=p.vy;p.y+=p.vy*dt;p.on=false;p.m=null;
  if((h=this.hitSolid(p.x,p.y))){if(p.vy>0){p.y=h.y*T-PH;p.on=true;}else p.y=(h.y+1)*T;p.vy=0;}
  var b=p.y+PH,x0=Math.floor(p.x/T),x1=Math.floor((p.x+PW-0.01)/T);
  if(p.vy>=0&&!p.on){
    var ty=Math.floor(b/T);
    for(i=x0;i<=x1;i++){k=this.at(i,ty);var top=ty*T;if((k==='='||k==='~')&&pb<=top+0.6&&b>=top){var key=i+','+ty;if(k==='~'){if(this.cr[key]>0.4)continue;if(this.cr[key]==null){this.cr[key]=0;this.ev.push('pop');}}p.y=top-PH;p.vy=0;p.on=true;}}
    for(i=0;i<this.movers.length&&!p.on;i++){var q=this.movers[i];if(p.x+PW>q.x&&p.x<q.x+T*2&&pb<=q.py+3&&b>=q.y-0.5){p.y=q.y-PH;p.vy=0;p.on=true;p.m=q;}}
  }
  if(p.on&&!was&&vy0>200)p.land=0.12;
  /* touching things */
  var y0=Math.floor(p.y/T),y1=Math.floor((p.y+PH-0.01)/T);
  for(var j=y0;j<=y1;j++)for(i=x0;i<=x1;i++){k=this.at(i,j);if(k==='.'||k==='#')continue;var tx=i*T,tt=j*T;
    if(k==='o'){key=i+','+j;if(!this.coins[key]){this.coins[key]=1;this.got++;this.ev.push('good');}}
    else if(k==='^'){if(p.x+PW>tx+6&&p.x<tx+26&&p.y+PH>tt+15)return this.die();}
    else if(k==='l'){if(p.y+PH>tt+10)return this.die();}
    else if(k==='j'){if(p.vy>=0&&p.y+PH>tt+14&&p.x+PW>tx+4&&p.x<tx+28){p.vy=-s.j*1.48;p.y=tt+14-PH;p.spr=true;p.on=false;p.coy=0;p.m=null;this.sq=key=i+','+j;this.sqT=this.t;this.ev.push('spring');}}
    else if(k==='c'){if(!this.cp||this.cp.k!==i+','+j){this.cp={k:i+','+j,x:tx+6,y:tt+T-PH};this.ev.push('check');}}
    else if(k==='F'){this.done=true;this.ev.push('win');return;}}
  for(i=0;i<this.saws.length;i++){var w=this.saws[i],cx=Math.max(p.x,Math.min(w.x,p.x+PW)),cy=Math.max(p.y,Math.min(w.y,p.y+PH));if((cx-w.x)*(cx-w.x)+(cy-w.y)*(cy-w.y)<13*13)return this.die();}
  if(p.y>H*T+40)this.die();
};
Sim.prototype.stars=function(){return 1+(this.got===this.total?1:0)+(this.falls===0?1:0);};

/* ---------------- starter courses ---------------- */
function grid(w){var a=[];for(var i=0;i<w*H;i++)a.push('.');
  return {w:w,a:a,set:function(x,y,c){if(x>=0&&x<w&&y>=0&&y<H)a[y*w+x]=c;return this;},row:function(x0,x1,y,c){for(var x=x0;x<=x1;x++)this.set(x,y,c);return this;},
    ground:function(x0,x1,y){for(var j=y;j<H;j++)this.row(x0,x1,j,'#');return this;},out:function(){return a.join('');}};}
var STARTERS={
  blank:function(w){return grid(w).ground(0,w-1,11).set(2,10,'S').set(w-3,10,'F').out();},
  easy:function(){var g=grid(60);
    g.ground(0,9,11).set(2,10,'S').row(6,8,9,'o');g.ground(12,18,11).set(15,10,'^');g.row(20,22,9,'=').row(20,22,8,'o');g.ground(24,30,11).set(27,10,'c');
    g.row(32,33,10,'~').row(35,36,9,'~').set(33,8,'o').set(36,7,'o');g.ground(38,45,11).set(42,10,'j').row(41,43,4,'o');g.ground(46,50,8);g.ground(53,59,11).set(57,10,'F');return g.out();},
  tricky:function(){var g=grid(84);
    g.ground(0,7,11).set(2,10,'S').set(6,8,'o');g.row(8,13,13,'l').row(9,10,9,'=');g.ground(13,19,11).set(16,10,'^').set(16,7,'o');
    g.row(20,31,13,'l').set(23,9,'h').set(24,7,'o').row(28,29,9,'=');g.ground(32,40,11).set(33,10,'c').set(37,10,'j').row(36,38,4,'o');g.ground(41,46,7).set(44,3,'o');
    g.row(47,49,8,'~').set(48,7,'o');g.ground(51,59,11).set(52,10,'c').set(56,10,'z');g.row(60,67,13,'l').set(61,9,'v').row(64,65,8,'=').set(65,6,'o').row(67,68,9,'~');
    g.ground(70,83,11).set(73,10,'^').set(77,10,'^').set(75,8,'o').set(81,10,'F');return g.out();}};
var STARTW={easy:60,tricky:84};

/* ---------------- drawing ---------------- */
function rr(g,x,y,w,h,r){r=Math.min(r,w/2,h/2);g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();}
function circ(g,x,y,r,c){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,6.2832);g.fill();}
function hash(n){n=Math.sin(n*127.1)*43758.5453;return n-Math.floor(n);}
function mover(g,x,y,s,k){g.fillStyle='rgba(0,0,0,.28)';rr(g,x+1,y+4,62,13,6);g.fill();g.fillStyle=s.plat;rr(g,x,y,64,12,6);g.fill();g.fillStyle='#fff';g.beginPath();
  if(k==='h'){g.moveTo(x+18,y+2);g.lineTo(x+18,y+10);g.lineTo(x+11,y+6);g.moveTo(x+46,y+2);g.lineTo(x+46,y+10);g.lineTo(x+53,y+6);}
  else{g.moveTo(x+27,y+5);g.lineTo(x+37,y+5);g.lineTo(x+32,y+1);g.moveTo(x+27,y+7);g.lineTo(x+37,y+7);g.lineTo(x+32,y+11);}g.fill();}
function saw(g,x,y,t,k){g.save();g.translate(x,y);g.rotate(t*5);g.fillStyle=k==='z'?'#ff5a5a':'#dfe4f5';g.beginPath();for(var i=0;i<16;i++){var a=i*Math.PI/8,r=i%2?11:16;g.lineTo(Math.cos(a)*r,Math.sin(a)*r);}g.closePath();g.fill();circ(g,0,0,7,k==='z'?'#a81f35':'#8a92b5');circ(g,0,0,3,'#fff');g.restore();}
function flag(g,x,y,c,t,up){g.fillStyle='#e9ecfa';rr(g,x+7,y+(up?-14:2),4,up?46:30,2);g.fill();var w=Math.sin(t*4)*2,b=up?-14:3;g.fillStyle=c;g.beginPath();g.moveTo(x+11,y+b);g.quadraticCurveTo(x+20,y+b+3+w,x+29,y+b+(up?9:7));g.quadraticCurveTo(x+20,y+b+11+w,x+11,y+b+(up?18:14));g.closePath();g.fill();}
/* one piece at x,y. o: {up: open air above, t, on: checkpoint lit, squash} */
function piece(g,c,x,y,s,o){var t=o.t||0,i;
  if(c==='#'){g.fillStyle=s.body;g.fillRect(x,y,T+0.6,T+0.6);if(o.n!=null){g.fillStyle=s.dark;var h=hash(o.n);rr(g,x+4+h*12,y+13+hash(o.n+9)*8,8,5,2);g.fill();}
    if(o.up){g.fillStyle=s.top;g.fillRect(x,y,T+0.6,9);for(i=0;i<4;i++){g.beginPath();g.arc(x+4+i*8,y+8,4.3,0,Math.PI);g.fill();}}}
  else if(c==='='){g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x,y+4,T+0.5,9);g.fillStyle=s.plat;g.fillRect(x,y,T+0.5,9);g.fillStyle='rgba(255,255,255,.45)';g.fillRect(x,y,T+0.5,2.5);}
  else if(c==='~'){var a=o.cr;if(a>0.4){g.globalAlpha=0.16;}var sh=a!=null&&a<=0.4?Math.sin(a*70)*1.6:0;g.fillStyle='#c98a4b';rr(g,x+1+sh,y,T-2,11,3);g.fill();g.strokeStyle='#6f4218';g.lineWidth=1.8;g.beginPath();g.moveTo(x+9+sh,y);g.lineTo(x+13+sh,y+6);g.lineTo(x+10+sh,y+11);g.moveTo(x+22+sh,y);g.lineTo(x+19+sh,y+5);g.lineTo(x+24+sh,y+11);g.stroke();g.globalAlpha=1;}
  else if(c==='j'){var q=o.squash?20:10;g.fillStyle='#39406f';rr(g,x+4,y+27,24,5,2);g.fill();g.strokeStyle='#e9ecfa';g.lineWidth=2.6;g.beginPath();var tp=27-q;for(i=0;i<=4;i++)g.lineTo(x+(i%2?23:9),y+27-(q*i/4));g.stroke();g.fillStyle='#ff5a5a';rr(g,x+3,y+tp-5,26,7,3.5);g.fill();}
  else if(c==='^'){for(i=0;i<3;i++){g.fillStyle='#eef1fb';g.beginPath();g.moveTo(x+1+i*10,y+T);g.lineTo(x+6+i*10,y+12);g.lineTo(x+6+i*10,y+T);g.fill();g.fillStyle='#9aa3c7';g.beginPath();g.moveTo(x+6+i*10,y+12);g.lineTo(x+11+i*10,y+T);g.lineTo(x+6+i*10,y+T);g.fill();}}
  else if(c==='l'){var up=o.up!==false;g.fillStyle=s.goo;g.fillRect(x,y+(up?10:0),T+0.6,T-(up?10:0)+0.6);if(up){g.fillStyle=s.gooTop;g.beginPath();g.moveTo(x,y+18);for(i=0;i<=4;i++)g.lineTo(x+i*8.1,y+9+Math.sin(t*2.6+(x+i*8)*0.14)*2.4);g.lineTo(x+T+0.6,y+18);g.closePath();g.fill();var bt=(t*0.7+hash(x))%1;if(hash(x+3)>0.5)circ(g,x+8+hash(x)*16,y+30-bt*14,2.6*(1-bt)+0.6,s.gooTop);}}
  else if(c==='s'||c==='z')saw(g,x+16,y+16,t,c);
  else if(c==='h'||c==='v')mover(g,x,y,s,c);
  else if(c==='o'){var w=Math.abs(Math.cos(t*3+x*0.02));g.fillStyle='#b97a00';g.beginPath();g.ellipse(x+16,y+17,1.5+8*w,9,0,0,6.2832);g.fill();g.fillStyle='#ffd23c';g.beginPath();g.ellipse(x+16,y+16,1.5+8*w,9,0,0,6.2832);g.fill();g.fillStyle='#fff3b0';g.beginPath();g.ellipse(x+16,y+16,0.6+4*w,5,0,0,6.2832);g.fill();}
  else if(c==='c')flag(g,x,y,o.on?'#5ee37f':'#b9c4ff',o.on?t:0,false);
  else if(c==='S'){g.fillStyle='#22b96b';rr(g,x+2,y+3,28,16,4);g.fill();g.fillStyle='#e9ecfa';g.fillRect(x+14,y+19,4,13);g.fillStyle='#fff';g.beginPath();g.moveTo(x+11,y+6);g.lineTo(x+22,y+11);g.lineTo(x+11,y+16);g.fill();}
  else if(c==='F'){g.globalAlpha=0.22+0.08*Math.sin(t*3);circ(g,x+16,y+6,30,'#ffd84a');g.globalAlpha=1;flag(g,x,y,'#ffd84a',t,true);g.fillStyle='#1b2150';for(i=0;i<3;i++)g.fillRect(x+12+i*4,y-9+(i%2)*4+Math.sin(t*4)*0.8,4,4);}
}
function hill(g,vw,off,base,amp,wl,c){g.fillStyle=c;g.beginPath();g.moveTo(0,H*T);for(var x=0;x<=vw+16;x+=16){var u=(x+off)/wl;g.lineTo(x,base-Math.sin(u)*amp-Math.sin(u*2.3+1)*amp*0.4);}g.lineTo(vw+16,H*T);g.fill();}
function peaks(g,vw,off,base,wl,c,cap){var n=Math.floor(off/wl)-1;for(var i=n;(i-1)*wl-off<vw;i++){var x=i*wl-off,h=90+hash(i)*110;g.fillStyle=c;g.beginPath();g.moveTo(x-wl*0.75,base);g.lineTo(x,base-h);g.lineTo(x+wl*0.75,base);g.fill();if(cap){g.fillStyle=cap;var f=0.28;g.beginPath();g.moveTo(x-wl*0.75*f,base-h*(1-f));g.lineTo(x,base-h);g.lineTo(x+wl*0.75*f,base-h*(1-f));g.lineTo(x+wl*0.07,base-h*(1-f)-7);g.lineTo(x-wl*0.05,base-h*(1-f)+6);g.fill();}}}
function backdrop(g,st,cam,vw,t,y0,y1){var s=STYLES[st],HH=H*T,i,x,gr=g.createLinearGradient(0,0,0,HH);gr.addColorStop(0,s.bg[0]);gr.addColorStop(1,s.bg[1]);g.fillStyle=gr;g.fillRect(0,y0,vw,y1-y0);
  if(st==='sky'){circ(g,vw*0.8,70,34,'#fff2b3');for(i=0;i<7;i++){x=((i*190+hash(i)*90-cam*0.15+t*5)%(vw+260)+vw+260)%(vw+260)-130;var y=50+hash(i+4)*130;g.fillStyle='rgba(255,255,255,.85)';g.beginPath();g.ellipse(x,y,46,13,0,0,6.3);g.ellipse(x-14,y-10,20,15,0,0,6.3);g.ellipse(x+14,y-13,24,19,0,0,6.3);g.fill();}hill(g,vw,cam*0.25,330,34,150,'#8fd6a0');hill(g,vw,cam*0.45+300,385,28,110,'#63bf7c');}
  else if(st==='lava'){peaks(g,vw,cam*0.2,HH,190,'#4d1a2c');peaks(g,vw,cam*0.4+80,HH+40,150,'#38121f');for(i=0;i<9;i++){x=((i*130-cam*0.4)%(vw+200)+vw+200)%(vw+200)-60;var l=40+hash(i)*70;g.fillStyle='#1a0818';g.beginPath();g.moveTo(x-26,0);g.lineTo(x,l);g.lineTo(x+26,0);g.fill();}for(i=0;i<22;i++){var u=(t*(0.06+hash(i)*0.08)+hash(i+7))%1;x=((hash(i+2)*vw*1.3-cam*0.5+Math.sin(t+i)*12)%vw+vw)%vw;g.globalAlpha=1-u;circ(g,x,HH*(1-u),1.5+hash(i)*2,'#ffa83a');}g.globalAlpha=1;}
  else if(st==='ice'){peaks(g,vw,cam*0.15,HH,230,'#8fbce8','#ffffff');peaks(g,vw,cam*0.35+90,HH+50,170,'#b3d5f3','#ffffff');for(i=0;i<40;i++){x=((hash(i)*vw*1.4-cam*0.5+Math.sin(t*0.7+i)*18)%vw+vw)%vw;circ(g,x,((t*(24+hash(i+1)*30)+hash(i+5)*HH)%HH),1.2+hash(i+3)*2,'rgba(255,255,255,.9)');}}
  else{for(i=0;i<70;i++){x=((hash(i)*vw*1.5-cam*0.05)%vw+vw)%vw;g.globalAlpha=0.5+0.5*Math.sin(t*1.5+i);circ(g,x,hash(i+11)*330,0.7+hash(i+5)*1.3,'#fff');}g.globalAlpha=1;var px=vw*0.76-cam*0.03;circ(g,px,96,44,'#ff9a6b');g.save();g.beginPath();g.arc(px,96,44,0,6.3);g.clip();g.fillStyle='#e8784f';g.fillRect(px-50,80,100,9);g.fillRect(px-50,104,100,14);g.restore();g.strokeStyle='#ffd9b0';g.lineWidth=5;g.beginPath();g.ellipse(px,96,70,14,-0.25,0.15,Math.PI-0.15);g.stroke();hill(g,vw,cam*0.25,360,22,130,'#4a4690');hill(g,vw,cam*0.45+200,400,18,95,'#3b3878');}
  if(y1>HH){g.fillStyle='#0e1440';g.fillRect(0,HH-1,vw,y1-HH+1);}
}
function hero(g,p,t,col,dead){var cx=p.x+PW/2,b=p.y+PH,st=p.land>0?0.16:Math.max(-0.12,Math.min(0.14,-p.vy/4200)),sx=1+(p.land>0?st:-st),sy=1-(p.land>0?st:-st),r=p.on?p.run*0.13:0;
  g.save();g.translate(cx,b);if(dead){g.globalAlpha=Math.max(0,dead/0.55);g.rotate((0.55-dead)*9);g.translate(0,-(0.55-dead)*50);}g.scale(p.face*sx,sy);
  var a=p.on&&Math.abs(p.vx)>12?Math.sin(r)*5:0;g.fillStyle='#1b2150';rr(g,-8+a,-6,8,6,2.5);g.fill();rr(g,1-a,-6,8,6,2.5);g.fill();
  var w=Math.sin(t*9)*3;g.fillStyle='#ffd84a';g.beginPath();g.moveTo(-7,-14);g.lineTo(-19,-15+w);g.lineTo(-17,-9+w);g.lineTo(-7,-9);g.fill();
  g.fillStyle=col;rr(g,-11,-29,22,25,9);g.fill();g.fillStyle='rgba(255,255,255,.28)';rr(g,-8,-27,11,5,2.5);g.fill();g.fillStyle='#ffd84a';g.fillRect(-11,-12,22,4);
  g.fillStyle='#fff';rr(g,-3,-24,13,10,5);g.fill();circ(g,2.5,-19,2.1,'#1b2150');circ(g,7.5,-19,2.1,'#1b2150');g.restore();}
/* draws the course. g is already scaled so 1 unit = 1 course unit; cam is the left edge, vw the visible width; sim is null in the editor */
function world(g,c,sim,cam,vw,t,o){o=o||{};var s=STYLES[c.st],x0=Math.max(0,Math.floor(cam/T)-1),x1=Math.min(c.w-1,Math.ceil((cam+vw)/T)+1),x,y,ch,k;
  g.save();g.translate(-cam,0);
  for(var pass=0;pass<2;pass++)for(y=0;y<H;y++)for(x=x0;x<=x1;x++){ch=c.d[y*c.w+x];if(ch==='.'||(pass===0)!==(ch==='#'||ch==='l'))continue;
    if(sim&&(ch==='h'||ch==='v'||ch==='s'||ch==='z'))continue;k=x+','+y;if(sim&&ch==='o'&&sim.coins[k])continue;var ab=y?c.d[(y-1)*c.w+x]:'.';
    if(!sim&&(ch==='h'||ch==='v'||ch==='z')){g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2;g.setLineDash([5,5]);g.beginPath();var mx=x*T+(ch==='z'?16:32),my=y*T+(ch==='z'?16:6);if(ch==='v'){g.moveTo(mx,my-64);g.lineTo(mx,my+64);}else{g.moveTo(mx-64,my);g.lineTo(mx+64,my);}g.stroke();g.setLineDash([]);}
    piece(g,ch,x*T,y*T,s,{t:t,up:ch==='#'?ab!=='#':ab!=='l'&&ab!=='#',n:x*31+y*17,cr:sim?sim.cr[k]:null,on:sim?sim.cp&&sim.cp.k===k:false,squash:sim&&sim.sq===k&&t-sim.sqT<0.25});}
  if(sim){sim.movers.forEach(function(m){if(m.x>cam-80&&m.x<cam+vw+20)mover(g,m.x,m.y,s,m.k);});sim.saws.forEach(function(m){if(m.x>cam-30&&m.x<cam+vw+30)saw(g,m.x,m.y,t,m.k);});}
  g.restore();}
function thumb(cv,c){var g=cv.getContext('2d'),k=cv.height/(H*T),vw=cv.width/k;g.setTransform(k,0,0,k,0,0);backdrop(g,c.st,0,vw,2,0,H*T);world(g,c,null,0,vw,2);}

root.Course={T:T,H:H,MINW:MINW,MAXW:MAXW,PIECES:PIECES,STYLES:STYLES,STARTERS:STARTERS,STARTW:STARTW,valid:valid,Sim:Sim,piece:piece,world:world,backdrop:backdrop,thumb:thumb,rr:rr};
if(typeof document==='undefined')return;

/* ---------------- full-screen player ---------------- */
var AC=null,store={get:function(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}},set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true;}catch(e){return false;}}};
function sfx(n){if(!store.get('va_sound',true))return;try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();
  var c={jump:['triangle',300,620,0.07,0.13],good:['triangle',700,1050,0.07,0.1],pop:['square',300,160,0.04,0.09],hit:['sawtooth',240,70,0.09,0.3],spring:['triangle',260,980,0.09,0.24],check:['sine',520,780,0.09,0.22],win:['triangle',520,1040,0.11,0.45]}[n];if(!c)return;
  var w=AC.currentTime,a=AC.createOscillator(),v=AC.createGain();a.connect(v);v.connect(AC.destination);a.type=c[0];a.frequency.setValueAtTime(c[1],w);a.frequency.exponentialRampToValueAtTime(c[2],w+c[4]);v.gain.setValueAtTime(c[3],w);v.gain.exponentialRampToValueAtTime(0.001,w+c[4]);a.start(w);a.stop(w+c[4]+0.02);}catch(e){}}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;if(tag==='button')e.type='button';return e;}
/* o: {course,title,by,exitLabel,onExit,onWin(sim),winButtons:[{label,main,fn}]} */
function play(o){
  var c=o.course,sim=new Sim(c),box=el('div','cp'),cv=el('canvas'),g,bar=el('div','cp-bar'),back=el('button','ib',o.exitLabel||'← Back'),name=el('div','cp-name',o.title||''),info=el('div','cp-info'),again=el('button','ib','Restart'),
    pad=el('div','cp-pad'),lb=el('i','cp-l','◀'),rb=el('i','cp-r','▶'),jb=el('div','cp-jump','JUMP'),card=el('div','cp-over'),keys={},tch={l:false,r:false,j:false},cam=0,raf=0,last=0,acc=0,alive=true,W,Hh,D,sc,oy,col='#3d8bff',manual=false;
  var pf=store.get('va_profile',null);if(pf&&typeof pf.color==='number')col='#'+('000000'+pf.color.toString(16)).slice(-6);
  box.setAttribute('role','dialog');box.setAttribute('aria-label',o.title||'Play');card.hidden=true;
  pad.appendChild(lb);pad.appendChild(rb);bar.appendChild(back);bar.appendChild(name);bar.appendChild(info);bar.appendChild(again);[cv,bar,pad,jb,card].forEach(function(e){box.appendChild(e);});document.body.appendChild(box);g=cv.getContext('2d',{alpha:false});
  function touchOn(){box.classList.add('touch');size();}
  function size(){W=box.clientWidth;Hh=box.clientHeight;D=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(W*D);cv.height=Math.round(Hh*D);sc=Math.min(Hh/(H*T),W/350);
    var port=Hh>W*1.1;oy=port?Math.max(56,Math.min(Hh-H*T*sc-(box.classList.contains('touch')?150:0),(Hh-H*T*sc)/2)):(Hh-H*T*sc);if(!isFinite(oy)||oy<0)oy=0;snap();draw();}
  function target(){var vw=W/sc;return Math.max(0,Math.min(c.w*T-vw,sim.p.x+PW/2-vw*0.42+sim.p.face*18));}
  function snap(){cam=target();}
  function draw(){var k=sc*D,vw=W/sc,off=0;if(c.w*T<vw)off=(vw-c.w*T)/2;g.setTransform(k,0,0,k,0,oy*D);backdrop(g,c.st,cam,vw,sim.t,-oy/sc,(Hh-oy)/sc);g.translate(off,0);world(g,c,sim,cam,vw,sim.t);g.translate(-cam,0);hero(g,sim.p,sim.t,col,sim.dead);
    info.textContent=(sim.total?'Coins '+sim.got+'/'+sim.total+'   ':'')+sim.t.toFixed(1)+'s';}
  function tick(){sim.step({l:keys.ArrowLeft||keys.KeyA||tch.l,r:keys.ArrowRight||keys.KeyD||tch.r,j:keys.Space||keys.ArrowUp||keys.KeyW||tch.j},1/60);while(sim.ev.length){var e=sim.ev.shift();sfx(e);}
    if(sim.done)finish();}
  function frame(ts){if(!alive)return;raf=requestAnimationFrame(frame);if(manual)return;var dt=Math.min(0.1,(ts-last)/1000||0);last=ts;acc+=dt;var n=0;while(acc>=1/60&&n<6&&!sim.done){tick();acc-=1/60;n++;}if(n===6)acc=0;var tg=target();cam+=(tg-cam)*Math.min(1,dt*7);draw();}
  function restart(){sim=new Sim(c);card.hidden=true;acc=0;clear();snap();}
  function clear(){keys={};tch.l=tch.r=tch.j=false;lb.classList.remove('on');rb.classList.remove('on');jb.classList.remove('on');}
  function finish(){if(o.onWin)o.onWin(sim);var n=sim.stars();card.innerHTML='';var b=el('div','card'),st=el('div','stars');b.appendChild(el('h1','','You made it!'));for(var i=0;i<3;i++)st.appendChild(el('i',i<n?'on':''));st.setAttribute('role','img');st.setAttribute('aria-label',n+' of 3 stars');b.appendChild(st);
    b.appendChild(el('p','tag',sim.t.toFixed(1)+' seconds, '+(sim.falls===0?'no falls':sim.falls+(sim.falls===1?' fall':' falls'))+(sim.total?', '+sim.got+' of '+sim.total+' coins':'')));
    b.appendChild(el('p','small','A star for finishing, one for every coin, one for no falls.'));
    var list=(o.winButtons||[]).concat([{label:'Play again',main:!(o.winButtons||[]).length,fn:restart},{label:(o.exitLabel||'Back').replace('← ',''),fn:close}]);
    list.forEach(function(x){var q=el('button','btn'+(x.main?'':' alt'),x.label);q.addEventListener('click',function(){if(x.fn!==restart&&x.fn!==close)destroy();x.fn();});b.appendChild(q);});card.appendChild(b);
    setTimeout(function(){if(alive&&sim.done){card.hidden=false;var f=card.querySelector('.btn');if(f)f.focus({preventScroll:true});}},manual?0:450);}
  function kd(e){if(e.target&&/INPUT|TEXTAREA/.test(e.target.tagName))return;if(e.code==='Escape'){close();return;}if(sim.done)return;if(e.code==='KeyR'){restart();return;}if(e.code==='Space'||e.code.indexOf('Arrow')===0)e.preventDefault();keys[e.code]=true;}
  function ku(e){keys[e.code]=false;}
  function destroy(){alive=false;cancelAnimationFrame(raf);window.removeEventListener('keydown',kd);window.removeEventListener('keyup',ku);window.removeEventListener('resize',size);window.removeEventListener('blur',clear);box.remove();if(root.COURSE_PLAY===api)root.COURSE_PLAY=null;}
  function close(){destroy();if(o.onExit)o.onExit();}
  var padId=null;function padMove(e){var r=pad.getBoundingClientRect(),left=e.clientX<r.left+r.width/2;tch.l=left;tch.r=!left;lb.classList.toggle('on',left);rb.classList.toggle('on',!left);}
  function padUp(e){if(e.pointerId!==padId)return;padId=null;tch.l=tch.r=false;lb.classList.remove('on');rb.classList.remove('on');}
  pad.addEventListener('pointerdown',function(e){e.preventDefault();padId=e.pointerId;try{pad.setPointerCapture(padId);}catch(x){}padMove(e);});pad.addEventListener('pointermove',function(e){if(e.pointerId===padId)padMove(e);});pad.addEventListener('pointerup',padUp);pad.addEventListener('pointercancel',padUp);
  jb.addEventListener('pointerdown',function(e){e.preventDefault();try{jb.setPointerCapture(e.pointerId);}catch(x){}tch.j=true;jb.classList.add('on');});['pointerup','pointercancel'].forEach(function(n){jb.addEventListener(n,function(){tch.j=false;jb.classList.remove('on');});});
  box.addEventListener('pointerdown',function(e){if(e.pointerType==='touch'&&!box.classList.contains('touch'))touchOn();});box.addEventListener('contextmenu',function(e){e.preventDefault();});
  back.addEventListener('click',close);again.addEventListener('click',function(){restart();again.blur();});
  window.addEventListener('keydown',kd);window.addEventListener('keyup',ku);window.addEventListener('resize',size);window.addEventListener('blur',clear);
  if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();
  if(window.matchMedia&&matchMedia('(pointer:coarse)').matches)box.classList.add('touch');size();raf=requestAnimationFrame(frame);
  var api={get sim(){return sim;},close:close,restart:restart,manual:function(v){manual=v;},feed:function(list){for(var i=0;i<list.length&&!sim.done;i++){keys={ArrowLeft:list[i]&1,ArrowRight:list[i]&2,Space:list[i]&4};tick();}cam=target();draw();return sim.done;}};
  root.COURSE_PLAY=api;return api;
}
root.Course.play=play;root.Course.el=el;root.Course.store=store;root.Course.sfx=sfx;
})(typeof window!=='undefined'?window:globalThis);
