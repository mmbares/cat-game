/* Finds a run through the level and saves it as demo.js. Run this only when the level was meant to change:   node solve.js [folder of the level]
   The places it goes through, in order, are listed as route in rules/<level name>.js.
   It never counts on the paws catching an edge (EV.paws), so the run only makes jumps that land by themselves. */
const G=process.argv[2]?require('path').resolve(process.argv[2]):[__dirname+'/../page',__dirname+'/..'].find(d=>require('fs').existsSync(d+'/level.js'));
const E=require(G+'/engine.js'),L=require(G+'/level.js'),fs=require('fs');const N=4;
const ACT=[];for(const x of[1,-1,0])for(const j of[0,1])ACT.push({x,y:0,jump:!!j});for(const x of[0,1,-1])ACT.push({x,y:-1,jump:false});
const key=s=>[s.x>>2,s.y>>2,Math.round(s.vx/60),Math.round(s.vy/60),s.on>=0?1:s.climb>=0?2:0,s.hold>5?2:s.hold?1:0,s.was?1:0,s.free>4?1:0,s.flat?1:0,s.wlate>0?s.wside:0,s.lock+3>>2,s.fall.some(f=>f>16)?1:0,...(s.moved||[]).map(m=>m?1:0)].join();
function solve(start,goal,max=7e5){const seen=new Set([key(start)]);let layer=[{s:start,id:-1}];const par=[],act=[];for(let d=0;d<170&&layer.length;d++){const next=[];for(const {s,id} of layer)for(let a=0;a<ACT.length;a++){const n=E.copy(s);let fin=false,saved=false;for(let f=0;f<N;f++){E.step(L,n,ACT[a]);if(n.ev&E.EV.paws){saved=true;break;}if(goal(n)){fin=true;break;}if(n.won)break;}if(saved)continue;if(!fin){if(n.won||n.y>s.y+260)continue;const h=key(n);if(seen.has(h))continue;seen.add(h);}par.push(id);act.push(a);const me=par.length-1;if(fin){const q=[];for(let i=me;i!==-1;i=par[i])q.push(act[i]);return q.reverse();}next.push({s:n,id:me});if(par.length>max)return null;}layer=next;}return null;}
const on=(y,x0,x1)=>s=>s.on>=0&&Math.abs(s.y-y)<2&&s.x>=x0&&s.x<=x1, got=i=>s=>s.off[i]&&s.on>=0;
if(require.main===module){const legs=require('./rules/'+L.name.toLowerCase().replace(/[^a-z0-9]+/g,'-')+'.js').route({on,got,L});let sp=L.spots[0],s=E.spawn(L,sp.x,sp.y,sp.face);for(let i=0;i<10;i++)E.step(L,s,{x:0,y:0,jump:false});let out=[],J=0,bad=0;const push=(k,n)=>{const c=(k.x+1)*3+k.y+1+(k.jump?9:0);const l=out[out.length-1];l&&l[0]===c?l[1]+=n:out.push([c,n]);};
push({x:0,y:0},10);
for(const [name,g,rest] of legs){const q=solve(s,g);if(!q){console.log('NO ROUTE to',name,'from',s.x,s.y);bad=1;break;}let w=s.was;for(const a of q){for(let f=0;f<N;f++){E.step(L,s,ACT[a]);push(ACT[a],1);if(g(s))break;}if(ACT[a].jump&&!w)J++;w=ACT[a].jump;}
 for(let i=0;i<rest;i++){E.step(L,s,{x:0,y:0,jump:false});push({x:0,y:0},1);}console.log(name.padEnd(26),'ok',q.length*N,'frames at',s.x,s.y);}
fs.writeFileSync(G+'/demo.js','/* The demo run, one letter per held key combination and how many frames. */\nconst DEMO = '+JSON.stringify(out.map(([c,n])=>String.fromCharCode(48+c)+n).join(' '))+';\nif (typeof module !== "undefined") module.exports = DEMO;\n');
console.log(bad?'INCOMPLETE':'DONE',{jumps:J,seconds:(s.t/60).toFixed(1),knocked:s.off.filter(Boolean).length,won:s.won});}
module.exports={solve,on,got,ACT,N};
