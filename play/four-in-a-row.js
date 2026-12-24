/* Four in a Row: drop discs and line up four before the computer does. */
(function(){
var COLS=7,ROWS=6,CS=48,X0=12,Y0=154,R=19,YOU=1,CPU=2,COL=['','#ffd84a','#ff7fd0'];
var bd,sel,state,fall,wait,line,wins,round,msg,who,lastX,botT;
/* board: bd[c] is a column, index 0 is the bottom */
function newBoard(){var b=[],c;for(c=0;c<COLS;c++)b.push([]);return b;}
function at(b,c,r){return c>=0&&c<COLS&&r>=0&&r<ROWS?b[c][r]||0:-1;}
/* the line of 4+ through (c,r) for player p, or null */
function fourAt(b,c,r,p){var d=[[1,0],[0,1],[1,1],[1,-1]],i,s,n,x,y,cells;
  for(i=0;i<4;i++){cells=[[c,r]];for(s=-1;s<=1;s+=2)for(n=1;n<4;n++){x=c+d[i][0]*n*s;y=r+d[i][1]*n*s;if(at(b,x,y)!==p)break;cells.push([x,y]);}
    if(cells.length>=4)return cells;}
  return null;}
function open(b){var a=[],c;for(c=0;c<COLS;c++)if(b[c].length<ROWS)a.push(c);return a;}
function winCols(b,p){return open(b).filter(function(c){return !!fourAt(b,c,b[c].length,p);});}
/* can p make a move that leaves two winning threats at once? */
function canFork(b,p){return open(b).some(function(c){b[c].push(p);var n=winCols(b,p).length;b[c].pop();return n>=2;});}
/* the computer's chooser: win, block, stay safe, then like the middle */
function choose(b,me,level){
  var them=3-me,mv=open(b),a=winCols(b,me);if(a.length)return a[0];
  a=winCols(b,them);if(a.length)return a[0];
  var safe=mv.filter(function(c){b[c].push(me);var bad=winCols(b,them).length>0;b[c].pop();return !bad;});
  if(safe.length)mv=safe;
  if(level>=2){var calm=mv.filter(function(c){b[c].push(me);var bad=!winCols(b,me).length&&canFork(b,them);b[c].pop();return !bad;});if(calm.length)mv=calm;}
  var best=mv[0],bs=-99,noise=Math.max(0.6,3-level*0.8);
  mv.forEach(function(c){var s=3-Math.abs(c-3)+Math.random()*noise;if(s>bs){bs=s;best=c;}});
  return best;}
/* deeper search, used only by the bot */
function evalB(b,me){var s=0,c,r,i,n,m,t,v,d=[[1,0],[0,1],[1,1],[1,-1]];
  for(c=0;c<COLS;c++)for(r=0;r<ROWS;r++){if(at(b,c,r)===me)s+=3-Math.abs(c-3);
    for(i=0;i<4;i++){if(at(b,c+d[i][0]*3,r+d[i][1]*3)<0)continue;m=0;t=0;for(n=0;n<4;n++){v=at(b,c+d[i][0]*n,r+d[i][1]*n);if(v===me)m++;else if(v)t++;}
      if(!t)s+=m===3?30:m===2?5:0;if(!m)s-=t===3?30:t===2?5:0;}}
  return s;}
function search(b,me,depth,al,be){var mv=[3,2,4,1,5,0,6],i,c,v,any=false;
  for(i=0;i<7;i++){c=mv[i];if(b[c].length>=ROWS)continue;any=true;
    if(fourAt(b,c,b[c].length,me))return 10000+depth;
    b[c].push(me);v=depth<=1?evalB(b,me):-search(b,3-me,depth-1,-be,-al);b[c].pop();
    if(v>al)al=v;if(al>=be)break;}
  return any?al:0;}
function deepPick(b){var best=-1,bs=-1e9;open(b).forEach(function(c){var v;if(fourAt(b,c,b[c].length,YOU))v=1e6;else{b[c].push(YOU);v=-search(b,CPU,4,-1e5,1e5);b[c].pop();}
  v+=Math.random()*3;if(v>bs){bs=v;best=c;}});return best;}

function cx(c){return X0+c*CS+CS/2;}
function cy(r){return Y0+(ROWS-1-r)*CS+CS/2;}
function newRound(){bd=newBoard();state='you';fall=null;line=null;msg='';sel=3;who=YOU;botT=0;}
function drop(k,c,p){if(bd[c].length>=ROWS)return false;who=p;fall={c:c,r:bd[c].length,p:p,y:Y0-26,v:120};state='drop';k.sfx('jump');return true;}
function playerDrop(k,c){if(state!=='you')return;sel=c;if(!drop(k,c,YOU))k.sfx('hit');}
function land(k){var f=fall;fall=null;bd[f.c][f.r]=f.p;k.sfx('blip');
  line=fourAt(bd,f.c,f.r,f.p);
  if(line){wait=1.8;if(f.p===YOU){state='won';wins++;k.add(1);msg='You got four!';k.sfx('win');}else{state='lost';msg='Computer got four';k.sfx('bad');}return;}
  if(!open(bd).length){state='tie';wait=1.6;msg='Board full. Tie!';return;}
  if(f.p===YOU){state='think';wait=0.5;}else state='you';}
function disc(k,g,x,y,p){k.circle(g,x,y,R+1,COL[p]);g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=3;g.beginPath();g.arc(x,y,R-6,0,k.TAU);g.stroke();k.circle(g,x-6,y-7,4,'rgba(255,255,255,.55)');}

Kit.start({id:'four-in-a-row',title:'Four in a Row',tag:'Line up four before the computer does.',field:[360,560],bg:'#111742',scoreName:'Wins',
  how:['Click a column to drop your yellow disc.','Or move with Left and Right, then press Space or Down.','Get four across, down or diagonal. Win as many rounds as you can!'],
  howTouch:['Tap a column to drop your yellow disc.','Get four in a row: across, down or diagonal.','Win as many rounds as you can!'],
  init:function(k){wins=0;round=1;lastX=k.pointer.x;newRound();},
  onTap:function(k,x,y){if(x>=X0-6&&x<=X0+COLS*CS+6)playerDrop(k,k.clamp(Math.floor((x-X0)/CS),0,COLS-1));},
  onKey:function(k,c){if(c==='ArrowLeft'||c==='KeyA')sel=(sel+COLS-1)%COLS;else if(c==='ArrowRight'||c==='KeyD')sel=(sel+1)%COLS;else if(c==='Space'||c==='ArrowDown'||c==='KeyS'||c==='Enter')playerDrop(k,sel);},
  update:function(k,dt){
    if(k.pointer.x!==lastX){lastX=k.pointer.x;if(state==='you')sel=k.clamp(Math.floor((lastX-X0)/CS),0,COLS-1);}
    if(state==='drop'){fall.v+=2200*dt;fall.y+=fall.v*dt;if(fall.y>=cy(fall.r)){fall.y=cy(fall.r);land(k);}return;}
    if(state==='you')return;
    wait-=dt;if(wait>0)return;
    if(state==='think'){drop(k,choose(bd,CPU,wins),CPU);}
    else if(state==='lost'){k.over('You won '+wins+(wins===1?' round.':' rounds.'));}
    else{round++;newRound();}
  },
  draw:function(k,g){
    var c,r,i,x,y,turn=(state==='you'||(state==='drop'&&who===YOU))?YOU:CPU,title=msg||(turn===YOU?'Your turn':'Computer\'s turn');
    k.text(g,'Round '+round,k.w/2,30,14,'#b9c4ff','center',true);
    k.text(g,title,k.w/2,70,msg?22:20,msg?(state==='lost'?COL[CPU]:state==='won'?COL[YOU]:'#ffffff'):COL[turn]);
    if(state==='think')for(i=0;i<3;i++)k.circle(g,k.w/2-16+i*16,100,3+1.5*Math.max(0,Math.sin(k.t*10-i)),COL[CPU]);
    if(state==='you'){x=cx(sel);y=Y0-28+Math.sin(k.t*5)*2;g.fillStyle='rgba(255,255,255,.07)';g.fillRect(x-CS/2,Y0-6,CS,ROWS*CS+6);disc(k,g,x,y,YOU);}
    for(c=0;c<COLS;c++)for(r=0;r<ROWS;r++){k.circle(g,cx(c),cy(r),R+2,'#0c1136');if(bd[c][r])disc(k,g,cx(c),cy(r),bd[c][r]);}
    if(fall)disc(k,g,cx(fall.c),fall.y,fall.p);
    /* blue board with round holes, drawn over the discs */
    k.rr(g,X0-6,Y0-6,COLS*CS+12,ROWS*CS+12,16);
    for(c=0;c<COLS;c++)for(r=0;r<ROWS;r++){g.moveTo(cx(c)+R,cy(r));g.arc(cx(c),cy(r),R,0,k.TAU);}
    g.fillStyle='#3b55d9';g.fill('evenodd');
    g.strokeStyle='#6f8bff';g.lineWidth=2;for(c=0;c<COLS;c++)for(r=0;r<ROWS;r++){g.beginPath();g.arc(cx(c),cy(r),R+1,0,k.TAU);g.stroke();}
    g.fillStyle='#2c3a94';k.rr(g,X0+8,Y0+ROWS*CS+6,22,20,5);g.fill();k.rr(g,X0+COLS*CS-30,Y0+ROWS*CS+6,22,20,5);g.fill();
    if(line){g.strokeStyle='#ffffff';g.lineWidth=4+Math.sin(k.t*12)*1.5;for(i=0;i<line.length;i++){g.beginPath();g.arc(cx(line[i][0]),cy(line[i][1]),R-1,0,k.TAU);g.stroke();}}
    disc(k,g,54,510,YOU);k.text(g,'You',80,511,15,'#ffffff','left');
    k.text(g,'vs',k.w/2,511,13,'#b9c4ff','center',true);
    disc(k,g,306,510,CPU);k.text(g,'Computer',280,511,15,'#ffffff','right');
  },
  bot:function(k){k.keys={};if(state!=='you'){botT=0;return;}botT++;if(botT===4)sel=deepPick(bd);if(botT>=18)playerDrop(k,sel);}
});
})();
