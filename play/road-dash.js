/* Road Dash: weave through traffic, grab coins and pick up shields. */
(function(){
var LX=[90,180,270],PW=40,PH=68,COL=['#ff5a5a','#ff9a2e','#ffd84a','#5ee37f','#b06bff','#ff7fd0'];
var lane,px,py,items,bushes,speed,dist,bonus,scroll,nextRow,free,shield,safe,sinceShield,from,msg,msgT;
function go(k,l){l=k.clamp(l,0,2);if(l!==lane){lane=l;k.sfx('blip');}}
/* one row of traffic: never more than two lanes, so one lane is always open */
function row(k){
  var open=k.clamp(free+k.randInt(-1,1),0,2),lanes=[0,1,2].filter(function(l){return l!==open;}),n=Math.random()<Math.min(0.65,0.2+dist/2500)?2:1;
  if(n===1)lanes=[k.pick(lanes)];
  var tall=0;
  lanes.forEach(function(l){var truck=Math.random()<0.28,h=truck?104:68;tall=Math.max(tall,h);items.push({t:'car',truck:truck,l:l,y:-h/2-10,w:truck?48:42,h:h,c:truck?k.pick(['#35d7ff','#6f8bff','#5ee37f','#ff9a2e']):k.pick(COL)});});
  /* the space behind this row holds coins and sometimes a shield */
  var gap=Math.max(165,250-dist/14),top=-10-tall;
  if(sinceShield>9&&!shield){sinceShield=0;items.push({t:'shield',l:open,y:top-gap/2,w:32,h:32});}
  else if(Math.random()<0.7){var cl=Math.random()<0.6?open:k.randInt(0,2),m=k.randInt(2,3);for(var i=0;i<m;i++)items.push({t:'coin',l:cl,y:top-gap/2+(i-(m-1)/2)*34,w:24,h:24});}
  free=open;nextRow=tall+gap;
}
function wheels(g,k,x,y,w,h,list){g.fillStyle='#0b0e24';list.forEach(function(f){k.rr(g,x-w/2-5,y+h*f-8,9,16,3);g.fill();k.rr(g,x+w/2-4,y+h*f-8,9,16,3);g.fill();});}
function car(g,k,x,y,w,h,c,mine){
  wheels(g,k,x,y,w,h,[-0.3,0.3]);
  g.fillStyle=c;k.rr(g,x-w/2,y-h/2,w,h,13);g.fill();
  g.fillStyle='#1b2a63';k.rr(g,x-w/2+5,y-h*0.22,w-10,15,5);g.fill();k.rr(g,x-w/2+6,y+h*0.2,w-12,11,4);g.fill();
  g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x-w/2+9,y-h*0.2,7,4);
  if(mine){g.fillStyle='#ffffff';g.fillRect(x-4,y-h/2+3,8,10);g.fillRect(x-4,y+1,8,11);g.fillStyle='#fff6a8';}else g.fillStyle='#ff5a5a';
  var ly=mine?y-h/2+3:y+h/2-7;g.fillRect(x-w/2+5,ly,8,4);g.fillRect(x+w/2-13,ly,8,4);
}
function truck(g,k,x,y,w,h,c){
  wheels(g,k,x,y,w,h,[-0.36,-0.1,0.34]);
  g.fillStyle=c;k.rr(g,x-w/2+2,y-h/2,w-4,h*0.31,9);g.fill();
  g.fillStyle='#1b2a63';k.rr(g,x-w/2+7,y-h*0.4,w-14,12,4);g.fill();
  g.fillStyle='#e6e9ff';k.rr(g,x-w/2,y-h*0.16,w,h*0.66,6);g.fill();
  g.fillStyle='#aab2e0';for(var i=0;i<3;i++)g.fillRect(x-w/2+5,y+i*h*0.16,w-10,3);
  g.fillStyle='#ff5a5a';g.fillRect(x-w/2+5,y+h/2-6,9,4);g.fillRect(x+w/2-14,y+h/2-6,9,4);
}
function shieldIcon(g,x,y,s){g.fillStyle='#35d7ff';g.strokeStyle='#ffffff';g.lineWidth=2.5;g.beginPath();g.moveTo(x,y-s);g.lineTo(x+s*0.85,y-s*0.55);g.quadraticCurveTo(x+s*0.75,y+s*0.6,x,y+s);g.quadraticCurveTo(x-s*0.75,y+s*0.6,x-s*0.85,y-s*0.55);g.closePath();g.fill();g.stroke();}
Kit.start({id:'road-dash',title:'Road Dash',tag:'Weave through traffic and grab the coins.',field:[360,560],bg:'#3a4170',
  how:['Change lane with the left and right arrow keys.','Or click the left or right half of the road.','Grab coins. A blue shield saves you from one crash.'],
  howTouch:['Swipe left or right to change lane.','Or tap the left or right half of the road.','Grab coins. A blue shield saves you from one crash.'],
  init:function(k){lane=1;px=LX[1];py=k.h-82;items=[];speed=250;dist=0;bonus=0;scroll=0;nextRow=60;free=1;shield=false;safe=0;sinceShield=0;from=null;msg='';msgT=0;
    bushes=[];for(var i=0;i<14;i++)bushes.push({x:(i%2?k.w-22:22)+k.rand(-8,8),y:i*44+k.rand(-10,10),r:k.rand(9,15)});},
  /* a swipe starts with a press, so the swipe replaces whatever that press did */
  onTap:function(k,x){from=lane;go(k,lane+(x<k.w/2?-1:1));},
  onSwipe:function(k,d){var base=from===null?lane:from;from=null;if(d==='left')go(k,base-1);else if(d==='right')go(k,base+1);else go(k,base);},
  onKey:function(k,c){if(c==='ArrowLeft'||c==='KeyA')go(k,lane-1);else if(c==='ArrowRight'||c==='KeyD')go(k,lane+1);},
  update:function(k,dt){
    speed=Math.min(520,speed+5*dt);var v=speed*0.66,move=v*dt;
    scroll+=speed*dt;if(k.t>0.5)dist+=speed*dt/25; /* short rolling start */sinceShield+=dt;if(safe>0)safe-=dt;if(msgT>0)msgT-=dt;
    px+=k.clamp(LX[lane]-px,-620*dt,620*dt);
    bushes.forEach(function(b){b.y+=speed*dt;if(b.y>k.h+20){b.y-=k.h+56;b.r=k.rand(9,15);}});
    nextRow-=move;if(nextRow<=0)row(k);
    for(var i=items.length-1;i>=0;i--){var o=items[i];o.y+=move;
      if(o.y>k.h+80){items.splice(i,1);continue;}
      var slack=o.t==='car'?-6:6;
      if(Math.abs(LX[o.l]-px)<(o.w+PW)/2+slack&&Math.abs(o.y-py)<(o.h+PH)/2+slack){
        if(o.t==='coin'){bonus+=10;msg='+10';msgT=0.5;k.sfx('good');items.splice(i,1);}
        else if(o.t==='shield'){shield=true;msg='Shield!';msgT=0.9;k.sfx('win');items.splice(i,1);}
        else if(safe<=0){
          if(shield){shield=false;safe=1;msg='Saved!';msgT=0.9;k.sfx('hit');items.splice(i,1);}
          else{k.score=Math.floor(dist)+bonus;k.sfx('bad');k.over('You drove '+Math.floor(dist)+' m.');return;}
        }
      }
    }
    k.score=Math.floor(dist)+bonus;
  },
  draw:function(k,g){
    g.fillStyle='#2f8f5b';g.fillRect(0,0,45,k.h);g.fillRect(k.w-45,0,45,k.h);
    bushes.forEach(function(b){k.circle(g,b.x,b.y,b.r,'#1f6b43');k.circle(g,b.x-b.r*0.3,b.y-b.r*0.3,b.r*0.55,'#5ee37f');});
    g.fillStyle='#ffffff';g.fillRect(45,0,4,k.h);g.fillRect(k.w-49,0,4,k.h);
    g.fillStyle='#ffd84a';for(var y=scroll%64-64;y<k.h;y+=64){g.fillRect(133,y,4,34);g.fillRect(223,y,4,34);}
    items.forEach(function(o){var x=LX[o.l];
      if(o.t==='car'){if(o.truck)truck(g,k,x,o.y,o.w,o.h,o.c);else car(g,k,x,o.y,o.w,o.h,o.c);}
      else if(o.t==='coin'){k.circle(g,x,o.y,12,'#ff9a2e');k.circle(g,x,o.y,9,'#ffd84a');g.fillStyle='#fff6a8';g.fillRect(x-2,o.y-6,4,12);}
      else{k.circle(g,x,o.y,20,'rgba(255,255,255,.25)');shieldIcon(g,x,o.y,15);}
    });
    if(shield){var p=Math.sin(k.t*8)*3;k.circle(g,px,py,48+p,'rgba(53,215,255,.28)');g.strokeStyle='#35d7ff';g.lineWidth=3;g.beginPath();g.arc(px,py,48+p,0,k.TAU);g.stroke();}
    if(safe<=0||Math.floor(safe*12)%2)car(g,k,px,py,PW,PH,'#35d7ff',true);
    if(msgT>0)k.text(g,msg,px,py-62,17,'#ffffff');
    k.text(g,Math.floor(dist)+' m',k.w/2,20,16,'#ffffff');
  },
  bot:function(k){
    k.keys={};k.pointer.down=false;
    /* clear road ahead in each lane, plus a small pull toward coins and shields */
    var room=[900,900,900],want=[0,0,0];
    items.forEach(function(o){var d=py-o.y-(o.h+PH)/2;if(o.y-o.h/2>py+PH/2)return;
      if(o.t==='car')room[o.l]=Math.min(room[o.l],Math.max(0,d));else if(d>0&&d<260)want[o.l]+=o.t==='coin'?10:60;});
    var best=lane,bs=-1e9;
    for(var l=0;l<3;l++){
      if(l!==lane&&room[l]<30)continue;
      if(Math.abs(l-lane)===2&&room[1]<60)continue;
      var s=Math.min(room[l],230)+want[l]-Math.abs(l-lane)*4;
      if(s>bs){bs=s;best=l;}
    }
    if(best!==lane&&Math.abs(px-LX[lane])<8)go(k,lane+(best>lane?1:-1));
  }
});
})();
