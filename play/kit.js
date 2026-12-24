/* Vilasi Arcade mini-game kit. A game file calls Kit.start({...}) once. See play/KIT.md. */
(function(){
'use strict';
var TAU=Math.PI*2,FIX=1/60,cfg=null,cv,g,W=0,H=0,DPR=1,sc=1,ox=0,oy=0,FW=360,FH=560,mode='load',manual=false,acc=0,last=0,best=0,mute=false,endT=0,shown=-1,AC=null,isTouch=false,pd=null;
var $=function(id){return document.getElementById(id);};
var k={w:FW,h:FH,t:0,score:0,best:0,keys:{},pointer:{x:0,y:0,down:false},touch:false,TAU:TAU,
  get left(){return !!(k.keys.ArrowLeft||k.keys.KeyA);},get right(){return !!(k.keys.ArrowRight||k.keys.KeyD);},
  get up(){return !!(k.keys.ArrowUp||k.keys.KeyW);},get down(){return !!(k.keys.ArrowDown||k.keys.KeyS);},
  add:function(n){k.score+=n;},
  rand:function(a,b){return a+Math.random()*(b-a);},
  randInt:function(a,b){return Math.floor(a+Math.random()*(b-a+1));},
  pick:function(arr){return arr[Math.floor(Math.random()*arr.length)];},
  clamp:function(v,a,b){return v<a?a:v>b?b:v;},
  over:function(msg,title){end(title||'Game over',msg||'');},
  win:function(msg,title){end(title||'You win!',msg||'');},
  sfx:sfx,
  rr:function(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.lineTo(x+w-r,y);c.quadraticCurveTo(x+w,y,x+w,y+r);c.lineTo(x+w,y+h-r);c.quadraticCurveTo(x+w,y+h,x+w-r,y+h);c.lineTo(x+r,y+h);c.quadraticCurveTo(x,y+h,x,y+h-r);c.lineTo(x,y+r);c.quadraticCurveTo(x,y,x+r,y);c.closePath();},
  circle:function(c,x,y,r,col){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();},
  text:function(c,str,x,y,size,col,align,plain){c.font=(plain?'700 ':'400 ')+size+'px '+(plain?'"Chakra Petch",Verdana,sans-serif':'"Bungee",Impact,sans-serif');c.textAlign=align||'center';c.textBaseline='middle';c.fillStyle=col||'#fff';c.fillText(str,x,y);}
};
function store(){try{localStorage.setItem('vilasi_mini_'+cfg.id,JSON.stringify({best:best}));localStorage.setItem('vilasi_mini_mute',mute?'1':'0');}catch(e){}}
function sfx(n){if(mute)return;try{if(!AC){var A=window.AudioContext||window.webkitAudioContext;if(!A)return;AC=new A();}if(AC.state==='suspended')AC.resume();
  var c={blip:['sine',520,520,0.06,0.06],good:['triangle',520,880,0.09,0.14],bad:['sawtooth',260,70,0.1,0.35],pop:['square',340,180,0.05,0.08],win:['triangle',520,1040,0.11,0.4],jump:['triangle',300,620,0.08,0.14],hit:['square',180,120,0.07,0.1]}[n]||['sine',440,440,0.05,0.06];
  var now=AC.currentTime,o=AC.createOscillator(),v=AC.createGain();o.connect(v);v.connect(AC.destination);o.type=c[0];o.frequency.setValueAtTime(c[1],now);o.frequency.exponentialRampToValueAtTime(c[2],now+c[4]);v.gain.setValueAtTime(c[3],now);v.gain.exponentialRampToValueAtTime(0.001,now+c[4]);o.start(now);o.stop(now+c[4]+0.02);}catch(e){}}
function resize(){DPR=Math.min(2,window.devicePixelRatio||1);W=window.innerWidth;H=window.innerHeight;cv.width=Math.round(W*DPR);cv.height=Math.round(H*DPR);
  var top=52,pad=8;sc=Math.min((W-pad*2)/FW,(H-top-pad)/FH);ox=(W-FW*sc)/2;oy=top+(H-top-pad-FH*sc)/2;}
function toField(e){return [(e.clientX-ox)/sc,(e.clientY-oy)/sc];}
function hud(){var s=Math.floor(k.score);if(s!==shown){shown=s;$('sv').textContent=s;}}
function begin(){k.t=0;k.score=0;k.keys={};k.pointer.down=false;shown=-1;mode='run';$('title').hidden=true;$('over').hidden=true;$('sc').hidden=false;$('bl').textContent=best?'Best '+best:'';
  cfg.init(k);hud();if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();sfx('blip');}
function end(title,msg){if(mode!=='run')return;mode='over';endT=performance.now();var s=Math.floor(k.score),nb=s>best;if(nb){best=s;k.best=best;store();}
  $('ot').textContent=nb&&s>0?'New best!':title;$('om').textContent=msg;$('os').textContent=s;$('ob').textContent=best;$('osl').textContent=cfg.scoreName||'Score';
  var showIt=function(){if(mode==='over'){$('over').hidden=false;try{$('again').focus({preventScroll:true});}catch(e){}}};if(manual)showIt();else setTimeout(showIt,420);}
function canRestart(){return mode==='over'&&performance.now()-endT>650;}
function frame(ts){if(!manual){var dt=Math.min(0.05,(ts-last)/1000||0);last=ts;if(mode==='run'){acc+=dt;var n=0;while(acc>=FIX&&n<5&&mode==='run'){k.t+=FIX;cfg.update(k,FIX);acc-=FIX;n++;}if(n===5)acc=0;hud();}render();}requestAnimationFrame(frame);}
function render(){g.setTransform(1,0,0,1,0,0);g.fillStyle=cfg.frame||'#10153a';g.fillRect(0,0,cv.width,cv.height);
  g.setTransform(sc*DPR,0,0,sc*DPR,ox*DPR,oy*DPR);g.save();k.rr(g,0,0,FW,FH,10);g.clip();g.fillStyle=cfg.bg||'#111742';g.fillRect(0,0,FW,FH);cfg.draw(k,g);g.restore();
  if(FW>FH&&H>W*1.2){g.setTransform(DPR,0,0,DPR,0,0);k.text(g,'Turn your screen sideways for a bigger game',W/2,oy+FH*sc+34,14,'#b9c4ff','center',true);}}
function boot(){
  cv=$('c');g=cv.getContext('2d',{alpha:false});FW=(cfg.field&&cfg.field[0])||360;FH=(cfg.field&&cfg.field[1])||560;k.w=FW;k.h=FH;
  try{var sv=JSON.parse(localStorage.getItem('vilasi_mini_'+cfg.id)||'null');if(sv)best=+sv.best||0;mute=localStorage.getItem('vilasi_mini_mute')==='1';}catch(e){}
  k.best=best;isTouch=!!(window.matchMedia&&matchMedia('(pointer:coarse)').matches);k.touch=isTouch;
  document.title=cfg.title+' | Vilasi Arcade';$('tt').textContent=cfg.title;$('tg').textContent=cfg.tag||'';$('sl').textContent=cfg.scoreName||'Score';
  var how=(isTouch&&cfg.howTouch)||cfg.how||[];$('th').innerHTML='';how.forEach(function(t){var li=document.createElement('li');li.textContent=t;$('th').appendChild(li);});
  $('tb').textContent=best?'Your best: '+best:'';$('mute').textContent='Sound: '+(mute?'off':'on');
  resize();cfg.init(k);mode='title';$('title').hidden=false;
  window.addEventListener('resize',resize);window.addEventListener('orientationchange',function(){setTimeout(resize,200);});
  $('play').addEventListener('click',begin);$('again').addEventListener('click',begin);
  $('mute').addEventListener('click',function(){mute=!mute;store();this.textContent='Sound: '+(mute?'off':'on');if(!mute)sfx('blip');this.blur();});
  cv.addEventListener('pointerdown',function(e){e.preventDefault();if(e.pointerType==='touch'&&!k.touch){k.touch=true;}var p=toField(e);k.pointer.x=p[0];k.pointer.y=p[1];k.pointer.down=true;pd={x:e.clientX,y:e.clientY,t:performance.now()};
    if(mode==='run'&&cfg.onTap)cfg.onTap(k,p[0],p[1]);});
  window.addEventListener('pointermove',function(e){var p=toField(e);k.pointer.x=p[0];k.pointer.y=p[1];});
  window.addEventListener('pointerup',function(e){k.pointer.down=false;if(pd&&mode==='run'&&cfg.onSwipe){var dx=e.clientX-pd.x,dy=e.clientY-pd.y;if(Math.max(Math.abs(dx),Math.abs(dy))>24&&performance.now()-pd.t<700)cfg.onSwipe(k,Math.abs(dx)>Math.abs(dy)?(dx<0?'left':'right'):(dy<0?'up':'down'));}pd=null;});
  window.addEventListener('pointercancel',function(){k.pointer.down=false;pd=null;});
  $('over').addEventListener('pointerdown',function(e){if(e.target.closest('a,button'))return;if(canRestart())begin();});
  window.addEventListener('keydown',function(e){var c=e.code;if(c==='Space'||c.indexOf('Arrow')===0)e.preventDefault();
    if(mode==='title'){if(c==='Space'||c==='Enter')begin();return;}
    if(mode==='over'){if((c==='Space'||c==='Enter')&&canRestart()){e.preventDefault();begin();}return;}
    if(e.repeat)return;k.keys[c]=true;if(mode==='run'&&cfg.onKey)cfg.onKey(k,c);});
  window.addEventListener('keyup',function(e){k.keys[e.code]=false;});
  window.addEventListener('blur',function(){k.keys={};k.pointer.down=false;});
  document.addEventListener('gesturestart',function(e){e.preventDefault();});
  document.addEventListener('visibilitychange',function(){last=performance.now();acc=0;});
  requestAnimationFrame(frame);
  window.KIT={k:k,cfg:cfg,get mode(){return mode;},manual:function(v){manual=!!v;},start:begin,render:render,
    run:function(n,bot){for(var i=0;i<n&&mode==='run';i++){if(bot&&cfg.bot)cfg.bot(k);k.t+=FIX;cfg.update(k,FIX);}hud();render();return mode;},
    tap:function(x,y){k.pointer.x=x;k.pointer.y=y;if(mode==='run'&&cfg.onTap)cfg.onTap(k,x,y);},key:function(c){if(mode==='run'&&cfg.onKey)cfg.onKey(k,c);},swipe:function(d){if(mode==='run'&&cfg.onSwipe)cfg.onSwipe(k,d);}};
}
window.Kit={start:function(c){if(cfg)return;cfg=c;if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();}};
})();
