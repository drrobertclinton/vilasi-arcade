/* Sky Hop: bounce from platform to platform as high as you can. */
(function(){
var GR=1100,JUMP=570,SPRING=960,R=15,PW=64,MOVE=320;
var b,plats,cam,top,startY,nextY,keyMode,lastPx,clouds,stars;
function make(k,y){
  var h=(startY-y)/10,hard=Math.min(1,h/700),r=Math.random(),t='n';
  if(h>25&&r<0.12+hard*0.2)t='m';else if(h>60&&r<0.24+hard*0.36)t='c';
  plats.push({x:k.rand(PW/2,k.w-PW/2),y:y,t:t,v:(Math.random()<0.5?-1:1)*k.rand(50,70+hard*60),spring:t==='n'&&Math.random()<0.08,dead:false,fall:0,squash:0});
}
/* gaps grow with height but stay well under one bounce (about 147 units) */
function fill(k){while(nextY>cam-60){make(k,nextY);var hard=Math.min(1,(startY-nextY)/7000);nextY-=k.rand(38+hard*55,58+hard*62);}}
function wrapDx(k,a,c){var d=a-c;if(d>k.w/2)d-=k.w;if(d<-k.w/2)d+=k.w;return d;}
function mix(a,c,f){return 'rgb('+Math.round(a[0]+(c[0]-a[0])*f)+','+Math.round(a[1]+(c[1]-a[1])*f)+','+Math.round(a[2]+(c[2]-a[2])*f)+')';}
function blob(g,k){
  var st=k.clamp(-b.vy/2600,-0.1,0.18),sx=1-st,sy=1+st,look=k.clamp(b.vx/MOVE,-1,1)*3;
  var xs=[b.x];if(b.x<R*2)xs.push(b.x+k.w);if(b.x>k.w-R*2)xs.push(b.x-k.w);
  xs.forEach(function(x){
    var y=b.y-cam;
    g.fillStyle='#ff9a2e';k.rr(g,x-12,y+R*sy-5,10,7,3);g.fill();k.rr(g,x+2,y+R*sy-5,10,7,3);g.fill();
    g.save();g.translate(x,y);g.scale(sx,sy);k.circle(g,0,0,R,'#ff7fd0');g.strokeStyle='#8a2a6c';g.lineWidth=2;g.beginPath();g.arc(0,0,R,0,k.TAU);g.stroke();g.restore();
    [-6,6].forEach(function(e){k.circle(g,x+e+look*0.4,y-4,5,'#ffffff');k.circle(g,x+e+look,y-4+(b.vy>0?1.5:-1.5),2.6,'#111742');});
    g.strokeStyle='#8a2a6c';g.lineWidth=2;g.beginPath();g.arc(x+look*0.5,y+4,4,0.2,Math.PI-0.2);g.stroke();
  });
}
Kit.start({id:'sky-hop',title:'Sky Hop',tag:'Bounce your way up to the stars.',field:[360,560],bg:'#35a7e8',scoreName:'Height',
  how:['Steer with your mouse or the arrow keys.','You bounce by yourself. Go off one side to come back on the other.','Orange platforms crumble. Red springs launch you high.'],
  howTouch:['Hold your finger where you want to go.','You bounce by yourself. Go off one side to come back on the other.','Orange platforms crumble. Red springs launch you high.'],
  init:function(k){startY=k.h-50;b={x:k.w/2,y:startY-R,vx:0,vy:-JUMP};cam=0;top=startY;keyMode=true;lastPx=k.pointer.x;
    plats=[{x:k.w/2,y:startY,t:'n',v:0,spring:false,dead:false,fall:0,squash:0}];nextY=startY-55;fill(k);
    clouds=[];for(var i=0;i<6;i++)clouds.push({x:k.rand(20,k.w-20),y:i*110+k.rand(0,60),s:k.rand(0.6,1.2)});
    stars=[];for(i=0;i<60;i++)stars.push({x:k.rand(0,k.w),y:k.rand(0,k.h),r:k.rand(0.7,2)});},
  update:function(k,dt){
    if(k.left||k.right){keyMode=true;lastPx=k.pointer.x;b.vx=k.left?-MOVE:MOVE;}
    else{
      if(k.pointer.down||k.pointer.x!==lastPx)keyMode=false;
      lastPx=k.pointer.x;
      if(!keyMode&&(k.pointer.down||!k.touch))b.vx=k.clamp((k.pointer.x-b.x)*9,-MOVE,MOVE);else b.vx=0;
    }
    if(k.t<0.5){b.x=(b.x+b.vx*dt+k.w)%k.w;return;} /* a moment to get ready */
    var py=b.y;b.vy+=GR*dt;b.x=(b.x+b.vx*dt+k.w)%k.w;b.y+=b.vy*dt;
    for(var i=plats.length-1;i>=0;i--){var p=plats[i];
      if(p.t==='m'){p.x+=p.v*dt;if(p.x<PW/2){p.x=PW/2;p.v=Math.abs(p.v);}if(p.x>k.w-PW/2){p.x=k.w-PW/2;p.v=-Math.abs(p.v);}}
      if(p.squash>0)p.squash-=dt;
      if(p.dead){p.fall+=500*dt;p.y+=p.fall*dt;}
      else if(b.vy>0&&py+R<=p.y+1&&b.y+R>=p.y&&Math.abs(wrapDx(k,b.x,p.x))<PW/2+R*0.6){
        b.y=p.y-R;
        if(p.spring){b.vy=-SPRING;p.squash=0.25;k.sfx('good');}else{b.vy=-JUMP;k.sfx('jump');}
        if(p.t==='c'){p.dead=true;k.sfx('pop');}
      }
      if(p.y>cam+k.h+40)plats.splice(i,1);
    }
    cam=Math.min(cam,b.y-k.h*0.45);top=Math.min(top,b.y+R);
    k.score=Math.max(0,Math.floor((startY-top)/10));
    fill(k);
    if(b.y-R>cam+k.h){k.sfx('bad');k.over('You climbed to height '+k.score+'.');return;}
  },
  draw:function(k,g){
    var f=k.clamp(-cam/9000,0,1),gr=g.createLinearGradient(0,0,0,k.h);
    gr.addColorStop(0,mix([53,140,225],[7,9,32],f));gr.addColorStop(1,mix([150,220,250],[34,38,100],f));
    g.fillStyle=gr;g.fillRect(0,0,k.w,k.h);
    var sa=k.clamp((f-0.3)*2.5,0,1);
    if(sa>0){g.globalAlpha=sa;stars.forEach(function(s){k.circle(g,s.x,(s.y-cam*0.08)%k.h,s.r,'#ffffff');});g.globalAlpha=1;}
    var ca=k.clamp(1-f*1.8,0,1)*0.75;
    if(ca>0){g.globalAlpha=ca;g.fillStyle='#ffffff';clouds.forEach(function(c){var y=(c.y-cam*0.3)%660-50,s=c.s;g.beginPath();[[0,0,20],[22,5,15],[-22,6,14],[4,9,16]].forEach(function(p){g.moveTo(c.x+(p[0]+p[2])*s,y+p[1]*s);g.arc(c.x+p[0]*s,y+p[1]*s,p[2]*s,0,k.TAU);});g.fill();});g.globalAlpha=1;}
    plats.forEach(function(p){var y=p.y-cam,x=p.x-PW/2;if(y<-30||y>k.h+20)return;
      var col=p.t==='m'?['#6f8bff','#3b4fc4']:p.t==='c'?['#ff9a2e','#b35f0d']:['#5ee37f','#23904a'];
      g.fillStyle=col[1];k.rr(g,x,y+3,PW,12,6);g.fill();g.fillStyle=col[0];k.rr(g,x,y,PW,10,5);g.fill();
      g.strokeStyle='#111742';g.lineWidth=1.5;k.rr(g,x,y,PW,15,6);g.stroke();
      if(p.t==='c'){g.strokeStyle='#5a2c00';g.lineWidth=2;g.beginPath();g.moveTo(p.x-8,y);g.lineTo(p.x,y+6);g.lineTo(p.x-4,y+9);g.lineTo(p.x+5,y+15);g.stroke();}
      if(p.t==='m'){g.fillStyle='#ffffff';g.beginPath();g.moveTo(x+8,y+5);g.lineTo(x+16,y+1);g.lineTo(x+16,y+9);g.moveTo(x+PW-8,y+5);g.lineTo(x+PW-16,y+1);g.lineTo(x+PW-16,y+9);g.fill();}
      if(p.spring){var sh=p.squash>0?16:9;g.strokeStyle='#ffffff';g.lineWidth=2;g.beginPath();g.moveTo(p.x-6,y);g.lineTo(p.x+6,y-sh*0.35);g.lineTo(p.x-6,y-sh*0.7);g.lineTo(p.x+6,y-sh);g.stroke();
        g.fillStyle='#ff5a5a';k.rr(g,p.x-11,y-sh-6,22,7,3);g.fill();}
    });
    blob(g,k);
  },
  bot:function(k){
    k.keys={};k.pointer.down=false;
    var apex=b.y+R-(b.vy<0?b.vy*b.vy/(2*GR):0),goal=null,i,p;
    for(i=0;i<plats.length;i++){p=plats[i];
      if(p.dead||p.y<apex+6||p.y<cam+10)continue;
      var drop=p.y-(b.y+R),disc=b.vy*b.vy+2*GR*drop;if(disc<0)continue;
      var t=(-b.vy+Math.sqrt(disc))/GR,x=p.x;
      if(t<=0)continue;
      if(p.t==='m'){var lo=PW/2,span=k.w-PW,u=(p.x-lo+(p.v<0?2*span-2*(p.x-lo):0)+Math.abs(p.v)*t)%(2*span);x=lo+(u>span?2*span-u:u);}
      var d=wrapDx(k,x,b.x);
      if(Math.abs(d)-PW/2>MOVE*t)continue;
      if(!goal||p.y<goal.y)goal={y:p.y,d:d};
    }
    if(goal&&Math.abs(goal.d)>8)k.keys[goal.d<0?'ArrowLeft':'ArrowRight']=true;
  }
});
})();
