// Out the window. Run "node art/window.js" from the project root.
// Three overlapping paintings, one continuous 2588 x 560 cutaway.
// Registration lists alternate world coordinate and atlas coordinate.
const fs = require('fs'), {execFileSync} = require('child_process');
const L = require('../level2/level.js');
const W = L.w - L.left, H = L.h;
const convert = (cmd,input) => execFileSync('convert',cmd.split(' '),{input,maxBuffer:16000000});
const paint = convert('art/window.png -depth 8 rgb:-');
const yard = Buffer.alloc(W*H*3), gain = Buffer.alloc(yard.length,100);
const clamp = (n,max=255) => Math.min(max,Math.max(0,n));
const at = (x,y) => 3*(W*y+x-L.left);
function map(x,a){
  let i=2;
  while(i<a.length-2 && x>a[i])i+=2;
  return a[i-1]+(a[i+1]-a[i-1])*(x-a[i-2])/(a[i]-a[i-2]);
}
function sample(u,v){
  const x=Math.floor(u),y=Math.floor(v),k=3*(y*1014+x);
  const a=u-x,b=v-y;
  return [0,1,2].map(j=>(1-b)*((1-a)*paint[k+j]+a*paint[k+j+3])
                         +b*((1-a)*paint[k+j+3042]+a*paint[k+j+3045]));
}
const room=[-36,0,28,56,140,159,190,211,222,233,326,340,356,360,410,422,412,424,466,470,486,480,524,516,535,529,548,542,568,562];
const house=[0,0,112,98,148,135,230,206,312,277,340,311,384,354,410,378,414,380,454,418,472,438,480,444,492,461,510,474,560,516];
const garden=[540,34,594,77,650,136,706,184,732,208,776,254,822,288,864,334,912,375,962,419,994,457,1008,465,1092,546,1106,555,1138,591,1204,637,1236,660,1278,723,1402,824,1434,863,1452,873];
const lawn=[0,516,205,705,362,848,370,856,382,868,420,902,432,916,442,924,444,927,462,944,465,949,474,954,488,972,503,983,512,993,560,1032];
const conservatory=[1452,0,1456,4,1498,45,1556,96,1574,112,1610,146,1700,232,1722,253,1776,295,1850,374,1870,384,1900,415,1932,448,1956,465,2016,519,2034,536,2056,550,2106,603,2142,631,2172,671,2306,786,2342,822,2483,950,2552,1014];
const glass=[0,1032,157,1150,242,1247,288,1298,296,1308,306,1317,324,1331,336,1343,382,1381,406,1409,408,1412,432,1433,446,1449,452,1454,480,1479,492,1490,512,1507,560,1550];
const tree=[0,1032,100,1110,322,1328,331,1339,366,1371,402,1405,446,1444,474,1471,476,1473,502,1503,560,1550];
// Align long straight surfaces separately from local furniture. In particular,
// neither the tabletop nor the grill should bend the horizontal fence rail.
function atlas(x,y){
  let u,v;
  if(x<(y<180?583:y<410?556:564)){
    u=map(x,room); v=map(y,house);
    if(x>492 && x<560 && y>312 && y<410)v=map(y,[312,277,382,351,390,359,410,378]);
  }else if(x<1452){
    u=map(x,garden); v=map(y,lawn);
    if(y>=382 && y<=503){
      if(x>=1180 && x<1325)v=map(y,[382,868,412,890,442,922,503,983]);
      if(x>=1390)v=map(y,[382,868,468,949,503,983]);
    }
  }else{
    u=map(x,conservatory); v=map(y,x>=2053?tree:glass);
    if(x<1504 && y>=382)v=map(y,[382,1381,430,1433,502,1500,560,1550]);
  }
  let c=sample(u,v);
  // The two distant hedges overlap behind the barrel. Carry the outer
  // leaves around the join before laying in the fence across their bases.
  if(x>=1452&&x<1466&&y>235&&y<360){
    const offset=x-1452, tip=10+3*Math.sin(y*.7)-offset;
    if(tip>0)c=mix(c,sample(873-offset,map(y,lawn)-offset*.95),clamp(tip/4,1));
  }
  // The laundry sill is painted at the depth of the playable opening below.
  if(x>=548&&x<567&&y>=380&&y<405)c=sample(73+(x-548)*.95,map(y,lawn));
  if(x>=524&&x<548&&y>=396&&y<402)c=sample(map(x,room),map(402,house));
  const sx=Math.max(1-Math.abs(x-567)/68,1-Math.abs(x-1452)/51,1-Math.abs(x-2038)/55);
  if(sx>0&&y<297){
    const sky=clamp((c[2]-c[0]-59)/50,1)*clamp(sx*1.9,1)*clamp((297-y)/40,1);
    c=mix(c,[5+.00113*y*y,88+.35*y,199+.22*y],sky);
  }
  return c;
}
for(let y=0;y<H;y++)for(let x=L.left;x<L.w;x++){
  const k=at(x,y), color=atlas(x,y);
  for(let j=0;j<3;j++)yard[k+j]=clamp(Math.round(color[j]));
}
// Recessed sash windows. Each side wall recedes 3 pixels left per pixel
// up. The voids are open to the garden, with no panes or bars inside.
// Front trim and the board under the paws are cut back out for the posts.
function mix(a,b,t){return a.map((v,i)=>v+(b[i]-v)*t)}
function put(x,y,c){
  const k=at(x,y);
  for(let j=0;j<3;j++)yard[k+j]=clamp(Math.round(c[j]));
}
function hex(s){return s.match(/../g).map(q=>parseInt(q,16))}
const colors=s=>s.split(' ').map(hex);
const ivory=colors('513c3c b58860 ffdc92 fffff1 fff6c9 e8d3ab 876348 5d4240');
const edge=colors('674738 ebad63 fff4bd fffde1 f7deb3 c79865 74534c');
const trim=colors('4b3943 92624a ffd286 fffbd9 fff5c4 f8d596 dcad79 b57c5c 634845');
const head=colors('634133 ffdf93 fffdd9 ffe2ae b1794e 48364a');
function opening(front,y0,y1,width,depth,side){
  const left=front-depth;
  for(let x=left;x<front+width;x++){
    const d=Math.floor(Math.max(0,front-x)/3);
    for(let t=y0-6;t<y1+6;t++){
      const y=t-d;
      let c;
      if(t<y0)c=head[t-y0+6];
      else if(t>=y1)c=ivory[t-y1+1];
      else if(x-left<7)c=edge[x-left];
      else if(x>=front)c=trim[Math.round((x-front)*8/(width-1))];
      else{
        // Warm reflected light, sky over the pickets and soft leaf detail.
        const u=x-left,h=t-y0;
        const outside=side==='east'&&y0<300 ? sample(625+u*.95,map(y,tree)) :
            side==='east' ? sample(767+u*.48,map(y,lawn)) :
            side==='west' ? sample(760+u*.97,map(y,lawn)) :
            sample(285+u*.9,map(y,lawn));
        c=mix(outside,[225,224,185],.12);
        if(side==="house"&&y>=357)c=mix(sample(132+u,map(y,lawn)),[225,224,185],.12);
        if(h<4)c=mix(c,[51,46,67],.44-h*.09);
      }
      put(x,y,c);
    }
  }
  // The sill runs through the opening on the same slope as the wall.
  const end=front+width+(side==="house"?16:6);
  for(let i=0;i<=depth;i++){
    const x=left-6+i,y=y1-Math.floor((depth-i)/3);
    for(let a=0;a<end-front+6;a++)put(x+a,y,a===0?ivory[0]:i===0?ivory[1]:a===1?ivory[2]:a<5?ivory[3]:ivory[4]);
    put(end-depth+i,y,ivory[0]);
  }
  for(let x=front-6;x<=end;x++)for(let i=0;i<6;i++)put(x,y1+i,x===end?ivory[0]:ivory[i+2]);
}
require('./window-details')({at,yard,mix,put,clamp,convert,colors});
require('./window-fence')({at,yard,mix,put,clamp});
opening(524,322,390,11,39,'house');
opening(1556,336,406,18,57,'west');
opening(2016,250,306,18,57,'east');
opening(2016,382,452,18,57,'east');
// Cool reflected light separates detail in dark wood, brickwork and leaves.
// Keep the unlit artwork recoverable in the same way as breakfast.js.
for(let y=0;y<H;y++)for(let x=L.left;x<L.w;x++){
  const k=at(x,y), base=[yard[k],yard[k+1],yard[k+2]];
  const l=.299*base[0]+.587*base[1]+.114*base[2];
  const fill=Math.max(0,1-l/100);
  let color=base.map((v,j)=>Math.round(v+fill*[45,56,68][j]));
  // Haze behind the fence. Keep the clothesline and washing in focus.
  const far=x>=578&&x<1490&&y<355;
  if(far&&y>172)color=mix(color,[164,184,196],.23*clamp((y-172)/60,1)*clamp((355-y)/23,1)*clamp((x-578)/42,1)*clamp((1490-x)/41,1));
  const shade=(x>=2038&&x<2450&&y>=497&&y<532)?
      Math.max(0,1-((x-2235)/208)**2-((y-509)/18)**2):0;
  const ray=x>1576&&x<1955&&y<492&&y>175+Math.abs(x-1795)*.34?
      clamp(Math.cos((x+y*.056)*.069)*.9+.15,1):0;
  for(let j=0;j<3;j++){
    const raw=color[j],contrast=1+.27*(l-132)/132*(1-l/255)*2;
    const exposure=contrast*(1-shade*[.49,.33,.18][j]+ray*[.14,.1,.04][j]);
    const b=clamp(Math.round(raw*exposure));
    yard[k+j]=b;
    if(raw)gain[k+j]=Math.round(100*b/raw);
  }
}
const index=JSON.parse(fs.readFileSync('level2/sprites.js','utf8').match(/const SPR = (.*);/)[1]);
const posts=JSON.parse(fs.readFileSync('level2/game.js','utf8').match(/const POSTS = (.*);/)[1].replace(/'/g,'"'));
const sheet=convert('level2/sheet.png -depth 8 rgba:-');
// The playable poses, cardboard and matching potted flower are the same
// designs as Breakfast time. Leave their origin and sprite rectangles alone.
const breakfast=convert('level1/sheet.png -depth 8 rgba:-');
const shared=JSON.parse(fs.readFileSync('level1/sprites.js','utf8').match(/const SPR = (.*);/)[1]);
for(const [name,[a,b,w,h]] of Object.entries(index)){
  if(!shared[name]||name.startsWith('post'))continue;
  const [sx,sy,sw,sh]=shared[name];
  if(w!==sw||h!==sh)throw Error('Inconsistent sprite size: '+name);
  for(let r=0;r<h;r++){
    const off=4*((sy+r)*720+sx);
    breakfast.copy(sheet,4*((b+r)*720+a),off,off+4*w);
  }
}
// Preserve the existing silhouettes when finishing the individual props.
// Paint from a clean strip every time so the lighting never accumulates.
const strip=convert('art/window-props.png -depth 8 rgba:-');
for(const name of ['shirt','bedsheet']){
  const [a,b,w,h]=index[name], cloth=['shirt','bedsheet','sock'].includes(name);
  for(let i=0;i<w;i++)for(let r=0;r<h;r++){
    const s=4*(396*r+a+i-278),k=4*((b+r)*720+a+i);
    if(!strip[s+3])continue;
    const x=i/w,y=r/h,ink=strip[s]+strip[s+1]+strip[s+2]<130;
    const light=cloth ? .09*Math.cos(i*.82+r*.06)+.04*Math.cos(i*1.81):.12*Math.cos((x-.31)*6.5);
    const shine=cloth?0:Math.abs(x-.26-y*.05)<.044&&y<.82?46:0;
    for(let j=0;j<3;j++){
      const value=strip[s+j],lit=value*(1.04+light-.22*y)+shine;
      sheet[k+j]=ink?[40,28,47][j]:clamp(Math.round(lit*[1.04,.97,.91][j]+[2,0,9][j]));
    }
  }
}
require('./window-knocks')({convert,sheet,index});
for(const [key,x,y] of posts){
  const [a,b,w,h]=index[key];
  for(let r=0;r<h;r++)for(let i=0;i<w;i++){
    const k=4*((b+r)*720+a+i), src=at(x+i,y+r);
    if(sheet[k+3])yard.copy(sheet,k,src,src+3);
  }
}
const write=(path,buf)=>convert('-size '+W+'x'+H+' -depth 8 rgb:- -strip PNG24:'+path,buf);
write('level2/yard.png',yard);
write('check/light/level2.png',gain);
convert('-size 720x644 -depth 8 rgba:- -strip PNG32:level2/sheet.png',sheet);
