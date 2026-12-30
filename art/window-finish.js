// Final material and light pass in world space, before exposure and post masks.
module.exports=function({at,yard,mix,put,clamp,colors,sample,map,lawn,tree,fence,L}){
 const pixel=(x,y)=>Array.from(yard.subarray(at(x,y),at(x,y)+3));
 const noise=(x,y)=>((x*1237^y*2017^x*y*97)>>>0)%101/100;
 const [ink,warm,white,sky,bronze]=colors('281d29 ffe3af fffdf0 94d9f2 99653f');
 const shade=(x,y,c,a)=>put(x,y,mix(pixel(x,y),c,clamp(a,1)));
 function ramp(p,t){
   const i=clamp(t,1)*(p.length-1),k=Math.floor(i);
   return mix(p[k],p[Math.min(k+1,p.length-1)],i-k);
 }
 function light(c,x,y,d=0){
   const n=d+(noise(x,y)-.5)*8+Math.cos(.87*x+y*.16)*3;
   return c.map(v=>v+n);
 }
 // Carry the dado and chair rail behind the dryer into the window reveal.
 const panel=colors('142c3e 204051 387084 112836 183749 254653 294957 294957 294957');
 for(let x=451;x<524;x++){
   const z=Math.max(0,x-464),s=Math.round(z/3);
   for(let y=385;y<410+s;y++){
     if(x<477&&y>=408)continue;
     const t=y-385-s;
     let c=t<0?(x>=464?[79,103,112]:pixel(x,y-32)):t<11?pixel(443,t+385):panel[(x-451)%9];
     put(x,y,light(c,x,y,-s*.85));
   }
 }
 // Painted box sash, lifted to leave the lower opening completely clear.
 const reveal=colors('2f2530 75503d c18856 ffedc2 edc58d b67c4b 644437 352631');
 const cap=colors('29202a 815740 e5b677 fffad7 f8e9bf d1ae81 865a3e 422932');
 for(let x=475;x<524;x++){
   const d=Math.round((524-x)/3);
   for(let t=244;t<=322;t++){
     const y=t-d,u=x-475;
     if(t<249){shade(x,y,ink,(t-244)*.12);continue}
     let c;
     if(t<267)c=ramp(cap,(t-249)/17);
     else if(u<11)c=ramp(reveal,u/10);
     else if(t<274)c=ramp(reveal,(t-267)/6);
     else if(u<15||u>=45)c=ramp(reveal,(u<15?u-11:u-45)/3);
     else if(t>=291&&t<296)c=ramp(cap,(t-291)/4);
     else if(u>=28&&u<=32)c=ramp(reveal,(u-28)/4);
     else {
       c=mix(sample(305+u,map(y,lawn)),sky,.23);
       c=mix(c,white,(u+t*.52)%27<5?.35:.04);
       c=mix(c,ink,.5*clamp((279-t)/5,1));
     }
     put(x,y,light(c,x,y));
   }
 }
 // Tubular highlights and soft cast shadows share the same subpixel stroke.
 function stroke(x,y,X,Y,width,c,alpha=1){
   const a=X-x,b=Y-y,r=width*.5+.5,n=a*a+b*b||1;
   for(let j=Math.floor(Math.min(y,Y)-r);j<=Math.max(y,Y)+r;j++)
   for(let i=Math.floor(Math.min(x,X)-r);i<=Math.max(x,X)+r;i++){
     const u=clamp(((i-x)*a+(j-y)*b)/n,1);
     const d=r-Math.hypot(x+u*a-i,y+u*b-j);
     if(d>0)shade(i,j,c,alpha*clamp(d,1));
   }
 }
 function disc(x,y,w,c,a){stroke(x,y,x,y,w,c,a)}
 // The same vertical cedar run continues beyond the open lights. Replace
 // the old curtain rod and its knob with a plain, mitred head casing.
 const metal=colors('2c2630 69605a 8b989b e5eae0 fffce3 eee1bf f3e9cc fff3d0 ab977f 6f594a 372934');
 const sash=colors('281c28 6c402f c08952 fbe3ae fff8d5 f3c786 ab7448 713d30 36232b');
 for(let x=475;x<=524;x++){
   const drop=Math.round((524-x)/3);
   for(let t=318;t<400;t++){
     const y=t-drop;
     if(x<485&&t<393)put(x,y,light(ramp(reveal,(x-475)/10),x,y,-(t-318)/3));
     if(t>389&&x>=485&&x<524)put(x,y,light(ramp(cap,(t-390)/9),x,y,-42));
     if(x<485||x>=524)continue;
     if(t>=396)put(x,y,light(panel[(x-451)%9],x,y));
   }
 }
 for(let x=535;x<548;x++)for(let y=360;y<391;y++){
   const c=fence(x,y);
   if(c)put(x,y,c);
 }
 for(let x=475;x<524;x++)for(let y=397-Math.round((524-x)/3);y<385+Math.round((x-464)/3);y++)
   put(x,y,light([79,103,112],x,y));
 for(let x=524;x<=546;x++)for(let y=247;y<=270;y++){
   const t=y-247;
   put(x,y,light(ramp(cap,t/23),x,y,x===546?-80:0));
 }
 // A short end return closes the lintel against the outside wall.
 stroke(524,251,546,251,1.4,warm,.88);
 stroke(524,261,546,261,1.2,bronze,.78);
 for(let x=475;x<524;x++){
   const y=249-(524-x)/3;
   stroke(x,y+4,x,y+4,1.3,warm,.9);
   stroke(x,y+12,x,y+12,1.2,bronze,.86);
 }
 // The bevel is in shade under the lintel. Warm rim light picks out
 // the extruded channel and wood grain in the horizontal sill.
 for(const [front,w,h,b,d] of [[524,11,322,390,39],[1556,18,336,406,57],[2016,18,250,306,57],[2016,18,382,452,57]]){
   const house=front===524, right=front===2016;
   const start=front-d,end=front+w+(house?16:6);
   for(let x=start;x<front;x++){
     const off=Math.floor((front-x)/3);
     for(let t=h-6;t<b;t++){
       const y=t-off,z=x-start;
       if(t<h)put(x,y,light(ramp(cap,(t-h+6)/5),x,y,-15));
       else if(z<7)put(x,y,light(ramp(reveal,z/6),x,y,-18-40*clamp((h+9-t)/9,1)));
       else {
         const view=right&&h<300?sample(625+z*.95,map(y,tree)):sample(house?282+z:right?786+z:748+z,map(y,lawn));
         let c=y>=360?fence(805+z,y)||view:view;
         c=mix(c,sky,.07);
         const shadow=Math.max(clamp((h+6-t)/6,1),clamp((z-d+4)/4,1));
         put(x,y,mix(c,ink,shadow*.58));
       }
     }
   }
   const first=house?270:right?248:249;
   for(let x=front;x<front+w;x++)for(let y=first;y<(house?391:454);y++){
     if(right&&h===382&&y<314||right&&h===250&&y>305)continue;
     const u=(x-front)/(w-1);

     let c=ramp(house?sash:metal,u);
     c=light(c,x,y,8*Math.cos(.067*y+x*.05)-26*clamp((first+16-y)/16,1));
     if(y<h&&y>=h-6)c=ramp(cap,(y-h+6)/5);
     put(x,y,c);
   }
   for(let x=start-6;x<=end;x++){
     const off=clamp((front-6-x)/3,d/3), back=clamp((end-x)/3,d/3);
     for(let y=Math.floor(b-back);y<=Math.round(b-off)+6;y++){
       const t=y-b+off;
       let c=t>=0?ramp(cap,t/6):mix([245,214,158],white,clamp((y-b+back)/5,1));
       if(y-b+back<.1)c=bronze;
       if(t<0&&x<start)c=mix(c,bronze,.42);
       if(x===end)c=ink;
       put(x,y,light(c,x,y,t>0&&x<front-6?-35:0));
     }
     if(x<front-6)shade(x,Math.round(b-off+7),ink,.45);
   }
   stroke(start-5,b-d/3,front-6,b,1.4,white,.9);
   stroke(front-6,b+.3,end-1,b+.3,1.6,white);
   stroke(start-4,b-d/3+6,front-6,b+6,.95,ink,.85);
 }
 // Two ivory enamel line posts, a braided cotton rope and brass eyes.
 // The rope's centreline uses the same parabola as the cat's footing.
 const rope=L.plats.find(p=>p.rope),post=colors('231b25 714e3b b48860 f2d79e ffffe6 c8bda4 796a5c 352736');
 for(const [x,c] of [[rope.x0,701],[rope.x1,908]]){
   stroke(c-10,500,c+4,503,5,ink,.36);
   for(let i=-5;i<=5;i++)for(let y=354;y<503;y++){
     const shade=clamp((y-458)/49,1);
     put(c+i,y,light(ramp(post,(i+5)/10),c+i,y,-shade*31));
   }
   stroke(c-9,354,c+8,360,9,ink);
   stroke(c-9,353,c+8,359,6.5,[189,169,136]);
   stroke(c-9,351.7,c+8,357.7,2.6,white);
   disc(c+8,359,6,warm);disc(c+8,359,2.5,bronze);
   stroke(c,367,x,370,5,ink);disc(x,370,6,ink);disc(x,370,4,warm);
 }
 const braid=colors('352430 ffffe4 f4d28d 855a4b 2c212d');
 for(let x=rope.x0;x<=rope.x1;x++){
   const u=(x-rope.x0)/(rope.x1-rope.x0),y=rope.y+4*rope.sag*u*(1-u);
   for(let j=Math.floor(y-2);j<y+9;j++){
     const t=j-y;
     if(t>2.8)shade(x,j,ink,.25*clamp(2-Math.abs(t-5),1));
     else shade(x,j,light(ramp(braid,(t+1.3)/4),x,j,x%4===0?-19:0),clamp(2.9-Math.abs(t-.6),1));
   }
 }
 // A three-burner cart, 94 by 90 in projection. One folded side
 // shelf keeps the playable surface on the left. The lid has a curved
 // shoulder, a separate end casting, and a porcelain-enamel crown.
 const enamel=colors('171829 566073 a1b9ca 637c90 2c475e 183044 102035 152332 0e1122');
 const steel=colors('302334 807067 ece0c3 fffdea c6d1d6 858997 534857 291f2b');
 const side=colors('141325 293549 243047 121f32 0d1221');
 function panelRect(x,y,w,h,p,along=false,dim=0){
   for(let j=0;j<h;j++)for(let i=0;i<w;i++)put(x+i,y+j,
     light(ramp(p,along?i/(w-1):j/(h-1)),x+i,y+j,dim));
 }
 function bar(x,y,X,Y,w=4){
   stroke(x,y,X,Y,w+2,ink);
   stroke(x,y,X,Y,w,[135,140,148]);
   stroke(x,y-.8,X,Y-.8,w*.46,white);
 }
 // Continue the paving underneath all three visible castors.
 for(let x=1230;x<1281;x++)for(let y=494;y<=504;y++)put(x,y,pixel(x-81,y));
 for(let x=1190;x<1296;x++)for(let y=489;y<508;y++){
   const r=((x-1244)/52)**2+((y-499)/8)**2;
   shade(x,y,ink,.65*clamp((1-r)*2,1));
 }
 for(const [x,y] of [[1218,494],[1238,499],[1277,499]]){
   disc(x-1,y+1,10,ink);disc(x,y,9,[42,45,55]);disc(x,y,5,[120,126,131]);
   disc(x-.8,y-1,2.6,white);disc(x,y+1,2,ink);
 }
 for(let x=1214;x<1234;x++){
   const z=(x-1214)/20;
   for(let y=445;y<=489+6*z;y++)put(x,y,light(ramp(side,z),x,y,-15*clamp((462-y)/10,1)));
 }
 panelRect(1234,451,48,45,side,true);
 panelRect(1236,461,43,30,colors('101327 26364a 435467 314157 172136'),true);
 for(let y=462;y<491;y++)for(let x=1237;x<1279;x++)shade(x,y,ink,clamp((469-y)/12,1));
 stroke(1237,490,1278,490,1.3,[126,128,132]);
 bar(1245,466,1269,466,2.4);
 bar(1214,487,1234,494,2.6);bar(1234,494,1280,494,2.6);
 // Brushed stainless shelf over a pair of triangular supports.
 stroke(1207,445,1216,456,3,ink);
 for(let x=1186;x<1238;x++){
   const back=Math.min(18,x-1186),front=Math.min(18,1237-x);
   for(let y=436+Math.round((18-front)/3);y<=448-Math.round((18-back)/3);y++){
     const t=y-442+Math.round((18-back)/3);
     const c=t<0?mix([151,157,159],white,(y-436)/6):ramp(steel,t/6);
     put(x,y,light(c,x,y,back<18?-26:0));
   }
 }
 stroke(1186,436,1204,442,1.7,white);
 stroke(1204,442,1237,442,1.8,white);
 // The end casting and the rolled lid share a rounded profile.
 for(let x=1212;x<=1282;x++){
   const z=clamp((x-1212)/22,1),u=clamp((x-1257)/22+1,2)-1;
   const start=406+6*z*z*z+(x<1234?2:2*u*u);
   const end=437+6*z;
   for(let y=Math.floor(start);y<=end;y++){
     const t=(y-start)/(end-start),p=x<1234?ramp(side,z):ramp(enamel,t);
     const corner=x<1234?z*z:1;
     let c=p;
     if(y<start+1)c=ink;
     else if(y<start+2.4)c=mix(p,white,.68);
     else if(x===1212||x===1282||x===1233||x===1279)c=ink;
     else if(x===1234||x===1280||x===1213)c=mix(p,sky,.6);
     else if(x<1234)c=mix(p,sky,.22*clamp((.4-t)*3,1));
     put(x,y,light(c,x,y,9*corner+6*Math.sin(x*.32+t*.8)));
   }
 }
 stroke(1213,435,1234,442,2,ink);
 stroke(1214,434,1234,441,1,[96,116,129]);
 // Thermometer, two standoffs and tubular handle.
 disc(1257,426,9,ink);disc(1257,425.7,7,white);disc(1257,426,5,[209,177,121]);
 stroke(1257,426,1258,424,1.4,ink);
 for(const x of [1240,1275])stroke(x,434,x+2,438,5,ink);
 bar(1240,437,1276,437,3);
 panelRect(1233,442,50,18,steel);
 for(const x of [1243,1258,1273]){
   disc(x,452,11,ink);disc(x,451,10,[150,70,43]);disc(x,450,8,[228,226,205]);
   disc(x+.4,451,6,[77,86,92]);stroke(x-1,449,x,452,2.1,[198,207,206]);disc(x-1,448,1.8,white);
 }
 panelRect(1283,443,5,28,steel,true,-34);
 // A hard maple handle and a slotted spatula hung on the shelf rail.
 stroke(1208,448,1208,467,3.6,ink);stroke(1208,449,1208,460,2,[199,117,48]);
 stroke(1208,460,1208,467,1.5,white);panelRect(1204,466,9,11,steel,true);
 for(let i=0;i<3;i++)stroke(1206+i*2,469,1206+i*2,473,.9,ink);
 // Flat brass hook supporting several slack, slightly offset coils.
 const hose=colors('09242a 0d5747 43a873 b8e894 499657 124d39 0a2830');
 function loop(cx,cy,rx,ry,width,shadow=false){
   for(let x=Math.floor(cx-rx-5);x<=cx+rx+5;x++)for(let y=Math.floor(cy-ry-5);y<=cy+ry+5;y++){
     const u=(x-cx)/rx,v=(y-cy)/ry,d=(Math.hypot(u,v)-1)*rx;
     if(Math.abs(d)>width*.5+.5)continue;
     const p=clamp(.5+d/width,1),c=ramp(hose,p+.18*(.5+v));
     shade(x,y,shadow?ink:light(c,x,y,-v*15-u*13),clamp(width*.5+.5-Math.abs(d),1)*(shadow?.52:1));
   }
 }
 const hook=1376;
 panelRect(hook-5,395,11,18,steel,true,-36);
 disc(hook,398,3,ink);disc(hook,397,1,white);
 for(let i=0;i<4;i++)loop(hook-5+i*2,431-i*2,18,25,8,true);
 stroke(1394,433,1399,457,5,ink);stroke(1394,433,1399,457,3,hose[2]);
 for(let i=0;i<4;i++)loop(hook-2+i*1.7,430-i*2.5,18-i,26-i,5.8);
 stroke(hook-3,396,hook-3,405,3,[65,64,53]);bar(hook-1,403,hook+7,403,3);
 stroke(1384,400,1395,411,6,ink);stroke(1384,400,1395,411,4,hose[2]);
 stroke(1384,399,1395,410,1.2,hose[3]);
 stroke(1394,410,1399,416,6,ink);stroke(1394,410,1399,416,4,[195,118,49]);
 stroke(1394,409,1399,415,1.6,warm);disc(1399,416,2,ink);
 // Grass overlaps the foot of each fence, including the sloped return.
 // Keep the paving, furniture and branch silhouette untouched.
 const grass=colors('182c20 344729 516b21 7c9325 b4c938 eadc71');
 for(const [a,b] of [[549,582],[662,694],[708,718],[785,810],[875,901],[916,946],[1298,1388],[1447,1450],[2040,2050],[2112,2125],[2352,2550]]){
   for(let x=a;x<b;x++){
     const y=484+Math.max(0,(x-2440)/3)+Math.sin(x*.32)*1.2;
     const h=.4+noise(x,31)**2*6,lean=8*noise(x,61)-4;
     const c=ramp(grass,(.21+noise(x,51)*.44)*(x>2000?.65:1));
     stroke(x,y+2,x+lean,y-h,2.1,c,.83);
     if(noise(x,71)>.68)stroke(x,y-1,x+lean,y-h,1.3,mix(c,warm,.40),.77);
   }
 }
}
