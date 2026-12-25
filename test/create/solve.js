/* Plays obstacle courses by itself to prove each one can be finished. Used on the starter courses:  node test/create/solve.js */
require('../../create/course.js');
const C=globalThis.Course;
const copy=s=>{const n=Object.create(C.Sim.prototype);Object.assign(n,s);n.p={...s.p};n.cr={...s.cr};n.coins={...s.coins};n.movers=s.movers.map(m=>({...m}));n.saws=s.saws.map(m=>({...m}));n.ev=[];
  n.p.m=s.p.m?n.movers[s.movers.indexOf(s.p.m)]:null;return n;};
const ACT=[2,6,0,1,5,4];
function solve(c,limit=60000){
  const start=new C.Sim(c),heap=[],seen=new Set();
  const push=n=>{heap.push(n);let i=heap.length-1;while(i&&heap[(i-1)>>1].k>heap[i].k){const j=(i-1)>>1;[heap[i],heap[j]]=[heap[j],heap[i]];i=j;}};
  const pop=()=>{const r=heap[0],e=heap.pop();if(heap.length){heap[0]=e;let i=0;for(;;){let a=2*i+1;if(a>=heap.length)break;if(a+1<heap.length&&heap[a+1].k<heap[a].k)a++;if(heap[a].k>=heap[i].k)break;[heap[i],heap[a]]=[heap[a],heap[i]];i=a;}}return r;};
  push({s:start,k:0,a:null,up:null});let n=0,far=0;
  while(heap.length&&n++<limit){const o=pop();
    for(const a of ACT){const s=copy(o.s);for(let i=0;i<8&&!s.done&&!s.dead;i++)s.step({l:a&1,r:a&2,j:a&4},1/60);
      if(s.dead)continue;const node={s,a,up:o};if(s.done){const out=[];for(let q=node;q.up;q=q.up)for(let i=0;i<8;i++)out.push(q.a);return {ok:true,keys:trim(c,out.reverse()),n};}
      const p=s.p,moving=s.movers.length||s.saws.length;const key=[p.x>>3,p.y>>3,Math.round(p.vy/90),Math.round(p.vx/90),p.held?1:0,moving?Math.floor(s.t*3)%14:0].join();if(seen.has(key))continue;seen.add(key);
      far=Math.max(far,p.x/32);node.k=-p.x+s.t*30;push(node);}}
  return {ok:false,far,n};
}
function trim(c,k){const s=new C.Sim(c);for(let i=0;i<k.length;i++){s.step({l:k[i]&1,r:k[i]&2,j:k[i]&4},1/60);if(s.done)return k.slice(0,i+1);}throw new Error('replay differs');}
module.exports={solve,C};
if(require.main===module){let bad=0;
  for(const st in C.STYLES)for(const n in C.STARTERS){const w=C.STARTW[n]||50,c={st,w,d:C.STARTERS[n](w)},v=C.valid(c),r=v?solve(c):{ok:false};if(!r.ok)bad++;console.log(r.ok?'PASS':'FAIL',st,n,'valid='+v,r.ok?(r.keys.length/60).toFixed(1)+'s':'stuck near column '+(r.far||0).toFixed(1));}
  console.log('RESULT',bad?'FAILED':'OK');process.exit(bad?1:0);}
