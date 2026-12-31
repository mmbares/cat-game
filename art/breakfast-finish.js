// Level 1 cardboard, including the three poses where the cat is inside.
// Keep the flap geometry from box.py. Paint only cardboard, never the cat.
const fs=require('fs'),{execFileSync}=require('child_process');
const io=(s,input)=>execFileSync('convert',s.split(' '),{input});
const read=p=>io(p+' -depth 8 rgba:-');
const write=(p,w,h,data)=>io('-size '+w+'x'+h+' -depth 8 rgba:- -strip PNG32:'+p,data);
const rgba=h=>parseInt(h+'ff',16);
const src=read('art/box-template.png'), kraft=Buffer.from(src);
const sheet=read('level1/sheet.png'),stride=720;
const spr=JSON.parse(fs.readFileSync('level1/sprites.js','utf8').match(/const SPR = (.*);/)[1]);
const color=(a,x,y,w)=>a.readUInt32BE(4*(y*w+x));
const paint=(a,x,y,w,c)=>a.writeUInt32BE(rgba(c),4*(y*w+x));
const shade=(c,n)=>c.match(/../g).map(v=>Math.max(0,Math.min(255,parseInt(v,16)+n)).toString(16).padStart(2,'0')).join('');
const paper={
 '16222c':'543329','4a2c22':'4d2924','5c3829':'65301c','69402b':'925132','7a4a30':'9e5b2c',
 '99623a':'814325','aa7040':'96512c','b9824e':'a05529','bd7f4b':'ab6232','cf965c':'c57836',
 'd0975b':'ce803d','d79d62':'d58e45','e0a86b':'e39d4f','e6b278':'efb265','e6b67e':'fbc481',
 'e6bd84':'c88d4d','edbd82':'f4c67f','f0c48c':'ffdf9b','f6cf9b':'ffe4aa','f6dcae':'f8d38e',
 'fbdcae':'ffeabb','fff0cf':'fff3bf'
};
for(let y=0;y<64;y++)for(let x=0;x<84;x++){
 const k=4*(y*84+x),c=src.toString('hex',k,k+3);
 if(!src[k+3])continue;
 let tone=paper[c],light=0;
 if(!tone)throw Error(c);
 if(c==='16222c'){
   // Narrow shaded edge under the side, ochre catch light on upper folds.
   tone=y>49?'42291f':y<26?'926038':y>40?'734329':'79442c';
 }else{
   const grain=(x*17+y*23+x*y*3)%29;
   light=grain<2?8:grain>25?-6:0;
   if(c==='e0a86b'){
     light+=Math.round((48-x)*.85-(y-48)*.75);
     if(y<46)light-=12;
     if(x===39||x===63)light+=15;
     if(x===41&&y>49||x===62&&y<50)light-=15;
   }
   if(c==='bd7f4b'){
     light+=Math.round((x-28)*1.65);
     if(y<40)light-=12;
     if(x===19||x===34)light+=14;
   }
   if(c==='cf965c')light+=Math.round((y-21)*4+(36-x)*.48);
   if(c==='edbd82'||c==='e6b278')light+=((x-y)%4===0?4:0)+Math.round((36-y)*2);
   if(c==='f6dcae')light+=x===48?30:x===51?-10:0;
   if(y>=27&&y<33&&x>=18&&x<66)light+=Math.max(0,32-Math.abs(x-40));
 }
 paint(kraft,x,y,84,shade(tone,light));
}
// Rebuild each frame from a common template, preserving the paws over the lip.
function box(a,w,ox,oy,target,tw,tx){
 for(let y=0;y<64;y++)for(let x=0;x<84;x++){
   const original=color(a,ox+x,oy+y,w);
   const next=original===color(src,x,y,84)?color(kraft,x,y,84):original;
   target.writeUInt32BE(next,4*(y*tw+tx+x));
 }
}
for(const name of ['wonton','charlie','biscuit']){
 const cats=read('play/cats/'+name+'.png'),strip=Buffer.alloc(252*64*4);
 for(let i=0;i<3;i++)box(cats,756,84*i,128,strip,252,i*84);
 write('play/cats/'+name+'-breakfast.png',252,64,strip);
}
const [bx,by]=spr.box;
for(let y=0;y<64;y++)kraft.copy(sheet,4*((by+y)*stride+bx),y*336,(y+1)*336);
for(let i=0;i<3;i++){
 const [x,y]=spr['box'+i],tmp=Buffer.alloc(336*64);
 box(sheet,stride,x,y,tmp,84,0);
 for(let j=0;j<64;j++)tmp.copy(sheet,4*((y+j)*stride+x),j*336,(j+1)*336);
}
// Brushed chrome, dark teal enamel and a brass dial. The slots stay at
// the original height so the moving slices disappear inside the toaster.
function cell(name,draw){
 const [sx,sy,w,h]=spr[name];
 function dot(x,y,c){if(x<0||x>=w||y<0||y>=h)throw Error(name);paint(sheet,sx+x,sy+y,stride,c)}
 for(let y=0;y<h;y++)sheet.fill(0,4*((sy+y)*stride+sx),4*((sy+y)*stride+sx+w));
 const row=(a,b,y,c)=>{for(let x=a;x<=b;x++)dot(x,y,c)};
 draw(dot,row);
}
cell('toaster',(p,row)=>{
 const steel=['354251','8fa4ad','f5e6bc','fffce6','b5c4c2','788c99','415366'];
 for(let y=0;y<25;y++){
   const a=y<2?2-y:y<16?0:Math.round((y-16)*1.55);
   const b=y<5?30+3*y:y===24?41:43;
   for(let x=a;x<=b;x++){
     const side=x<15,depth=Math.max(0,Math.round((15-x)/3));
     let c=side?'3e6369':'42777a';
     if(y<6&&y<2+x/3)c=y===0?'65534e':y===1?'fff6da':'a3b7b8';
     else if(y<=9-depth||y>=21-depth&&y<=23-depth)c=steel[Math.min(6,y<11?Math.max(0,y+depth-4):y-19+depth)];
     else if(y>23-depth)c='373443';
     else if(side)c=x===2?'92b0a6':x<6?'3a6a70':'2a4f60';
     else c=x<18?'85c6b7':x<21?'5aa49c':x<34?'327b7e':x<40?'276170':'244655';
     if(x===a||x===b||y===24)c='363141';
     p(x,y,c);
   }
 }
 for(const x of [8,21]){row(x,x+10,2,'46505b');row(x+2,x+12,3,'272431');row(x+4,x+12,4,'718087')}
 for(let y=9;y<17;y++){row(43,44,y,'27394a');if(y<13)row(45,49,y,y===9?'fbd395':y===10?'cb8042':'55373a')}
 for(let y=0;y<6;y++)row(4,10,y+9,steel[y]);
 for(let x of [19,36])row(x,x+4,25,'463133');
 for(let y=-4;y<=4;y++)for(let x=-4;x<=4;x++){
   const d=x*x+y*y;if(d<=16)p(34+x,15+y,d>=14?'332e3a':d>=8?'ffda87':d>=5?'a06732':'354a54');
 }
 p(33,13,'fff7dd');p(34,14,'fff7dd');row(21,27,14,'1e4c58');row(21,27,15,'eece91');
 row(19,24,10,'bce2cc');
});
cell('toast',(p,row)=>{
 for(let y=0;y<19;y++){
   const l=y===0?3:y===1?1:y<6?0:y===18?3:2;
   row(l,13-l,y,'763923');
   if(y===0||y===18)continue;
   row(l+1,12-l,y,y<3?'f3ae52':'c46a2b');
   if(y>2&&y<17)row(l+2,11-l,y,y===3?'ffedab':y<8?'ffd17a':'edaa54');
 }
 for(const [x,y] of [[4,5],[6,10],[8,6],[7,13],[9,9]])p(x,y,'c17a40');
 row(5,8,0,'ffe7a4');row(6,7,1,'b9773e');
});
write('level1/sheet.png',stride,192,sheet);
