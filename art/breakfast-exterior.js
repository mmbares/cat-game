// Breakfast time. World coordinates, before the shared contrast pass.
module.exports = function exterior(rgb) {
 const W=1696, colors={};
 function color(s){return typeof s==='string'?(colors[s]??=s.match(/../g).map(h=>parseInt(h,16))):s}
 function mix(a,b,t){b=color(b);return color(a).map((v,i)=>v+(b[i]-v)*t)}
 function noise(x,y){
   let n=Math.imul(x,374761393)+Math.imul(y,668265263);
   n=Math.imul(n^(n>>>13),1274126177);return ((n^(n>>>16))>>>0)/4294967296;
 }
 function dot(x,y,c,d=0,a=1){
   if(x<0||x>=W||y<0||y>=480)return;
   c=color(c);let k=(y*W+x)*3;
   for(let i=0;i<3;i++,k++)rgb[k]=Math.min(255,Math.max(0,Math.round(rgb[k]*(1-a)+(c[i]+d)*a)));
 }
 function rect(x,y,w,h,c,a=1){for(let j=y;j<y+h;j++)for(let i=x;i<x+w;i++)dot(i,j,c,0,a)}
 // The same horizon wraps down the right edge of the cutaway.
 for(let y=0;y<345;y++)for(let x=y<72?0:1684;x<W;x++){
   const t=Math.min(1,y/57),sun=Math.exp(-((x-319)**2)/92000);
   const sky=mix(mix('8387bf','f8a79d',Math.sqrt(t)), 'ffe8b1',t*t);
   dot(x,y,mix(sky,'fff1be',sun*(.26+.52*t)),(noise(x,y)-.5)*4);
 }
 // Overlapping banks of rose and apricot cloud, lit along the upper left.
 function bank(cx,base,w,h,seed){
   let arcs=[];
   for(let i=0;i<24;i++){
     let u=noise(i,seed)*2-1,r=(.09+noise(seed,i)*.27)*(1-.62*Math.abs(u));
     arcs.push([u,r,(1-u*u)*(.26+.5*noise(i+80,seed))]);
   }
   for(let x=cx-w;x<=cx+w;x++){
     const u=(x-cx)/w;
     let height=0;
     for(let [p,r,z] of arcs)if(Math.abs(u-p)<r)height=Math.max(height,(z*.62+r)*Math.sqrt(1-((u-p)/r)**2));
     height*=Math.min(1,(1-Math.abs(u))*5);if(height<.015)continue;
     const top=base-Math.round(h*height+noise(x>>2,seed)*2);
     for(let y=top;y<=base;y++){
       const b=(base-y)/h+.09*noise(x>>2,y>>1)+.05*noise(x,y);
       const c=y-top<2?'fff0bd':b>.54?'ffdcaf':b>.35?'ffc4a3':b>.19?'eda6a0':'c98da2';
       dot(x,y,c,0,.8);
     }
   }
 }
 for(const args of [[36,42,120,38,7],[216,34,101,28,51],[654,51,206,68,9],[914,39,110,30,21],[1125,23,80,17,4],[1460,47,194,59,31],[1682,38,93,26,12]])bank(...args);
 for(let i=0;i<56;i++){
   let x=Math.floor(noise(i,777)*W),y=5+Math.floor(noise(42,i)*43);
   rect(x,y,6+Math.floor(noise(8,i)*58),1,'fff0bf',.39);
 }
 // Standing seams follow the room's three-to-one receding lines.
 for(let x=0;x<W;x++){
   const back=51+Math.max(0,Math.floor((x-1636)/3)), front=79+Math.min(0,Math.floor((x-36)/3));
   for(let y=back;y<front;y++){
     const u=x-3*(y-51),s=(u+128)%48;
     const grain=9*noise(x,y)+7*noise(x>>2,y)-8;
     let c=mix('57647a','efad86',.13+.25*noise(Math.floor(u/48),5)+.33*Math.exp(-((x-303)**2)/90000));
     if(s<5)c=['ffda9e','d49275','544458','464053','695468'][s];
     if(y-back<5)c=['56394a','ffda9c','c48a70','764d51','493a49'][y-back];
     if(x<117||x>W-6)c=mix(c,'ffc087',.13);
     dot(x,y,c,grain);
   }
   // Projects a short distance past the brick return.
   for(let j=0;j<10;j++){
     let c=['ffd69b','d3956e','95594c','583743','433145','87605b','b7876c','81524e','49313b','352b38'][j];
     if(j>=4&&j<9&&(x+16)%32<8)c=['492e37','b47855','f1b57f','ca885c','b67352','a4674f','634045','382834'][(x+16)%32];
     dot(x,front+j,c,noise(x,j)*10-5-(x<36?25:0));
   }
 }
 // Chimney shadow and lead flashing, brick courses and coping.
 for(let y=59;y<71;y++)rect(1199+(y-59)*3,y,80,1,'362e47',.46);
 for(let y=0;y<69;y++)for(let x=1196;x<1278;x++){
   const side=Math.max(0,1215-x),v=y+Math.floor(side/3);
   if(v<15||v>=69||side>16)continue;
   const row=Math.floor(v/7),u=x+(row%2)*11;
   let c=v%7===0||u%23===0?'d49475':v%7===6?'683b43':mix('943e36','e58352',noise(Math.floor(u/23),row));
   if(v<21)c=['ffdda2','bb8369','82525a','51343d','422d38'][Math.min(4,Math.max(0,v-15))];
   if(v>=64)c=['efbe86','a07c73','695361','433545','362937'][v-64];
   dot(x,y,c,(side? -35:0)+noise(x,y)*18-9);
 }
 for(let x=1193;x<1284;x++){
   let t=6+Math.min(6,Math.floor((x-1193)/3));
   for(let y=t;y<t+6;y++)dot(x,y,['ffe4b1','dea179','b67b5b','9b6350','67444a','3e303c'][y-t],x<1211?-25:0);
   if(x<1266)rect(x,6,1,t-6,'db9c79');
 }
 for(let x of [1220,1246])for(let i=0;i<17;i++)rect(x+i,0,1,9,i<2?'ffb87c':i<6?'de855d':i<13?'b65b43':'783f40');
 // Retain the antenna and three roosting birds as small rooftop silhouettes.
 rect(505,26,1,39,'433a4b');rect(506,28,1,36,'ffc693');
 for(let y of [29,33,37])rect(499,y,14,1,'514357');
 for(let [x,f] of [[341,1],[352,-1],[941,1]]){
   rect(x-9,65,22,2,'392b40',.5);
   ['..hhh.............','.hghh.............','bbgkg.............','..ggggg...........','..glttttt.........','..gllwwtttt.......','..glllwdddddd.....','...glllddddddddd..','....ggggg....dddd.','.....b.b..........','....bb.bb.........'].forEach((s,j)=>[...s].forEach((p,i)=>{
     if(p!=='.')dot(x+(2-i)*f,55+j,({h:'525266',g:'536579',k:'221e30',b:'a65a42',l:'9b93a2',w:'ffd7a4',t:'716e83',d:'41394e'})[p]);
   }));
 }
 // Cut brick reveals, with projecting sandstone blocks and a fine timber bead.
 for(let start of [47,1665])for(let y=89;y<439;y++)for(let i=0;i<18;i++){
   const course=Math.floor((y-89)/13),j=(y-89)%13;
   let c=mix('a46454','eaaf7d',noise(course,start));
   if(j===0||j===12)c=j?'684048':'ffdaa1';
   if(i<2||i>11)c=['54343a','ffcf95',,,,,,,,,,,'80483d','412934','ecb576','ab6e49','5c3536','382936'][i];
   dot(start+i,y,c,noise(start+i,y)*17-8-Math.max(0,18-(y-89))*2);
 }
 // Rusticated plinth and stone paving below the exposed floor.
 for(let x=0;x<W;x++)for(let y=450-Math.max(0,Math.floor((36-x)/3));y<480;y++){
   const dy=y-450+Math.max(0,Math.floor((36-x)/3));
   const u=x-(dy<10?0:dy<20?3*(dy-10):27),s=(u+1000)%64;
   let c=dy<3?'513039':dy<6?'ae7053':dy<10?'372431':dy<20?'b58b7c':dy<29?'826469':'544152';
   if(dy===10||dy===20)c='ebbb91';
   if(x>=36&&dy>=10&&s<(dy<20?4:2))c=s?'ca9880':'533e48';
   dot(x,y,c,noise(x,y)*14+noise(Math.floor((u+1000)/64),dy>>3)*15-15-(x<36?24:0));
 }
};
