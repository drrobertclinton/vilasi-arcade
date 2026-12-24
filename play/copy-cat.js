/* Copy Cat: watch the pads light up, then repeat the pattern. */
(function(){
var SIZE=156,X0=18,Y0=222,GAP=12;
var PADS=[
  {c:'#a8323f',on:'#ff5a5a',s:'blip',key:'ArrowUp',ax:0,ay:-1},
  {c:'#a88a22',on:'#ffd84a',s:'good',key:'ArrowRight',ax:1,ay:0},
  {c:'#23854a',on:'#5ee37f',s:'jump',key:'ArrowLeft',ax:-1,ay:0},
  {c:'#2c4aa8',on:'#35d7ff',s:'pop',key:'ArrowDown',ax:0,ay:1}
];
var seq,state,timer,pos,lit,litT,botWait,clock;
function padX(i){return X0+(i%2)*(SIZE+GAP);}
function padY(i){return Y0+Math.floor(i/2)*(SIZE+GAP);}
function stepTime(){return Math.max(0.2,0.55-seq.length*0.028);}
function light(k,i,t){lit=i;litT=t;k.sfx(PADS[i].s);}
function next(k,delay){seq.push(k.randInt(0,3));state='wait';timer=delay;pos=0;}
function press(k,i){
  if(state!=='input')return;
  light(k,i,0.22);
  if(i!==seq[pos]){state='done';k.sfx('bad');k.over('The pattern was '+seq.length+(seq.length===1?' step':' steps')+' long.');return;}
  pos++;
  if(pos>=seq.length){k.add(1);next(k,1);}
}
function tri(g,x1,y1,x2,y2,x3,y3,col){g.fillStyle=col;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.lineTo(x3,y3);g.closePath();g.fill();}
function cat(k,g){
  var x=k.w/2,y=112,dx=0,dy=0,i,e;
  if(lit>=0){dx=padX(lit)+SIZE/2-x;dy=padY(lit)+SIZE/2-y;var d=Math.hypot(dx,dy);dx=dx/d*7;dy=dy/d*7;}
  tri(g,x-64,y-14,x-55,y-80,x-12,y-48,'#ff9a2e');tri(g,x+64,y-14,x+55,y-80,x+12,y-48,'#ff9a2e');
  tri(g,x-52,y-32,x-49,y-66,x-25,y-47,'#ff7fd0');tri(g,x+52,y-32,x+49,y-66,x+25,y-47,'#ff7fd0');
  g.fillStyle='#ff9a2e';g.beginPath();g.ellipse(x,y,70,58,0,0,k.TAU);g.fill();
  g.strokeStyle='#d9701a';g.lineWidth=6;g.lineCap='round';g.beginPath();
  g.moveTo(x,y-52);g.lineTo(x,y-36);g.moveTo(x-18,y-50);g.lineTo(x-14,y-39);g.moveTo(x+18,y-50);g.lineTo(x+14,y-39);g.stroke();
  g.fillStyle='#fff1dd';g.beginPath();g.ellipse(x,y+29,34,22,0,0,k.TAU);g.fill();
  var blink=clock%3.4>3.25&&lit<0;
  for(i=-1;i<=1;i+=2){
    e=x+i*28;
    if(blink){g.strokeStyle='#232a5c';g.lineWidth=4;g.beginPath();g.moveTo(e-13,y-10);g.lineTo(e+13,y-10);g.stroke();continue;}
    k.circle(g,e,y-10,18,'#ffffff');k.circle(g,e+dx,y-10+dy,10,'#232a5c');k.circle(g,e+dx-3,y-13+dy,3,'#ffffff');
  }
  tri(g,x-8,y+15,x+8,y+15,x,y+24,'#e8467c');
  g.strokeStyle='#232a5c';g.lineWidth=2.5;g.beginPath();g.moveTo(x,y+23);g.quadraticCurveTo(x-4,y+36,x-15,y+31);g.moveTo(x,y+23);g.quadraticCurveTo(x+4,y+36,x+15,y+31);g.stroke();
  g.strokeStyle='#ffffff';g.lineWidth=2;g.beginPath();
  for(i=-1;i<=1;i+=2){g.moveTo(x+i*38,y+21);g.lineTo(x+i*94,y+10);g.moveTo(x+i*38,y+28);g.lineTo(x+i*96,y+30);g.moveTo(x+i*36,y+35);g.lineTo(x+i*88,y+48);}
  g.stroke();
}
function arrow(g,x,y,ax,ay){
  g.save();g.translate(x,y);g.rotate(Math.atan2(ay,ax));g.fillStyle='rgba(255,255,255,.85)';g.beginPath();
  g.moveTo(24,0);g.lineTo(0,-22);g.lineTo(0,-9);g.lineTo(-22,-9);g.lineTo(-22,9);g.lineTo(0,9);g.lineTo(0,22);g.closePath();g.fill();g.restore();
}
Kit.start({id:'copy-cat',title:'Copy Cat',tag:'Watch the pattern, then copy it.',field:[360,560],bg:'#111742',
  how:['Watch the pads light up in order.','Click the pads or press the arrow keys to repeat the pattern.','Each round adds one step. One wrong pad ends the game.'],
  howTouch:['Watch the pads light up in order.','Tap the pads to repeat the pattern.','Each round adds one step. One wrong pad ends the game.'],
  init:function(k){seq=[];lit=-1;litT=0;botWait=0;clock=0;next(k,0.8);},
  onTap:function(k,x,y){
    for(var i=0;i<4;i++)if(x>=padX(i)&&x<=padX(i)+SIZE&&y>=padY(i)&&y<=padY(i)+SIZE){press(k,i);return;}
  },
  onKey:function(k,code){
    for(var i=0;i<4;i++)if(PADS[i].key===code){press(k,i);return;}
  },
  update:function(k,dt){
    clock+=dt;
    if(litT>0){litT-=dt;if(litT<=0)lit=-1;}
    if(state!=='wait'&&state!=='show')return;
    timer-=dt;
    if(timer>0)return;
    if(state==='wait'){state='show';pos=0;}
    if(pos<seq.length){light(k,seq[pos],stepTime());timer=stepTime()*1.4;pos++;}
    else{state='input';pos=0;botWait=0.4;}
  },
  draw:function(k,g){
    var i,p,x,y,on;
    cat(k,g);
    var watching=state!=='input';
    k.text(g,watching?'Watch':'Your turn',k.w/2,192,24,watching?'#ffd84a':'#5ee37f');
    k.text(g,(watching?seq.length+(seq.length===1?' step':' steps'):pos+' of '+seq.length),348,192,13,'#b9c4ff','right',true);
    for(i=0;i<4;i++){
      p=PADS[i];x=padX(i);y=padY(i);on=lit===i;
      g.fillStyle=on?p.on:p.c;k.rr(g,x,y,SIZE,SIZE,28);g.fill();
      g.fillStyle=on?'rgba(255,255,255,.45)':'rgba(255,255,255,.12)';k.rr(g,x+14,y+10,SIZE-28,22,11);g.fill();
      if(on){g.strokeStyle='#ffffff';g.lineWidth=6;k.rr(g,x+3,y+3,SIZE-6,SIZE-6,26);g.stroke();}
      if(!k.touch)arrow(g,x+SIZE/2,y+SIZE/2+8,p.ax,p.ay);
    }
  },
  bot:function(k){
    if(state!=='input')return;
    botWait-=1/60;
    if(botWait>0)return;
    botWait=0.35;press(k,seq[pos]);
  }
});
})();
