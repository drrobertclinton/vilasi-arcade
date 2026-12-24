/* Star Blaster: an auto-firing rocket against space rocks and space jellies. */
(function(){
var ship,bolts,rocks,jellies,caps,bits,stars,shields,inv,dbl,fire,rockT,waveT,capT,wave,target,lastPX;
function addRock(k,x,y,r,vx,vy){var p=[];for(var i=0;i<9;i++)p.push(k.rand(0.75,1.12));
  rocks.push({x:x,y:y,r:r,vx:vx,vy:vy,a:k.rand(0,k.TAU),s:k.rand(-1.8,1.8),p:p,c:k.pick(['#ff9a2e','#b06bff','#6f8bff'])});}
function speed(k){return 1+k.t/110;}
function spawnWave(k){wave++;var n=Math.min(8,2+wave),amp=k.rand(35,80),cx=k.rand(amp+22,k.w-amp-22),col=k.pick(['#5ee37f','#35d7ff','#ff7fd0']),ph=k.rand(0,k.TAU);
  for(var i=0;i<n;i++)jellies.push({cx:cx,x:cx,y:-24-i*34,r:15,amp:amp,ph:ph+i*0.65,t:0,vy:38*Math.min(2.6,speed(k)),c:col});}
function burst(k,x,y,c,n){for(var i=0;i<n;i++){var a=k.rand(0,k.TAU),v=k.rand(40,170);bits.push({x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:k.rand(0.25,0.55),c:c});}}
function touches(a,x,y,r){var dx=a.x-x,dy=a.y-y;return dx*dx+dy*dy<(a.r+r)*(a.r+r);}
function hurt(k){if(inv>0)return false;shields--;inv=1.6;k.sfx('bad');burst(k,ship.x,ship.y,'#ff5a5a',18);
  if(shields<=0){k.over('You reached wave '+Math.max(1,wave)+'.');return true;}return false;}
function drawShip(g,k,x,y){
  var f=8+Math.sin(k.t*40)*3;g.fillStyle='#ff9a2e';g.beginPath();g.moveTo(x-6,y+13);g.lineTo(x,y+16+f);g.lineTo(x+6,y+13);g.fill();
  g.fillStyle='#ff5a5a';g.beginPath();g.moveTo(x-9,y);g.lineTo(x-19,y+17);g.lineTo(x-8,y+13);g.fill();g.beginPath();g.moveTo(x+9,y);g.lineTo(x+19,y+17);g.lineTo(x+8,y+13);g.fill();
  g.fillStyle='#ffffff';g.beginPath();g.moveTo(x,y-22);g.quadraticCurveTo(x+14,y-6,x+9,y+14);g.lineTo(x-9,y+14);g.quadraticCurveTo(x-14,y-6,x,y-22);g.fill();
  k.circle(g,x,y-4,5.5,'#35d7ff');k.circle(g,x-1.5,y-5.5,1.8,'#ffffff');}
function drawJelly(g,k,j){var x=j.x,y=j.y,r=j.r,i,s,tx;
  g.strokeStyle=j.c;g.lineWidth=2.5;g.lineCap='round';
  for(i=0;i<4;i++){tx=x-r*0.66+i*r*0.44;s=Math.sin(j.t*7+i*1.3)*4;g.beginPath();g.moveTo(tx,y+1);g.quadraticCurveTo(tx+s,y+8,tx,y+12);g.quadraticCurveTo(tx-s,y+16,tx+s*0.5,y+20);g.stroke();}
  g.fillStyle=j.c;g.beginPath();g.arc(x,y,r,Math.PI,0);g.quadraticCurveTo(x,y+7,x-r,y);g.fill();
  k.circle(g,x-5,y-5,3.4,'#ffffff');k.circle(g,x+5,y-5,3.4,'#ffffff');k.circle(g,x-5,y-4.4,1.7,'#111742');k.circle(g,x+5,y-4.4,1.7,'#111742');}
Kit.start({id:'star-blaster',title:'Star Blaster',tag:'Zap space rocks and wobbly space jellies.',field:[360,560],bg:'#0b0f2e',
  how:['Move your rocket with the mouse or the arrow keys. It fires by itself.','Do not let rocks or jellies hit you, or jellies slip past.','Catch capsules for double shot or an extra shield.'],
  howTouch:['Drag your finger to move your rocket. It fires by itself.','Do not let rocks or jellies hit you, or jellies slip past.','Catch capsules for double shot or an extra shield.'],
  init:function(k){ship={x:k.w/2,y:k.h-55,r:13};target=ship.x;lastPX=k.pointer.x;bolts=[];rocks=[];jellies=[];caps=[];bits=[];shields=3;inv=0;dbl=0;fire=0;rockT=1;waveT=3;capT=9;wave=0;
    stars=[];for(var i=0;i<70;i++)stars.push({x:k.rand(0,k.w),y:k.rand(0,k.h),n:i<45?0:1});
    addRock(k,90,90,26,18,55);addRock(k,260,30,26,-22,60);},
  update:function(k,dt){var i,j,o,b,sp=speed(k);
    for(i=0;i<stars.length;i++){o=stars[i];o.y+=(o.n?70:25)*dt;if(o.y>k.h){o.y=0;o.x=k.rand(0,k.w);}}
    if(k.left||k.right){ship.x+=(k.right?320:-320)*dt;target=ship.x;lastPX=k.pointer.x;}
    else{if(k.pointer.down||k.pointer.x!==lastPX){target=k.pointer.x;lastPX=k.pointer.x;}ship.x+=(target-ship.x)*Math.min(1,dt*18);}
    ship.x=k.clamp(ship.x,20,k.w-20);
    if(inv>0)inv-=dt;if(dbl>0)dbl-=dt;
    fire-=dt;if(fire<=0){fire=0.27;if(dbl>0){bolts.push({x:ship.x-10,y:ship.y-16});bolts.push({x:ship.x+10,y:ship.y-16});}else bolts.push({x:ship.x,y:ship.y-24});}
    rockT-=dt;if(rockT<=0){rockT=Math.max(0.32,1.5-k.t*0.009)*k.rand(0.8,1.2);var big=Math.random()<0.65;
      addRock(k,k.rand(28,k.w-28),-30,big?26:14,k.rand(-35,35),k.rand(55,90)*sp);}
    waveT-=dt;if(waveT<=0){waveT=Math.max(3.5,9-k.t/18);spawnWave(k);}
    capT-=dt;if(capT<=0){capT=k.rand(10,15);caps.push({x:k.rand(30,k.w-30),y:-16,r:13,kind:shields<3&&Math.random()<0.6?'shield':k.pick(['double','double','shield'])});}
    for(i=bolts.length-1;i>=0;i--){b=bolts[i];b.y-=520*dt;var used=b.y<-10;
      for(j=rocks.length-1;j>=0&&!used;j--){o=rocks[j];if(o.y>-o.r&&touches(o,b.x,b.y,4)){used=true;rocks.splice(j,1);k.sfx('pop');burst(k,o.x,o.y,o.c,10);
        if(o.r>20){k.add(10);addRock(k,o.x-8,o.y,14,-k.rand(35,70),o.vy*1.05);addRock(k,o.x+8,o.y,14,k.rand(35,70),o.vy*1.05);}else k.add(5);}}
      for(j=jellies.length-1;j>=0&&!used;j--){o=jellies[j];if(o.y>-o.r&&touches(o,b.x,b.y,4)){used=true;jellies.splice(j,1);k.add(20);k.sfx('blip');burst(k,o.x,o.y,o.c,12);}}
      if(used)bolts.splice(i,1);}
    for(i=rocks.length-1;i>=0;i--){o=rocks[i];o.x+=o.vx*dt;o.y+=o.vy*dt;o.a+=o.s*dt;
      if(o.x<o.r)o.vx=Math.abs(o.vx);if(o.x>k.w-o.r)o.vx=-Math.abs(o.vx);
      if(touches(o,ship.x,ship.y,ship.r)){rocks.splice(i,1);burst(k,o.x,o.y,o.c,8);if(hurt(k))return;}else if(o.y>k.h+30)rocks.splice(i,1);}
    for(i=jellies.length-1;i>=0;i--){o=jellies[i];o.t+=dt;o.y+=o.vy*dt;o.x=o.cx+Math.sin(o.t*2.4+o.ph)*o.amp;
      if(touches(o,ship.x,ship.y,ship.r)||o.y>k.h-14){jellies.splice(i,1);burst(k,o.x,o.y,o.c,10);if(hurt(k))return;}}
    for(i=caps.length-1;i>=0;i--){o=caps[i];o.y+=95*dt;
      if(touches(o,ship.x,ship.y,ship.r+4)){caps.splice(i,1);k.sfx('good');if(o.kind==='double')dbl=8;else shields=Math.min(5,shields+1);}else if(o.y>k.h+20)caps.splice(i,1);}
    for(i=bits.length-1;i>=0;i--){o=bits[i];o.x+=o.vx*dt;o.y+=o.vy*dt;o.life-=dt;if(o.life<=0)bits.splice(i,1);}
  },
  draw:function(k,g){var i,j,o;
    for(i=0;i<stars.length;i++){o=stars[i];g.fillStyle=o.n?'#b9c4ff':'#4a5599';g.fillRect(o.x,o.y,o.n?2.5:1.5,o.n?2.5:1.5);}
    for(i=0;i<bolts.length;i++){o=bolts[i];g.fillStyle='#ffd84a';k.rr(g,o.x-2.5,o.y-8,5,14,2.5);g.fill();}
    for(i=0;i<rocks.length;i++){o=rocks[i];g.fillStyle=o.c;g.beginPath();for(j=0;j<9;j++){var a=o.a+j*k.TAU/9,r=o.r*o.p[j];g.lineTo(o.x+Math.cos(a)*r,o.y+Math.sin(a)*r);}g.closePath();g.fill();
      k.circle(g,o.x+Math.cos(o.a)*o.r*0.4,o.y+Math.sin(o.a)*o.r*0.4,o.r*0.22,'rgba(0,0,0,.25)');k.circle(g,o.x+Math.cos(o.a+2.6)*o.r*0.5,o.y+Math.sin(o.a+2.6)*o.r*0.5,o.r*0.14,'rgba(0,0,0,.25)');}
    for(i=0;i<jellies.length;i++)drawJelly(g,k,jellies[i]);
    for(i=0;i<caps.length;i++){o=caps[i];var d=o.kind==='double';g.fillStyle='#ffffff';k.rr(g,o.x-11,o.y-15,22,30,11);g.fill();g.fillStyle=d?'#ffd84a':'#35d7ff';k.rr(g,o.x-8,o.y-12,16,24,8);g.fill();
      k.text(g,d?'x2':'+1',o.x,o.y+1,11,'#111742');}
    for(i=0;i<bits.length;i++){o=bits[i];g.globalAlpha=Math.min(1,o.life*3);k.circle(g,o.x,o.y,2.5,o.c);}g.globalAlpha=1;
    if(shields>0&&(inv<=0||Math.floor(inv*10)%2===0))drawShip(g,k,ship.x,ship.y);
    k.text(g,'Shields',12,20,12,'#b9c4ff','left',true);
    for(i=0;i<shields;i++){var x=76+i*20;g.fillStyle='#35d7ff';g.beginPath();g.moveTo(x-7,13);g.lineTo(x+7,13);g.quadraticCurveTo(x+7,24,x,28);g.quadraticCurveTo(x-7,24,x-7,13);g.fill();}
    k.text(g,'Wave '+Math.max(1,wave),k.w-12,20,13,'#b9c4ff','right',true);
    if(dbl>0)k.text(g,'Double shot '+Math.ceil(dbl),k.w/2,44,13,'#ffd84a','center',true);
  },
  bot:function(k){var list=rocks.concat(jellies),i,o,best=null,bs=-1e9,x=ship.x,danger=null;
    for(i=0;i<list.length;i++){o=list[i];if(o.y<0||o.y>ship.y-20&&Math.abs(o.x-ship.x)>60)continue;var s=o.y-Math.abs(o.x-ship.x)*0.5+(o.amp?40:0);if(s>bs){bs=s;best=o;}
      if(o.y>ship.y-75&&o.y<ship.y+25&&Math.abs(o.x-ship.x)<o.r+ship.r+12)danger=o;}
    if(best){var lead=(ship.y-best.y)/560;x=best.amp?best.cx+Math.sin((best.t+lead)*2.4+best.ph)*best.amp:best.x+best.vx*lead;}
    if(caps.length&&caps[0].y>330)x=caps[0].x;
    if(danger)x=danger.x<ship.x&&danger.x<k.w-80||danger.x<80?danger.x+70:danger.x-70;
    k.keys={};k.pointer.down=true;k.pointer.x=x;k.pointer.y=ship.y;}
});
})();
