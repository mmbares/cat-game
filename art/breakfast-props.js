// Level 1 knock-offs. Draw directly into the existing small sprite cells.
// Run from the repo root with node art/breakfast-props.js.
const fs=require('fs'),{execFileSync}=require('child_process');
const spr=JSON.parse(fs.readFileSync('level1/sprites.js','utf8').match(/const SPR = (.*);/)[1]);
const file='level1/sheet.png';
const convert=(args,input)=>execFileSync('convert',args.split(' '),{input});
const png=fs.readFileSync(file), W=png.readUInt32BE(16), H=png.readUInt32BE(20);
const data=convert(file+' -depth 8 rgba:-');
const ink='251d30',ivory='fff3cf',white='fffef2',brass='fac769',gold='b37435',sage='588549';
const ceramic=['967044','f9c977','fff7cf','e6b56a','b87331','714325'];
const blue=['2c4769','477caa','8bcbdc','376795','244477','182b50'];
const cream=['bd8863','ffe4ac','fffbed','f9e7c8','cbc5c1','897889'];
const jade=['216773','45ab9e','9be6c3','4bc6ae','248a88','1d475f'];
const copper=['7a3331','ef8543','ffb45e','d86235','ab392d','662337'];
const red=['702438','d94440'];
function sprite(name,draw){
 const [sx,sy,w,h]=spr[name],a=Array.from({length:h},()=>Array(w).fill(null));
 function p(x,y,c){if(x>=0&&y>=0&&x<w&&y<h)a[y][x]=c}
 function row(x,r,y,c){for(let i=x;i<=r;i++)p(i,y,c)}
 function line(x,y,r,b,c){
   let n=Math.max(Math.abs(r-x),Math.abs(b-y),1);
   for(let k=0;k<=n;k++)p(Math.round(x+(r-x)*k/n),Math.round(y+(b-y)*k/n),c);
 }
 function disc(x,y,rx,ry,c){
   for(let j=-ry;j<=ry;j++){let d=Math.round(rx*Math.sqrt(1-(j/(ry+.2))**2));row(x-d,x+d,y+j,c)}
 }
 function glaze(x,r,y,pal){
   for(let i=x;i<=r;i++){const t=(i-x)/(r-x||1);p(i,y,pal[t<.07?0:t<.19?1:t<.32?2:t<.66?3:t<.86?4:5])}
 }
 function vessel(x,y,widths,pal){
   widths.forEach((r,i)=>glaze(x-r,x+r,y+i,pal));
 }
 function rose(x,y){
   disc(x,y,3,3,'72233c');disc(x,y-1,3,2,'cc354e');
   row(x-2,x+1,y-3,'ff9583');p(x-2,y-2,'ffe4ab');p(x+2,y-1,'ff9271');
   line(x-2,y,x,y+1,'fa6659');p(x,y-1,'a3223e');p(x+1,y,brass);p(x-1,y-1,'ffd289');
 }
 function sprig(x,y){
   line(x-4,y+2,x+4,y-1,'385447');line(x-3,y+1,x-4,y-1,sage);
   line(x+2,y,x+4,y-3,sage);p(x+4,y+1,'2a6f68');p(x-2,y+2,'659049');
   disc(x,y-1,2,2,'982844');row(x-1,x+1,y-2,'ed5760');p(x,y,brass);p(x-1,y-1,'ffadb0');
 }
 function leaf(x,y,dir){
   line(x,y,x+dir*4,y-3,'143c39');line(x+dir,y,x+dir*4,y-2,'244f43');
   line(x,y-1,x+dir*3,y-3,'83a843');p(x+dir*2,y-2,'c9d65c');
 }
 function leaves(x,y){
   for(const d of [-1,1]){
     line(x,y,x+6*d,y-7,'30613e');leaf(x+d,y-2,d);leaf(x+4*d,y-4,d);leaf(x+3*d,y-5,-d);
   }
 }
 function spoon(x,y){
   line(x,y,x+8,y-8,ink);line(x,y+1,x+8,y-7,'788695');line(x,y,x+7,y-7,white);
   p(x+8,y-8,brass);
 }
 draw({p,row,line,disc,glaze,vessel,rose,sprig,leaves,leaf,spoon});
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   const pos=4*((sy+y)*W+sx+x);
   const c=a[y][x]||([a[y-1]?.[x],a[y+1]?.[x],a[y][x-1],a[y][x+1]].some(Boolean)?ink:null);
   data.writeUInt32BE(c?parseInt(c+'ff',16):0,pos);
 }
}
sprite('mug',({p,row,disc,glaze,vessel,sprig})=>{
 disc(18,8,4,5,ceramic[1]);disc(18,8,3,4,ivory);disc(18,8,2,3,null);
 vessel(8,2,[7,7,7,7,7,7,7,7,7,7,7,7,6,6,5],cream);
 disc(8,2,7,1,brass);row(3,13,2,'633827');row(4,9,2,'bc7439');
 glaze(1,15,4,blue);sprig(8,9);glaze(2,14,14,blue);glaze(4,12,17,ceramic);
 row(3,4,5,white);p(3,6,white);
});
sprite('vase',({p,row,line,vessel,glaze,leaves,rose,disc})=>{
 line(10,21,10,5,'235043');leaves(10,18);rose(4,9);rose(10,4);rose(15,11);disc(15,10,2,2,'ff9968');p(15,10,ivory);
 vessel(10,19,[5,4,4,3,3,3,4,5,6,7,8,8,8,8,8,7,7,6,5,4,4,4],jade);
 glaze(5,15,19,ceramic);glaze(7,13,24,ceramic);glaze(5,15,41,ceramic);
 for(const x of [4,10,16]){line(x-2,31,x,33,'216468');line(x,33,x+2,31,'216468');p(x,31,brass)}
 disc(10,34,2,2,ivory);p(10,34,gold);line(6,28,4,30,white);row(4,5,31,white);p(5,35,ivory);
});
sprite('clock',({p,row,line,disc,glaze})=>{
 line(7,20,5,23,brass);line(16,20,18,23,brass);
 line(5,6,18,6,ink);line(11,2,11,6,gold);row(10,13,2,brass);
 for(let x of [5,18]){
   disc(x,4,4,3,'8b4525');disc(x,3,3,2,brass);row(x-2,x,2,white);row(x-4,x+4,6,gold);
 }
 disc(11,13,10,9,'632037');disc(11,12,10,9,'b12f34');disc(11,13,9,9,'7c2933');
 disc(11,13,8,8,brass);disc(11,13,7,7,'734635');disc(11,13,6,6,ivory);
 for(let i=0;i<12;i++)p(11+Math.round(5.5*Math.sin(i*Math.PI/6)),13+Math.round(5.5*Math.cos(i*Math.PI/6)),i%3?'ad7246':ink);
 line(11,13,8,11,ink);line(11,13,14,9,ink);p(11,13,'bd3431');row(5,7,5,'ffae69');p(3,8,white);
});
sprite('teapot',({p,row,line,disc,glaze,vessel,sprig})=>{
 disc(8,13,7,7,blue[1]);disc(8,13,6,6,ivory);disc(8,13,4,5,null);row(4,8,6,brass);
 for(let i=0;i<12;i++)glaze(33-Math.floor(i*.8),Math.min(37,36-Math.floor(i*.48)),6+i,cream);
 glaze(32,37,6,ceramic);row(33,36,5,blue[4]);
 vessel(19,7,[7,8,9,10,10,11,11,11,11,11,10,10,9,8,7,6],cream);
 vessel(19,4,[4,6,7],blue);glaze(11,27,7,ceramic);disc(19,2,2,1,brass);p(18,2,white);
 sprig(19,15);for(let x of [12,26]){p(x,13,sage);p(x,14,red[1]);p(x,15,gold)}
 glaze(11,27,20,blue);glaze(13,25,23,ceramic);line(14,9,11,12,white);
});
sprite('pot',({row,p,line,vessel,glaze,rose,leaves,leaf})=>{
 for(let x of [6,12,19]){line(x,21,x,8,'25443a');leaves(x,20)}
 leaves(13,13);rose(5,12);rose(12,5);rose(20,10);rose(14,14);
 vessel(13,23,[9,9,9,8,8,8,8,7,7,7,7,6,6,6],copper);
 for(let y=20;y<=24;y++)glaze(2,23,y,y===20?ceramic:copper);
 row(4,21,25,'672538');glaze(6,20,33,ceramic);leaf(6,20,-1);leaf(19,20,1);p(5,21,white);
});
sprite('plate',({p,row,disc,sprig})=>{
 for(const [r,c] of [[9,'be8041'],[8,'22426b'],[7,'376795'],[6,brass],[5,white]])disc(10,9,r,r,c);
 for(let i=0;i<12;i++)p(10+Math.round(7*Math.cos(i*Math.PI/6)),9+Math.round(7*Math.sin(i*Math.PI/6)),ivory);
 sprig(10,10);p(5,4,white);row(6,8,2,white);
});
sprite('bowl',({p,row,disc,glaze,vessel,spoon})=>{
 vessel(12,10,[11,11,11,10,10,9,8,7,6,5,5,5],blue);
 disc(12,10,11,2,ivory);row(4,20,10,'d58d42');row(6,19,9,'eeb45e');
 for(let x of [6,11,16]){p(x,9,'923f2a');p(x+1,10,white);p(x+2,9,'c64c32')}
 spoon(19,9);glaze(2,22,13,ceramic);glaze(7,17,20,cream);
 for(let x of [6,12,18]){p(x-1,15,ivory);p(x,16,white);p(x+1,15,ivory);p(x,17,brass)}
});
sprite('jar',({p,row,line,disc,glaze,vessel})=>{
 vessel(12,8,[8,9,10,...Array(16).fill(10),9,8],jade);
 for(let [x,y] of [[7,22],[16,23],[13,17],[7,15],[17,13],[11,22]]){
   disc(x,y,4,4,'70412d');disc(x,y,3,3,'edaa54');row(x-2,x+1,y-2,'ffdc8b');
   p(x-1,y,'75392e');p(x+2,y-1,'773830');p(x,y+2,'9e5628');
 }
 vessel(12,4,[6,8,9,9,9],copper);glaze(3,21,8,ceramic);disc(12,2,2,1,brass);
 line(4,12,4,22,'b1eee1');line(5,12,5,16,white);line(20,14,20,24,'5faca9');row(6,16,26,'8ad3b8');p(5,19,white);
});
convert('-size '+W+'x'+H+' -depth 8 rgba:- -strip PNG32:'+file,data);
