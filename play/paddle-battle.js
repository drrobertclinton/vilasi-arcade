/* Paddle Battle: knock the ball past the computer's paddle. */
(function(){
var PW=12,PH=76,R=8,LX=26,RX=614;
var me,cpu,ball,trail,lives,points,state,timer,dir,target,lastY,think,aim,flash,hits,botOff,botDir;
function serveSoon(d){state='serve';timer=1.5;dir=d;ball={x:320,y:200,vx:0,vy:0};trail=[];hits=0;}
function launch(k){var sp=290+Math.min(points,10)*8,a=k.rand(-0.55,0.55);ball.vx=Math.cos(a)*sp*dir;ball.vy=Math.sin(a)*sp;state='play';newAim(k);k.sfx('jump');}
/* where the computer thinks it should be, compared with the ball */
function newAim(k){var e=Math.max(22,58-points*4);aim=k.rand(-e,e);}
function bounce(k,pad,d){var rel=k.clamp((ball.y-pad.y)/(PH/2+R),-1,1),sp=Math.min(640,Math.hypot(ball.vx,ball.vy)+18),a=rel*0.98;
  ball.vx=Math.cos(a)*sp*d;ball.vy=Math.sin(a)*sp;ball.x=pad.x+d*(PW/2+R);pad.kick=1;hits++;newAim(k);botOff=null;k.sfx('blip');}
function touches(pad){return Math.abs(ball.x-pad.x)<=PW/2+R&&Math.abs(ball.y-pad.y)<=PH/2+R;}
function heart(g,x,y,s,col){g.fillStyle=col;g.beginPath();g.moveTo(x,y+s);g.bezierCurveTo(x-s*1.7,y-s*0.1,x-s*0.8,y-s*1.3,x,y-s*0.4);g.bezierCurveTo(x+s*0.8,y-s*1.3,x+s*1.7,y-s*0.1,x,y+s);g.fill();}
/* the height the ball will have when it reaches x, counting wall bounces */
function predict(x){var t=(x-ball.x)/ball.vx,y=ball.y+ball.vy*t,span=400-2*R,m=((y-R)%(2*span)+2*span)%(2*span);return R+(m>span?2*span-m:m);}
function paddle(k,g,p,col){var x=p.x-PW/2+(p===me?-1:1)*p.kick*4;g.fillStyle=col;k.rr(g,x,p.y-PH/2,PW,PH,6);g.fill();g.fillStyle='rgba(255,255,255,.45)';g.fillRect(x+3,p.y-PH/2+7,3,PH-14);}

Kit.start({id:'paddle-battle',title:'Paddle Battle',tag:'Get the ball past the computer.',field:[640,400],bg:'#111742',scoreName:'Points',
  how:['You are the blue paddle on the left.','Move with your mouse or the Up and Down arrows.','Hit with the edge for sharp angles. You have 3 hearts.'],
  howTouch:['You are the blue paddle on the left.','Drag your finger up and down to move.','Hit with the edge for sharp angles. You have 3 hearts.'],
  init:function(k){me={x:LX,y:200,kick:0};cpu={x:RX,y:200,kick:0};lives=3;points=0;target=200;lastY=k.pointer.y;think=0;aim=0;flash=0;botOff=null;botDir=1;serveSoon(-1);},
  update:function(k,dt){
    if(k.pointer.y!==lastY||k.pointer.down){lastY=k.pointer.y;target=k.pointer.y;}
    if(k.up)target=me.y-400*dt;else if(k.down)target=me.y+400*dt;
    target=k.clamp(target,PH/2,k.h-PH/2);
    me.y+=k.clamp((target-me.y)*Math.min(1,dt*24),-900*dt,900*dt);
    me.kick=Math.max(0,me.kick-dt*6);cpu.kick=Math.max(0,cpu.kick-dt*6);flash=Math.max(0,flash-dt);
    /* computer: looks every so often, and can only move so fast */
    think-=dt;if(think<=0){think=Math.max(0.07,0.16-points*0.008);cpu.goal=(state==='play'&&ball.vx>0)?ball.y+aim:200;}
    var sp=Math.min(470,215+points*22)*dt;cpu.y=k.clamp(cpu.y+k.clamp((cpu.goal===undefined?200:cpu.goal)-cpu.y,-sp,sp),PH/2,k.h-PH/2);
    if(state==='serve'){var n=Math.ceil(timer*2);timer-=dt;if(timer<=0)launch(k);else if(Math.ceil(timer*2)!==n)k.sfx('pop');return;}
    trail.push([ball.x,ball.y]);if(trail.length>10)trail.shift();
    for(var s=0;s<4;s++){ball.x+=ball.vx*dt/4;ball.y+=ball.vy*dt/4;
      if(ball.y<R){ball.y=R;ball.vy=Math.abs(ball.vy);k.sfx('pop');}
      if(ball.y>k.h-R){ball.y=k.h-R;ball.vy=-Math.abs(ball.vy);k.sfx('pop');}
      if(ball.vx<0&&touches(me))bounce(k,me,1);
      else if(ball.vx>0&&touches(cpu))bounce(k,cpu,-1);
      if(ball.x>k.w+R){points++;k.add(1);flash=0.9;k.sfx('good');serveSoon(1);return;}
      if(ball.x<-R){lives--;flash=0;k.sfx('bad');if(lives<=0){k.over('You scored '+points+(points===1?' point.':' points.'));return;}serveSoon(-1);return;}
    }
  },
  draw:function(k,g){
    var i;g.strokeStyle='#2c3a94';g.lineWidth=4;g.setLineDash([14,12]);g.beginPath();g.moveTo(320,6);g.lineTo(320,400);g.stroke();g.setLineDash([]);
    g.lineWidth=3;g.beginPath();g.arc(320,200,56,0,k.TAU);g.stroke();
    k.text(g,String(points),230,70,54,'rgba(111,139,255,.4)');
    k.text(g,'YOU',24,26,19,'#35d7ff','left');for(i=0;i<3;i++)heart(g,108+i*31,25,12,i<lives?'#ff5a5a':'#2c3a94');
    k.text(g,'COMPUTER',616,26,19,'#ff7fd0','right');
    for(i=0;i<trail.length;i++){g.globalAlpha=(i+1)/trail.length*0.45;k.circle(g,trail[i][0],trail[i][1],R*(0.35+0.65*(i+1)/trail.length),'#ff9a2e');}g.globalAlpha=1;
    paddle(k,g,me,'#35d7ff');paddle(k,g,cpu,'#ff7fd0');
    k.circle(g,ball.x,ball.y,R,'#ffd84a');k.circle(g,ball.x-2.5,ball.y-2.5,2.5,'#ffffff');
    if(state==='serve'){k.text(g,String(Math.max(1,Math.ceil(timer*2))),320,112,44,'#ffffff');g.fillStyle='#111742';k.rr(g,190,276,260,32,10);g.fill();k.text(g,dir<0?'Ball coming to you':'Your serve',320,292,22,'#b9c4ff','center',true);}
    if(flash>0)k.text(g,'Point!',320,340,30,'#5ee37f');
  },
  bot:function(k){
    var y=200;k.keys={};k.pointer.down=true;
    if(state==='play'&&ball.vx<0){if(botOff===null){botDir=Math.random()<0.5?-1:1;botOff=botDir*k.rand(18,38);}y=predict(LX+PW/2+R)-botOff;}
    else botOff=null;
    k.pointer.y=k.clamp(y,0,400);
  }
});
})();
