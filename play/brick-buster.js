/* Brick Buster: bounce the ball off your paddle and clear every brick. */
(function(){
var COLS=7,ROWS=6,BW=46,BH=18,GAP=4,X0=7,Y0=70,COL=['#ff5a5a','#ff9a2e','#ffd84a','#5ee37f','#35d7ff','#b06bff'];
var pad,ball,bricks,lives,wave,stuck,left;
function build(){bricks=[];left=0;for(var r=0;r<ROWS;r++)for(var c=0;c<COLS;c++){bricks.push({x:X0+c*(BW+GAP),y:Y0+r*(BH+GAP),on:true,c:COL[r]});left++;}}
function serve(k){stuck=true;ball={x:pad.x,y:pad.y-14,vx:0,vy:0,r:7};}
function launch(k){if(!stuck)return;stuck=false;var sp=250+wave*22,a=k.rand(-0.5,0.5);ball.vx=Math.sin(a)*sp;ball.vy=-Math.cos(a)*sp;k.sfx('jump');}
Kit.start({id:'brick-buster',title:'Brick Buster',tag:'Bounce the ball and clear every brick.',field:[360,560],bg:'#111742',
  how:['Move the paddle with your mouse or the arrow keys.','Click or press Space to launch the ball.','Clear all the bricks to reach the next wave. You have 3 balls.'],
  howTouch:['Drag your finger to move the paddle.','Tap to launch the ball.','Clear all the bricks to reach the next wave. You have 3 balls.'],
  init:function(k){pad={x:k.w/2,y:k.h-40,w:76,h:12};lives=3;wave=1;build();serve(k);},
  onTap:function(k){launch(k);},
  onKey:function(k,c){if(c==='Space'||c==='ArrowUp')launch(k);},
  update:function(k,dt){
    if(k.left)pad.x-=330*dt;else if(k.right)pad.x+=330*dt;else if(k.pointer.down||!k.touch)pad.x+=(k.pointer.x-pad.x)*Math.min(1,dt*22);
    pad.x=k.clamp(pad.x,pad.w/2,k.w-pad.w/2);
    if(stuck){ball.x=pad.x;ball.y=pad.y-14;return;}
    var steps=3,h=dt/steps;
    for(var s=0;s<steps;s++){ball.x+=ball.vx*h;ball.y+=ball.vy*h;
      if(ball.x<ball.r){ball.x=ball.r;ball.vx=Math.abs(ball.vx);}
      if(ball.x>k.w-ball.r){ball.x=k.w-ball.r;ball.vx=-Math.abs(ball.vx);}
      if(ball.y<ball.r+44){ball.y=ball.r+44;ball.vy=Math.abs(ball.vy);}
      if(ball.vy>0&&ball.y+ball.r>=pad.y-pad.h/2&&ball.y<pad.y+pad.h&&Math.abs(ball.x-pad.x)<pad.w/2+ball.r){
        var sp=Math.hypot(ball.vx,ball.vy),a=k.clamp((ball.x-pad.x)/(pad.w/2),-1,1)*1.05;ball.vx=Math.sin(a)*sp;ball.vy=-Math.cos(a)*sp;ball.y=pad.y-pad.h/2-ball.r;k.sfx('blip');}
      for(var i=0;i<bricks.length;i++){var b=bricks[i];if(!b.on)continue;
        if(ball.x+ball.r>b.x&&ball.x-ball.r<b.x+BW&&ball.y+ball.r>b.y&&ball.y-ball.r<b.y+BH){b.on=false;left--;k.add(10*wave);k.sfx('pop');
          var px=Math.min(ball.x+ball.r-b.x,b.x+BW-(ball.x-ball.r)),py=Math.min(ball.y+ball.r-b.y,b.y+BH-(ball.y-ball.r));if(px<py)ball.vx=-ball.vx;else ball.vy=-ball.vy;break;}}
      if(ball.y>k.h+20){lives--;k.sfx('bad');if(lives<=0){k.over('You reached wave '+wave+'.');return;}serve(k);return;}
    }
    if(left===0){wave++;k.add(100);k.sfx('win');build();serve(k);}
  },
  draw:function(k,g){
    k.text(g,'Wave '+wave,12,56,13,'#b9c4ff','left',true);for(var i=0;i<lives;i++)k.circle(g,k.w-16-i*18,56,6,'#ffd84a');
    for(i=0;i<bricks.length;i++){var b=bricks[i];if(!b.on)continue;g.fillStyle=b.c;k.rr(g,b.x,b.y,BW,BH,5);g.fill();g.fillStyle='rgba(255,255,255,.25)';g.fillRect(b.x+4,b.y+3,BW-8,3);}
    g.fillStyle='#ffffff';k.rr(g,pad.x-pad.w/2,pad.y-pad.h/2,pad.w,pad.h,6);g.fill();g.fillStyle='#35d7ff';k.rr(g,pad.x-pad.w/2+4,pad.y-pad.h/2+3,pad.w-8,pad.h-6,3);g.fill();
    k.circle(g,ball.x,ball.y,ball.r,'#ffd84a');
    if(stuck)k.text(g,k.touch?'Tap to launch':'Click or press Space',k.w/2,k.h-90,15,'#b9c4ff','center',true);
  },
  bot:function(k){k.keys={};k.pointer.down=true;k.pointer.x=ball.x+Math.sin(k.t*3)*18;if(stuck)launch(k);}
});
})();
