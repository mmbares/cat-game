/* Draws level 4 in plain shapes, from its numbers, so it can be played before anything is painted. This version knows a loft condo in an old brick
   warehouse, cut open: walls of brick and concrete, tall arched windows, an open loft with a railing, and vents in the walls. Same viewing
   direction as the finished art: depth runs up and to the left, 3 across for every 1 up. The cat walks halfway back, so paint() makes two
   pictures: flat goes behind the cat, and front has the near halves of the walls, the sawn edges and the railing, which go over it.
   Every helper takes level positions: x, and heights above the same zero as in level.js. P draws on the back wall, F on the sawn front. */
const BLOCKS = (() => {
  const K = '#16222c', CUT = '#2b4750', SK = '#17333c', TOP = '#f3f2df', IR = '#1f2b33', S = 40;
  let g, ox;
  const X = x => x - ox, Y = h => up(h);
  function poly(p,c,s=K,w=1.6){g.beginPath();p.forEach(([x,y],i)=>g[i?'lineTo':'moveTo'](x,y));g.closePath();if(c){g.fillStyle=c;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=w;g.lineJoin='round';g.stroke()}}
  const shade=(c,k)=>{const n=parseInt(c.slice(1),16),f=v=>Math.max(0,Math.min(255,Math.round(k<0?v*(1+k):v+(255-v)*k)));return`rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
  const shade2=c=>{const n=parseInt(c.slice(1),16),f=v=>Math.round(v+(255-v)*.16);return`rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
  function box(x0,h1,x1,h0,c='#a8bdb1',d=30,top){const b=d/6,a=b*3,l=X(x0),r=X(x1),t=Y(h1),u=Y(h0);
   poly([[l-a,t-b],[l+a,t+b],[l+a,u+b],[l-a,u-b]],shade(c,-.25));poly([[l-a,t-b],[r-a,t-b],[r+a,t+b],[l+a,t+b]],top||shade(c,.45));poly([[l+a,t+b],[r+a,t+b],[r+a,u+b],[l+a,u+b]],c)}
  function front(x0,h1,x1,h0,c,d=30,s=K){const b=d/6,a=b*3;poly([[X(x0)+a,Y(h1)+b],[X(x1)+a,Y(h1)+b],[X(x1)+a,Y(h0)+b],[X(x0)+a,Y(h0)+b]],c,s,1.1)}
  function legs(x0,h,x1,h0,c='#b98a5a',d=30,t=6){const b=d/6,a=b*3;for(const x of[x0-a+3,x1-a-7])poly([[X(x),Y(h)],[X(x)+4,Y(h)],[X(x)+4,Y(h0)-b],[X(x),Y(h0)-b]],shade(c,-.35),K,1);for(const x of[x0+a,x1+a-5])poly([[X(x),Y(h)],[X(x)+5,Y(h)],[X(x)+5,Y(h0)+b],[X(x),Y(h0)+b]],c,K,1);box(x0,h,x1,h-t,c,d)}
  function ell(x,h,a,b,c,s=K){g.beginPath();g.ellipse(X(x),Y(h),a,b,0,0,7);g.fillStyle=c;if(c)g.fill();if(s){g.strokeStyle=s;g.lineWidth=1.3;g.stroke()}}
  function room(x0,x1,h0,h1,c,fl){const l=X(x0),r=X(x1);poly([[l-30,Y(h1)-12],[r-30,Y(h1)-12],[r-30,Y(h0)-10],[l-30,Y(h0)-10]],c,null);poly([[r-30,Y(h1)-12],[r+30,Y(h1)+10],[r+30,Y(h0)+10],[r-30,Y(h0)-10]],shade(c,-.2),K,1.2);poly([[l-30,Y(h0)-10],[r-30,Y(h0)-10],[r+30,Y(h0)+10],[l+30,Y(h0)+10]],fl,K,1.2)}
  function outer(x,h1,h0,c){poly([[X(x)-30,Y(h1)-10],[X(x)+30,Y(h1)+10],[X(x)+30,Y(h0)+10],[X(x)-30,Y(h0)-10]],c,K,1.4)}
  function hole(x,h1,h0,c='#ffd98c',s=K,flap=0){poly([[X(x)-22,Y(h1)-7],[X(x)+30,Y(h1)+10],[X(x)+30,Y(h0)+10],[X(x)-22,Y(h0)-7]],c,s,1.4);if(c==="#17333c"&&!flap&&h0>20&&h0!==40)poly([[X(x)-22,Y(h0)-5],[X(x)+30,Y(h0)+12],[X(x)+24,Y(h0)+30],[X(x)-28,Y(h0)+13]],'#c9d4cf',K,1.2)}
  function plant(x,h,n=30){for(const[a,b]of[[-9,n*.6],[8,n*.7],[0,n],[-5,n*.3],[7,n*.3]])ell(x+a,h+b,9,8,'#74ad8f','#3f6f5c')}
  function books(x0,h1,x1,h0){box(x0,h1,x1,h0,'#9a6b45');const n=Math.floor((h1-h0-6)/34);for(let k=0;k<n;k++){const h=h0+8+k*34;front(x0+5,h+27,x1-5,h,'#5e3f2c');for(let x=x0+7,i=0;x<x1-12;x+=7,i++)front(x,h+21+(i*5)%6,x+6,h,['#c0574a','#d9b35c','#5f98a0','#e6dcc0'][(i+k)%4],30,null)}}
  function doors(x0,h1,x1,h0,c){box(x0,h1,x1,h0,c);const m=(x0+x1)/2;front(x0+4,h1-7,m-1,h0+7,shade2(c));front(m+1,h1-7,x1-4,h0+7,shade2(c))}
  function drawers(x0,h1,x1,h0,c,n=2){box(x0,h1,x1,h0,c);const s=(h1-h0-4)/n;for(let i=0;i<n;i++)front(x0+5,h0+s*(i+1),x1-5,h0+s*i+5,shade2(c))}
  function stairs(x,h0,down){const w=64,L=X(x),B=Y(h0)-10,T=B-150;g.save();poly([[L-4,T-4],[L+w+4,T-4],[L+w+4,B],[L-4,B]],'#e4dcc3',K,1.2);poly([[L,T],[L+w,T],[L+w,B],[L,B]],'#7a5a40',K,1);
   const a=L+8,b=L+w-8,t=T+9,u=B-(down?46:14);poly([[a,t],[b,t],[b,u],[a,u]],'#f0d9a0',null);g.save();g.beginPath();g.rect(a,t,b-a,u-t);g.clip();
   const n=7,sw=(b-a)/n,sh=down?11:15;g.fillStyle='#a87849';for(let i=0;i<n;i++){const y=down?u-34+i*sh-20:u-8-i*sh;g.fillRect(a+i*sw,y,sw+1,200);g.fillStyle='#7a5040';g.fillRect(a+i*sw,y,sw+1,3);g.fillStyle='#a87849'}
   g.strokeStyle='#5e3f2c';g.lineWidth=2.4;const r=i=>(down?u-54+i*sh:u-8-i*sh)-32;g.beginPath();g.moveTo(a,r(0));g.lineTo(b,r(n));g.stroke();g.lineWidth=1.2;for(let i=0;i<n;i++){g.beginPath();g.moveTo(a+(i+.5)*sw,r(i+.5));g.lineTo(a+(i+.5)*sw,r(i)+32);g.stroke()}g.restore();
   poly([[a,t],[b,t],[b,u],[a,u]],null,K,1.1);poly([[(a+b)/2-1.5,t],[(a+b)/2+1.5,t],[(a+b)/2+1.5,u],[(a+b)/2-1.5,u]],'#7a5a40',null);ell(x+w-4,h0+68,2.6,2.6,'#ffd98c');g.restore()}
  function cut(x0,h1,x1,h0,c=CUT){poly([[X(x0)+30,Y(h1)+10],[X(x1)+30,Y(h1)+10],[X(x1)+30,Y(h0)+10],[X(x0)+30,Y(h0)+10]],c,K,1.2);if(c==='#ffe9b8')poly([[X(x0)+27,Y(h0)+9],[X(x1)+33,Y(h0)+9],[X(x1)+33,Y(h0)+14],[X(x0)+27,Y(h0)+14]],TOP,K,1.1)}
  const P=(x0,h1,x1,h0,c,s=K,w=1.2)=>poly([[X(x0)-30,Y(h1)-10],[X(x1)-30,Y(h1)-10],[X(x1)-30,Y(h0)-10],[X(x0)-30,Y(h0)-10]],c,s,w);
  const F=(x0,h1,x1,h0,c,s=K,w=1.2)=>poly([[X(x0)+30,Y(h1)+10],[X(x1)+30,Y(h1)+10],[X(x1)+30,Y(h0)+10],[X(x0)+30,Y(h0)+10]],c,s,w);
  const courses=(D,x0,x1,h0,h1,c,m)=>{D(x0,h1,x1,h0,c);for(let h=h0,i=0;h<h1;h+=12,i++){D(x0,h+1.3,x1,h,m,null);for(let x=x0+(i%2?8:20);x<x1-2;x+=24)D(x,Math.min(h+12,h1),x+1.3,h,m,null)}};
  const concrete=(x0,x1,h0,h1,c)=>{P(x0,h1,x1,h0,c,null);const m=shade(c,-.13);for(let x=x0+70;x<x1-8;x+=78)P(x,h1,x+1.6,h0,m,null);for(const f of[.36,.7])P(x0,h0+(h1-h0)*f+1,x1,h0+(h1-h0)*f-1,m,null);for(let x=x0+58;x<x1-8;x+=78)for(const f of[.3,.42,.64,.76])P(x,h0+(h1-h0)*f+2,x+3,h0+(h1-h0)*f-1,m,null)};
  const arched=(x0,x1,h0,h1)=>{const a=X(x0)-30,b=X(x1)-30,t=Y(h1)-10,u=Y(h0)-10,r=26,path=(o)=>{g.beginPath();g.moveTo(a-o,u+o);g.lineTo(a-o,t+r);g.quadraticCurveTo((a+b)/2,t-r-o*1.6,b+o,t+r);g.lineTo(b+o,u+o);g.closePath()};
   path(7);g.fillStyle='#b98a78';g.fill();g.strokeStyle=K;g.lineWidth=1.2;g.stroke();path(0);g.fillStyle='#27486a';g.fill();g.save();path(0);g.clip();
   for(let i=0;i<6;i++){const w=16+(i*7)%15,x=a+i*20-4,y=u-70-(i*37)%80;g.fillStyle='#1b3550';g.fillRect(x,y,w,300);g.fillStyle='#e9c46a';for(let q=0;q<5;q++)if((i+q)%3)g.fillRect(x+3+(q%2)*6,y+8+q*13,3,5)}
   g.strokeStyle='rgba(205,228,245,.35)';g.lineWidth=1.1;for(let i=0;i<34;i++){const x=a+(i*41)%(b-a),y=t+(i*73)%(u-t);g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+13);g.stroke()}
   g.fillStyle=IR;for(let i=1;i<4;i++)g.fillRect(a+i*(b-a)/4-1.5,t-20,3,u-t+20);for(let y=u-34;y>t;y-=34)g.fillRect(a,y,b-a,2.6);g.fillRect(a,Y(TWO-6)-10,b-a,13);g.restore();path(0);g.strokeStyle=IR;g.lineWidth=4;g.stroke();
   poly([[a-10,u],[b+10,u],[b+10,u+7],[a-10,u+7]],'#d9dbd6',K,1)};
  const fwin=(x0,x1,h0,h1,lit)=>{F(x0-5,h1+5,x1+5,h0-5,'#3a2c2b');F(x0,h1,x1,h0,lit?'#f0c777':'#2c4a63');for(let i=1;i<4;i++)F(x0+i*(x1-x0)/4-1.2,h1,x0+i*(x1-x0)/4+1.2,h0,IR,null);for(const f of[.33,.66])F(x0,h0+(h1-h0)*f+1.2,x1,h0+(h1-h0)*f-1.2,IR,null);F(x0-9,h0-5,x1+9,h0-11,'#a79f95')};
  const duct=(x0,x1,h,r=13)=>{P(x0,h+r,x1,h-r,'#aeb9bd',K,1.3);P(x0,h-r+7,x1,h-r,'#7f8d93',null);for(let x=x0+14;x<x1;x+=17)P(x,h+r,x+1.5,h-r,'#74838a',null);for(let x=x0+40;x<x1;x+=150)P(x,h+r+30,x+2.5,h+r,IR,null)};
  const city=(w)=>{for(const[x,bw,t]of[[-10,70,330],[48,54,470],[96,60,250],[150,70,400]]){g.fillStyle='#27425a';g.fillRect(x,Y(t),bw,Y(40)-Y(t));g.fillStyle='#d9b766';for(let i=0;i<40;i++)if((i*7+bw)%5<2)g.fillRect(x+8+(i%4)*13,Y(t)+14+Math.floor(i/4)*26,5,9)}};
  const tower=(x,h)=>{for(const d of[-22,0,22])F(x+d-2,h+40,x+d+2,h,IR,null);F(x-28,h+92,x+28,h+40,'#7a5a46');for(let d=-20;d<28;d+=11)F(x+d,h+92,x+d+1.2,h+40,'#5b4133',null);F(x-29,h+60,x+29,h+57,IR,null);F(x-29,h+80,x+29,h+77,IR,null);poly([[X(x-32)+30,Y(h+92)+10],[X(x)+30,Y(h+116)+10],[X(x+32)+30,Y(h+92)+10]],'#5d6f78',K,1.3)};
  const arc=(x,h)=>{g.strokeStyle=IR;g.lineWidth=2.6;for(const d of[28,44]){g.beginPath();g.moveTo(X(x),Y(h));g.lineTo(X(x),Y(h+92));g.quadraticCurveTo(X(x),Y(h+118+d/4),X(x+d),Y(h+108+d/3));g.stroke();ell(x+d,h+104+d/3,7,5,'#ffe2a0')}ell(x,h+1,11,3,IR)};
  const iron=(x0,x1,h)=>{g.strokeStyle='#1d2d36';g.lineWidth=2;for(let x=x0;x<=x1;x+=22){g.beginPath();g.moveTo(X(x)+30,Y(h)+10);g.lineTo(X(x)+30,Y(h+38)+10);g.stroke()}g.lineWidth=4;g.beginPath();g.moveTo(X(x0)+30,Y(h+38)+10);g.lineTo(X(x1)+30,Y(h+38)+10);g.stroke()};
  const drape=(x,w,h0,h1)=>{const L=X(x-w),R=X(x+w),T=Y(h1),B=Y(h0),n=Math.round(w/4.5);g.beginPath();g.moveTo(L+3,T);g.lineTo(R-3,T);g.lineTo(R,B);for(let i=0;i<n;i++){const q=(R-L)/n;g.quadraticCurveTo(R-(i+.5)*q,B+5,R-(i+1)*q,B)}g.closePath();g.fillStyle='#efe8d8';g.fill();g.save();g.clip();for(let i=0;i<n;i++){const q=(R-L)/n;g.fillStyle='rgba(150,135,115,.38)';g.fillRect(L+i*q,T,q*.38,B-T+6);g.fillStyle='rgba(255,255,255,.55)';g.fillRect(L+i*q+q*.6,T,q*.18,B-T+6)}g.restore();g.strokeStyle=K;g.lineWidth=1.3;g.stroke()};
  const rod=(x0,x1,h)=>{poly([[X(x0),Y(h+3)],[X(x1),Y(h+3)],[X(x1),Y(h-1)],[X(x0),Y(h-1)]],IR,null);for(const x of[x0,x1])ell(x,h+1,4,4,IR,null)};
  function bunk(x,h,w=158){for(const a of[x,x+w-6])box(a,h+162,a+7,h,'#a87849',10);box(x,h+42,x+w,h+20,'#8fb3d9',34);box(x,h+125,x+w,h+106,'#8fb3d9',34);box(x+w-36,h+134,x+w-4,h+125,'#f3f2df',26);for(const k of[24,48,72,96])poly([[X(x+26),Y(h+k)+8],[X(x+46),Y(h+k)+8],[X(x+46),Y(h+k)+12],[X(x+26),Y(h+k)+12]],'#c99a6a',K,1)}
  /* things that stand against the back wall: drawn a little further back, so the cat has room in front of them */
  const setBack = f => { g.save(); g.translate(-12, -4); f(); g.restore(); };
  /* warm strip lights */
  const glow = (x, h, a, b) => { g.save(); g.translate(X(x), Y(h)); g.scale(1, b / a); const c = g.createRadialGradient(0, 0, 0, 0, 0, a); c.addColorStop(0, 'rgba(255,214,130,.85)'); c.addColorStop(1, 'rgba(255,214,130,0)'); g.fillStyle = c; g.fillRect(-a, -a, 2 * a, 2 * a); g.restore(); };
  const trail = (x, h, n) => { for (let i = 0; i < n; i += 7) for (const d of [-4, 4]) ell(x + d + (i / 7 % 2) * 2 - 1, h - i, 4.5, 4, '#74ad8f', '#3f6f5c'); ell(x + 2, h + 5, 9, 7, '#74ad8f', '#3f6f5c'); };
  /* the bathroom's own walls: pale stone, and warm wood round the tub, with a lit niche, a rain shower and a round mirror */
  const bathroom = () => {
    room(560, 866, ONE, 404, '#b3a797', '#a9a49b'); concrete(560, 866, ONE, 404, '#b3a797'); P(590, 404, 724, ONE, '#a9754c', null); for (let h = ONE + 10; h < 404; h += 10) P(590, h + 1, 724, h, '#8a5c3a', null); P(724, 404, 726, ONE, IR, null);
    P(642, ONE + 112, 700, ONE + 82, '#6e482d'); glow(641, ONE + 117, 34, 18); [[650, '#3b2a22'], [660, '#c07c47'], [670, '#3b2a22']].forEach(([x, c]) => { P(x, ONE + 98, x + 7, ONE + 83, c, K, 1); P(x + 2, ONE + 102, x + 5, ONE + 98, IR, null); }); trail(660, ONE + 104, 22);
    P(626, ONE + 169, 656, ONE + 166, IR, null); P(653, ONE + 167, 656, ONE + 158, IR, null); P(640, ONE + 158, 669, ONE + 154, IR, null); P(698, ONE + 142, 701, ONE + 92, IR, null); P(694, ONE + 146, 705, ONE + 139, IR, null);
    const x = X(768) - 30, y = Y(ONE + 124) - 10; glow(738, ONE + 134, 46, 46); for (const [r, c] of [[30, '#ffe2a0'], [27, '#9db4b8']]) { g.beginPath(); g.ellipse(x, y, r, r, 0, 0, 7); g.fillStyle = c; g.fill(); g.strokeStyle = K; g.lineWidth = 1.2; g.stroke(); } g.save(); g.beginPath(); g.ellipse(x, y, 26, 26, 0, 0, 7); g.clip(); poly([[x - 30, y + 12], [x + 8, y - 30], [x + 18, y - 30], [x - 24, y + 24]], 'rgba(255,255,255,.3)', null); g.restore();
  };
  /* the kitchen's back wall: pale blue tiles, a white counter with a range and a microwave over it, glass cabinets, and a strip light over the island */
  const kitchen = () => {
    courses(P, 1006, 1222, ONE, TWO - 18, '#c5d4d8', '#aabdc3');
    g.save(); g.translate(-18, -6); box(1044, ONE + 78, 1190, ONE, '#f3f4f1', 20); box(1042, ONE + 82, 1192, ONE + 77, '#fbfbf7', 22); for (const x of [1146, 1168]) for (const h of [66, 44, 22]) { front(x, ONE + h + 8, x + 20, ONE + h - 11, '#fbfbf7', 20, '#9aa5a9'); front(x + 6, ONE + h + 3, x + 14, ONE + h + 1.5, '#7f8d93', 20, null); }
    box(1070, ONE + 83, 1108, ONE, '#8b979c', 22); front(1074, ONE + 76, 1104, ONE + 68, IR, 22); ell(1089, ONE + 86, 11, 3, IR); front(1100, ONE + 90, 1114, ONE + 88, IR, 20, null);
    box(1126, ONE + 102, 1132, ONE + 82, '#9cc23c', 6); box(1128, ONE + 107, 1130, ONE + 102, '#7ea02c', 3);
    box(1072, ONE + 178, 1108, ONE + 136, '#fbfbf7', 24); front(1086, ONE + 141, 1096, ONE + 139.5, '#7f8d93', 24, null); box(1072, ONE + 136, 1108, ONE + 113, '#8b979c', 24); front(1075, ONE + 133, 1099, ONE + 116, IR, 24); front(1102, ONE + 133, 1104, ONE + 116, '#d9dfe0', 24, null);
    for (const x of [1152, 1174]) { box(x, ONE + 178, x + 22, ONE + 142, '#fbfbf7', 22); box(x, ONE + 142, x + 22, ONE + 114, '#9aa5a9', 22); front(x + 3, ONE + 139, x + 19, ONE + 117, '#bcd0d4', 22); front(x + 3, ONE + 128, x + 19, ONE + 126.5, '#f3f4f1', 22, null); }
    g.restore();
    g.strokeStyle = IR; g.lineWidth = 1; for (const x of [1076, 1150]) { g.beginPath(); g.moveTo(X(x), Y(TWO - 18)); g.lineTo(X(x), Y(ONE + 168)); g.stroke(); } glow(1113, ONE + 164, 66, 14); poly([[X(1062), Y(ONE + 169)], [X(1164), Y(ONE + 169)], [X(1164), Y(ONE + 165)], [X(1062), Y(ONE + 165)]], '#fffdf0', K, 1);
  };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  const LOOK = {
    crate: (p, b) => box(p.x0, p.h, p.x1, b, '#b98a5a', 28), footstool: (p, b) => box(p.x0, p.h, p.x1, b, '#b5713f'),
    desk: (p, b) => legs(p.x0, p.h, p.x1, b, '#b98a5a'),
    chair: (p, b) => { box(p.x0 - 2, b + 82, p.x0 + 3, p.h, '#56636a', 24); legs(p.x0, p.h, p.x1, b, '#56636a', 24); },
    toilet: (p, b) => { const x = X((p.x0 + p.x1) / 2), y = Y(p.h), f = Y(b) + 1; g.save(); g.translate(-15, -5); box(p.x0 - 2, b + 70, p.x1 + 1, b + 26, '#eef0ea', 12); box(p.x0 - 4, b + 74, p.x1 + 3, b + 70, '#fbfbf7', 14); front(p.x0 + 9, b + 65, p.x0 + 15, b + 62, '#8a9aa0', 12, null); g.restore();
      poly([[x - 19, y - 2], [x + 15, y + 2], [x + 13, y + 15], [x + 8, y + 24], [x + 8, f], [x - 8, f], [x - 19, f - 5], [x - 19, y + 15]], '#dfe3dd', K, 1.2); poly([[x - 8, f], [x - 19, f - 5], [x - 19, y + 15], [x - 10, y + 20]], '#bcc5bf', null);
      g.save(); g.translate(x - 2, y + 1); g.transform(1, .12, 0, 1, 0, 0); for (const [d, c] of [[3, '#dfe3dd'], [0, '#fbfbf7']]) { g.beginPath(); g.ellipse(0, d, 19, 6.5, 0, 0, 7); g.fillStyle = c; g.fill(); g.strokeStyle = K; g.lineWidth = 1.2; g.stroke(); } g.restore(); },
    /* a built-in tub against the back wall, with a shower over it and a half screen of glass in a black frame */
    tub: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, b, '#eef0ea', 32); front(p.x0 + 5, p.h - 8, p.x1 - 5, b + 6, '#e2e6df', 32); poly([[X(p.x0) - 4, Y(p.h) - 3], [X(p.x1) - 14, Y(p.h) - 3], [X(p.x1) + 4, Y(p.h) + 3], [X(p.x0) + 14, Y(p.h) + 3]], '#9fc9ce', K, 1);
      const x = X(p.x1) - 4, t = Y(b + 166), y = Y(p.h); poly([[x - 14, t - 5], [x + 4, t + 1], [x + 4, y + 1], [x - 14, y - 5]], 'rgba(215,232,235,.3)', IR, 2.4); }),
    vanity: (p, b) => setBack(() => {
      glow((p.x0 + p.x1) / 2, b + 12, 46, 16); box(p.x0, p.h - 5, p.x1, b + 26, '#3c6a50'); for (let x = p.x0 + 6; x < p.x1 - 3; x += 5) front(x, p.h - 9, x + 1.4, b + 52, '#2c5340', 30, null); front(p.x0 + 2, b + 50, p.x1 - 2, b + 48.5, '#23422f', 30, null); box(p.x0, p.h, p.x1, p.h - 5, '#f3f2ec', 32);
      box(p.x0 + 9, p.h + 10, p.x0 + 33, p.h, '#fbfbf7', 16); ell(p.x0 + 21, p.h + 10, 10, 2.2, '#cfdcdc', null); poly([[X(p.x0 + 12), Y(p.h + 24)], [X(p.x0 + 26), Y(p.h + 24)], [X(p.x0 + 26), Y(p.h + 21)], [X(p.x0 + 15), Y(p.h + 21)], [X(p.x0 + 15), Y(p.h + 8)], [X(p.x0 + 12), Y(p.h + 8)]], IR, null); }),
    ledge: (p, b) => setBack(() => { glow((p.x0 + p.x1) / 2, p.h - 10, 36, 13); box(p.x0, p.h, p.x1, p.h - 6, '#b98a5a', 28);
      if (p.h < b + 120) { for (const [k, c] of [[0, '#d9cdb8'], [6, '#efe8d8'], [12, '#c9bba3']]) box(p.x0 + 24, p.h + k + 6, p.x0 + 44, p.h + k, c, 12); ell(p.x0 + 8, p.h + 17, 8, 7, '#74ad8f', '#3f6f5c'); box(p.x0 + 4, p.h + 11, p.x0 + 13, p.h, '#f3f2ec', 6); }
      else { trail(p.x0 + 4, p.h + 8, 40); box(p.x0 + 1, p.h + 11, p.x0 + 12, p.h, '#f3f2ec', 6); box(p.x0 + 26, p.h + 12, p.x0 + 33, p.h, IR, 5); g.strokeStyle = IR; g.lineWidth = 1.2; for (const d of [-5, -1, 4]) { g.beginPath(); g.moveTo(X(p.x0 + 29), Y(p.h + 12)); g.lineTo(X(p.x0 + 29 + d), Y(p.h + 28)); g.stroke(); } } }), linen: (p, b) => doors(p.x0, p.h, p.x1, b, '#d5d6d2'),
    /* a steel fridge built in under a white cabinet */
    fridge: (p, b) => setBack(() => { const top = b + 112, m = (p.x0 + p.x1) / 2 + 2; box(p.x0, p.h, p.x1, b, '#eef0ee', 30); front(p.x0 + 3, p.h - 3, p.x1 - 2, top + 2, '#fbfbf7', 30); front(p.x0 + 3, top, p.x1 - 2, b + 5, '#aab4b8', 30);
      front(p.x0 + 12, top - 2, p.x0 + 20, b + 7, '#c9d2d5', 30, null); front(p.x1 - 16, top - 2, p.x1 - 11, b + 7, '#c9d2d5', 30, null); front(m - .8, top, m + .8, b + 36, IR, 30, null); front(p.x0 + 3, b + 36, p.x1 - 2, b + 34.5, IR, 30, null);
      for (const d of [-5, 3]) front(m + d, top - 14, m + d + 2, b + 48, '#4b585e', 30, null); front(p.x0 + 8, b + 30, p.x1 - 7, b + 28, '#4b585e', 30, null); }),
    /* floating steel shelves, with white cups or green jars */
    kshelf: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, p.h - 5, '#9aa5a9', 26); const cups = p.x1 - p.x0 < 30; for (let x = p.x0 + 3; x < p.x1 - 7; x += cups ? 9 : 11) cups ? box(x, p.h + 10, x + 6, p.h, '#fbfbf7', 5) : (box(x, p.h + 11, x + 4, p.h, IR, 4), ell(x + 2, p.h + 12, 4, 3, '#9cc23c')); }),
    /* an island of white stone with a blue front, a sink with a tall tap, and lemons */
    island: (p, b) => { g.save(); g.translate(-10, -3); box(p.x0, p.h, p.x1, b, '#f0f1ee', 26); front(p.x0 + 8, p.h - 6, p.x1 - 8, b, '#6f8596', 26); for (const f of [.33, .66]) { const x = p.x0 + 8 + (p.x1 - p.x0 - 16) * f; front(x, p.h - 6, x + 1, b, '#5d7283', 26, null); }
      const s = (p.x0 + p.x1) / 2; poly([[X(s) - 12, Y(p.h) - 2.5], [X(s) + 14, Y(p.h) - 2.5], [X(s) + 22, Y(p.h) + 1], [X(s) - 4, Y(p.h) + 1]], '#b9c4c6', K, 1); g.strokeStyle = '#7f8d93'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(X(s) + 8, Y(p.h)); g.lineTo(X(s) + 8, Y(p.h + 20)); g.quadraticCurveTo(X(s) + 7, Y(p.h + 29), X(s) + 1, Y(p.h + 27)); g.quadraticCurveTo(X(s) - 3, Y(p.h + 25), X(s) - 3, Y(p.h + 17)); g.stroke();
      const q = p.x0 + 19; ell(q, p.h + 1, 14, 3.5, '#fbfbf7'); for (const [d, k, c] of [[-7, 4, '#f0cf3e'], [0, 4, '#9cc23c'], [7, 4, '#f0cf3e'], [-3, 8, '#f0cf3e'], [4, 8, '#f0cf3e']]) ell(q + d, p.h + k, 4, 3.4, c, '#8a7a20'); g.restore(); },
    /* black wire bar stools, standing at the near side of the island */
    stool: (p, b) => { const l = X(p.x0), r = X(p.x1), y = Y(p.h), f = Y(b); g.strokeStyle = IR; g.lineWidth = 2; for (const [dx, dy] of [[-5, -3], [0, 3]]) { g.beginPath(); g.moveTo(l + 4 + dx, y); g.lineTo(l + dx - 1, f + dy); g.lineTo(r + dx + 1, f + dy); g.lineTo(r - 4 + dx, y); g.stroke(); } g.lineWidth = 1.5; g.beginPath(); g.moveTo(l + 1, y + 30); g.lineTo(r - 1, y + 30); g.stroke();
      poly([[l - 6, y - 3], [r - 6, y - 3], [r + 1, y + 2], [l + 1, y + 2]], '#3c4a52', IR, 2); poly([[l + 2, y + 1], [r - 1, y + 1], [r + 1, y - 15], [l, y - 15]], 'rgba(31,43,51,.35)', IR, 2); g.lineWidth = .9; for (let x = l + 4; x < r - 1; x += 4) { g.beginPath(); g.moveTo(x, y - 14); g.lineTo(x, y); g.stroke(); } for (const d of [-10, -5]) { g.beginPath(); g.moveTo(l + 1, y + d); g.lineTo(r, y + d); g.stroke(); } },
    leather: (p, b) => { box(p.x0, p.h, p.x1, b + 10, '#b5713f'); box(p.x1 - 10, b + 72, p.x1, b + 10, '#c07c47', 30); for (const x of [p.x0 + 6, p.x1 - 4]) box(x, b + 10, x + 3, b - 2, IR, 4); },
    coffee: (p, b) => { for (const x of [p.x0 + 2, p.x0 + 16, p.x1 - 8, p.x1 + 8]) poly([[X(x), Y(p.h)], [X(x) + 3, Y(p.h)], [X(x) + 3, Y(b) + 4], [X(x), Y(b) + 4]], IR, null); box(p.x0, p.h, p.x1, p.h - 7, '#a9754c', 34); },
    sofa: (p, b) => { box(p.x0 + 2, b + 68, p.x1, b + 30, '#c3c6c3', 14); box(p.x0, p.h, p.x1, b + 4, '#d9dad6', 36); for (const k of [1, 2]) { const x = p.x0 + (p.x1 - p.x0) * k / 3; front(x, p.h - 2, x + 1.5, b + 6, '#a9adab', 36, null); } for (const x of [p.x0 + 14, p.x0 + 52]) box(x, b + 60, x + 24, b + 37, '#aeb3b2', 8); },
    bed: (p, b) => { box(p.x1 - 6, b + 76, p.x1 + 4, b, '#56636a', 40); box(p.x0, p.h - 8, p.x1 - 4, b + 7, '#8b9598', 42); box(p.x0 + 3, p.h, p.x1 - 32, p.h - 8, '#c9cdcc', 42); box(p.x1 - 30, p.h + 6, p.x1 - 8, p.h - 6, '#eceee9', 34); },
    drawers: (p, b) => drawers(p.x0, p.h, p.x1, b, '#b98a5a', p.h - b > 70 ? 3 : 2),
    chest: (p, b) => { box(p.x0, p.h, p.x1, b, '#c0574a', 28); front(p.x0 + 12, p.h - 8, p.x0 + 21, p.h - 16, '#e8cf8f', 28); },
    cubes: (p, b) => { box(p.x0, p.h, p.x1, b, '#5f98a0', 28); for (const h of [42, 6]) { front(p.x0 + 5, b + h + 32, p.x1 - 5, b + h, '#33565e', 28); for (let x = p.x0 + 7, i = 0; x < p.x1 - 11; x += 6, i++) front(x, b + h + 20 + i * 5 % 7, x + 5, b + h, ['#c0574a', '#d9b35c', '#e6dcc0', '#8a6fb0'][i % 4], 28, null); } },
    bunk: (p, b) => bunk(p.x0, b, p.x1 - p.x0)
  };
  function paint(L) {
    const flat = layer(L), W = L.w - L.left, R = 1576, ROOF = 742;
    const put = (b, a, z) => { for (const p of L.plats.map(p => ({ ...p, h: FLOOR - p.y })).filter(p => LOOK[p.look] && p.h > b && p.h < b + 190 && p.x0 >= a && p.x1 <= z).sort((p, q) => (p.look === 'stool') - (q.look === 'stool') || q.x0 - p.x0)) LOOK[p.look](p, b); };
    /* a stormy evening over the town, and the street */
    const sky = g.createLinearGradient(0, 0, 0, L.h); sky.addColorStop(0, '#2f4a64'); sky.addColorStop(1, '#3d5d78'); g.fillStyle = sky; g.fillRect(0, 0, W, L.h); for (const [x, y, a] of [[.16, 88, 70], [.45, 55, 55], [.9, 62, 60]]) { g.beginPath(); g.ellipse(W * x, y, a, 13, 0, 0, 7); g.fillStyle = '#46647e'; g.fill(); } city();
    poly([[0, Y(S) - 10], [W, Y(S) - 10], [W, L.h], [0, L.h]], '#4a5358', null); poly([[0, Y(S) + 12], [W, Y(S) + 12], [W, Y(S) + 17], [0, Y(S) + 17]], '#8b9391', null);
    /* rooms, from right to left, so that nearer walls cover what is behind them */
    room(782, R, ONE, 618, '#a3a8a8', '#b98d5c'); concrete(782, 1206, ONE, 618, '#a3a8a8'); courses(P, 1206, R, ONE, 618, '#93594a', '#734237');
    bathroom(); room(160, 480, ONE, 404, '#93594a', '#b98d5c'); courses(P, 160, 480, ONE, 404, '#93594a', '#734237');
    room(640, 770, TWO, 566, '#7f8489', '#b98d5c'); room(160, 590, TWO, 618, '#8f9db3', '#b98d5c'); concrete(160, 590, TWO, 618, '#8f9db3');
    for (const [a, b] of [[1302, 1380], [1400, 1478], [1498, 1564]]) arched(a, b, ONE + 34, 532);
    poly([[X(R) - 30, Y(618) - 12], [X(R) + 30, Y(618) + 10], [X(R) + 30, Y(ONE) + 10], [X(R) - 30, Y(ONE) - 10]], '#7a473b', K, 1.2);
    for (const [h1, h0] of [[542, TWO + 4], [TWO - 10, ONE + 40]]) { poly([[X(R) - 16, Y(h1) - 5], [X(R) + 18, Y(h1) + 7], [X(R) + 18, Y(h0) + 7], [X(R) - 16, Y(h0) - 5]], '#27486a', IR, 3.5); g.strokeStyle = IR; g.lineWidth = 2; for (const f of [.33, .66]) { const h = h0 + (h1 - h0) * f; g.beginPath(); g.moveTo(X(R) - 16, Y(h) - 5); g.lineTo(X(R) + 18, Y(h) + 7); g.stroke(); } }
    duct(800, R + 4, 580); stairs(246, ONE); stairs(248, TWO, 1);
    /* openings of the vents that face us */
    for (const [x, h] of [[480, ONE + 8], [866, ONE + 148], [590, TWO + 148], [590, TWO + 8]]) hole(x, h + 14, h, SK, K, 1);
    { const x = 770, b = TWO; hole(x, b + 138, b, '#5d6f78', K, 1); ell(x - 14, b + 76, 2.6, 2.6, '#ffd98c'); }
    /* the long side of the building */
    outer(130, ROOF, S - 6, '#6d4239'); g.strokeStyle = 'rgba(30,15,15,.28)'; g.lineWidth = 1; for (let h = S + 6; h < ROOF; h += 12) { g.beginPath(); g.moveTo(X(130) - 30, Y(h) - 10); g.lineTo(X(130) + 30, Y(h) + 10); g.stroke(); } for (const [h, c] of [[90, '#2c4a63'], [289, '#ffd98c'], [498, '#ffd98c'], [664, '#2c4a63']]) hole(130, h + 62, h, c);
    /* study */
    ell(268, ONE, 26, 8, '#8b9598'); P(394, ONE + 156, 452, ONE + 116, '#d9dad6'); P(399, ONE + 151, 447, ONE + 121, '#5f98a0'); put(ONE, 190, 480); { const [a, , y] = L.laptop, h = FLOOR - y; box(a + 4, h + 3, a + 40, h, '#5d7078', 24); poly([[X(a) - 4, Y(h + 31)], [X(a) + 30, Y(h + 31)], [X(a) + 30, Y(h + 7)], [X(a) - 4, Y(h + 7)]], '#3e5a66'); g.fillStyle = '#cfe5e8'; g.fillRect(X(a) - 1, Y(h + 28), 29, 18); }
    poly([[X(728) - 6, Y(ONE) - 2], [X(796) - 6, Y(ONE) - 2], [X(796) + 14, Y(ONE) + 5], [X(728) + 14, Y(ONE) + 5]], '#cdb894', K, 1); put(ONE, 590, 866);
    /* kitchen, under the loft */
    kitchen(); put(ONE, 976, 1200);
    /* living room */
    rod(1216, 1574, ONE + 336); drape(1244, 25, ONE + 3, 548); drape(1360, 13, ONE + 3, 548); drape(1458, 13, ONE + 3, 548); drape(1550, 12, ONE + 3, 548);
    poly([[X(1306) - 16, Y(ONE) - 6], [X(1566) - 16, Y(ONE) - 6], [X(1566) + 18, Y(ONE) + 7], [X(1306) + 18, Y(ONE) + 7]], '#6f777b', K, 1); put(ONE, 1290, 1576);
    /* upstairs */
    put(TWO, 190, 590);
    g.strokeStyle = '#1f2b33'; g.lineWidth = 3; g.beginPath(); g.moveTo(X(654), Y(TWO + 104)); g.lineTo(X(748), Y(TWO + 104)); g.stroke(); [[680, '#5f98a0'], [698, '#e8b93f'], [716, '#8a6a9a'], [734, '#b5713f']].forEach(([x, c]) => poly([[X(x) - 7, Y(TWO + 102)], [X(x) + 7, Y(TWO + 102)], [X(x) + 10, Y(TWO + 54)], [X(x) - 10, Y(TWO + 54)]], c, K, 1)); put(TWO, 670, 770);
    P(1040, TWO + 142, 1090, TWO + 106, '#d9dad6'); P(1045, TWO + 137, 1085, TWO + 111, '#56636a'); arc(972, TWO);
    g.strokeStyle = IR; g.lineWidth = 3; g.beginPath(); g.moveTo(X(880), Y(TWO)); g.lineTo(X(880), Y(TWO + 132)); g.lineTo(X(946), Y(TWO + 132)); g.lineTo(X(946), Y(TWO)); g.stroke(); [[892, '#b5713f'], [906, '#e8e4d6'], [919, '#56636a'], [933, '#e8b93f']].forEach(([x, c]) => poly([[X(x) - 4, Y(TWO + 130)], [X(x) + 5, Y(TWO + 130)], [X(x) + 8, Y(TWO + 84)], [X(x) - 8, Y(TWO + 84)]], c, K, 1)); put(TWO, 812, 1198);

    const front = layer(L);
    /* near halves of the walls between rooms: the same picture, cut out along the wall */
    for (const w of L.walls) if (/^wall|end wall/.test(w.use)) { g.save(); g.beginPath(); g.moveTo(X(w.x0), w.y0); g.lineTo(X(w.x0) + 31, w.y0 + 10); g.lineTo(X(w.x0) + 31, w.y1 + 10); g.lineTo(X(w.x0), w.y1); g.clip(); g.drawImage(flat, 0, 0); g.restore(); }
    /* the sawn building. cut: from the left face of a wall to the right edge of its collision, less the 30 that the front is nearer */
    cut(130, 642, 160, 190); for (const h of [289, 498]) cut(130, h + 62, 160, h, '#ffe9b8'); cut(R, 642, R + 30, 190);
    cut(480, 404, 560, ONE); cut(866, 404, 946, ONE); cut(590, 618, 640, TWO); cut(770, 618, 782, TWO); cut(640, 618, 770, TWO + 138);
    cut(130, ONE, R + 30, ONE - 24); cut(160, TWO, 946, TWO - 24); cut(946, TWO, 1168, TWO - 18, IR); cut(130, 642, R + 30, 618);
    /* floors above and below, and the condo next door */
    courses(F, 130, L.w, 642, ROOF, '#6d4239', '#55332c'); courses(F, 130, L.w, S, 190, '#6d4239', '#55332c'); courses(F, R + 30, L.w, 190, 642, '#6d4239', '#55332c');
    for (let x = 190, i = 0; x < L.w; x += 150, i++) { fwin(x, x + 84, 664, 716, i % 4 === 1); fwin(x, x + 84, 84, 164, [0, 1, 0, 0, 1, 0, 1, 0, 0, 1][i]); }
    poly([[X(122) - 30, Y(ROOF + 14) - 10], [W, Y(ROOF + 14) - 10], [W, Y(ROOF + 14) + 10], [X(122) + 30, Y(ROOF + 14) + 10]], '#8b9598', K, 1.3); F(122, ROOF + 14, L.w, ROOF, '#a79f95'); tower(1386, ROOF + 14);
    iron(800, 1164, TWO);
    /* where a vent comes out on the far side of a wall: a dark mouth in a thin flange, with its cover hanging open */
    for (const [x, h, low] of [[560, ONE + 8, 1], [946, ONE + 148], [782, TWO + 148], [640, TWO + 8, 1]]) { const a = X(x) + 30, t = Y(h + 14) + 10, b = Y(h) + 10; poly([[a - 12, t], [a, t], [a, b], [a - 12, b]], SK, null); for (const y of [t - 7, b - 1]) poly([[a, y], [a + 3, y], [a + 3, y + 8], [a, y + 8]], '#dfe8e6', K, 1.1); if (low) poly([[a + 3, t - 7], [a + 7, t - 7], [a + 12, t - 24], [a + 8, t - 24]], '#c9d4cf', K, 1.1); else poly([[a + 3, b + 7], [a + 7, b + 7], [a + 12, b + 24], [a + 8, b + 24]], '#c9d4cf', K, 1.1); }
    return { flat, front };
  }
  /* a vent, seen once the cat is in it. The front of the wall fades (a: 0 to 1) to show it from end to end */
  const way = (c, w, a) => { c.save(); c.globalAlpha = a; for (const [e, col] of [[4, K], [3, '#c9d4cf'], [0, SK]]) for (const [x0, y0, x1, y1] of w.parts) { c.fillStyle = col; c.fillRect(x0 - e, y0 - e, x1 - x0 + 2 * e, y1 - y0 + 3 + 2 * e); } c.fillStyle = '#274852'; for (const [x0, y0, x1, y1] of w.parts) for (let q = x0 + 12; q < x1 - 6; q += 20) c.fillRect(q, y0, 2, y1 - y0 + 3); c.restore(); };
  return { paint, way, K };
})();
