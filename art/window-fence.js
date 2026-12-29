// Register one continuous residential dog-ear cedar fence to a world grid.
// Board dimensions do not change at atlas joins; the return only foreshortens.
module.exports=function({at,yard,mix,put,clamp}){
 const original=Buffer.from(yard), W=2588,H=560,left=-36;
 const old=(x,y)=>Array.from(original.subarray(at(x,y),at(x,y)+3));
 const wood=c=>c[0]>c[1]*1.09&&c[0]>c[2]*1.11&&c[1]>=c[2]*.82;
 const polys=[
 [540,350,552,350,552,484,540,484],
 [582,419,594,413,634,413,660,420,662,486,583,486],
 [690,349,714,356,714,362,705,363,705,493,696,493,696,359,690,358],
 [896,349,922,355,922,363,913,362,913,493,903,493,903,359,896,358],
 [718,451,759,452,782,459,784,486,718,486],
 [810,468,824,464,851,466,874,477,874,490,810,490],
 // Preserve separate slats, seats, legs and table rather than a solid bounding box.
 [957,421,963,421,963,460,957,460],[980,421,986,421,986,461,980,461],
 [960,424,984,424,984,432,960,432],[960,436,984,436,984,445,960,445],
 [956,458,982,458,1004,463,1004,469,976,471,956,467],
 [958,466,965,466,965,487,958,487],[971,468,979,468,979,502,971,502],
 [980,469,986,469,986,491,980,491],[990,468,997,468,997,502,990,502],
 [990,439,1078,439,1105,446,1106,452,1094,453,1093,458,1014,458,1000,451,990,448],
 [1001,450,1009,450,1009,494,1001,494],[1018,451,1028,451,1028,504,1018,504],
 [1076,455,1084,455,1084,494,1076,494],[1090,451,1100,451,1100,504,1090,504],
 [1101,421,1109,421,1109,460,1101,460],[1127,421,1132,421,1132,461,1127,461],
 [1104,424,1130,424,1130,433,1104,433],[1104,436,1130,436,1130,445,1104,445],
 [1100,458,1128,458,1146,463,1146,469,1119,472,1100,467],
 [1103,467,1110,467,1110,495,1103,495],[1118,469,1125,469,1125,504,1118,504],
 [1127,469,1133,469,1133,491,1127,491],[1136,468,1144,468,1144,502,1136,502],
 [727,451,727,443,735,441,734,430,742,427,747,430,745,424,752,421,758,420,761,426,770,426,774,433,770,440,778,441,778,451,781,456,789,458,789,466,729,466],
 [1230,409,1254,408,1274,412,1284,429,1284,488,1230,488],
 [1200,438,1214,433,1220,432,1236,434,1251,441,1251,449,1200,449],
 [1223,446,1232,446,1232,473,1223,473],
 [1379,413,1389,413,1389,425,1379,425],
 [1392,466,1405,462,1427,462,1445,471,1445,485,1392,485],
 [1451,430,1462,424,1493,425,1504,432,1504,488,1451,488],
 [2026,349,2040,349,2040,482,2026,482],
 [2051,441,2075,442,2111,451,2111,488,2051,488],
 [2144,361,2203,361,2213,376,2144,376],[2265,361,2324,361,2324,375,2265,375],
 [2108,395,2174,395,2174,415,2108,415],
 [2204,431,2246,431,2252,459,2276,480,2288,486,2181,486,2204,470],
 [2119,474,2142,463,2178,471,2183,489,2119,489],
 [2302,473,2313,468,2342,468,2351,477,2351,489,2302,489]];
 function inside(x,y,p){let b=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>y)!==(p[j+1]>y)&&x<(p[j]-p[i])*(y-p[i+1])/(p[j+1]-p[i+1])+p[i])b=!b;return b}
 function fore(x,y,c){
  if(polys.some(p=>inside(x+.5,y+.5,p)))return true;
  if(x>=705&&x<=910){const u=(x-707)/200,q=369+11.5*4*u*(1-u);if(Math.abs(y-q)<2.6)return true}
  const hose=Math.hypot(x-1385,y-429);
  if((hose>8&&hose<17)||(x>=1394&&x<=1401&&y>=438&&y<=455))return true;
  const veg=c[1]>=c[0]*.91&&c[1]>c[2]*1.02;
  const pink=c[0]>c[1]*1.13&&c[2]>c[1]*.98&&c[0]>c[2]*1.07;
  const cool=c[2]>c[0]*.88&&c[1]>c[0]*.79;
  const pale=c[0]>160&&c[1]>c[0]*.8&&c[2]>c[0]*.66;
  if((x>=1010&&x<=1201&&y<=424)||(x>=1236&&x<=1294&&y<393)||(x>=713&&x<=786&&y>=411&&y<=467))
    if(veg||pink||(cool&&c[1]>c[0]*.94)||(pale&&c[2]>c[0]*.77))return true;
  if(x>=2040&&x<=2418&&y<463&&!wood(c))return true;
  if(y>462&&veg)return true;
  if(x>=954&&x<=1146&&y>=420&&y<483&&(pale||cool)&&c[2]>c[0]*.65)return true;
  if(x>=580&&x<=663&&y>=411&&(pale||cool)&&!wood(c))return true;
  return false;
 }
 // Transfer broad dappled light from the atlas separately from the old geometry.
 const cols=W+1,lums=new Float64Array((H+1)*cols),counts=new Int32Array((H+1)*cols);
 for(let y=0;y<H;y++){let s=0,n=0;for(let i=0;i<W;i++){const c=old(i+left,y);if(y>=345&&y<=520&&wood(c)){s+=(c[0]+c[1]+c[2])/3;n++}const k=(y+1)*cols+i+1;lums[k]=lums[k-cols]+s;counts[k]=counts[k-cols]+n}}
 function light(x,y,rx=14,ry=13){const a=Math.max(0,x-left-rx),b=Math.min(W,x-left+rx+1),c=Math.max(0,y-ry),d=Math.min(H,y+ry+1);const sum=t=>t[d*cols+b]-t[d*cols+a]-t[c*cols+b]+t[c*cols+a];const n=sum(counts);return n>8?sum(lums)/n:100}
 // Deterministic fine variation in wood, independent of board pitch.
 function grain(i,u,y){return 6*Math.sin(1.61*u+.35*Math.sin(.065*y+i*1.7)+i*.93)+4*Math.sin(3.81*u+.34*Math.sin(.105*y+i)+i*2.2)+2*Math.sin(.21*y+u*2.14+i*9.3)}
 function board(x,y,side){
  const pitch=side?11:16,start=side?2440:548,u=((x-start)%pitch+pitch)%pitch,i=Math.floor((x-start)/pitch),drop=side?Math.floor((x-2440)/3):0,top=360+drop,rel=y-top,inset=side?2:3,cap=Math.max(0,inset-u,inset-(pitch-1-u));
  if(rel<cap){const c=old(x,y);if(wood(c)&&rel>=-8)return mix(old(x,Math.max(0,top-9-(Math.abs(x)%4))),[36,63,43],.12);return null}
  if(rel>=120)return null;
  const lum=light(x,y),local=light(x,y,3,4),m=clamp((local-lum)*1.25+24,60)-24;
  const d=clamp((lum-100)*.85+m+Math.sin(i*1.88)*3+36,100)-36,g=grain(i,u,rel);
  const c=[138,87,59].map((v,j)=>v+g*[1,.87,.7][j]+d*[1.1,.89,.68][j]);
  if(u===0)return mix(c,[50,36,38],.74);if(u===pitch-1)return mix(c,[65,38,31],.58);
  if(u===1)return mix(c,[237,163,96],.40);if(rel===cap)return mix(c,[249,183,113],.62);if(rel===cap+1)return mix(c,[211,148,85],.3);
  if((u===Math.round(pitch*.31)||u===Math.round(pitch*.69))&&(rel===24||rel===99))return mix(c,[202,181,145],.59);
  return c;
 }
 function run(x0,x1,side){for(let x=x0;x<x1;x++){const drop=side?Math.floor((x-2440)/3):0;for(let y=352+drop;y<480+drop;y++){const c=old(x,y);if(fore(x,y,c))continue;const a=board(x,y,side);if(a)put(x,y,a)}}}
 run(548,1498,false);run(2040,2440,false);run(2440,2552,true);
 for(let x=2434;x<=2445;x++)for(let y=351;y<486+(x>2440?Math.floor((x-2440)/3):0);y++){const c=x<2437?[179,119,77]:x<2442?[122,76,49]:[75,45,33],n=old(x,y);if(y>462&&n[1]>=n[0]*.9)continue;put(x,y,y<354?mix(c,[218,166,108],.44):c)}
};
