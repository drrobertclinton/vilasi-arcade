/* Vilasi Arcade: Create a Game. Pick a style, build on a grid, beat your own course, then send it in for approval. */
(function(){
'use strict';
var C=window.Course,el=C.el,store=C.store,A=window.ArcadeAPI,T=C.T,H=C.H,app=document.getElementById('app'),list=store.get('va_courses',[]).filter(C.valid),ed=null;
var W1='Happy Brave Speedy Clever Sunny Mighty Jolly Lucky Zippy Cosmic Bouncy Turbo Super Swift Merry Golden'.split(' '),W2='Otter Falcon Panda Comet Tiger Rocket Turtle Dolphin Badger Puffin Gecko Koala Wizard Pirate Robot Yeti'.split(' ');
var WORDS={'new':['new','Waiting for review'],ok:['ok','Approved!'],no:['no','Not accepted'],back:['back','Needs a change'],down:['no','Taken down']};
function rnd(n){return Math.floor(Math.random()*n);}
function nick(){return W1[rnd(W1.length)]+' '+W2[rnd(W2.length)]+' '+(1+rnd(99));}
function save(){return store.set('va_courses',list);}
function clear(){if(ed){ed.stop();ed=null;}app.innerHTML='';window.scrollTo(0,0);}
function on(e,f){e.addEventListener('click',f);return e;}
function add(p){for(var i=1;i<arguments.length;i++)if(arguments[i])p.appendChild(arguments[i]);return p;}
function head(txt,f,href){var b=el(href?'a':'button','ib',txt);if(href)b.href=href;else on(b,f);return add(el('div','topbar'),b);}
function pic(c){var v=el('canvas');v.width=480;v.height=300;C.thumb(v,c);v.setAttribute('aria-hidden','true');return v;}
function dialog(label){var back=document.activeElement,p=el('div','panel'),c=el('div','card l');p.setAttribute('role','dialog');p.setAttribute('aria-modal','true');p.setAttribute('aria-label',label);p.appendChild(c);document.body.appendChild(p);
  p.addEventListener('keydown',function(e){e.stopPropagation();if(e.key==='Escape')x.close();if(e.key==='Tab'){var f=c.querySelectorAll('button:not(:disabled),input,a');if(e.shiftKey&&document.activeElement===f[0]){e.preventDefault();f[f.length-1].focus();}else if(!e.shiftKey&&document.activeElement===f[f.length-1]){e.preventDefault();f[0].focus();}}});
  var x={card:c,close:function(){p.remove();if(back&&back.isConnected)back.focus();}};return x;}
function ask(title,text,yes,f,red){var d=dialog(title);add(d.card,el('h1','',title),el('p','tag',text),on(el('button','btn'+(red?' red':''),yes),function(){d.close();f();}),on(el('button','btn alt','Cancel'),d.close));d.card.querySelector('.btn.alt').focus();}

/* ---- my courses */
function home(){
  clear();var w=el('div','wrap');app.appendChild(w);add(w,head('← Arcade',null,'../'),el('h1','','Create a Game'),el('p','tag','Build your own obstacle course, test it, and save it.'+(A.ready?' When you can beat it, send it in. If we approve it, everyone can play it.':'')),
    on(el('button','btn fit','+ New course'),styles));
  if(!list.length)return;w.appendChild(el('h2','','My courses'));var g=el('div','grid');w.appendChild(g);
  list.slice().sort(function(a,b){return (b.up||0)-(a.up||0);}).forEach(function(c){
    var t=el('div','tile'),i=el('div','t'),ac=el('div','acts');add(i,el('strong','',c.t||'My course'),el('span','',C.STYLES[c.st].n));
    if(c.sub){var s=WORDS[c.sub.s]||WORDS['new'];i.appendChild(el('span','pill '+s[0],s[1]));if(c.sub.note)i.appendChild(el('p','note',c.sub.note));if(c.sub.s==='ok'){var l=el('a','ib y','See it');l.href=A.keep('../made/?c='+c.sub.id);ac.appendChild(l);}}
    var e=on(el('button','ib go','Edit'),function(){edit(c);}),p=on(el('button','ib','Play'),function(){C.play({course:c,title:c.t||'My course',exitLabel:'← Back'});}),d=on(el('button','ib','Delete'),function(){
      ask('Delete this course?','This removes "'+(c.t||'My course')+'" from this device. You can\'t undo it.'+(c.sub&&c.sub.s==='ok'?' The approved copy stays in the arcade.':''),'Delete',function(){list=list.filter(function(o){return o!==c;});save();home();},true);});
    [[e,'Edit '],[p,'Play '],[d,'Delete ']].forEach(function(x){x[0].setAttribute('aria-label',x[1]+(c.t||'My course'));ac.appendChild(x[0]);});add(t,pic(c),i,ac);g.appendChild(t);});
  w.appendChild(el('p','small','Your courses are saved in this browser on this device.')).style.marginTop='16px';
}
/* ask the server what happened to anything sent in */
function refresh(){if(!A.ready)return;var due=list.filter(function(c){return c.sub&&c.sub.s!=='no'&&c.sub.s!=='down';});if(!due.length)return;
  Promise.all(due.map(function(c){return A.status(c.sub.id).then(function(s){if(!s||!WORDS[s.s])return false;var ch=c.sub.s!==s.s||(c.sub.note||'')!==(s.note||'');c.sub.s=s.s;c.sub.note=String(s.note||'').slice(0,300);return ch;}).catch(function(){return false;});})).then(function(r){if(r.indexOf(true)>=0){save();if(!ed&&!document.querySelector('.panel,.cp')&&view===home)home();}});}
var view=home;
/* ---- new course */
function styles(){
  view=styles;clear();var w=el('div','wrap'),pick='easy',len=50;app.appendChild(w);add(w,head('← My courses',function(){view=home;home();}),el('h1','','New course'),el('p','tag','Choose how to start, then pick a style. Each style plays differently.'),el('h2','','Start from'));
  var ch=el('div','chips'),lc=el('div','chips'),g=el('div','grid');
  function chips(box,opts,get,set){opts.forEach(function(o){var b=on(el('button','',o[1]),function(){set(o[0]);[].forEach.call(box.children,function(q){q.setAttribute('aria-pressed',q===b);});paint();});b.setAttribute('aria-pressed',o[0]===get);box.appendChild(b);});}
  chips(ch,[['easy','Easy starter'],['tricky','Tricky starter'],['blank','Blank']],pick,function(v){pick=v;lc.hidden=v!=='blank';});chips(lc,[[50,'Short'],[80,'Medium'],[110,'Long']],len,function(v){len=v;});lc.hidden=true;add(w,ch,lc,el('h2','','Style'),g);
  function paint(){g.innerHTML='';Object.keys(C.STYLES).forEach(function(k){var wd=C.STARTW[pick]||len,c={st:k,w:wd,d:C.STARTERS[pick](wd)},b=el('button','tile'),i=el('div','t');add(i,el('strong','',C.STYLES[k].n),el('span','',C.STYLES[k].feel));add(b,pic(c),i);on(b,function(){
    if(list.length>=30){ask('Your list is full','You can keep 30 courses on this device. Delete one to make room.','See my courses',function(){view=home;home();});return;}
    c.up=Date.now();c.t='';list.push(c);save();edit(c);});g.appendChild(b);});}
  paint();
}

/* ---- the builder */
function edit(c){
  view=edit;clear();var box=el('div','ed'),top=el('div','ed-top'),mid=el('div','ed-mid'),cv=el('canvas'),msg=el('div','ed-msg'),mapRow=el('div','ed-map'),map=el('canvas'),pal=el('div','pal'),g=cv.getContext('2d',{alpha:false}),mg=map.getContext('2d');
  var tool='#',cam=0,camY=0,z=1,D=1,W=0,Hh=0,undo=[],redo=[],dirty=true,raf=0,ptr={},paintId=null,lastCell=null,pan=null,stroke=null,msgT=0,saveT=0,hover=null;
  msg.setAttribute('role','status');msg.hidden=true;cv.setAttribute('aria-label','Course grid. Pick a piece below, then click or tap squares to place it.');
  var bBack=on(el('button','ib','← Save'),function(){flush();view=home;home();}),bU=on(el('button','ib','Undo'),function(){hist(undo,redo);}),bR=on(el('button','ib','Redo'),function(){hist(redo,undo);}),bT=on(el('button','ib go','Test ▶'),test),bS=on(el('button','ib y','Submit'),submit);
  add(top,bBack,bU,bR,el('div','sp'),bT,A.ready?bS:null);var bL=on(el('button','ib','+ Longer'),longer);add(mapRow,map,bL);add(mid,cv,msg);add(box,top,mid,mapRow,pal);app.appendChild(box);
  function say(t){msg.textContent=t;msg.hidden=false;clearTimeout(msgT);msgT=setTimeout(function(){msg.hidden=true;},3800);}
  var tools=[['hand','Move'],['.','Erase']].concat(Object.keys(C.PIECES).map(function(k){return [k,C.PIECES[k].n];}));
  var HELP={hand:'Drag to look around.','.':'Tap or drag to erase.','~':'Crumbles just after you step on it.',h:'Slides side to side along the dotted line.',v:'Rides up and down along the dotted line.',j:'Launches you high.','^':'Touch it and you go back to the checkpoint.',l:'Fall in and you go back to the checkpoint.',s:'Spins in place. Don\'t touch!',z:'Rolls side to side along the dotted line.',c:'Players come back here after a fall.',S:'Tap to move the start.',F:'Tap to move the finish.'};
  tools.forEach(function(o){var b=el('button'),ic=el('canvas');ic.width=ic.height=80;var q=ic.getContext('2d');icon(q,o[0]);add(b,ic,el('span','',o[1]));b.setAttribute('aria-pressed',o[0]===tool);b.dataset.tool=o[0];on(b,function(){tool=o[0];[].forEach.call(pal.children,function(x){x.setAttribute('aria-pressed',x===b);});if(HELP[tool])say(HELP[tool]);cv.style.cursor=tool==='hand'?'grab':'crosshair';dirty=true;});pal.appendChild(b);});
  function icon(q,k){q.scale(2,2);q.lineWidth=3;q.lineCap='round';if(k==='hand'){q.strokeStyle='#fff';q.beginPath();[[20,6,20,34],[6,20,34,20],[20,6,15,11],[20,6,25,11],[20,34,15,29],[20,34,25,29],[6,20,11,15],[6,20,11,25],[34,20,29,15],[34,20,29,25]].forEach(function(l){q.moveTo(l[0],l[1]);q.lineTo(l[2],l[3]);});q.stroke();}
    else if(k==='.'){q.translate(20,20);q.rotate(-0.6);q.fillStyle='#ff8fb4';C.rr(q,-14,-8,28,16,4);q.fill();q.fillStyle='#fff';q.fillRect(-14,-8,10,16);}
    else{var wide=k==='h'||k==='v',f=wide?0.58:k==='F'?0.72:1;q.translate(wide?1.5:4,wide?16:k==='F'?13:4);q.scale(f,f);C.piece(q,k,0,k==='='||k==='~'?11:0,C.STYLES[c.st],{t:0.02,up:true,n:3});}}
  function size(){W=mid.clientWidth;Hh=mid.clientHeight;if(!W||!Hh)return;D=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(W*D);cv.height=Math.round(Hh*D);var first=z===1&&!cam;z=Math.max(Hh/(H*T),0.72);map.width=Math.round(map.clientWidth*D);map.height=Math.round(map.clientHeight*D);if(first)camY=1e9;clamp();dirty=true;}
  function clamp(){var vw=W/z,vh=Hh/z;cam=Math.max(-24,Math.min(cam,Math.max(-24,c.w*T-vw+24)));camY=Math.max(0,Math.min(camY,Math.max(0,H*T-vh)));}
  function draw(){raf=requestAnimationFrame(draw);if(!dirty||!W)return;dirty=false;var k=z*D,vw=W/z,x,y;g.setTransform(k,0,0,k,0,-camY*k);C.backdrop(g,c.st,Math.max(0,cam),vw,1,camY,camY+Hh/z);C.world(g,c,null,cam,vw,1);
    g.strokeStyle='rgba(255,255,255,.2)';g.lineWidth=1/z;g.beginPath();var a=Math.max(0,Math.floor(cam/T)),b=Math.min(c.w,Math.ceil((cam+vw)/T));for(x=a;x<=b;x++){g.moveTo(x*T-cam,0);g.lineTo(x*T-cam,H*T);}for(y=0;y<=H;y++){g.moveTo(a*T-cam,y*T);g.lineTo(b*T-cam,y*T);}g.stroke();
    if(hover&&tool!=='hand'){g.strokeStyle='#ffd84a';g.lineWidth=2.5;g.strokeRect(hover.x*T-cam,hover.y*T,T*(tool==='h'||tool==='v'?2:1),T);}
    var mk=map.width/c.w,mh=map.height/H;mg.fillStyle='#0e1440';mg.fillRect(0,0,map.width,map.height);var cl={'#':'#8f9ad8','l':C.STYLES[c.st].goo,'S':'#5ee37f','F':'#ffd84a','c':'#fff','o':'#ffd23c'};for(y=0;y<H;y++)for(x=0;x<c.w;x++){var ch=c.d[y*c.w+x];if(ch==='.')continue;mg.fillStyle=cl[ch]||'#ff9a2e';var big=ch==='S'||ch==='F'?2:1;mg.fillRect(x*mk,(y-big+1)*mh,Math.max(1,mk*big),mh*big);}
    mg.strokeStyle='#fff';mg.lineWidth=2*D;mg.strokeRect(Math.max(0,cam/T*mk)+D,D,Math.min(map.width,vw/T*mk)-2*D,map.height-2*D);bU.disabled=!undo.length;bR.disabled=!redo.length;bL.disabled=c.w>=C.MAXW;}
  function snapS(){return c.w+'|'+c.d;}
  function load(s){var i=s.indexOf('|');c.w=+s.slice(0,i);c.d=s.slice(i+1);}
  function changed(){c.up=Date.now();dirty=true;clearTimeout(saveT);saveT=setTimeout(flush,500);}
  function flush(){clearTimeout(saveT);if(!save())say('This browser won\'t save. Private browsing may be on.');}
  function hist(from,to){if(!from.length||paintId!=null)return;to.push(snapS());load(from.pop());clamp();changed();}
  function push(s){undo.push(s);if(undo.length>80)undo.shift();redo=[];}
  function longer(){if(c.w>=C.MAXW)return;push(snapS());var n=Math.min(C.MAXW,c.w+10),o='';for(var y=0;y<H;y++){var r=c.d.substr(y*c.w,c.w),last=r[c.w-1]==='#'?'#':'.';for(var i=c.w;i<n;i++)r+=last;o+=r;}c.w=n;c.d=o;cam=1e9;clamp();changed();say('Added room at the end.');}
  function cell(e){var r=cv.getBoundingClientRect();return {x:Math.floor(((e.clientX-r.left)/z+cam)/T),y:Math.floor(((e.clientY-r.top)/z+camY)/T)};}
  function put(x,y,k){if(x<0||y<0||x>=c.w||y>=H)return;var i=y*c.w+x,old=c.d[i];if(old===k)return;if(old==='S'||old==='F'){if(k!=='.'||!stroke.warned){stroke.warned=true;say('Pick '+(old==='S'?'Start':'Finish')+' and tap a square to move it.');}return;}
    var d=c.d;if(k==='S'||k==='F')d=d.replace(k,'.');c.d=d.slice(0,i)+k+d.slice(i+1);changed();}
  function line(a,b){var n=Math.max(Math.abs(a.x-b.x),Math.abs(a.y-b.y),1);for(var i=0;i<=n;i++)put(Math.round(a.x+(b.x-a.x)*i/n),Math.round(a.y+(b.y-a.y)*i/n),stroke.k);}
  function endStroke(cancel){if(!stroke)return;if(cancel)load(stroke.s),dirty=true;else if(stroke.s!==snapS()){push(stroke.s);dirty=true;}stroke=null;paintId=null;}
  cv.addEventListener('pointerdown',function(e){e.preventDefault();try{cv.setPointerCapture(e.pointerId);}catch(x){}ptr[e.pointerId]={x:e.clientX,y:e.clientY};var ids=Object.keys(ptr);
    if(ids.length===2){endStroke(true);pan=mean();return;}if(ids.length>2)return;if(tool==='hand'||e.button===1){pan=mean();return;}
    var k=e.button===2?'.':tool;paintId=e.pointerId;stroke={s:snapS(),k:k};lastCell=cell(e);put(lastCell.x,lastCell.y,k);});
  function mean(){var a=0,b=0,n=0;for(var i in ptr){a+=ptr[i].x;b+=ptr[i].y;n++;}return {x:a/n,y:b/n,n:n};}
  cv.addEventListener('pointermove',function(e){if(e.pointerType==='mouse'){var h=cell(e);if(!hover||h.x!==hover.x||h.y!==hover.y){hover=h;dirty=true;}}if(!ptr[e.pointerId])return;ptr[e.pointerId]={x:e.clientX,y:e.clientY};
    if(pan){var m=mean();if(m.n===pan.n){cam-=(m.x-pan.x)/z;camY-=(m.y-pan.y)/z;clamp();dirty=true;}pan=m;return;}
    if(e.pointerId===paintId&&stroke){var q=cell(e);if(q.x===lastCell.x&&q.y===lastCell.y)return;var P=C.PIECES[stroke.k];if(stroke.k==='.'||(P&&P.drag))line(lastCell,q);else if(P&&P.one)put(q.x,q.y,stroke.k);lastCell=q;}});
  function up(e){delete ptr[e.pointerId];if(e.pointerId===paintId)endStroke(e.type==='pointercancel');pan=Object.keys(ptr).length&&pan?mean():null;}
  cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',function(){hover=null;dirty=true;});cv.addEventListener('contextmenu',function(e){e.preventDefault();});
  cv.addEventListener('wheel',function(e){e.preventDefault();var k=e.deltaMode===1?30:1;cam+=(Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY)*k/z;clamp();dirty=true;},{passive:false});
  var md=false;function mapTo(e){var r=map.getBoundingClientRect();cam=(e.clientX-r.left)/r.width*c.w*T-W/z/2;clamp();dirty=true;}
  map.addEventListener('pointerdown',function(e){md=true;try{map.setPointerCapture(e.pointerId);}catch(x){}mapTo(e);});map.addEventListener('pointermove',function(e){if(md)mapTo(e);});['pointerup','pointercancel'].forEach(function(n){map.addEventListener(n,function(){md=false;});});
  function keys(e){if(document.querySelector('.panel,.cp'))return;var m=e.ctrlKey||e.metaKey;if(m&&e.code==='KeyZ'){e.preventDefault();if(e.shiftKey)hist(redo,undo);else hist(undo,redo);}else if(m&&e.code==='KeyY'){e.preventDefault();hist(redo,undo);}else if(e.code==='ArrowRight'||e.code==='ArrowLeft'){cam+=(e.code==='ArrowRight'?1:-1)*T*3;clamp();dirty=true;}}
  window.addEventListener('keydown',keys);window.addEventListener('resize',size);var ro=window.ResizeObserver?new ResizeObserver(size):null;if(ro)ro.observe(mid);
  function test(){flush();var now=snapS();C.play({course:c,title:'Testing',exitLabel:'← Keep building',onWin:function(){c.beat=now;flush();},winButtons:A.ready?[{label:'Submit it',main:true,fn:submit}]:[]});}
  function submit(){
    flush();
    if(c.sub&&c.sub.d===snapS()&&(c.sub.s==='new'||c.sub.s==='ok')){say(c.sub.s==='ok'?'This course is already approved.':'You already sent this one. It\'s waiting for review.');return;}
    if(c.beat!==snapS()){var q=dialog('Beat it first');add(q.card,el('h1','','Beat it first'),el('p','tag','Play your course and reach the finish. That proves other players can too. If you change it, beat it again.'),on(el('button','btn','Test it now'),function(){q.close();test();}),on(el('button','btn alt','Keep building'),q.close));q.card.querySelector('.btn').focus();return;}
    var day=new Date().toDateString(),sent=store.get('va_sent',{});if(sent.day!==day)sent={day:day,n:0};if(sent.n>=5){say('You can send 5 courses a day. Try again tomorrow.');return;}
    var d=dialog('Submit your course'),l=el('label','','Course name'),inp=el('input'),by=store.get('va_nick',null)||nick(),nm=el('span','',by),nb=el('div','nick'),ck=el('label','chk'),cb=el('input'),st=el('p','small'),go=el('button','btn','Submit for review');
    inp.type='text';inp.maxLength=24;inp.value=c.t||'';inp.autocomplete='off';inp.placeholder='Like: Jelly Jump Canyon';l.appendChild(inp);cb.type='checkbox';st.setAttribute('role','status');
    add(nb,nm,on(el('button','ib','Change'),function(){by=nick();nm.textContent=by;}));add(ck,cb,el('span','','I made this course. It doesn\'t copy another game\'s name or characters, and the name has no personal info. Vilasi Arcade can show it and share it.'));
    add(d.card,el('h1','','Submit your course'),l,el('strong','','Your maker name'),nb,ck,st,on(go,send),on(el('button','btn alt','Cancel'),d.close));inp.focus();
    cb.addEventListener('change',function(){st.textContent='';});
    function bad(t){st.className='small err';st.textContent=t;}
    function send(){var t=inp.value.replace(/[\u2018\u2019]/g,"'").replace(/\s+/g,' ').trim();if(t.length<3)return bad('Give your course a name with at least 3 letters.');if(!/^[A-Za-z0-9 '!?&-]{3,24}$/.test(t))return bad('Use only letters, numbers, spaces and \' ! ? & - in the name.');if(/\d{4,}/.test(t.replace(/[ -]/g,'')))return bad('Please leave long numbers out of the name.');if(!cb.checked)return bad('Check the box to agree first.');
      go.disabled=true;st.className='small';st.textContent='Sending...';var what=snapS();
      A.submit(c,t,by).then(function(id){c.t=t;c.sub={id:id,s:'new',d:what,by:by};store.set('va_nick',by);sent.n++;store.set('va_sent',sent);flush();d.card.innerHTML='';
        add(d.card,el('h1','','Sent!'),el('p','tag','We play every course before it goes in the arcade. Come back to Create a Game on this device to see the answer.'),on(el('button','btn','My courses'),function(){d.close();view=home;home();}),on(el('button','btn alt','Keep building'),d.close));d.card.querySelector('.btn').focus();C.sfx('win');},
        function(){go.disabled=false;bad('It didn\'t send. Check your internet and try again. Your course is saved.');});}
  }
  ed={stop:function(){cancelAnimationFrame(raf);window.removeEventListener('keydown',keys);window.removeEventListener('resize',size);if(ro)ro.disconnect();clearTimeout(saveT);},get c(){return c;},cellXY:function(x,y){var r=cv.getBoundingClientRect();return [r.left+((x+0.5)*T-cam)*z,r.top+((y+0.5)*T-camY)*z];}};window.MAKER=ed;
  size();raf=requestAnimationFrame(draw);say('Pick a piece below, then tap or drag on the grid.');
}
home();refresh();
window.addEventListener('pageshow',function(e){if(e.persisted)refresh();});
})();
