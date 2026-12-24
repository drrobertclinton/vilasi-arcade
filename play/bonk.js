/* Bonk!: tap the gophers before they duck back down, but leave the cactus alone. */
(function(){
var XS=[64,180,296],YS=[190,318,446],holes,lives,wait,stars,shake,flash;
function init(){holes=[];for(var i=0;i<9;i++)holes.push({x:XS[i%3],y:YS[Math.floor(i/3)],m:null});lives=3;wait=0.5;stars=[];shake=0;flash=0;}
function spawn(k){
  var free=[],busy=0,i,max=k.t<12?1:k.t<35?2:3;
  for(i=0;i<9;i++){if(holes[i].m)busy++;else free.push(holes[i]);}
  if(busy>=max||!free.length)return false;
  var r=Math.random(),type=k.t>7&&r<0.07?'gold':k.t>3&&r<0.24?'cactus':'gopher';
  var hold=Math.max(0.65,1.6-k.t*0.012);if(type==='gold')hold*=0.6;
  k.pick(free).m={type:type,age:0,hold:hold,rise:0,hit:0};
  return true;
}
function hurt(k){lives--;shake=0.3;flash=0.3;k.sfx('bad');if(lives<=0){lives=0;k.over('The gophers got the garden!');return true;}return false;}
function bonk(k,h){
  var m=h.m;if(!m||m.hit||m.rise<0.3)return;
  if(m.type==='cactus'){m.hit=0.35;stars.push({x:h.x,y:h.y-55,t:0.7,s:'Ouch!',c:'#ff5a5a'});hurt(k);return;}
  var pts=m.type==='gold'?50:10;m.hit=0.25;k.add(pts);k.sfx(m.type==='gold'?'good':'hit');
  stars.push({x:h.x,y:h.y-55,t:0.7,s:'+'+pts,c:m.type==='gold'?'#ffd84a':'#ffffff'});
}
function keyHole(k,c){var m=/^(Digit|Numpad)([1-9])$/.exec(c);if(m)bonk(k,holes[+m[2]-1]);}
function tap(k,x,y){for(var i=0;i<9;i++){var h=holes[i];if(Math.abs(x-h.x)<=57&&y>h.y-100&&y<=h.y+26){bonk(k,h);return;}}}
function oval(g,x,y,rx,ry,col){g.fillStyle=col;g.beginPath();g.ellipse(x,y,rx,ry,0,0,Math.PI*2);g.fill();}
function star(g,x,y,r,col){g.fillStyle=col;g.beginPath();for(var i=0;i<10;i++){var a=i*Math.PI/5-Math.PI/2,d=i%2?r*0.45:r;g.lineTo(x+Math.cos(a)*d,y+Math.sin(a)*d);}g.closePath();g.fill();}
function heart(g,x,y,s,col){g.fillStyle=col;g.beginPath();g.moveTo(x,y+s);g.bezierCurveTo(x-s*1.7,y-s*0.1,x-s*0.8,y-s*1.3,x,y-s*0.4);g.bezierCurveTo(x+s*0.8,y-s*1.3,x+s*1.7,y-s*0.1,x,y+s);g.fill();}
/* drawn with (0,0) at the bottom middle of the creature */
function gopher(k,g,gold,hit){
  var fur=gold?'#ffcf33':'#a9683a',dark=gold?'#d99a00':'#7c4625',light=gold?'#fff0a8':'#e8bd8c';
  oval(g,-27,-62,10,11,dark);oval(g,27,-62,10,11,dark);oval(g,-27,-62,5,6,'#ff9fb0');oval(g,27,-62,5,6,'#ff9fb0');
  g.fillStyle=fur;k.rr(g,-34,-74,68,96,32);g.fill();
  oval(g,0,-24,23,17,light);
  if(hit){g.strokeStyle='#2a1608';g.lineWidth=3;for(var s=-1;s<=1;s+=2){g.beginPath();g.moveTo(s*13-5,-53);g.lineTo(s*13+5,-43);g.moveTo(s*13+5,-53);g.lineTo(s*13-5,-43);g.stroke();}}
  else{for(s=-1;s<=1;s+=2){k.circle(g,s*13,-48,6.5,'#2a1608');k.circle(g,s*13+2,-50,2.3,'#ffffff');}}
  oval(g,0,-33,8,6,'#ff7f9a');
  g.fillStyle='#ffffff';g.fillRect(-8,-24,7.4,11);g.fillRect(0.6,-24,7.4,11);
  if(gold){star(g,-24,-72,7,'#ffffff');star(g,28,-36,5,'#ffffff');}
}
function cactus(k,g){
  g.strokeStyle='#f4ffd0';g.lineWidth=2.5;g.beginPath();
  for(var y=-72;y<=-6;y+=14){g.moveTo(-20,y);g.lineTo(-33,y-5);g.moveTo(20,y);g.lineTo(33,y-5);}
  for(var x=-12;x<=12;x+=12){g.moveTo(x,-76);g.lineTo(x*1.5,-92);}g.stroke();
  g.fillStyle='#1f9e57';k.rr(g,-23,-84,46,106,22);g.fill();k.rr(g,-42,-52,24,17,8);g.fill();k.rr(g,-42,-68,15,32,7);g.fill();k.rr(g,18,-38,24,17,8);g.fill();k.rr(g,27,-56,15,34,7);g.fill();
  g.strokeStyle='#5ee37f';g.lineWidth=3;g.beginPath();g.moveTo(-11,-70);g.lineTo(-11,-6);g.moveTo(11,-70);g.lineTo(11,-6);g.stroke();
  k.circle(g,-8,-48,4,'#0d2b18');k.circle(g,8,-48,4,'#0d2b18');g.strokeStyle='#0d2b18';g.beginPath();g.arc(0,-28,8,Math.PI*1.15,Math.PI*1.85);g.stroke();
  k.circle(g,0,-85,8,'#ff7fd0');k.circle(g,0,-85,3,'#ffd84a');
}
function backdrop(k,g){
  g.fillStyle='#7ed6ff';g.fillRect(0,0,k.w,92);
  for(var x=4;x<k.w;x+=30){g.fillStyle='#f6e6c4';k.rr(g,x,56,18,48,7);g.fill();}
  g.fillStyle='#e0c896';g.fillRect(0,76,k.w,7);
  g.fillStyle='#4fae4a';g.fillRect(0,92,k.w,k.h-92);
  g.fillStyle='#48a243';for(var y=92;y<k.h;y+=64)g.fillRect(0,y,k.w,32);
  var f=[[20,122,'#ff7fd0'],[122,112,'#ffffff'],[240,126,'#ffd84a'],[340,240,'#ffffff'],[16,366,'#ffd84a'],[122,250,'#ff7fd0'],[238,386,'#ffffff'],[30,522,'#ffffff'],[150,512,'#ff7fd0'],[262,530,'#ffd84a'],[334,500,'#ff7fd0']];
  for(var i=0;i<f.length;i++){for(var j=0;j<5;j++)k.circle(g,f[i][0]+Math.cos(j*1.257)*5,f[i][1]+Math.sin(j*1.257)*5,4,f[i][2]);k.circle(g,f[i][0],f[i][1],3,'#ff9a2e');}
}
Kit.start({id:'bonk',title:'Bonk!',tag:'Bonk the gophers. Mind the cactus!',field:[360,560],bg:'#4fae4a',
  how:['Click a gopher to bonk it, or press keys 1 to 9.','Do not bonk the spiky cactus. Gold gophers are worth 50.','A gopher that gets away costs a heart. You have 3.'],
  howTouch:['Tap a gopher to bonk it.','Do not tap the spiky cactus. Gold gophers are worth 50.','A gopher that gets away costs a heart. You have 3.'],
  init:init,onTap:tap,onKey:keyHole,
  update:function(k,dt){
    shake=Math.max(0,shake-dt);flash=Math.max(0,flash-dt);
    for(var i=stars.length-1;i>=0;i--){stars[i].t-=dt;if(stars[i].t<=0)stars.splice(i,1);}
    for(i=0;i<9;i++){var h=holes[i],m=h.m;if(!m)continue;
      if(m.hit){m.hit-=dt;m.rise=Math.max(0,m.rise-dt*3);if(m.hit<=0)h.m=null;continue;}
      m.age+=dt;
      if(m.age<m.hold)m.rise=Math.min(1,m.rise+dt/0.16);else{m.rise-=dt/0.22;if(m.rise<=0){h.m=null;if(m.type==='gopher'){stars.push({x:h.x,y:h.y-30,t:0.7,s:'Missed!',c:'#ffd0d0'});if(hurt(k))return;}}}
    }
    wait-=dt;if(wait<=0)wait=spawn(k)?Math.max(0.42,1.15-k.t*0.01)*k.rand(0.8,1.2):0.12;
  },
  draw:function(k,g){
    backdrop(k,g);
    g.save();if(shake>0)g.translate(Math.sin(shake*90)*5,0);
    for(var i=0;i<9;i++){var h=holes[i],m=h.m;
      oval(g,h.x,h.y+4,56,23,'#8a5a2c');oval(g,h.x,h.y,46,16,'#2b160a');
      if(m&&m.rise>0){g.save();g.beginPath();g.moveTo(h.x-56,h.y-130);g.lineTo(h.x+56,h.y-130);g.lineTo(h.x+56,h.y);g.lineTo(h.x+46,h.y);g.ellipse(h.x,h.y,46,16,0,0,Math.PI);g.lineTo(h.x-56,h.y);g.closePath();g.clip();
        g.translate(h.x,h.y+6+(1-m.rise)*92);if(m.type==='cactus')cactus(k,g);else gopher(k,g,m.type==='gold',m.hit>0);g.restore();}
      g.strokeStyle='#b5804a';g.lineWidth=7;g.beginPath();g.ellipse(h.x,h.y,47,17,0,0.05,Math.PI-0.05);g.stroke();
      if(!k.touch){k.circle(g,h.x+47,h.y+18,10,'#111742');k.text(g,''+(i+1),h.x+47,h.y+19,12,'#ffffff','center',true);}
    }
    g.restore();
    for(i=0;i<stars.length;i++){var s=stars[i],a=0.7-s.t,y=s.y-a*30;
      if(s.s.charAt(0)==='+')for(var j=0;j<6;j++){var an=j*1.047+a*3;star(g,s.x+Math.cos(an)*(16+a*60),s.y+Math.sin(an)*(16+a*60),Math.max(1,9-a*9),'#ffd84a');}
      g.lineWidth=4;g.strokeStyle='#2b160a';g.font='400 20px "Bungee",Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.strokeText(s.s,s.x,y);k.text(g,s.s,s.x,y,20,s.c);}
    g.fillStyle='rgba(17,23,66,.85)';k.rr(g,k.w-108,10,98,32,16);g.fill();
    for(i=0;i<3;i++)heart(g,k.w-86+i*27,27,9,i<lives?'#ff5a5a':'#4a5180');
    if(flash>0){g.fillStyle='rgba(255,60,60,'+flash+')';g.fillRect(0,0,k.w,k.h);}
  },
  bot:function(k){k.keys={};k.pointer.down=false;for(var i=0;i<9;i++){var m=holes[i].m;if(m&&!m.hit&&m.type!=='cactus'&&m.age>(m.type==='gold'?0.3:Math.min(0.9,m.hold*0.7))){tap(k,holes[i].x,holes[i].y-40);return;}}}
});
})();
