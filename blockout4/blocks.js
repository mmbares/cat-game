/* Draws level 4 in plain shapes, from its numbers, so it can be played before anything is painted. This version knows a loft condo in an old brick
   warehouse, cut open: walls of brick and concrete, tall arched windows, an open loft with a railing, and vents in the walls. Same viewing
   direction as the finished art: depth runs up and to the left, 3 across for every 1 up. The cat walks halfway back, so paint() makes two
   pictures: flat goes behind the cat, and front has the near halves of the walls, the sawn edges and the railing, which go over it.
   Every helper takes level positions: x, and heights above the same zero as in level.js. P draws on the back wall, F on the sawn front. */
const BLOCKS = (() => {
  const K = '#16222c', CUT = '#2b4750', SK = '#17333c', TOP = '#f3f2df', IR = '#1f2b33', S = 40;
  let g, ox;
  /* the upstairs ceiling is drawn 26 higher than where it is solid, as in level 3, or the cat's ears go into it */
  const UP = 644;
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
  const iron=(x0,x1,h)=>{g.strokeStyle='#1d2d36';g.lineWidth=2;for(let x=x0;x<=x1;x+=22){g.beginPath();g.moveTo(X(x)+30,Y(h)+10);g.lineTo(X(x)+30,Y(h+38)+10);g.stroke()}g.lineWidth=4;g.beginPath();g.moveTo(X(x0)+30,Y(h+38)+10);g.lineTo(X(x1)+30,Y(h+38)+10);g.stroke()};
  const drape=(x,w,h0,h1)=>{const L=X(x-w),R=X(x+w),T=Y(h1),B=Y(h0),n=Math.round(w/4.5);g.beginPath();g.moveTo(L+3,T);g.lineTo(R-3,T);g.lineTo(R,B);for(let i=0;i<n;i++){const q=(R-L)/n;g.quadraticCurveTo(R-(i+.5)*q,B+5,R-(i+1)*q,B)}g.closePath();g.fillStyle='#efe8d8';g.fill();g.save();g.clip();for(let i=0;i<n;i++){const q=(R-L)/n;g.fillStyle='rgba(150,135,115,.38)';g.fillRect(L+i*q,T,q*.38,B-T+6);g.fillStyle='rgba(255,255,255,.55)';g.fillRect(L+i*q+q*.6,T,q*.18,B-T+6)}g.restore();g.strokeStyle=K;g.lineWidth=1.3;g.stroke()};
  const rod=(x0,x1,h)=>{poly([[X(x0),Y(h+3)],[X(x1),Y(h+3)],[X(x1),Y(h-1)],[X(x0),Y(h-1)]],IR,null);for(const x of[x0,x1])ell(x,h+1,4,4,IR,null)};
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
  /* the closet: white built-in shelves, with a narrow rack of shoes between two rails of clothes, baskets along the top and a pale rug.
     Everything on the shelves is packed in, so that nothing here looks like a place to land */
  const closet = () => {
    const shirt = (x, h1, h0, c, check) => { poly([[X(x) - 2, Y(h1)], [X(x) + 2, Y(h1)], [X(x) + 5, Y(h1 - 5)], [X(x) + 5.5, Y(h0)], [X(x) - 5.5, Y(h0)], [X(x) - 5, Y(h1 - 5)]], c, K, 1); if (check) { for (let h = h1 - 11; h > h0 + 2; h -= 8) poly([[X(x) - 4.5, Y(h)], [X(x) + 4.5, Y(h)], [X(x) + 4.5, Y(h - 2)], [X(x) - 4.5, Y(h - 2)]], check, null); poly([[X(x) - 1, Y(h1 - 4)], [X(x) + 1, Y(h1 - 4)], [X(x) + 1, Y(h0 + 1)], [X(x) - 1, Y(h0 + 1)]], check, null); } };
    const rail = (x0, x1, all) => { poly([[X(x0), Y(TWO + 97)], [X(x1), Y(TWO + 97)], [X(x1), Y(TWO + 95)], [X(x0), Y(TWO + 95)]], IR, null); all.forEach(([x, h0, c, check]) => shirt(x, TWO + 95, TWO + h0, c, check)); };
    rail(722, 742, [[738, 44, '#7d8f86'], [729, 38, '#5f7f9e']]);
    /* the rack, and a pair of shoes on every shelf */
    box(688, TWO + 101, 714, TWO + 9, '#f3f2ec', 14); front(691, TWO + 99, 711, TWO + 11, '#b9b1a2', 14, null);
    [['#8a5a3c'], ['#3c4449'], ['#c9a35c'], ['#5f7f9e'], ['#8a5a3c']].forEach(([c], i) => { const h = TWO + 12 + i * 18, y = Y(h) + 2; front(690, h, 712, h - 2.5, '#fbfbf7', 14, null); for (const x of [X(699), X(709)]) { g.beginPath(); g.moveTo(x - 1, y); g.lineTo(x - 1, y - 9); g.lineTo(x + 3, y - 9); g.lineTo(x + 4, y - 5); g.quadraticCurveTo(x + 8, y - 4, x + 8, y); g.closePath(); g.fillStyle = c; g.fill(); g.strokeStyle = K; g.lineWidth = .9; g.stroke(); } });
    rail(662, 690, [[685, 40, '#a8573f'], [676, 46, '#5f8a72', '#d9e0cf']]);
    /* the long top shelf, with two baskets that fill it up to the ceiling */
    box(650, TWO + 105, 738, TWO + 101, '#fbfbf7', 16);
    for (const [a, b] of [[711, 736], [670, 697]]) { box(a, TWO + 122, b, TWO + 105, '#c9a063', 12); for (const h of [110, 115]) front(a + 1, TWO + h, b - 1, TWO + h - 1.2, '#94703f', 12, null); for (let x = a + 5; x < b - 2; x += 5) front(x, TWO + 121, x + 1, TWO + 106, '#94703f', 12, null); }
    /* the rug */
    for (const [e, c, o] of [[0, '#d8d0c0', K], [5, '#a99f90', null], [7, '#e6dfd0', null]]) poly([[X(674 + e) - 12, Y(TWO) - 4 + e / 4], [X(735) - 12, Y(TWO) - 4 + e / 4], [X(735) + 12, Y(TWO) + 4 - e / 4], [X(674 + e) + 12, Y(TWO) + 4 - e / 4]], c, o, 1);
  };
  /* the guest room: one wall of pale shelves, square cells with doors, fabric bins and books. The two cells the cat uses are left empty */
  const guestRoom = () => {
    const U = '#cfc8ba', IN = '#a89f90', W0 = 390, T = TWO + 160;
    box(W0, T, 590, TWO, U, 20);
    const cell = (x0, x1, h0, h1, what) => { front(x0 + 2, h1 - 2, x1 - 2, h0 + 2, what === 'door' ? shade2(U) : IN, 20);
      if (what === 'bin' || what === 'grey') { front(x0 + 5, h0 + 30, x1 - 5, h0 + 3, what === 'grey' ? '#8e9193' : '#ebe7dd', 20); front((x0 + x1) / 2 - 4, h0 + 22, (x0 + x1) / 2 + 4, h0 + 18, '#fbfbf7', 20, null); }
      if (what === 'books') ['#ebe7dd', '#d6cdbd', '#fbfbf7', '#c9bba3'].forEach((c, i) => front(x0 + 6 + i * 5, h0 + 28 - i % 2 * 4, x0 + 10 + i * 5, h0 + 3, c, 20));
      if (what === 'candle') { front(x0 + 14, h0 + 18, x0 + 21, h0 + 3, '#fbfbf7', 20); ell(x0 + 27.5, h0 + 18, 2, 3.5, '#ffd98c', null); } };
    const y = i => TWO + i * 40;
    ['door', 'bin', 'empty', 'door'].forEach((w, i) => cell(390, 426, y(i), y(i + 1), i === 2 ? 'empty' : w));
    cell(426, 462, y(3), y(4), 'empty'); cell(426, 462, y(2), y(3), 'books'); cell(426, 462, y(1), y(2), 'grey');
    cell(554, 590, y(3), y(4), 'door'); cell(554, 590, y(2), y(3), 'grey'); cell(554, 590, y(1), y(2), 'bin');
    cell(462, 508, y(3), y(4), 'books'); cell(508, 554, y(3), y(4), 'candle');
    front(470, TWO + 116, 524, TWO + 74, '#fbfbf7', 20); front(475, TWO + 111, 519, TWO + 79, '#e4ded2', 20, null); ell(495, TWO + 95, 10, 12, '#a9a49a', null);
    poly([[X(340) - 14, Y(TWO) - 5], [X(566) - 14, Y(TWO) - 5], [X(566) + 16, Y(TWO) + 6], [X(340) + 16, Y(TWO) + 6]], '#b99d74', K, 1);
  };
  /* the kitchen's back wall, kept plain: pale tiles, and one counter with a hood over the stove */
  const kitchen = () => {
    P(1006, TWO - 18, 1222, ONE, '#c5d4d8', null); for (let h = ONE + 24; h < TWO - 18; h += 24) P(1006, h + 1, 1222, h, '#b5c6cc', null);
    g.save(); g.translate(-18, -6); box(1044, ONE + 78, 1192, ONE, '#f3f4f1', 20); box(1148, ONE + 196, 1168, ONE + 150, '#c9d2d5', 16); box(1138, ONE + 150, 1180, ONE + 138, '#aab4b8', 22); g.restore();
  };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  const LOOK = {
    /* a dark desk with closed sides and two drawers on the right */
    bench: (p, b) => { legs(p.x0, p.h, p.x1, b, '#b98a5a', 24); box(p.x0, p.h + 3, p.x1, p.h, '#e6dfd0', 24); },
    doorshelf: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, p.h - 5, '#d8d1c3', 24); }),
    nightstand: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, b, '#cfc8ba', 28); front(p.x0 + 3, p.h - 5, p.x1 - 3, b + 5, shade2('#cfc8ba'), 28); glow(p.x0 + 27, p.h + 18, 26, 22); box(p.x0 + 23, p.h + 10, p.x0 + 31, p.h, '#d9cdb8', 8); poly([[X(p.x0 + 22), Y(p.h + 10)], [X(p.x0 + 32), Y(p.h + 10)], [X(p.x0 + 30), Y(p.h + 22)], [X(p.x0 + 24), Y(p.h + 22)]], '#fbf3df', K, 1.1); }),
    guestbed: (p, b) => footBed(p, b, { head: '#b9ac97', frame: '#cfc8ba', pillows: ['#ffffff', '#ffffff'], throwc: '#d8c9ab' }),
    loftbed: (p, b) => footBed(p, b, { head: '#b09a7c', frame: '#93795c', pillows: ['#a9adb0', '#a9adb0'], front: '#2d4a6e', throwc: '#8f969c' }),
    /* a round side table with a pattern of dots, books and a pencil cup */
    drum: (p, b) => setBack(() => { const m = (p.x0 + p.x1) / 2, w = (p.x1 - p.x0) / 2; poly([[X(m - w), Y(p.h)], [X(m + w), Y(p.h)], [X(m + w), Y(b + 2)], [X(m), Y(b - 3)], [X(m - w), Y(b + 2)]], '#d9d4c8', K, 1.2); for (let h = b + 5; h < p.h - 4; h += 7) for (let x = m - w + 5; x < m + w - 3; x += 7) ell(x, h, 2.2, 2.2, '#8d877a', null); ell(m, p.h, w, 5, '#eceae2'); box(m - 11, p.h + 5, m + 7, p.h, '#33565e', 10); box(m + 6, p.h + 13, m + 13, p.h, '#56636a', 6); }),
    desk: (p, b) => setBack(() => { box(p.x0 + 2, p.h - 5, p.x1 - 2, b, '#4b5054', 28); front(p.x0 + 6, p.h - 7, p.x1 - 36, b, '#33373b', 28); for (const [h1, h0] of [[p.h - 8, b + 42], [b + 39, b + 8]]) { front(p.x1 - 32, h1, p.x1 - 6, h0, '#5b6165', 28); front(p.x1 - 25, h1 - 6, p.x1 - 13, h1 - 8, '#d9dee0', 28, null); } box(p.x0, p.h, p.x1, p.h - 5, '#5f656a', 32); }),
    /* an office chair with a mesh back, on a star base with casters */
    chair: (p, b) => { const m = X((p.x0 + p.x1) / 2), f = Y(b); g.strokeStyle = IR; g.lineWidth = 3; for (const [d, e] of [[-15, 1], [15, 1], [-7, 5], [8, 5]]) { g.beginPath(); g.moveTo(m, f - 9); g.lineTo(m + d, f + e - 3); g.stroke(); ell((p.x0 + p.x1) / 2 + d, b - e + 1, 2.6, 2.6, IR, null); } g.lineWidth = 4; g.beginPath(); g.moveTo(m, f - 8); g.lineTo(m, Y(p.h - 6)); g.stroke();
      const l = X(p.x0), y = Y(p.h); poly([[l - 10, y - 46], [l + 1, y - 42], [l + 5, y], [l - 6, y - 4]], 'rgba(31,43,51,.55)', IR, 2.4); box(p.x0, p.h, p.x1, p.h - 8, '#3c4449', 24); },
    /* a long wooden shelf with books and a trailing plant */
    bookshelf: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, p.h - 5, '#9a6b45', 26); ['#5f7f8e', '#d9cdb8', '#a8573f', '#e6dcc0', '#56636a', '#c9a35c'].forEach((c, i) => box(p.x0 + 24 + i * 5.5, p.h + 20 + i * 5 % 7, p.x0 + 29 + i * 5.5, p.h, c, 10)); trail(p.x0 + 8, p.h + 10, 22); box(p.x0 + 2, p.h + 12, p.x0 + 14, p.h, '#8a7a68', 8); }),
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
      else { trail(p.x0 + 4, p.h + 8, 40); box(p.x0 + 1, p.h + 11, p.x0 + 12, p.h, '#f3f2ec', 6); box(p.x0 + 26, p.h + 12, p.x0 + 33, p.h, IR, 5); g.strokeStyle = IR; g.lineWidth = 1.2; for (const d of [-5, -1, 4]) { g.beginPath(); g.moveTo(X(p.x0 + 29), Y(p.h + 12)); g.lineTo(X(p.x0 + 29 + d), Y(p.h + 28)); g.stroke(); } } }),
    /* a steel fridge built in under a white cabinet */
    fridge: (p, b) => setBack(() => { const top = b + 112, m = (p.x0 + p.x1) / 2 + 2; box(p.x0, p.h, p.x1, b, '#eef0ee', 30); front(p.x0 + 3, p.h - 3, p.x1 - 2, top + 2, '#fbfbf7', 30); front(p.x0 + 3, top, p.x1 - 2, b + 5, '#aab4b8', 30);
      front(m - .8, top, m + .8, b + 36, IR, 30, null); front(p.x0 + 3, b + 36, p.x1 - 2, b + 34.5, IR, 30, null);
      for (const d of [-5, 3]) front(m + d, top - 14, m + d + 2, b + 48, '#4b585e', 30, null); front(p.x0 + 8, b + 30, p.x1 - 7, b + 28, '#4b585e', 30, null); }),
    /* one floating steel shelf with a few white bowls */
    kshelf: (p, b) => setBack(() => { box(p.x0, p.h, p.x1, p.h - 5, '#9aa5a9', 26); for (const k of [0, 5, 10]) box(p.x0 + 44, p.h + k + 5, p.x0 + 62, p.h + k, '#fbfbf7', 10); }),
    /* an island of white stone with a blue front, and a sink with a tall tap */
    island: (p, b) => { g.save(); g.translate(-10, -3); box(p.x0, p.h, p.x1, b, '#f0f1ee', 26); front(p.x0 + 8, p.h - 6, p.x1 - 8, b, '#6f8596', 26); 
      const s = (p.x0 + p.x1) / 2; poly([[X(s) - 12, Y(p.h) - 2.5], [X(s) + 14, Y(p.h) - 2.5], [X(s) + 22, Y(p.h) + 1], [X(s) - 4, Y(p.h) + 1]], '#b9c4c6', K, 1); g.strokeStyle = '#7f8d93'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(X(s) + 8, Y(p.h)); g.lineTo(X(s) + 8, Y(p.h + 20)); g.quadraticCurveTo(X(s) + 7, Y(p.h + 29), X(s) + 1, Y(p.h + 27)); g.quadraticCurveTo(X(s) - 3, Y(p.h + 25), X(s) - 3, Y(p.h + 17)); g.stroke(); g.restore(); },
    /* black wire bar stools, standing at the near side of the island */
    stool: (p, b) => { const l = X(p.x0), r = X(p.x1), y = Y(p.h), f = Y(b); g.strokeStyle = IR; g.lineWidth = 2; for (const [dx, dy] of [[-5, -3], [0, 3]]) { g.beginPath(); g.moveTo(l + 4 + dx, y); g.lineTo(l + dx - 1, f + dy); g.lineTo(r + dx + 1, f + dy); g.lineTo(r - 4 + dx, y); g.stroke(); } g.lineWidth = 1.5; g.beginPath(); g.moveTo(l + 1, y + 30); g.lineTo(r - 1, y + 30); g.stroke();
      poly([[l - 6, y - 3], [r - 6, y - 3], [r + 1, y + 2], [l + 1, y + 2]], '#3c4a52', IR, 2); poly([[l + 2, y + 1], [r - 1, y + 1], [r + 1, y - 15], [l, y - 15]], 'rgba(31,43,51,.35)', IR, 2); g.lineWidth = .9; for (let x = l + 4; x < r - 1; x += 4) { g.beginPath(); g.moveTo(x, y - 14); g.lineTo(x, y); g.stroke(); } for (const d of [-10, -5]) { g.beginPath(); g.moveTo(l + 1, y + d); g.lineTo(r, y + d); g.stroke(); } },
    leather: (p, b) => { box(p.x0, p.h, p.x1, b + 10, '#b5713f'); box(p.x1 - 10, b + 72, p.x1, b + 10, '#c07c47', 30); for (const x of [p.x0 + 6, p.x1 - 4]) box(x, b + 10, x + 3, b - 2, IR, 4); },
    coffee: (p, b) => { for (const x of [p.x0 + 2, p.x0 + 16, p.x1 - 8, p.x1 + 8]) poly([[X(x), Y(p.h)], [X(x) + 3, Y(p.h)], [X(x) + 3, Y(b) + 4], [X(x), Y(b) + 4]], IR, null); box(p.x0, p.h, p.x1, p.h - 7, '#a9754c', 34); },
    sofa: (p, b) => { box(p.x0 + 2, b + 68, p.x1, b + 30, '#c3c6c3', 14); box(p.x0, p.h, p.x1, b + 4, '#d9dad6', 36); for (const k of [1, 2]) { const x = p.x0 + (p.x1 - p.x0) * k / 3; front(x, p.h - 2, x + 1.5, b + 6, '#a9adab', 36, null); } for (const x of [p.x0 + 14, p.x0 + 52]) box(x, b + 60, x + 24, b + 37, '#aeb3b2', 8); },
  };
  /* a bed seen from its foot: headboard at the back wall, two pillows side by side, and a throw across the end nearest the player */
  function footBed(p, b, c) { const at = (t, f) => { g.save(); g.translate(t, t / 3); f(); g.restore(); }, m = (p.x0 + p.x1) / 2;
    at(-21, () => box(p.x0 - 2, p.h + 26, p.x1 + 2, b, c.head, 6));
    at(5, () => { box(p.x0, p.h - 16, p.x1, b + 4, c.frame, 50); box(p.x0 + 2, p.h, p.x1 - 2, p.h - 16, '#fbfbf7', 50); });
    [[p.x0 + 8, m - 3], [m + 3, p.x1 - 8]].forEach(([a, z], i) => at(-10, () => box(a, p.h + 10, z, p.h, c.pillows[i], 16)));
    if (c.front) at(-3, () => box(m - 14, p.h + 13, m + 16, p.h, c.front, 10));
    at(21, () => box(p.x0 + 1, p.h + 2, p.x1 - 1, p.h - 14, c.throwc, 18)); }
  /* the loft bedroom: a white wall with a ladder shelf, a black reading lamp, a wall hanging, a picture, a paddle and a striped rug */
  const loftRoom = () => {
    const W1 = '#f1f0ea';
    for (const x of [826, 866]) poly([[X(x) - 12, Y(TWO) - 4], [X(x) - 6, Y(TWO) - 4], [X(x) - 14, Y(TWO + 156) - 4], [X(x) - 19, Y(TWO + 156) - 4]], W1, K, 1.1);
    for (const [h, x1] of [[TWO + 40, 898], [TWO + 80, 884], [TWO + 122, 868]]) { box(826, h, x1, h - 5, W1, 22); }
    const books = (x, h, n) => ['#c0574a', '#5f98a0', '#d9b35c', '#56636a', '#e6dcc0', '#74885f', '#a8573f'].slice(0, n).forEach((c, i) => front(x + i * 5, h + 18 + i * 5 % 7, x + 4 + i * 5, h, c, 14));
    books(826, TWO + 80, 5); books(826, TWO + 122, 6); box(828, TWO + 14, 852, TWO, '#2b353b', 14); box(830, TWO + 22, 850, TWO + 14, '#3f8fb0', 12); box(834, TWO + 27, 848, TWO + 22, '#e8c93f', 8);
    /* a black lamp on an arm from the wall, with its cord hanging down */
    P(966, TWO + 104, 972, TWO + 92, IR, null); g.strokeStyle = IR; g.lineWidth = 2.6; g.beginPath(); g.moveTo(X(969) - 30, Y(TWO + 98) - 10); g.lineTo(X(953) - 30, Y(TWO + 102) - 10); g.stroke(); ell(953 - 30, TWO + 98 + 10, 8, 8, '#1f2b33'); g.lineWidth = 1; g.beginPath(); g.moveTo(X(969) - 30, Y(TWO + 92) - 10); g.lineTo(X(970) - 30, Y(TWO + 2) - 10); g.stroke();
    P(986, TWO + 132, 1016, TWO + 129, '#a9754c'); ['#2d4a6e', '#d9d4c8', '#56636a', '#e6dcc0', '#2d4a6e'].forEach((c, i) => P(988 + i * 5.5, TWO + 129, 992 + i * 5.5, TWO + 100 + i * 7 % 13, c, K, .8));
    P(1032, TWO + 136, 1084, TWO + 98, '#c9d0d3'); P(1036, TWO + 132, 1080, TWO + 102, '#fbfbf7', null); P(1038, TWO + 120, 1078, TWO + 104, '#3f6f8f', null);
    const x = X(1150) - 30; poly([[x - 2, Y(TWO + 142)], [x + 2, Y(TWO + 142)], [x + 2, Y(TWO + 74)], [x - 2, Y(TWO + 74)]], '#b98a5a', K, 1); poly([[x - 2, Y(TWO + 74)], [x + 2, Y(TWO + 74)], [x + 9, Y(TWO + 60)], [x + 8, Y(TWO + 42)], [x - 8, Y(TWO + 42)], [x - 9, Y(TWO + 60)]], '#b98a5a', K, 1.1);
    const rug = (a, z, c, o) => poly([[X(a) - 16, Y(TWO) - 5], [X(z) - 16, Y(TWO) - 5], [X(z) + 16, Y(TWO) + 6], [X(a) + 16, Y(TWO) + 6]], c, o, 1);
    poly([[X(782) - 30, Y(TWO) - 10], [X(1176) - 30, Y(TWO) - 10], [X(1176) + 30, Y(TWO) + 10], [X(782) + 30, Y(TWO) + 10]], '#b98d5c', K, 1.2); rug(930, 1130, '#c9c6bd', K); for (let a = 940; a < 1120; a += 24) rug(a, a + 10, '#8f8a7e', null);
  };
  function paint(L) {
    const flat = layer(L), W = L.w - L.left, R = 1576, ROOF = 742;
    const put = (b, a, z) => { for (const p of L.plats.map(p => ({ ...p, h: FLOOR - p.y })).filter(p => LOOK[p.look] && p.h > b && p.h < b + 190 && p.x0 >= a && p.x1 <= z).sort((p, q) => (p.look === 'stool') - (q.look === 'stool') || q.x0 - p.x0)) LOOK[p.look](p, b); };
    /* a stormy evening over the town, and the street */
    const sky = g.createLinearGradient(0, 0, 0, L.h); sky.addColorStop(0, '#2f4a64'); sky.addColorStop(1, '#3d5d78'); g.fillStyle = sky; g.fillRect(0, 0, W, L.h); for (const [x, y, a] of [[.16, 88, 70], [.45, 55, 55], [.9, 62, 60]]) { g.beginPath(); g.ellipse(W * x, y, a, 13, 0, 0, 7); g.fillStyle = '#46647e'; g.fill(); } city();
    poly([[0, Y(S) - 10], [W, Y(S) - 10], [W, L.h], [0, L.h]], '#4a5358', null); poly([[0, Y(S) + 12], [W, Y(S) + 12], [W, Y(S) + 17], [0, Y(S) + 17]], '#8b9391', null);
    /* rooms, from right to left, so that nearer walls cover what is behind them */
    room(782, R, ONE, UP, '#a3a8a8', '#b98d5c'); concrete(782, 1206, ONE, UP, '#a3a8a8'); P(812, UP, 1206, TWO, '#e9e7e1', null); courses(P, 1206, R, ONE, UP, '#93594a', '#734237');
    bathroom(); room(160, 480, ONE, 404, '#56697b', '#9a6640'); P(160, ONE + 9, 480, ONE, '#eceae2', K, 1);
    room(640, 770, TWO, 566, '#e3ded2', '#b98d5c'); room(160, 590, TWO, UP, '#bfb8aa', '#b98d5c');
    for (const [a, b] of [[1302, 1380], [1400, 1478], [1498, 1564]]) arched(a, b, ONE + 34, 532);
    poly([[X(R) - 30, Y(UP) - 12], [X(R) + 30, Y(UP) + 10], [X(R) + 30, Y(ONE) + 10], [X(R) - 30, Y(ONE) - 10]], '#7a473b', K, 1.2);
    for (const [h1, h0] of [[542, TWO + 4], [TWO - 10, ONE + 40]]) { poly([[X(R) - 16, Y(h1) - 5], [X(R) + 18, Y(h1) + 7], [X(R) + 18, Y(h0) + 7], [X(R) - 16, Y(h0) - 5]], '#27486a', IR, 3.5); g.strokeStyle = IR; g.lineWidth = 2; for (const f of [.33, .66]) { const h = h0 + (h1 - h0) * f; g.beginPath(); g.moveTo(X(R) - 16, Y(h) - 5); g.lineTo(X(R) + 18, Y(h) + 7); g.stroke(); } }
    duct(800, R + 4, 580); stairs(246, ONE); stairs(248, TWO, 1);
    /* openings of the vents that face us */
    for (const [x, h] of [[480, ONE + 8], [866, ONE + 148]]) hole(x, h + 14, h, SK, K, 1);
    { const x = 770, b = TWO; hole(x, b + 138, b, '#eeece4', K, 1); for (const [h1, h0] of [[112, 86], [66, 12]]) poly([[X(x) - 8, Y(b + h1) - 2.7], [X(x) + 22, Y(b + h1) + 7.3], [X(x) + 22, Y(b + h0) + 7.3], [X(x) - 8, Y(b + h0) - 2.7]], '#dcd8cc', '#8d8a80', 1); ell(x - 14, b + 76, 2.6, 2.6, '#ffd98c'); }
    /* the long side of the building */
    outer(130, ROOF, S - 6, '#6d4239'); g.strokeStyle = 'rgba(30,15,15,.28)'; g.lineWidth = 1; for (let h = S + 6; h < ROOF; h += 12) { g.beginPath(); g.moveTo(X(130) - 30, Y(h) - 10); g.lineTo(X(130) + 30, Y(h) + 10); g.stroke(); } for (const [h, c] of [[90, '#2c4a63'], [289, '#ffd98c'], [498, '#ffd98c'], [664, '#2c4a63']]) hole(130, h + 62, h, c);
    /* home office: a map on the wall, a rug, and a computer and a lamp on the desk */
    P(228, ONE + 142, 262, ONE + 94, IR); P(231, ONE + 139, 259, ONE + 97, '#e4dcc6', null);
    g.strokeStyle = '#8b7f68'; g.lineWidth = 1; for (const [a, b, c, d] of [[233, 134, 257, 104], [235, 102, 254, 136], [232, 120, 258, 116]]) { g.beginPath(); g.moveTo(X(a) - 30, Y(ONE + b) - 10); g.lineTo(X(c) - 30, Y(ONE + d) - 10); g.stroke(); }
    poly([[X(262) - 14, Y(ONE) - 5], [X(430) - 14, Y(ONE) - 5], [X(430) + 14, Y(ONE) + 6], [X(262) + 14, Y(ONE) + 6]], '#b9ad9c', K, 1); put(ONE, 190, 480);
    { const [a, , y] = L.laptop, h = FLOOR - y, l = X(a) - 6; box(a + 8, h + 9, a + 22, h + 3, '#c9d0d3', 8); poly([[l, Y(h + 41)], [l + 40, Y(h + 41)], [l + 40, Y(h + 6)], [l, Y(h + 6)]], '#d9dee0', K, 1.2); g.fillStyle = '#cfe5e8'; g.fillRect(l + 2, Y(h + 39), 36, 28); poly([[l + 2, Y(h) - 3], [l + 28, Y(h) - 3], [l + 34, Y(h)], [l + 8, Y(h)]], '#eef0ee', K, .8);
      const q = X(345); ell(345, h + 4, 8, 2.4, IR); g.strokeStyle = IR; g.lineWidth = 2; g.beginPath(); g.moveTo(q, Y(h + 4)); g.lineTo(q - 3, Y(h + 27)); g.lineTo(q + 4, Y(h + 34)); g.stroke(); glow(355, h + 20, 16, 14); poly([[q + 2, Y(h + 37)], [q + 8, Y(h + 35)], [q + 14, Y(h + 26)], [q + 2, Y(h + 28)]], IR, IR, 1); }
    poly([[X(728) - 6, Y(ONE) - 2], [X(796) - 6, Y(ONE) - 2], [X(796) + 14, Y(ONE) + 5], [X(728) + 14, Y(ONE) + 5]], '#cdb894', K, 1); put(ONE, 590, 866);
    /* kitchen, under the loft */
    kitchen(); put(ONE, 976, 1200);
    /* living room */
    rod(1216, 1574, ONE + 336); drape(1244, 25, ONE + 3, 548); drape(1360, 13, ONE + 3, 548); drape(1458, 13, ONE + 3, 548); drape(1550, 12, ONE + 3, 548);
    poly([[X(1306) - 16, Y(ONE) - 6], [X(1566) - 16, Y(ONE) - 6], [X(1566) + 18, Y(ONE) + 7], [X(1306) + 18, Y(ONE) + 7]], '#6f777b', K, 1); put(ONE, 1290, 1576);
    /* upstairs */
    guestRoom(); for (const h of [TWO + 160, TWO + 8]) hole(590, h + 14, h, SK, K, 1); put(TWO, 190, 590);
    closet(); put(TWO, 670, 770);
    loftRoom(); put(TWO, 812, 1198);

    const front = layer(L);
    /* near halves of the walls between rooms: the same picture, cut out along the wall */
    for (const w of L.walls) if (/^wall|end wall/.test(w.use)) { g.save(); g.beginPath(); const y0 = w.y0 <= Y(618) ? Y(UP) : w.y0; g.moveTo(X(w.x0), y0); g.lineTo(X(w.x0) + 31, y0 + 10); g.lineTo(X(w.x0) + 31, w.y1 + 10); g.lineTo(X(w.x0), w.y1); g.clip(); g.drawImage(flat, 0, 0); g.restore(); }
    /* the sawn building. cut: from the left face of a wall to the right edge of its collision, less the 30 that the front is nearer */
    cut(130, UP + 24, 160, 190); for (const h of [289, 498]) cut(130, h + 62, 160, h, '#ffe9b8'); cut(R, UP + 24, R + 30, 190);
    cut(480, 404, 560, ONE); cut(866, 404, 946, ONE); cut(590, UP, 640, TWO); cut(770, UP, 782, TWO); cut(640, UP, 770, TWO + 138);
    cut(130, ONE, R + 30, ONE - 24); cut(160, TWO, 946, TWO - 24); cut(946, TWO, 1168, TWO - 18, IR); cut(130, UP + 24, R + 30, UP);
    /* floors above and below, and the condo next door */
    courses(F, 130, L.w, UP + 24, ROOF, '#6d4239', '#55332c'); courses(F, 130, L.w, S, 190, '#6d4239', '#55332c'); courses(F, R + 30, L.w, 190, UP + 24, '#6d4239', '#55332c');
    for (let x = 190, i = 0; x < L.w; x += 150, i++) { fwin(x, x + 84, 682, 726, i % 4 === 1); fwin(x, x + 84, 84, 164, [0, 1, 0, 0, 1, 0, 1, 0, 0, 1][i]); }
    poly([[X(122) - 30, Y(ROOF + 14) - 10], [W, Y(ROOF + 14) - 10], [W, Y(ROOF + 14) + 10], [X(122) + 30, Y(ROOF + 14) + 10]], '#8b9598', K, 1.3); F(122, ROOF + 14, L.w, ROOF, '#a79f95'); tower(1386, ROOF + 14);
    iron(800, 1164, TWO);
    /* where a vent comes out on the far side of a wall: a dark mouth in a thin flange, with its cover hanging open */
    for (const [x, h, low] of [[560, ONE + 8, 1], [946, ONE + 148], [782, TWO + 160], [640, TWO + 8, 1]]) { const a = X(x) + 30, t = Y(h + 14) + 10, b = Y(h) + 10; poly([[a - 12, t], [a, t], [a, b], [a - 12, b]], SK, null); for (const y of [t - 7, b - 1]) poly([[a, y], [a + 3, y], [a + 3, y + 8], [a, y + 8]], '#dfe8e6', K, 1.1); if (low) poly([[a + 3, t - 7], [a + 7, t - 7], [a + 12, t - 24], [a + 8, t - 24]], '#c9d4cf', K, 1.1); else poly([[a + 3, b + 7], [a + 7, b + 7], [a + 12, b + 24], [a + 8, b + 24]], '#c9d4cf', K, 1.1); }
    return { flat, front };
  }
  /* a vent, seen once the cat is in it. The front of the wall fades (a: 0 to 1) to show it from end to end */
  const way = (c, w, a) => { c.save(); c.globalAlpha = a; for (const [e, col] of [[4, K], [3, '#c9d4cf'], [0, SK]]) for (const [x0, y0, x1, y1] of w.parts) { c.fillStyle = col; c.fillRect(x0 - e, y0 - e, x1 - x0 + 2 * e, y1 - y0 + 3 + 2 * e); } c.fillStyle = '#274852'; for (const [x0, y0, x1, y1] of w.parts) for (let q = x0 + 12; q < x1 - 6; q += 20) c.fillRect(q, y0, 2, y1 - y0 + 3); c.restore(); };
  return { paint, way, K };
})();
