/* Memory Match: flip two cards at a time and find every pair before the time bar runs out. */
(function(){
var COL=['#ff5a5a','#ffd84a','#c9d4ff','#3fbf63','#1fa8e0','#ff9a2e','#ff7fd0','#6f8bff','#b06bff','#e8467c'];
var cards,cols,rows,cw,ch,x0,y0,gap=8,round,time,total,open,wait,pause,bonus,cur,showCur,botWait,seen,pairsLeft;
function build(k){
  round++;
  cols=round===1?3:4;rows=round<3?4:5;
  var pairs=cols*rows/2,sym=[],i,j,t,deck=[];
  total=round===1?45:round===2?60:Math.max(40,75-(round-3)*6);time=total;
  for(i=0;i<10;i++)sym.push(i);
  for(i=9;i>0;i--){j=k.randInt(0,i);t=sym[i];sym[i]=sym[j];sym[j]=t;}
  for(i=0;i<pairs;i++)deck.push(sym[i],sym[i]);
  for(i=deck.length-1;i>0;i--){j=k.randInt(0,i);t=deck[i];deck[i]=deck[j];deck[j]=t;}
  cw=cols===3?96:78;ch=rows===4?108:88;
  x0=(k.w-cols*cw-(cols-1)*gap)/2;y0=64+(482-rows*ch-(rows-1)*gap)/2;
  cards=deck.map(function(s,n){return {s:s,x:x0+(n%cols)*(cw+gap),y:y0+Math.floor(n/cols)*(ch+gap),up:false,done:false,p:0};});
  open=[];wait=0;pause=0;cur=0;seen={};pairsLeft=pairs;botWait=0.4;
}
function flip(k,i){
  var c=cards[i];
  if(pause>0||wait>0||!c||c.up||c.done)return;
  c.up=true;seen[i]=c.s;open.push(i);k.sfx('blip');
  if(open.length<2)return;
  var a=cards[open[0]];
  if(a.s===c.s){
    a.done=c.done=true;open=[];pairsLeft--;k.sfx('good');
    if(!pairsLeft){bonus=cols*rows/2*10+Math.floor(time);k.add(bonus);pause=1.7;k.sfx('win');}
  }else wait=0.7;
}
function symbol(k,g,s,x,y,r){
  var i,a,d;
  g.save();g.translate(x,y);g.fillStyle=COL[s];g.strokeStyle=COL[s];g.lineJoin='round';g.lineCap='round';g.beginPath();
  if(s===0){ /* heart */
    g.moveTo(0,r*0.85);g.bezierCurveTo(-r*1.5,-r*0.1,-r*0.75,-r*1.25,0,-r*0.4);g.bezierCurveTo(r*0.75,-r*1.25,r*1.5,-r*0.1,0,r*0.85);g.fill();
  }else if(s===1){ /* star */
    for(i=0;i<10;i++){a=-Math.PI/2+i*Math.PI/5;d=i%2?r*0.45:r;g.lineTo(Math.cos(a)*d,Math.sin(a)*d);}g.closePath();g.fill();
  }else if(s===2){ /* moon */
    g.arc(0,0,r*0.95,Math.PI*0.35,Math.PI*1.65,false);g.bezierCurveTo(-r*0.35,-r*0.5,-r*0.35,r*0.5,Math.cos(Math.PI*0.35)*r*0.95,Math.sin(Math.PI*0.35)*r*0.95);g.fill();
  }else if(s===3){ /* leaf */
    g.moveTo(-r*0.7,r*0.7);g.quadraticCurveTo(-r*0.95,-r*0.75,r*0.85,-r*0.85);g.quadraticCurveTo(r*0.75,r*0.95,-r*0.7,r*0.7);g.fill();
    g.strokeStyle='#d8ffd8';g.lineWidth=2.5;g.beginPath();g.moveTo(-r*0.95,r*0.95);g.lineTo(r*0.4,-r*0.4);g.stroke();
  }else if(s===4){ /* drop */
    g.moveTo(0,-r);g.bezierCurveTo(r*0.2,-r*0.55,r*0.75,-r*0.1,r*0.72,r*0.3);g.arc(0,r*0.3,r*0.72,0,Math.PI);g.bezierCurveTo(-r*0.75,-r*0.1,-r*0.2,-r*0.55,0,-r);g.fill();
    k.circle(g,-r*0.28,r*0.3,r*0.16,'#ffffff');
  }else if(s===5){ /* sun */
    g.arc(0,0,r*0.5,0,k.TAU);g.fill();g.lineWidth=r*0.18;g.beginPath();
    for(i=0;i<8;i++){a=i*Math.PI/4;g.moveTo(Math.cos(a)*r*0.72,Math.sin(a)*r*0.72);g.lineTo(Math.cos(a)*r,Math.sin(a)*r);}g.stroke();
  }else if(s===6){ /* diamond */
    g.moveTo(0,r);g.lineTo(-r*0.95,-r*0.25);g.lineTo(-r*0.5,-r*0.75);g.lineTo(r*0.5,-r*0.75);g.lineTo(r*0.95,-r*0.25);g.closePath();g.fill();
    g.strokeStyle='#ffe0f2';g.lineWidth=2;g.beginPath();g.moveTo(-r*0.95,-r*0.25);g.lineTo(r*0.95,-r*0.25);g.moveTo(-r*0.4,-r*0.25);g.lineTo(0,r);g.lineTo(r*0.4,-r*0.25);g.stroke();
  }else if(s===7){ /* cloud */
    g.arc(-r*0.5,r*0.15,r*0.42,0,k.TAU);g.arc(0,-r*0.2,r*0.55,0,k.TAU);g.arc(r*0.55,r*0.15,r*0.42,0,k.TAU);g.rect(-r*0.5,r*0.1,r*1.05,r*0.47);g.fill();
  }else if(s===8){ /* bolt */
    g.moveTo(r*0.25,-r);g.lineTo(-r*0.6,r*0.12);g.lineTo(-r*0.05,r*0.12);g.lineTo(-r*0.25,r);g.lineTo(r*0.65,-r*0.2);g.lineTo(r*0.08,-r*0.2);g.closePath();g.fill();
  }else{ /* flower */
    for(i=0;i<5;i++){a=-Math.PI/2+i*k.TAU/5;k.circle(g,Math.cos(a)*r*0.57,Math.sin(a)*r*0.57,r*0.43,COL[s]);}
    k.circle(g,0,0,r*0.33,'#ffd84a');
  }
  g.restore();
}
Kit.start({id:'memory-match',title:'Memory Match',tag:'Find all the pairs before time runs out.',field:[360,560],bg:'#111742',
  how:['Click a card to flip it, or use the arrow keys and Space or Enter.','Flip two cards. Matching pairs stay face up.','Clear every pair before the time bar runs out.'],
  howTouch:['Tap a card to flip it.','Flip two cards. Matching pairs stay face up.','Clear every pair before the time bar runs out.'],
  init:function(k){round=0;showCur=false;bonus=0;build(k);},
  onTap:function(k,x,y){
    for(var i=0;i<cards.length;i++){var c=cards[i];if(x>=c.x-3&&x<=c.x+cw+3&&y>=c.y-3&&y<=c.y+ch+3){showCur=false;cur=i;flip(k,i);return;}}
  },
  onKey:function(k,code){
    var x=cur%cols,y=Math.floor(cur/cols);
    if(code==='ArrowLeft')x=(x+cols-1)%cols;else if(code==='ArrowRight')x=(x+1)%cols;
    else if(code==='ArrowUp')y=(y+rows-1)%rows;else if(code==='ArrowDown')y=(y+1)%rows;
    else if(code==='Space'||code==='Enter'){showCur=true;flip(k,cur);return;}
    else return;
    showCur=true;cur=y*cols+x;
  },
  update:function(k,dt){
    cards.forEach(function(c){var to=c.up?1:0;c.p=c.p<to?Math.min(to,c.p+dt/0.2):Math.max(to,c.p-dt/0.2);});
    if(pause>0){pause-=dt;if(pause<=0)build(k);return;}
    if(wait>0){wait-=dt;if(wait<=0){open.forEach(function(i){cards[i].up=false;});open=[];}}
    time-=dt;
    if(time<=0){time=0;k.sfx('bad');k.over('Time ran out in round '+round+'.');return;}
  },
  draw:function(k,g){
    var f=k.clamp(time/total,0,1),i,c;
    g.fillStyle='#252d66';k.rr(g,12,10,336,14,7);g.fill();
    if(f>0){g.fillStyle=f>0.5?'#5ee37f':f>0.22?'#ffd84a':'#ff5a5a';k.rr(g,12,10,Math.max(14,336*f),14,7);g.fill();}
    k.text(g,'Round '+round,12,42,14,'#b9c4ff','left',true);
    k.text(g,Math.ceil(time)+'s left',348,42,14,'#b9c4ff','right',true);
    for(i=0;i<cards.length;i++){
      c=cards[i];
      var s=Math.max(0.04,Math.abs(1-2*c.p)),cx=c.x+cw/2,cy=c.y+ch/2;
      g.save();g.translate(cx,cy);g.scale(s,1);
      if(c.p>0.5){
        g.fillStyle=c.done?'#5ee37f':'#ffffff';k.rr(g,-cw/2,-ch/2,cw,ch,12);g.fill();
        g.fillStyle='#232a5c';k.rr(g,-cw/2+5,-ch/2+5,cw-10,ch-10,8);g.fill();
        symbol(k,g,c.s,0,0,Math.min(cw,ch)*0.31);
      }else{
        g.fillStyle='#6f8bff';k.rr(g,-cw/2,-ch/2,cw,ch,12);g.fill();
        g.strokeStyle='#b9c4ff';g.lineWidth=2;k.rr(g,-cw/2+7,-ch/2+7,cw-14,ch-14,8);g.stroke();
        k.text(g,'?',0,2,30,'#ffffff');
      }
      g.restore();
    }
    if(showCur){c=cards[cur];g.strokeStyle='#ffd84a';g.lineWidth=4;k.rr(g,c.x-3,c.y-3,cw+6,ch+6,14);g.stroke();}
    if(pause>0&&pause<1.45){
      g.fillStyle='rgba(17,23,66,.92)';k.rr(g,40,225,280,110,16);g.fill();
      k.text(g,'Round clear!',k.w/2,262,26,'#ffd84a');
      k.text(g,'+'+bonus+' points',k.w/2,304,18,'#ffffff','center',true);
    }
  },
  bot:function(k){
    botWait-=1/60;
    if(botWait>0||wait>0||pause>0)return;
    botWait=0.35;
    var live=[],i,j,a;
    for(i=0;i<cards.length;i++)if(!cards[i].up&&!cards[i].done)live.push(i);
    if(open.length){
      a=open[0];
      for(i=0;i<live.length;i++)if(seen[live[i]]===cards[a].s){flip(k,live[i]);return;}
    }else{
      for(i=0;i<live.length;i++)for(j=i+1;j<live.length;j++)if(seen[live[i]]!==undefined&&seen[live[i]]===seen[live[j]]){flip(k,live[i]);return;}
    }
    var fresh=live.filter(function(n){return seen[n]===undefined;});
    flip(k,k.pick(fresh.length?fresh:live));
  }
});
})();
