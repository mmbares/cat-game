// Painted folded and extended wings, in the existing six animation cells.
// The brass spring on each peg sits directly on the line.
module.exports=function({sheet,index,colors}){
 const [ink,cream,wood,gold,shadow,metal]=colors('312338 fff8db c08a4e fee0a1 704031 718194');
 function cell(name,fn){
   const [a,b,w,h]=index[name];
   for(let y=0;y<h;y++)for(let x=0;x<w;x++){
     const k=4*((b+y)*720+a+x),sum=[0,0,0];let n=0;
     for(let i=0;i<4;i++)for(let j=0;j<4;j++){
       const c=fn(x+(i+.5)/4-w/2,y+(j+.5)/4);
       if(c){n++;c.forEach((v,i)=>sum[i]+=v)}
     }
     sheet.set([...sum.map(v=>Math.round(v/(n||1))),Math.round(255*n/16)],k);
   }
 }
 for(const [i,p] of ['74382d d76726 ffab33 ffdc63','772545 cb4560 f78883 ffcda3','36477e 478acf 89d8ff e0fcff'].entries()){
   const palette=colors(p);
   for(const open of [true,false])cell('fly'+i+(open?'a':'b'),(x,y)=>{
     const u=Math.abs(x)/(open?1:.61),v=y+(open?0:.4);
     if(v<4&&v>1&&Math.abs(Math.abs(x)-(4-v)*.51)<.33)return ink;
     if(Math.hypot(x/.87,(v-6.55)/3.5)<1)return v<4.7?shadow:ink;
     const fore=Math.hypot((u-4.35)/3.95,(v-4.15+(u-4.35)*.47)/2.85);
     const back=Math.hypot((u-3.37)/2.95,(v-8.24-(u-3.37)*.24)/2.43);
     const d=Math.min(fore,back);
     if(d>1)return;
     if(Math.hypot(u-6.65,v-2.62)<.63||Math.hypot(u-4.6,v-9.47)<.5)return cream;
     if(d>.76||Math.abs(v-6.88+u*.23)<.25)return ink;
     if(Math.abs(v-6.8+u*.76)<.19)return palette[0];
     return palette[v<3.6?3:v<6?2:v<8?1:2];
   });
 }
 cell('peg',(x,y)=>{
   const u=x+.2*(y-5.5);
   if(y<.55||y>12||Math.abs(u)>(y<5?2.24:1.83))return;
   if(Math.abs(u)>1.3||y<1||y>11.4)return shadow;
   if(y<4&&Math.abs(u)<.34)return ink;
   if(Math.hypot(u,y-5.55)<1.28)return y<5.4?cream:y<6?metal:ink;
   return u<-.65?cream:u<.45?gold:wood;
 });
};
