/* Slide 15: a sliding number puzzle, 3x3 then 4x4. */
(function(){
var BX=12,BY=112,BS=336,GAP=6,DUR=0.11,COL=['#ff7fd0','#ffd84a','#5ee37f','#35d7ff'];
var n,round,cells,gap,hist,moves,time,anim,solved,wait,pending,got,shuffled,botT;
function home(i){return i===n*n-1?0:i+1;}
function isSolved(){for(var i=0;i<n*n;i++)if(cells[i]!==home(i))return false;return true;}
function near(i){var r=Math.floor(i/n),c=i%n,a=[];if(r>0)a.push(i-n);if(r<n-1)a.push(i+n);if(c>0)a.push(i-1);if(c<n-1)a.push(i+1);return a;}
/* move the tile at cell i (next to the gap) into the gap */
function shift(i){var v=cells[i],g=gap;cells[g]=v;cells[i]=0;gap=i;return v;}
function deal(k){n=round===1?3:4;cells=[];for(var i=0;i<n*n;i++)cells.push(home(i));gap=n*n-1;hist=[];anim={};
  var count=round===1?50:140,prev=-1;
  while(hist.length<count||isSolved()){var opts=near(gap).filter(function(x){return x!==prev;}),pick=k.pick(opts);prev=gap;hist.push(gap);shift(pick);}
  shuffled=hist.length;moves=0;time=0;solved=false;wait=0;pending=null;}
function slideOne(k,i,undo){var from=i,to=gap;if(!undo)hist.push(to);var v=shift(i);
  anim[v]={dx:(from%n)-(to%n),dy:Math.floor(from/n)-Math.floor(to/n),t:0};moves++;}
function after(k){k.sfx('blip');if(!isSolved())return;solved=true;wait=1.6;got=Math.max(100,1000-4*moves-2*Math.floor(time));k.add(got);k.sfx('win');}
/* slide the tile at cell i, or the whole line between it and the gap */
function press(k,i){if(solved||i===gap)return;var r=Math.floor(i/n),c=i%n,gr=Math.floor(gap/n),gc=gap%n,step;
  if(r===gr)step=c>gc?1:-1;else if(c===gc)step=r>gr?n:-n;else return;
  while(gap!==i)slideOne(k,gap+step);after(k);}
function push(k,dir){if(solved)return;var r=Math.floor(gap/n),c=gap%n,i=-1;
  if(dir==='left'&&c<n-1)i=gap+1;if(dir==='right'&&c>0)i=gap-1;if(dir==='up'&&r<n-1)i=gap+n;if(dir==='down'&&r>0)i=gap-n;
  if(i>=0){slideOne(k,i);after(k);}}
function clock(t){var s=Math.floor(t),m=s%60;return Math.floor(s/60)+':'+(m<10?'0':'')+m;}
function tile(k,g,v,x,y,s,ok){var row=Math.floor((v-1)/n);g.fillStyle=COL[row];k.rr(g,x,y,s,s,s*0.18);g.fill();
  g.fillStyle='rgba(0,0,0,.18)';k.rr(g,x+4,y+s-9,s-8,5,2.5);g.fill();
  if(ok){g.strokeStyle='#ffffff';g.lineWidth=4;k.rr(g,x+3,y+3,s-6,s-6,s*0.15);g.stroke();k.circle(g,x+s-14,y+14,4,'#ffffff');}
  k.text(g,String(v),x+s/2,y+s/2,s*(n===3?0.42:0.4),'#111742');}
Kit.start({id:'slide-15',title:'Slide 15',tag:'Slide the tiles back into number order.',field:[360,560],bg:'#111742',scoreName:'Points',
  how:['Click a tile in line with the gap to slide it.','Arrow keys slide a tile into the gap.','Put the numbers in order. Fewer moves and less time score more.'],
  howTouch:['Tap a tile in line with the gap to slide it.','Or swipe to slide a tile into the gap.','Put the numbers in order. Fewer moves and less time score more.'],
  init:function(k){round=1;got=0;botT=0;deal(k);},
  /* a tap acts on release, so that a swipe is not counted twice */
  onTap:function(k,x,y){var s=BS/n,c=Math.floor((x-BX)/s),r=Math.floor((y-BY)/s);pending=c>=0&&c<n&&r>=0&&r<n?r*n+c:null;},
  onSwipe:function(k,dir){pending=null;push(k,dir);},
  onKey:function(k,code){var d={ArrowLeft:'left',KeyA:'left',ArrowRight:'right',KeyD:'right',ArrowUp:'up',KeyW:'up',ArrowDown:'down',KeyS:'down'}[code];if(d)push(k,d);},
  update:function(k,dt){
    if(pending!==null&&!k.pointer.down){var i=pending;pending=null;press(k,i);}
    for(var v in anim){anim[v].t+=dt;if(anim[v].t>=DUR)delete anim[v];}
    if(!solved){time+=dt;return;}
    wait-=dt;if(wait>0)return;
    if(round===1){round=2;deal(k);}else{k.win('You solved both puzzles!');}
  },
  draw:function(k,g){var s=BS/n,i,v,a,f;
    k.text(g,n===3?'Round 1 of 2':'Round 2 of 2',k.w/2,30,18,'#ffffff');
    k.text(g,'Moves '+moves,BX+8,74,17,'#b9c4ff','left',true);k.text(g,'Time '+clock(time),k.w-BX-8,74,17,'#b9c4ff','right',true);
    g.fillStyle='#232b63';k.rr(g,BX-6,BY-6,BS+12,BS+12,18);g.fill();
    for(i=0;i<n*n;i++){v=cells[i];if(!v)continue;a=anim[v];f=a?1-a.t/DUR:0;
      tile(k,g,v,BX+(i%n)*s+(a?a.dx*f*s:0)+GAP/2,BY+Math.floor(i/n)*s+(a?a.dy*f*s:0)+GAP/2,s-GAP,!a&&v===home(i));}
    k.text(g,'Goal',k.w/2-52,505,14,'#b9c4ff','right',true);
    var m=n===3?24:19,gx=k.w/2-36,gy=505-n*m/2;
    for(i=0;i<n*n-1;i++){var x=gx+(i%n)*m,y=gy+Math.floor(i/n)*m;g.fillStyle=COL[Math.floor(i/n)];k.rr(g,x,y,m-2,m-2,4);g.fill();k.text(g,String(i+1),x+m/2-1,y+m/2-1,m*0.48,'#111742','center',true);}
    if(solved){g.fillStyle='#111742';k.rr(g,50,235,260,100,18);g.fill();g.strokeStyle='#ffd84a';g.lineWidth=3;g.stroke();k.text(g,'Solved!',k.w/2,268,34,'#ffd84a');k.text(g,'+'+got+' points',k.w/2,308,18,'#ffffff','center',true);}
  },
  /* undoes every slide in reverse order, one every few frames */
  bot:function(k){k.keys={};k.pointer.down=false;pending=null;if(solved||!hist.length)return;if(++botT<7)return;botT=0;slideOne(k,hist.pop(),true);after(k);}
});
})();
