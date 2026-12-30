// Restore the wall behind the china cupboard. Paint the four sashes before
// restoring foreground hardware. Only exposed glass contributes direct light.
module.exports = function windows(rgb, level) {
  const painted = Buffer.from(rgb), stride=1696;
  const {head,sill,rail,run,windows}=level.daylight;
  const offset=(x,y)=>3*(y*stride+x);
  const sample=(x,y)=>painted.subarray(offset(x,y),offset(x,y)+3);
  function put(x,y,c,a=1) {
    const i=offset(x,y);
    for(let j=0;j<3;j++) rgb[i+j]=Math.round(rgb[i+j]*(1-a)+c[j]*a);
  }
  // Clean wallpaper, sampled at the same height on the same wall.
  for(let y=122;y<=222;y++)for(let x=565;x<777;x++) {
    if(y>=220&&x<642)continue;
    put(x,y,sample(x+214,y),Math.min(1,(y-121)/5,(777-x)/12));
  }
  for(let y=134;y<204;y++)for(let x=686;x<742;x++)
    put(x+120,y,sample(x,y),Math.min(1,(x-686)/3,(742-x)/3,(y-134)/3,(204-y)/3));
  // Remove the highlight that was painted on the upstream side of the jamb.
  for(let x=65;x<86;x++)for(let y=192;y<317;y++)
    put(x,y,sample(x,134+(y-192)%52),Math.min(1,(y-191)/16,(317-y)/10));
  // Both the moulding and the muntins have a shaded return and a sunlit lip.
  const trim=['493137','86604e','ddb694','ffe0b7','c79472','ab795e','e5bd99','785140','4b3637','996b50'];
  const bars=['49343a','99684c','efc18a','ffe3b5','b78262','624039'];
  const color=s=>s.match(/../g).map(p=>parseInt(p,16));
  const profile=trim.map(color), muntin=bars.map(color);
  function cover(i,x,y) {
    if(i===1) return (y>=254&&y<=265)||(y>=231&&y<254&&[675,695,730,749,767].some(cx=>Math.hypot(x-cx,y-244)<10.7));
    if(i===2) return (y>=251&&y<=267)||(y>=233&&y<251&&x<=1060&&y>=243-10*Math.sqrt(Math.max(0,1-((x-1030)/32)**2)))||(x>=1055&&y>=265&&y<=288);
    if(i===3) return (y>=220&&y<=231)||(y<220&&[1318,1333,1398,1415].some(cx=>Math.abs(x-cx)<=2))||
      (y>=231&&((x>=1328&&x<=1354&&y<=270)||(x>=1359&&x<=1380&&y<=263)||(x>=1384&&x<=1408&&y<=272)));
    return false;
  }
  // The street is assembled from the panes of the painted rowhouse views.
  // Sample around old sash bars so that only the new continuous grid remains.
  function view(i,u,v) {
    let x=u,y=v;
    if(i===1)x=1-u;
    if(i===2)x=1-u;
    if(i===3&&v>.51)return sample(1324+Math.floor(u*79),274+Math.floor((v-.49)*88));
    if(i===1&&v>.51)return sample(668+Math.floor(u*93)+(u>.5?6:0),270+Math.floor((v-.51)*99));
    if(i===2&&v>.59)return sample(1007+Math.floor(u*51),275+Math.floor((v-.59)*104));
    const px=x<.5?97+Math.floor(x*80):145+Math.floor((x-.5)*74);
    const py=y<.5?205+Math.floor(y*90):258+Math.floor((y-.5)*118);
    return sample(px,py);
  }
  windows.forEach(([a,b],i)=>{
    const l=a-level.left,r=b-level.left,mid=(l+r)/2;
    for(let y=head;y<sill;y++)for(let x=l;x<r;x++){
      const d=Math.min(x-l,r-1-x,y-head,sill-1-y);
      let c;
      if(d<10)c=profile[d];
      else if(y>=rail-3&&y<rail+3)c=muntin[y-rail+3];
      else if(x>=mid-3&&x<mid+3)c=muntin[x-mid+3];
      else c=view(i,(x-l-10)/(r-l-20),(y-head-10)/(sill-head-20));
      put(x,y,c);
      if(cover(i,x,y)) put(x,y,sample(x,y));
    }
    for(let y=0;y<7;y++)for(let x=l-3;x<r+3;x++)
      put(x,sill+y,profile[[3,2,6,4,5,1,0][y]],(x<l-1||x>=r+1) ? .75 : 1);
    if(i===1) for(let y=333;y<338;y++)for(let x=l-4;x<=r+3;x++)put(x,y,sample(x,339));
    // The brass spout is in front of the sill, including its curved tip.
    if(i===2)for(let x=990;x<=998;x++)for(let y=322;y<=331;y++){
      if((x<996&&y<327)||(x>=994&&y>=325&&y<331))put(x,y,sample(x,y));
    }
    // Parallel rays travel down and right. Integrate the open parts of the
    // glass along each ray. Shelf, towels and grille cast their own shadows.
    for(let y=head+10;y<=(i===0?431:440);y++)for(let x=l+10;x<r+237;x++){
      if(x<r&&y<sill+7)continue;
      let n=0;
      for(let sx=l+11;sx<r-10&&sx<x;sx+=2){
        const sy=Math.round(y-(x-sx)/run);
        if(sy<head+10||sy>=sill-10||Math.abs(sx-mid)<4||Math.abs(sy-rail)<4||cover(i,sx,sy))continue;
        n++;
      }
      if(!n)continue;
      const strength=Math.min(1,n/27)*Math.min(1,((i===0?432:445)-y)/7);
      const dapples=.82+.12*Math.cos(x*.19+y*.07)+.06*Math.sin(x*.6-y*.49);
      put(x,y,[255,211,129],strength*dapples*(y>=414&&i>0?.41:y>410?.31:.155));
    }
  });
};
