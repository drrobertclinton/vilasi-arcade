/* Wing It: flap a paper plane through the gaps between cloud pillars. */
(function(){
var PX=96,PW=64,FLOOR=528,SPACE=205,GRAV=900,FLAP=-285,COL=[['#ffffff','#e3ecff'],['#ffd9ee','#ffc0e2'],['#e6dcff','#d3c4ff'],['#d9fbe8','#bdf2d6'],['#fff0c2','#ffe39a']];
var plane,pipes,clouds,started,count,dist,lastGap;
function level(){return Math.min(1,count/35);}
function addPipe(k,x){var gap=178-58*level(),c=k.clamp(lastGap+k.rand(-140,140),gap/2+52,FLOOR-gap/2-52);lastGap=c;count++;pipes.push({x:x,top:c-gap/2,bot:c+gap/2,done:false,c:count%COL.length});}
function flap(k){started=true;plane.vy=FLAP;k.sfx('jump');}
function puff(g,k,x,y,s,col){k.circle(g,x-16*s,y+3*s,13*s,col);k.circle(g,x+2*s,y-5*s,18*s,col);k.circle(g,x+20*s,y+4*s,12*s,col);}
/* a puffy column from y0 to y1; end is the y of the edge facing the gap */
function pillar(g,k,x,y0,y1,dir,c){
  var end=dir>0?y1:y0,far=dir>0?y0:y1,i,y;
  g.fillStyle=c[1];k.rr(g,x+4,y0-(dir>0?20:-10),PW-8,y1-y0+10,16);g.fill();
  for(y=end-dir*30;dir>0?y>far-20:y<far+20;y-=dir*28){k.circle(g,x+14,y,14,c[1]);k.circle(g,x+PW-14,y-dir*12,14,c[1]);k.circle(g,x+PW/2-5,y-dir*4,18,c[0]);}
  for(i=0;i<3;i++)k.circle(g,x+13+i*19,end-dir*(i===1?18:14),i===1?18:13,c[0]);
  k.circle(g,x+PW/2-6,end-dir*24,5,'rgba(255,255,255,.8)');
}
Kit.start({id:'wing-it',title:'Wing It',tag:'Fly your paper plane through the clouds.',field:[360,560],bg:'#8fd8ff',
  how:['Click or press Space to flap upward.','Fly through the gaps between the cloud pillars.','Do not touch the clouds, the ground or the top.'],
  howTouch:['Tap to flap upward.','Fly through the gaps between the cloud pillars.','Do not touch the clouds, the ground or the top.'],
  init:function(k){plane={y:260,vy:0,a:0};pipes=[];clouds=[];started=false;count=0;dist=0;lastGap=270;
    for(var i=0;i<6;i++)clouds.push({x:i*75+k.rand(-20,20),y:k.rand(40,440),s:k.rand(0.6,1.3),v:k.rand(10,26)});},
  onTap:function(k){flap(k);},
  onKey:function(k,c){if(c==='Space'||c==='ArrowUp'||c==='KeyW')flap(k);},
  update:function(k,dt){
    var i,p;
    for(i=0;i<clouds.length;i++){var c=clouds[i];c.x-=c.v*dt;if(c.x<-50){c.x=k.w+50;c.y=k.rand(40,440);}}
    if(!started){plane.y=260+Math.sin(k.t*4)*6;return;}
    var speed=125+85*level();dist+=speed*dt;
    plane.vy=Math.min(430,plane.vy+GRAV*dt);plane.y+=plane.vy*dt;
    plane.a+=(k.clamp(plane.vy/520,-0.5,0.8)-plane.a)*Math.min(1,dt*12);
    if(!pipes.length||pipes[pipes.length-1].x<k.w+20-SPACE)addPipe(k,k.w+20);
    for(i=0;i<pipes.length;i++){p=pipes[i];p.x-=speed*dt;
      if(!p.done&&p.x+PW<PX-10){p.done=true;k.add(1);k.sfx('good');}
      if(PX+11>p.x+3&&PX-11<p.x+PW-3&&(plane.y-8<p.top-2||plane.y+8>p.bot+2)){k.sfx('bad');k.over('You flew into a cloud.');return;}}
    if(pipes[0].x<-PW-20)pipes.shift();
    if(plane.y+9>FLOOR){plane.y=FLOOR-9;k.sfx('bad');k.over('Your plane landed too hard.');return;}
    if(plane.y-9<0){plane.y=9;k.sfx('bad');k.over('You flew too high.');return;}
  },
  draw:function(k,g){
    var i,sky=g.createLinearGradient(0,0,0,k.h);sky.addColorStop(0,'#5fb8ff');sky.addColorStop(1,'#d5f3ff');g.fillStyle=sky;g.fillRect(0,0,k.w,k.h);
    k.circle(g,300,70,30,'#fff3b0');
    g.globalAlpha=0.55;for(i=0;i<clouds.length;i++){var c=clouds[i];puff(g,k,c.x,c.y,c.s,'#ffffff');}g.globalAlpha=1;
    for(i=0;i<pipes.length;i++){var p=pipes[i];pillar(g,k,p.x,0,p.top,1,COL[p.c]);pillar(g,k,p.x,p.bot,FLOOR+10,-1,COL[p.c]);}
    g.fillStyle='#5ee37f';g.fillRect(0,FLOOR,k.w,k.h-FLOOR);
    for(i=0;i<12;i++)k.circle(g,i*40-(dist%40),FLOOR+8,14,'#7ff09a');
    g.fillStyle='#3fbf62';g.fillRect(0,FLOOR+14,k.w,k.h-FLOOR-14);
    g.save();g.translate(PX,plane.y);g.rotate(plane.a);g.lineJoin='round';g.lineWidth=2;g.strokeStyle='#2b3a78';
    function tri(a,b,col){g.fillStyle=col;g.beginPath();g.moveTo(20,0);g.lineTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.closePath();g.fill();g.stroke();}
    tri([-18,-14],[-9,0],'#ffffff');tri([-9,0],[-14,11],'#b9c4ff');tri([-20,3],[-9,0],'#ff7fd0');
    g.restore();
    if(!started){k.text(g,k.touch?'Tap to fly':'Click or Space to fly',k.w/2,350,k.touch?24:18,'#1b2560','center');}
  },
  bot:function(k){
    if(!started){flap(k);return;}
    var t=null;for(var i=0;i<pipes.length;i++)if(pipes[i].x+PW>PX-14){t=pipes[i];break;}
    var floor=t?t.bot:330;
    if(plane.vy>0&&plane.y+plane.vy*0.05>floor-22)flap(k);
  }
});
})();
