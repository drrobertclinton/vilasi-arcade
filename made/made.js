/* Vilasi Arcade: approved courses made by players. */
(function(){
'use strict';
var C=window.Course,A=window.ArcadeAPI,el=C.el,app=document.getElementById('app'),w=el('div','wrap'),g=el('div','grid'),st=el('p','tag','Loading courses...'),more=el('button','btn alt fit','Show more'),last=0;
app.innerHTML='';app.appendChild(w);var top=el('div','topbar'),b=el('a','ib','← Arcade'),mk=el('a','ib y','Create a Game');b.href='../';mk.href=A.keep('../create/');top.appendChild(b);top.appendChild(mk);
var foot=el('p','small','See something that shouldn\'t be here? '),idea=el('a','','Tell us in the Ideas box.');idea.href='../#ideas-box';idea.style.color='#ffd84a';foot.appendChild(idea);foot.style.marginTop='24px';st.setAttribute('role','status');more.hidden=true;more.style.marginTop='18px';
[top,el('h1','','Made by Players'),st,g,more,foot].forEach(function(e){w.appendChild(e);});
function open(c){C.play({course:c,title:c.t+' by '+c.by,exitLabel:'← Courses',onExit:function(){history.replaceState(null,'',A.keep('./'));}});history.replaceState(null,'',A.keep('./?c='+c.id));}
function tile(c){var t=el('button','tile'),v=el('canvas'),i=el('div','t');v.width=480;v.height=300;C.thumb(v,c);v.setAttribute('aria-hidden','true');i.appendChild(el('strong','',c.t));i.appendChild(el('span','','by '+c.by));i.appendChild(el('span','',C.STYLES[c.st].n+', '+C.STYLES[c.st].feel.toLowerCase()));t.appendChild(v);t.appendChild(i);t.addEventListener('click',function(){open(c);});g.appendChild(t);}
function load(){more.disabled=true;A.made(last).then(function(r){more.disabled=false;r.forEach(tile);if(r.length)last=r[r.length-1].at;more.hidden=r.length<24;st.textContent=g.children.length?'Obstacle courses built by other players. Pick one and play.':'No courses here yet. Yours could be the first!';},function(){more.disabled=false;more.hidden=false;more.textContent='Try again';st.textContent='The courses didn\'t load. Check your internet and try again.';});}
more.addEventListener('click',function(){more.textContent='Show more';load();});
if(!A.ready){st.textContent='Player-made courses are coming soon.';foot.hidden=true;return;}
load();var m=/[?&]c=([a-z0-9]{12})/.exec(location.search);if(m)A.one(m[1]).then(function(c){if(c)open(c);else st.textContent='That course isn\'t in the arcade anymore.';},function(){});
})();
