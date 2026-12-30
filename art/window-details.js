// Surface details for Out the window. All dimensions below are world pixels.
// Run from window.js, after registration and before cutting the open sashes.
module.exports=function({at,yard,mix,put,clamp,convert,colors}){
 const original=Buffer.from(yard);
 const pixel=(x,y)=>Array.from(original.subarray(at(x,y),at(x,y)+3));
 const rand=(x,y)=>((x*1237^y*2017^x*y*97)>>>0)%101/100;
 const ink=[54,44,43], sun=[255,238,174];
 function line(x,y,X,Y,c,w=1){
   const n=Math.max(1,Math.abs(X-x),Math.abs(Y-y));
   for(let i=0;i<=n;i++)for(let j=0;j<w;j++)put(Math.round(x+(X-x)*i/n),Math.round(y+(Y-y)*i/n)+j,c);
 }
 function path(p,c,w=1){
   for(let j=2;j<p.length;j+=2)line(...p.slice(j-2,j+2),c,w);
 }
 // Ticking paper, like the fabric on an ironing board. Lighting is baked
 // separately so the vertical repeats don't change direction in the sun.
 function laundry(){
   const keep=new Set(), shadows=new Map();
   function mask(p){
     for(let y=186;y<385;y++){
       const cut=[];
       for(let i=0;i<p.length;i+=2){
         const a=p[i],b=p[i+1],c=p[(i+2)%p.length],d=p[(i+3)%p.length];
         if((b<=y)!==(d<=y))cut.push(a+(c-a)*(y-b)/(d-b));
       }
       cut.sort((a,b)=>a-b);
       for(let j=0;j<cut.length;j+=2)for(let x=Math.round(cut[j]);x<=Math.round(cut[j+1]);x++)keep.add(at(x,y));
     }
   }
   mask([38,316,124,316,124,385,38,385]); // door
   mask([138,350,141,351,139,385,134,385]);
   mask([158,263,321,263,321,270,158,270]);
   for(const x of [166,313])mask([x-3,259,x+3,259,x+4,275,x-3,275]);
   for(const [x,w,b] of [[197,18,334],[243,14,332],[283,13,332]]){
     mask([x-3,269,x+1,269,x+1,275,x+8,276,x+17,283,x+21,306,x+16,310,x+w,307,x+w,b,x-w,b,x-w,308,x-20,311,x-22,307,x-18,286,x-17,282,x-6,276,x-3,276]);
   }
   mask([353,338,403,338,403,325,407,323,435,323,439,326,438,341,446,341,446,349,352,349]);
   for(const x of [376,433])mask([x-6,346,x+4,346,x+2,354,x-5,358]);
   // The open window and its casing are painted after the wallpaper.
   for(const k of keep)for(let i=1;i<7;i++){
     const t=k+3*i*(at(0,1)/3-at(0,0)/3-1);
     if(!shadows.has(t))shadows.set(t,.40-i*.047);
   }
   for(let x=28;x<526;x++)for(let y=187;y<385;y++){
     const k=at(x,y),z=Math.max(0,x-464),h=y-z/3;
     if(keep.has(k)||h<187||x>=524&&y<246)continue;
     const u=Math.floor((x-z*.55)%22),t=h+x*.77;
     const shade=Math.min(1,(h-187)/23,(x-28)/14,(386-y)/9);
     const sky=(z>0?.79:1)*(.78+.22*shade)*(.9+.08*(y-187)/197);
     let c=mix([187,205,207],[130,170,189],u===0||u===8?.93:u===2||u===6?.54:u<9?.35:0);
     const beam=t>595&&t<618||t>672&&t<688||t>703&&t<713;
     const light=clamp((y-236)/32,1)*clamp((x-214)/190,1)*(beam?.64:t>569&&t<722?.29:.02);
     c=mix(c.map(v=>v*sky+rand(x,y)*6),sun,light);
     put(x,y,mix(c,[33,56,76],shadows.get(k)||0));
   }
 }
 laundry();
 // Two empty beech hangers on pegs alongside the shirts.
 function hangers(){
   const [dark,oak,light,steel]=colors('54382b ba6532 ffd58a e2ecee');
   for(let j=0;j<8;j++)line(357,264+j,423,264+j,[dark,light,oak,oak,oak,oak,dark,dark][j]);
   for(const x of [370,411]){
     line(x-2,266,x+2,266,dark,6);
     line(x-1,267,x+1,267,light,3);
     const hook=[x-4,268,x-3,264,x+2,264,x+4,268,x,273,x,277];
     const rail=[x-19,288,x-17,285,x-4,277,x+4,277,x+17,285,x+19,288,x-19,288];
     for(const p of [hook,rail]){
       const shadow=p.map((v,i)=>v+(i%2?5:-4));
       path(shadow,[143,157,156],3);
     }
     path(hook,dark,3);path(hook,steel);
     path(rail,dark,4);path(rail,oak,3);path(rail,light);
   }
 }
 hangers();
 // Retain the painted side panel and laundry loads. Register both front
 // faces to the same 56-pixel pitch, including the narrow reveal.
 for(let y=408;y<=485;y++)for(let x=343;x<=476;x++){
   const offset=clamp((419-y)/10,1)*18;
   const u=365-offset, join=411-offset*.85;
   const q=x<u?x:x<u+56?u+(x-u)*(join-u)/56:join+(x-u-56)*(477-offset-join)/56;
   if(x>476-offset)continue;
   const i=Math.floor(q);
   put(x,y,mix(pixel(i,y),pixel(i+1,y),q-i));
 }
 // A single rectangular aluminium frame on the existing brick plinth.
 // Both depth edges drop 20 pixels over 60. The front eaves are at 242.
 function greenhouse(){
   const rgb=convert('art/window-glass.png -depth 8 rgb:-');
   function glass(u,v){
     const i=3*(1080*Math.round(v)+Math.round(u));
     return [0,1,2].map(j=>(rgb[i+j]+rgb[i+j+3]+rgb[i+j+3240]+rgb[i+j+3243])/4);
   }
   const frame=colors('474748 879696 e8ece0 fffede f2e7ca c3bca8 766358');
   const roof=x=>157+Math.abs(x-1795)*85/239;
   const r=x=>Math.round(roof(x));
   // Match the original sky near the eaves. The new glazing has no crest.
   for(let x=1485;x<=2050;x++){
     const a=x<1735?roof(x+60)-20:x<1795?137+(x-1735)/3:roof(x);
     for(let y=48;y<a+3;y++){
       const s=clamp((y-48)/44,1);
       const sky=mix(pixel(1483,y),pixel(2050,y),clamp((x-1870)/180,1)).map(v=>v+3*(rand(x,y)-.5));
       const og=pixel(x,y);
       put(x,y,mix(og,sky,s*clamp((x-1485)/2,1)*clamp((2051-x)/3,1)));
     }
   }
   // Retain pots, the flower basket, and the shelves. Align every other
   // pane on common horizontal rails. The glass sits behind the moving cat.
   for(let x=1574;x<1959;x++)for(let y=r(x);y<=445;y++){
     const u=198+(x-1574)*1.86,v=144+(y-157)*1.766;
     if(x>=1769&&x<=1864&&y>=324&&y<=337)continue;

     if(x>=1884&&x<1948&&y>=290&&y<319)continue;
     if(y>=376&&x<1692||y>=354&&x>=1848||y>=395&&x>=1692&&x<1848)continue;
     let c=glass(u,v);
     if(y>=305&&y<324&&x>=1774&&x<=1851)c=glass(u,383+(y-305)*2.5);
     if(y>331&&x>1691&&x<1848)c=mix(c,pixel(x,y),clamp((y-331)/39,1));
     if(y>320&&x>=1848)c=mix(c,pixel(x,y),clamp((y-320)/30,1));
     put(x,y,c);
   }
   // Back posts continue behind the planters, not through them.
   for(const [x,bottom] of [[1795,409],[1856,376]]){
     for(let y=r(x);y<bottom;y++){
       if(y>=322&&y<=336)continue;

       for(let i=-3;i<=3;i++){
         const color=frame[i+3];
         const post=mix(color,[69,113,126],.1+Math.max(0,y-260)/540);
         const start=at(x+i,y);
         put(x+i,y,mix(Array.from(yard.subarray(start,start+3)),post,clamp((bottom-y)/24,1)));
       }
     }
   }
   // A slim bar supported by the rafters. Two continuous chains suspend
   // the seed tray, and three suspension wires meet at a hook for the flowers.
   function chain(x,y,X,Y){
     line(x-1,y,X-1,Y,[67,58,56]);line(x+1,y,X+1,Y,[66,56,59]);
     line(x,y,X,Y,[255,227,161]);
     for(let t=1;t<Y-y;t+=4)put(Math.round(x+(X-x)*t/(Y-y)),y+t,[169,117,66]);
   }
   for(const x of [1779,1846])chain(x,r(x)+3,x,324);
   for(const x of [1896,1916,1936])chain(1916,224,x,293);
   line(1916,r(1916),1916,224,ink,2);
   // The rear and front gables are congruent. A rafter at every bay
   // carries the roof glass from ridge to eave.
   // Use the painted blue glazing itself. Project a full pane, including
   // its divided lights, onto the matching four corners of the roof.
   for(let x=1490;x<=1799;x++)for(let y=132;y<=248;y++){
     const d=(157+(1795-x)*85/239-y)/(20+60*85/239);
     const u=(x+60*d-1556)/239;
     if(u<-.019||u>1.016||d<-.08||d>1.10)continue;
     const g=glass(177+437*u-128*d,294-151*u-(34+16*u)*d);
     const shadow=glass(211+u*370,303+42*d);
     put(x,y,mix(g,shadow,g[2]>g[0]*1.32&&g[1]>116?.17:0));
   }
   // Side panes and jambs share the same depth as the open windows.
   for(const [left,front] of [[1499,1556],[1959,2016]]){
     for(let x=left;x<front;x++){
       const off=Math.floor((front-x)/3);
       for(let t=242;t<452;t++){
         const y=t-off,d=x-left;
         if(left===1499&&y>=430&&x<1505)continue;
         const u=d/57;
         // Map each reveal on its own plane to keep stiles plumb.
         const v=left===1499?278+31*u+(t-242)*1.79:391+34*u+(t-306)*1.46;
         put(x,y,glass(left===1499?53+119*u:925+109*u,v));
       }
     }
     for(let x=front;x<front+18;x++)for(let y=241;y<455;y++)put(x,y,frame[x===front?0:x-front<4?1:x-front<6?3:x-front<14?4:x-front<17?5:6]);
   }
   // Clear the overhang of the earlier, steeper gable at both ends.
   for(let x=2034;x<=2050;x++)for(let y=239;y<=256;y++)put(x,y,pixel(2053,y));
   for(let x=1486;x<1499;x++)for(let y=224;y<=235;y++)put(x,y,pixel(1485,y));
   for(let x=1492;x<1503;x++)for(let y=225;y<=350;y++){
     if(x<1494)put(x,y,pixel(1492,y));
     else put(x,y,frame[Math.round((x-1494)*6/8)]);
   }
   for(let x=1553;x<=2047;x++){
     const h=roof(x),u=614+(x-1795)*1.81;
     for(let y=Math.floor(h-4);y<=h+7;y++){
       const v=143+Math.abs(u-614)*(u<614?151/437:168/452)+(y-h)*1.85;
       const c=glass(u,v);
       put(x,y,mix(c,[175,184,181],x>1795?.12:.04));
     }
   }
 }
 greenhouse();
 // The atlas supplies all five branch silhouettes. Add shallow bark
 // fissures only in the sunlit wood, without changing any edges.
 for(const [x,y] of [[2046,322],[2102,331],[2154,366],[2276,366],[2116,402]]){
   for(let i=4;i<29;i++){
     const j=Math.round(4+Math.sin(i*.31));
     const c=pixel(x+i,y+j);
     if(c[0]>c[1]*1.25&&i%13<9)put(x+i,y+j,mix(c,ink,.28));
   }
 }
};
