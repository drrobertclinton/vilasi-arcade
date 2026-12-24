/* Stack Tower: drop sliding blocks to build the tallest tower. */
(function(){
var BH=26,BASE=500,MAXW=160,PAL=['#ff5a5a','#ff9a2e','#ffd84a','#5ee37f','#35d7ff','#6f8bff','#b06bff','#ff7fd0'];
var blocks,cur,bits,cam,dir,streak,flash,msg,dead,wait,aim,stars;
function mix(a,b,t){var r='#',i,x,y,h;for(i=1;i<7;i+=2){x=parseInt(a.substr(i,2),16);y=parseInt(b.substr(i,2),16);h=Math.round(x+(y-x)*t).toString(16);r+=h.length<2?'0'+h:h;}return r;}
function color(n){var f=(n/3)%PAL.length,i=Math.floor(f);return mix(PAL[i],PAL[(i+1)%PAL.length],f-i);}
function topY(n){return BASE-n*BH;}
function speed(){return Math.min(320,135+4.5*(blocks.length-1));}
function next(k){var w=blocks[blocks.length-1].w;dir=-dir;cur={x:dir>0?0:k.w-w,w:w};wait=0.12;
  aim=Math.random()<0.25?k.pick([-1,1])*k.rand(7,14):0;}
function drop(k){
  if(dead||wait>0||!cur)return;
  var n=blocks.length,below=blocks[n-1],dx=cur.x-below.x,y=topY(n),c=color(n);
  if(Math.abs(dx)<=4){
    streak++;var w=below.w,x=below.x;
    if(streak>=3&&w<MAXW){var g=Math.min(8,MAXW-w);w+=g;x=k.clamp(x-g/2,0,k.w-w);}
    blocks.push({x:x,w:w,c:c});k.add(3);flash=1;msg=streak>1?'Perfect x'+streak:'Perfect!';k.sfx('good');
  }else{
    streak=0;var left=Math.max(cur.x,below.x),right=Math.min(cur.x+cur.w,below.x+below.w);
    if(right-left<=0){bits.push({x:cur.x,y:y,w:cur.w,c:c,vy:0,vx:dx>0?40:-40,a:0,va:dx>0?2:-2});cur=null;dead=0.8;k.sfx('bad');return;}
    blocks.push({x:left,w:right-left,c:c});k.add(1);k.sfx('pop');
    bits.push({x:dx>0?right:cur.x,y:y,w:cur.w-(right-left),c:c,vy:0,vx:dx>0?60:-60,a:0,va:dx>0?3:-3});
  }
  next(k);
}
function block(g,k,x,y,w,c){g.fillStyle=c;k.rr(g,x,y,w,BH-1,4);g.fill();g.fillStyle='rgba(255,255,255,.3)';g.fillRect(x+3,y+3,Math.max(0,w-6),4);g.fillStyle='rgba(0,0,0,.18)';g.fillRect(x+2,y+BH-7,Math.max(0,w-4),5);}
Kit.start({id:'stack-tower',title:'Stack Tower',tag:'Drop the blocks and build it high.',field:[360,560],bg:'#111742',
  how:['Click or press Space to drop the sliding block.','Anything hanging over the edge gets sliced off.','Line it up perfectly for bonus points and wider blocks.'],
  howTouch:['Tap to drop the sliding block.','Anything hanging over the edge gets sliced off.','Line it up perfectly for bonus points and wider blocks.'],
  init:function(k){blocks=[{x:(k.w-MAXW)/2,w:MAXW,c:color(0)}];bits=[];cam=0;dir=-1;streak=0;flash=0;msg='';dead=0;
    stars=[];for(var i=0;i<45;i++)stars.push({x:k.rand(0,k.w),y:k.rand(0,k.h),r:k.rand(0.6,1.8)});next(k);wait=0;},
  onTap:function(k){drop(k);},
  onKey:function(k,c){if(c==='Space'||c==='ArrowDown'||c==='KeyS')drop(k);},
  update:function(k,dt){
    var i,b;wait-=dt;flash=Math.max(0,flash-dt*1.6);
    for(i=bits.length-1;i>=0;i--){b=bits[i];b.vy+=900*dt;b.y+=b.vy*dt;b.x+=b.vx*dt;b.a+=b.va*dt;if(b.y+cam>k.h+60)bits.splice(i,1);}
    cam+=(Math.max(0,300-topY(blocks.length-1))-cam)*Math.min(1,dt*6);
    if(dead){dead-=dt;if(dead<=0){dead=-1;k.over('You built '+(blocks.length-1)+' floors.');}return;}
    cur.x+=dir*speed()*dt;
    if(cur.x+cur.w>=k.w){cur.x=k.w-cur.w;dir=-1;}
    if(cur.x<=0){cur.x=0;dir=1;}
  },
  draw:function(k,g){
    var i,b,n=blocks.length;
    for(i=0;i<stars.length;i++){b=stars[i];k.circle(g,b.x,(b.y+cam*0.15)%k.h,b.r,'rgba(185,196,255,.6)');}
    k.circle(g,56,92+cam*0.1,26,'#fff3b0');k.circle(g,68,84+cam*0.1,23,'#111742');
    g.save();g.translate(0,cam);
    /* skyline and ground */
    var hs=[90,140,70,165,110,80,150,100];
    for(i=0;i<8;i++){g.fillStyle=i%2?'#1c2562':'#222d72';g.fillRect(i*46-2,BASE+BH-hs[i],44,hs[i]);g.fillStyle='rgba(255,216,74,.45)';for(var r=0;r<hs[i]-24;r+=22){g.fillRect(i*46+8,BASE+BH-hs[i]+10+r,6,8);if((i+r)%3)g.fillRect(i*46+26,BASE+BH-hs[i]+10+r,6,8);}}
    g.fillStyle='#2f3c8f';g.fillRect(0,BASE+BH,k.w,200);g.fillStyle='#5ee37f';g.fillRect(0,BASE+BH,k.w,5);
    for(i=Math.max(0,n-26);i<n;i++){b=blocks[i];block(g,k,b.x,topY(i),b.w,b.c);}
    if(flash>0){b=blocks[n-1];var p=(1-flash)*14;g.globalAlpha=flash;g.strokeStyle='#ffffff';g.lineWidth=3;k.rr(g,b.x-p,topY(n-1)-p,b.w+p*2,BH+p*2,7);g.stroke();g.globalAlpha=1;}
    if(cur)block(g,k,cur.x,topY(n),cur.w,color(n));
    for(i=0;i<bits.length;i++){b=bits[i];g.save();g.translate(b.x+b.w/2,b.y+BH/2);g.rotate(b.a);block(g,k,-b.w/2,-BH/2,b.w,b.c);g.restore();}
    g.restore();
    k.text(g,'Floor '+(n-1),k.w-14,28,15,'#b9c4ff','right');
    if(flash>0){g.globalAlpha=Math.min(1,flash*2);k.text(g,msg,k.w/2,150,26,'#ffd84a','center');g.globalAlpha=1;}
    if(n===1&&!dead)k.text(g,k.touch?'Tap to drop':'Click or Space to drop',k.w/2,210,k.touch?22:18,'#ffffff','center');
  },
  bot:function(k){
    if(!cur||dead||wait>0)return;
    var t=blocks[blocks.length-1],off=Math.abs(aim)<t.w/2?aim:0;
    if(Math.abs(cur.x-(t.x+off))<=speed()/110)drop(k);
  }
});
})();
