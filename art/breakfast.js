// Run from the project root with Node and ImageMagick. The atlas holds three
// consecutive cutaways. Register their painted edges to Level 1 in world pixels.
// This is the first painting of the level, in one piece. Since then every object has a picture of its own in art/objects/level1,
// and art/assemble.js makes the level. Running this again would put the first painting back over every later fix.
if(!process.argv.includes('--first-painting')){
 console.error('Use "node art/assemble.js level1". This script brings back the first painting: add --first-painting if you really want that.');
 process.exit(1);
}
const {execFileSync:convert}=require('child_process');
function img(args,input){return convert('convert',args.split(' '),{input,maxBuffer:16000000})}
const src=img('art/breakfast.png -depth 8 rgb:-'), out=img('art/breakfast-frame.png -depth 8 rgb:-');
const near=Buffer.alloc(1696*480*4);
function map(t,pts){
 let i=2;while(i<pts.length-2&&t>pts[i])i+=2;
 return pts[i-1]+(t-pts[i-2])*(pts[i+1]-pts[i-1])/(pts[i]-pts[i-2]);
}
const living=[0,0,64,104,204,317,273,441,278,444,334,516,350,535,370,575,452,737,481,770,516,820,564,899];
const dining=[564,7,656,158,778,347,894,534,995,696,1054,775,1120,892];
const kitchen=[1120,0,1144,33,1164,69,1260,229,1295,280,1330,331,1456,541,1528,654,1552,689,1632,820,1664,863,1696,916];
// Each uninterrupted horizontal surface uses one mapping. Keep shared
// wall rails and baseboards independent of the heights of nearby furniture.
const lounge=[89,0,110,37,210,191,274,293,310,355,321,374,354,415,376,449,386,471,402,486,406,495,414,513,420,528,440,560,450,571];
const diningRoom=[89,573,110,610,224,783,252,831,260,843,286,889,326,948,336,962,342,972,348,978,354,989,380,1034,403,1073,414,1090,426,1109,440,1128,450,1144];
const cookRoom=[89,1146,110,1182,224,1355,234,1368,252,1404,286,1462,312,1496,326,1519,342,1544,350,1556,376,1599,380,1607,403,1644,414,1659,426,1680,440,1699,450,1717];
function atlas(x,y){
 let u=map(x,x<564?living:x<1120?dining:kitchen);
 let v=map(y,x<564?lounge:x<1120?diningRoom:cookRoom);
 // One straight return on the underside of the arch, with a common datum
 // for the wainscot and the oak floor visible beyond the door.
 if(x>=485&&x<564){
   const lip=239+(x-485)/3;
   if(y>216&&y<278&&x<548){
     const old=241+Math.max(0,x-489)*.30;
     v=map(y,[216,203,lip,old-1,lip+9,old+13,278,304]);
   }
   if(y>=278) v=map(y,[278,304,326,377,403,491,414,513,426,535,440,560,450,571]);
 }
 if(x>=1551&&y>=130&&y<326)v=map(y,[130,1212,272,1432,326,1519]);
 // The range fits in one source panel, including all four knobs. Join
 // only at its outer enamel return, away from the oven glass.
 if(x>=1054&&x<1145&&y>=338&&y<425){
   if(x<1139){
     u=map(x,[1054,775,1071,805,1139,915]);
     v=map(y,[338,965,342,971,354,990,420,1099,425,1107]);
   }else{
     u=map(x,[1139,24,1145,33]);
     v=map(y,[338,1538,342,1544,354,1563,420,1669,425,1678]);
   }
 }
 // Keep the kitchen side of the doorway on the same wall plane. Sample
 // the uninterrupted section left of the chair for the narrow reveal.
 if(x>=517&&x<564&&y>=303&&y<414) {
   u=map(x,[517,4,540,40,564,7]);
   v=map(y,diningRoom);
 }
 // Keep horizontal seams on the hood and backsplash at the same height
 // on both sides of the atlas boundary.
 if(x>=1120&&x<1153&&y>=249&&y<292) {
   v=map(y,[249,1400,252,1405,258,1415,277,1447,279,1450,286,1462,292,1472]);
 }
 return [u-.5,v-.5];
}
for(let x=0;x<1696;x++){
 for(let y=89;y<450;y++){
  const [u,v]=atlas(x+.5,y+.5);
  const k=1696*y+x;
  // Average a small footprint, preserving fine ink and avoiding aliasing.
  for(let j=0;j<3;j++){
   let sum=0;
   for(let a of [-.55,0,.55])for(let b of [-.55,0,.55]){
    let p=Math.max(0,Math.min(915,Math.round(u+a))),q=Math.max(0,Math.min(1716,Math.round(v+b)));
    sum+=src[(q*916+p)*3+j];
   }
   let c=sum/9;
   // Keep shadow detail, and quiet the patterned walls behind the route.
   const wall=Math.min(1,Math.max(0,(325-y)/42))*Math.min(1,Math.max(0,(y-110)/20));
   out[k*3+j]=Math.round(c*(.96-.18*wall)+[6,8,12][j]+wall*[20,22,25][j]);
  }
 }
}
// The cut between atlas panels crossed the specular reflection. Carry the
// metal grain continuously from the bright side to the shaded end.
function bridge(x0,x1,top,bottom){
 for(let y=top;y<bottom;y++)for(let j=0;j<3;j++){
   const start=3*(1696*y+x0)+j,end=start+3*(x1-x0);
   for(let x=x0+1;x<x1;x++){
     const t=(x-x0)/(x1-x0);
     out[start+3*(x-x0)]=Math.round((1-t)*out[start]+t*out[end]);
   }
 }
}
bridge(1108,1135,252,278);
bridge(1115,1126,278,287);
bridge(1133,1142,347,353);
bridge(1108,1138,89,116);
// Cool reflected skylight fills the deep shadows of the dark wood and cloth.
for(let k=89*1696*3;k<450*1696*3;k+=3){
 const l=.299*out[k]+.587*out[k+1]+.114*out[k+2];
 const fill=Math.max(0,1-l/94);
 for(let j=0;j<3;j++)out[k+j]=Math.min(255,Math.round(out[k+j]+fill*[40,54,68][j]));
}
require("./breakfast-exterior")(out);
require("./breakfast-floor")(out);
require("./breakfast-windows")(out,require("../level1/level"));
// Store the actual per-channel gain so the level checker can inspect the
// untinted art separately from the final contrast, as it does in mood.py.
const gain=Buffer.alloc(out.length,100);
for(let k=0;k<out.length;k+=3){
 const l=.299*out[k]+.587*out[k+1]+.114*out[k+2];
 // A gentle S curve, with a soft shoulder for sunlight and white ceramics.
 const slope=1+.19*(l-132)/132*(1-l/255)*2;
 for(let j=0;j<3;j++){
   const raw=out[k+j], value=Math.max(0,Math.min(255,Math.round(raw*slope+(raw-l)*.025)));
   if(raw)gain[k+j]=Math.round(100*value/raw);
   out[k+j]=value;
 }
}
// Only the rolled fronts and legs pass in front of a seated cat.
for(let y=376;y<=425;y++)for(let x=350;x<=481;x++){
 const k=1696*y+x;
 if((x<371||x>=457)&&y<=(x<371?423:424)){
  out.copy(near,4*k,3*k,3*k+3); near[k*4+3]=255;
 }
}
img('-size 1696x480 -depth 8 rgb:- PNG24:level1/home.png',out);
img('-size 1696x480 -depth 8 rgba:- PNG32:level1/near.png',near);
img('-size 1696x480 -depth 8 rgb:- PNG24:check/light/level1.png',gain);
