/* Vilasi Arcade: the private review page. The server refuses every request unless the signed-in account is on its reviewer list. */
(function(){
'use strict';
var C=window.Course,A=window.ArcadeAPI,el=C.el,app=document.getElementById('app'),w=el('div','wrap'),tab='new',rows=[],TABS=[['new','Waiting'],['ok','Approved'],['back','Sent back'],['no','Rejected'],['down','Taken down']],st;
app.innerHTML='';app.appendChild(w);
function on(e,f){e.addEventListener('click',f);return e;}
function base(){w.innerHTML='';var t=el('div','topbar'),b=el('a','ib','← Arcade');b.href='../';t.appendChild(b);w.appendChild(t);w.appendChild(el('h1','','Review games'));st=el('p','tag');st.setAttribute('role','status');w.appendChild(st);return t;}
function door(msg){base();st.textContent=msg||'Sign in with a reviewer account to see what players sent in.';w.appendChild(on(el('button','btn fit','Sign in with Google'),function(){A.signIn().then(enter,function(){door('Sign-in didn\'t finish. Try again.');});}));}
function enter(me){if(!me)return door();base();st.textContent='Checking your account...';A.isAdmin().then(function(ok){if(ok)return load();base();st.textContent='This account isn\'t on the reviewer list.';w.appendChild(el('p','small','Reviewer ID to add: '));w.appendChild(el('p','code',me.uid));w.appendChild(on(el('button','btn alt fit','Use another account'),function(){A.signOut().then(function(){door();});}));});}
function load(){Promise.all([A.queue(),A.queue3()]).then(function(r){rows=r[0].concat(r[1]).sort(function(a,b){return b.at-a.at;});paint();},function(){base();st.textContent='The list didn\'t load. Check your internet and try again.';w.appendChild(on(el('button','btn alt fit','Try again'),load));});}
function paint(msg){
  var t=base();t.appendChild(on(el('button','ib','Refresh'),load));t.appendChild(on(el('button','ib','Sign out'),function(){A.signOut().then(function(){door();});}));
  var ch=el('div','chips');TABS.forEach(function(x){var n=rows.filter(function(c){return c.s===x[0];}).length,b=on(el('button','',x[1]+' '+n),function(){tab=x[0];paint();});b.setAttribute('aria-pressed',tab===x[0]);ch.appendChild(b);});w.appendChild(ch);
  var l=rows.filter(function(c){return c.s===tab;}),g=el('div','grid');if(tab==='new')l.reverse();st.textContent=msg||(l.length?(tab==='new'?'Oldest first. Play each one before you decide.':''):'Nothing here right now.');w.appendChild(g);
  l.forEach(function(c){var d=el('div','tile'),v=el('canvas'),i=el('div','t'),a=el('div','acts');v.width=480;v.height=300;if(c.k3)window.StudioPack.thumb(v,c.g).catch(function(){});else C.thumb(v,c);v.setAttribute('aria-hidden','true');i.appendChild(el('strong','',c.t));i.appendChild(el('span','','by '+c.by));i.appendChild(el('span','',(c.k3?'3D game from Vilasi Studio':C.STYLES[c.st].n)+' · '+new Date(c.at).toLocaleString([], {month:'short',day:'numeric',hour:'numeric',minute:'2-digit'})));
    a.appendChild(on(el('button','ib y','Play'),function(){if(c.k3)window.open(A.keep('../studio/?play')+'#'+c.g,'_blank','noopener');else C.play({course:c,title:c.t,exitLabel:'← Review'});}));
    if(c.s!=='ok')a.appendChild(on(el('button','ib go','Approve'),function(){act(c,'ok','');}));
    if(c.s==='new'){a.appendChild(on(el('button','ib','Send back'),function(){ask(c,'back');}));a.appendChild(on(el('button','ib','Reject'),function(){ask(c,'no');}));}
    if(c.s==='ok')a.appendChild(on(el('button','ib','Take down'),function(){ask(c,'down');}));
    [].forEach.call(a.children,function(b){b.setAttribute('aria-label',b.textContent+' '+c.t);});d.appendChild(v);d.appendChild(i);d.appendChild(a);g.appendChild(d);});
}
function act(c,s,note){st.textContent='Saving...';w.querySelectorAll('.acts button').forEach(function(b){b.disabled=true;});return (c.k3?A.decide3(c,s,note):A.decide(c,s,note)).then(function(){c.s=s;paint({ok:'Approved. "'+c.t+'" is in the arcade now.',back:'Sent back with your note.',no:'Rejected.',down:'Taken down.'}[s]);},function(){paint('That didn\'t save. Try again.');});}
function ask(c,s){var p=el('div','panel'),k=el('div','card l'),T={back:['Send it back','What should the player change?','Send back'],no:['Reject it','Reason (optional)','Reject'],down:['Take it down','Reason (optional)','Take down']}[s],l=el('label','',T[1]),x=el('textarea'),e=el('p','small err');x.maxLength=300;x.rows=3;l.appendChild(x);p.setAttribute('role','dialog');p.setAttribute('aria-modal','true');p.setAttribute('aria-label',T[0]);
  function shut(){p.remove();}[el('h1','',T[0]),el('p','small','The player will see this note.'),l,e,on(el('button','btn'+(s==='back'?'':' red'),T[2]),function(){var n=x.value.trim();if(s==='back'&&n.length<3){e.textContent='Write a short note so the player knows what to fix.';return;}shut();act(c,s,n);}),on(el('button','btn alt','Cancel'),shut)].forEach(function(q){k.appendChild(q);});p.addEventListener('keydown',function(v){if(v.key==='Escape')shut();});p.appendChild(k);document.body.appendChild(p);x.focus();}
if(!A.ready){base();st.textContent='Submissions aren\'t switched on yet.';return;}
door();A.resume().then(function(m){if(m)enter(m);}).catch(function(){});
})();
