/* Fruit Catch: slide the basket to catch falling fruit and dodge the rocks. */
(function(){
var PTS={apple:10,orange:15,banana:20,grapes:25},FRUIT=['apple','apple','apple','orange','orange','banana','banana','grapes'],
  BW=86,RIM=486,GROUND=534,bx,tx,lastPx,items,pops,lives,combo,wait,lastX,flash;
function mult(){return Math.min(5,1+Math.floor(combo/5));}
function say(x,y,s,c){pops.push({x:x,y:y,s:s,c:c,t:0.8});}
function hurt(k){lives--;combo=0;flash=0.3;k.sfx('bad');if(lives<=0){lives=0;k.over('The orchard wins this time!');return true;}return false;}
function spawn(k){
  var r=Math.random(),type=k.t>4&&r<Math.min(0.28,0.14+k.t*0.0015)?'rock':lives<3&&r>0.94?'heart':k.pick(FRUIT),x;
  if(type==='rock'){x=lastX+(lastX<k.w/2?1:-1)*k.rand(105,165);}
  else{x=k.clamp(lastX+k.rand(-150,150),28,k.w-28);lastX=x;}
  items.push({type:type,x:k.clamp(x,28,k.w-28),y:-24,v:Math.min(330,145+k.t*1.8),a:k.rand(-0.3,0.3),done:false});
}
function leaf(g,x,y,a){g.fillStyle='#5ee37f';g.beginPath();g.ellipse(x,y,8,4,a,0,Math.PI*2);g.fill();}
function heart(g,x,y,s,col){g.fillStyle=col;g.beginPath();g.moveTo(x,y+s);g.bezierCurveTo(x-s*1.7,y-s*0.1,x-s*0.8,y-s*1.3,x,y-s*0.4);g.bezierCurveTo(x+s*0.8,y-s*1.3,x+s*1.7,y-s*0.1,x,y+s);g.fill();}
function stem(g,x,y){g.strokeStyle='#6b3f1d';g.lineWidth=3;g.beginPath();g.moveTo(x,y);g.lineTo(x+3,y-9);g.stroke();}
function item(k,g,it){
  g.save();g.translate(it.x,it.y);g.rotate(it.a);
  if(it.type==='apple'){k.circle(g,-6,1,13,'#e8323c');k.circle(g,6,1,13,'#e8323c');k.circle(g,0,6,12,'#e8323c');stem(g,0,-9);leaf(g,11,-15,-0.4);k.circle(g,-9,-3,4,'rgba(255,255,255,.55)');}
  else if(it.type==='orange'){k.circle(g,0,0,17,'#ff9a2e');k.circle(g,-6,-6,4,'rgba(255,255,255,.5)');k.circle(g,6,4,1.5,'#d9740f');k.circle(g,-2,9,1.5,'#d9740f');k.circle(g,9,-4,1.5,'#d9740f');k.circle(g,0,-15,3,'#2f7d32');leaf(g,8,-18,-0.3);}
  else if(it.type==='banana'){g.fillStyle='#ffd84a';g.strokeStyle='#b98a12';g.lineWidth=2;g.beginPath();g.moveTo(-20,-9);g.quadraticCurveTo(0,8,20,-12);g.quadraticCurveTo(10,24,-20,-1);g.closePath();g.fill();g.stroke();stem(g,19,-10);k.circle(g,-20,-5,3,'#6b3f1d');}
  else if(it.type==='grapes'){stem(g,0,-13);leaf(g,10,-18,-0.3);var p=[[-10,-9],[0,-10],[10,-9],[-5,0],[5,0],[0,10]];for(var i=0;i<p.length;i++){k.circle(g,p[i][0],p[i][1],7,'#9b4dff');k.circle(g,p[i][0]-2,p[i][1]-2,2,'#dcc0ff');}}
  else if(it.type==='rock'){g.fillStyle='#8b90a0';g.strokeStyle='#3d4052';g.lineWidth=3;g.beginPath();g.moveTo(-19,4);g.lineTo(-12,-13);g.lineTo(4,-18);g.lineTo(18,-6);g.lineTo(17,12);g.lineTo(0,18);g.lineTo(-15,15);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(-3,-9);g.lineTo(2,0);g.lineTo(-4,8);g.stroke();k.circle(g,9,-4,3,'#b9becd');}
  else{k.circle(g,0,0,21,'rgba(255,255,255,.75)');heart(g,0,1,12,'#ff3d6e');}
  g.restore();
}
function tree(k,g,x,y,r,dot){
  g.fillStyle='#8a5a2c';g.fillRect(x-9,y,18,GROUND-y);
  k.circle(g,x-r*0.7,y+8,r*0.75,'#3f9b4a');k.circle(g,x+r*0.7,y+8,r*0.75,'#3f9b4a');k.circle(g,x,y-r*0.3,r,'#4fb257');
  k.circle(g,x-r*0.5,y,5,dot);k.circle(g,x+r*0.3,y-r*0.6,5,dot);k.circle(g,x+r*0.8,y+14,5,dot);
}
Kit.start({id:'fruit-catch',title:'Fruit Catch',tag:'Catch the fruit. Dodge the rocks!',field:[360,560],bg:'#8fd8ff',
  how:['Move the basket with your mouse or the arrow keys.','Catch fruit in a row to multiply your points.','A missed fruit or a caught rock costs a heart.'],
  howTouch:['Drag your finger to move the basket.','Catch fruit in a row to multiply your points.','A missed fruit or a caught rock costs a heart.'],
  init:function(k){bx=tx=lastX=k.w/2;lastPx=k.pointer.x;items=[];pops=[];lives=3;combo=0;wait=0.2;flash=0;},
  onTap:function(k,x){tx=x;},
  update:function(k,dt){
    if(k.left||k.right){bx+=(k.left?-360:360)*dt;tx=bx;lastPx=k.pointer.x;}
    else{if(k.pointer.down||k.pointer.x!==lastPx){tx=k.pointer.x;lastPx=k.pointer.x;}bx+=(tx-bx)*Math.min(1,dt*20);}
    bx=k.clamp(bx,BW/2,k.w-BW/2);
    flash=Math.max(0,flash-dt);
    for(var i=pops.length-1;i>=0;i--){pops[i].t-=dt;if(pops[i].t<=0)pops.splice(i,1);}
    wait-=dt;if(wait<=0){spawn(k);wait=Math.max(0.52,1.05-k.t*0.006);}
    for(i=items.length-1;i>=0;i--){var it=items[i],was=it.y;it.y+=it.v*dt;
      var fruit=PTS[it.type];
      if(!it.done&&was<RIM&&it.y>=RIM){
        if(Math.abs(it.x-bx)<BW/2+8){items.splice(i,1);
          if(it.type==='rock'){say(it.x,RIM-20,'Ouch!','#ff5a5a');if(hurt(k))return;}
          else if(it.type==='heart'){lives=Math.min(3,lives+1);say(it.x,RIM-20,'+1 heart','#ff7fd0');k.sfx('win');}
          else{var before=mult();combo++;var p=fruit*mult();k.add(p);say(it.x,RIM-20,'+'+p,'#ffffff');k.sfx(mult()>before?'good':'pop');}
          continue;}
        it.done=true;}
      if(it.y>GROUND){items.splice(i,1);if(fruit){say(it.x,GROUND-24,'Missed!','#ff5a5a');if(hurt(k))return;}}
    }
  },
  draw:function(k,g){
    var sky=g.createLinearGradient(0,0,0,GROUND);sky.addColorStop(0,'#5fbdf5');sky.addColorStop(1,'#e8f8ff');g.fillStyle=sky;g.fillRect(0,0,k.w,k.h);
    k.circle(g,70,150,16,'#ffffff');k.circle(g,92,142,21,'#ffffff');k.circle(g,115,151,15,'#ffffff');k.circle(g,252,232,12,'#ffffff');k.circle(g,270,225,17,'#ffffff');k.circle(g,290,233,12,'#ffffff');
    k.circle(g,180,590,150,'#a5dd7c');k.circle(g,20,580,110,'#96d371');k.circle(g,350,585,125,'#96d371');
    tree(k,g,38,424,40,'#ff5a5a');tree(k,g,322,408,46,'#ff9a2e');
    g.fillStyle='#55b447';g.fillRect(0,GROUND-6,k.w,k.h-GROUND+6);g.fillStyle='#3f9636';
    for(var x=0;x<k.w;x+=14){g.beginPath();g.moveTo(x,GROUND-4);g.lineTo(x+5,GROUND-15);g.lineTo(x+10,GROUND-4);g.fill();}
    for(var i=0;i<items.length;i++)item(k,g,items[i]);
    var l=bx-BW/2,top=RIM;
    g.strokeStyle='#8a4f1d';g.lineWidth=6;g.beginPath();g.ellipse(bx,top+2,BW/2-8,24,0,Math.PI,Math.PI*2);g.stroke();
    g.fillStyle='#c9822f';g.beginPath();g.moveTo(l,top);g.lineTo(l+BW,top);g.lineTo(l+BW-14,top+42);g.lineTo(l+14,top+42);g.closePath();g.fill();
    g.strokeStyle='#8a4f1d';g.lineWidth=3;g.beginPath();g.moveTo(l+6,top+17);g.lineTo(l+BW-6,top+17);g.moveTo(l+11,top+31);g.lineTo(l+BW-11,top+31);
    for(x=1;x<6;x++){g.moveTo(l+x*BW/6,top+4);g.lineTo(l+14+x*(BW-28)/6,top+41);}g.stroke();
    g.fillStyle='#e8a54e';k.rr(g,l-4,top-5,BW+8,11,5);g.fill();g.strokeStyle='#8a4f1d';g.lineWidth=2;g.stroke();
    for(i=0;i<pops.length;i++){var p=pops[i],y=p.y-(0.8-p.t)*45;g.font='400 18px "Bungee",Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineWidth=4;g.strokeStyle='#111742';g.strokeText(p.s,p.x,y);k.text(g,p.s,p.x,y,18,p.c);}
    g.fillStyle='rgba(17,23,66,.85)';k.rr(g,k.w-108,10,98,32,16);g.fill();
    for(i=0;i<3;i++)heart(g,k.w-86+i*27,27,9,i<lives?'#ff5a5a':'#4a5180');
    if(combo>1){g.fillStyle='rgba(17,23,66,.85)';k.rr(g,10,10,138,32,16);g.fill();
      k.text(g,mult()>1?'Combo x'+mult():'In a row: '+combo,79,27,13,mult()>1?'#ffd84a':'#ffffff');}
    if(flash>0){g.fillStyle='rgba(255,60,60,'+flash+')';g.fillRect(0,0,k.w,k.h);}
  },
  bot:function(k){
    var goal=null,rock=null,i,it;
    for(i=0;i<items.length;i++){it=items[i];if(it.done||it.y>=RIM)continue;
      if(it.type==='rock'){if(!rock||it.y>rock.y)rock=it;}else if(!goal||it.y>goal.y)goal=it;}
    var x=goal?goal.x:bx;
    if(rock&&(!goal||rock.y>goal.y)&&rock.y>RIM-130){if(Math.abs(x-rock.x)<BW/2+20)x=rock.x+(rock.x<k.w/2?1:-1)*(BW/2+30);if(Math.abs(bx-rock.x)<BW/2+14)x=rock.x+(rock.x<k.w/2?1:-1)*(BW/2+30);}
    k.keys={};k.pointer.down=true;k.pointer.x=x;
  }
});
})();
