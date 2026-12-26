/* Vilasi Arcade: sending, reading and approving player-made courses.
   READY switches on the Submit button, the "Made by Players" games on the home page and the review page.
   Turn it on only after server/database.rules.json is published and Google sign-in is on for the review page. */
(function(){
'use strict';
var READY=true,AUTH={apiKey:'AIzaSyCrWY3Q_CZWZa2sKg4H9RWmI8PL35JJuUs',authDomain:'vilasi-arcade.firebaseapp.com',projectId:'vilasi-arcade'},DB='https://vilasi-arcade-default-rtdb.firebaseio.com',NS='',token=null,me=null;
var local=/^(localhost|127\.0\.0\.1)$/.test(location.hostname),emu=false;
if(local&&/[?&]emu=/.test(location.search)){emu=true;READY=true;DB='http://127.0.0.1:'+/[?&]emu=(\d+)/.exec(location.search)[1];NS='ns=vilasi-arcade-default-rtdb';}
function call(path,opt,q){
  var ps=[];if(NS)ps.push(NS);if(q)ps.push(q);opt=opt||{};var ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(ctl)ctl.abort();},12000);if(ctl)opt.signal=ctl.signal;
  return (opt.admin&&token?token():Promise.resolve(null)).then(function(tk){if(tk)ps.push('auth='+encodeURIComponent(tk));return fetch(DB+'/'+path+'.json'+(ps.length?'?'+ps.join('&'):''),opt);})
    .then(function(r){clearTimeout(tm);if(!r.ok)throw new Error(r.status===401||r.status===403?'denied':'server');return r.json();},function(e){clearTimeout(tm);throw e;});
}
function newId(){var s='',a=new Uint8Array(12);crypto.getRandomValues(a);for(var i=0;i<12;i++)s+='abcdefghijkmnpqrstuvwxyz23456789'[a[i]%32];return s;}
function rows(o){return Object.keys(o||{}).map(function(k){var v=o[k];v.id=k;return v;}).filter(function(v){return window.Course.valid(v);}).sort(function(a,b){return b.at-a.at;});}
/* games made in Vilasi Studio (3D): t title, by maker name, g the packed game */
function rows3(o){return Object.keys(o||{}).map(function(k){var v=o[k]||{};v.id=k;v.k3=true;return v;}).filter(function(v){return typeof v.t==='string'&&typeof v.by==='string'&&typeof v.g==='string'&&/^[jz][A-Za-z0-9_-]{10,12000}$/.test(v.g)&&typeof v.at==='number';}).sort(function(a,b){return b.at-a.at;});}
function script(u){return new Promise(function(ok,no){var s=document.createElement('script');s.src=u;s.async=false;s.onload=ok;s.onerror=no;document.head.appendChild(s);});}
var A=window.ArcadeAPI={get ready(){return READY;},keep:function(h){return emu?h+(h.indexOf('?')<0?'?':'&')+/emu=\d+/.exec(location.search)[0]:h;},
  submit:function(c,title,by){var id=newId();return call('subs/'+id,{method:'PUT',body:JSON.stringify({t:title,by:by,st:c.st,w:c.w,d:c.d,s:'new',at:{'.sv':'timestamp'}})}).then(function(){return id;});},
  submit3:function(g,title,by){var id=newId();return call('subs3/'+id,{method:'PUT',body:JSON.stringify({t:title,by:by,g:g,s:'new',at:{'.sv':'timestamp'}})}).then(function(){return id;});},
  made3:function(before){return call('made3',null,'orderBy="at"&limitToLast=24'+(before?'&endAt='+(before-1):'')).then(rows3);},
  status:function(id){return /^[a-z0-9]{12}$/.test(id)?call('status/'+id):Promise.resolve(null);},
  made:function(before){return call('made',null,'orderBy="at"&limitToLast=24'+(before?'&endAt='+(before-1):'')).then(rows);},
  one:function(id){return /^[a-z0-9]{12}$/.test(id)?call('made/'+id).then(function(v){if(!v)return null;v.id=id;return window.Course.valid(v)?v:null;}):Promise.resolve(null);},
  /* review page only */
  signIn:function(){
    if(emu){var t=localStorage.getItem('va_emu_token');if(!t)return Promise.reject(new Error('no test token'));me={uid:'tester',name:'Tester'};token=function(){return Promise.resolve(t);};return Promise.resolve(me);}
    return A.warm().then(function(){return window.firebase.auth().signInWithPopup(new window.firebase.auth.GoogleAuthProvider());}).then(function(r){return use(r.user);});},
  warm:function(){if(emu)return Promise.resolve();if(!A._w)A._w=Promise.all(['app','auth'].map(function(n){return script('https://www.gstatic.com/firebasejs/10.12.2/firebase-'+n+'-compat.js');})).then(function(){window.firebase.initializeApp(AUTH);});return A._w;},
  resume:function(){if(emu)return Promise.resolve(null);return A.warm().then(function(){return new Promise(function(ok){var off=window.firebase.auth().onAuthStateChanged(function(u){off();ok(u?use(u):null);});});});},
  signOut:function(){token=null;me=null;return emu?Promise.resolve():window.firebase.auth().signOut();},
  isAdmin:function(){return call('admins/'+me.uid,{admin:true}).then(function(v){return v===true;},function(){return false;});},
  queue:function(){return call('subs',{admin:true},'orderBy="at"&limitToLast=300').then(rows);},
  queue3:function(){return call('subs3',{admin:true},'orderBy="at"&limitToLast=300').then(rows3);},
  decide3:function(c,s,note){var up={};up['subs3/'+c.id+'/s']=s;up['status/'+c.id]={s:s};if(note)up['status/'+c.id].note=note;up['made3/'+c.id]=s==='ok'?{t:c.t,by:c.by,g:c.g,at:{'.sv':'timestamp'}}:null;return call('',{method:'PATCH',admin:true,body:JSON.stringify(up)});},
  decide:function(c,s,note){var up={};up['subs/'+c.id+'/s']=s;up['status/'+c.id]={s:s};if(note)up['status/'+c.id].note=note;up['made/'+c.id]=s==='ok'?{t:c.t,by:c.by,st:c.st,w:c.w,d:c.d,at:{'.sv':'timestamp'}}:null;return call('',{method:'PATCH',admin:true,body:JSON.stringify(up)});}
};
function use(u){me={uid:u.uid,name:u.displayName||''};token=function(){return u.getIdToken();};return me;}
})();
