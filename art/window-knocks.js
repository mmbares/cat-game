// The nine Level 2 knock-off paintings are registered in this exact order.
// Keep each original sprite rectangle and floor anchor. The generated atlas
// has three columns and three rows of isolated prop paintings.
module.exports=function({convert,sheet,index}){
  const N=418, W=3*N, SH=720;
  const source=convert('art/window-knocks.png -depth 8 rgba:-');
  if(source.length!==W*W*4)throw Error('Unexpected knock-off atlas dimensions');
  const names=['iron','soap','sock','pitcher','ketchup','can','pot','ball','gnome'];
  for(let i=0;i<names.length;i++){
    const name=names[i], [sx,sy,w,h]=index[name];
    const col=i%3*N, row=Math.floor(i/3)*N;
    const cell=Buffer.alloc(N*N*4);
    for(let y=0;y<N;y++){
      let s=4*((y+row)*W+col);
      source.copy(cell,y*N*4,s,s+N*4);
    }
    // Remove tiny transparent-matte fragments around the generated cutouts
    // without flattening the intentional holes in handles or the glass jug.
    // Use the largest connected silhouette at alpha > 45%.
    const seen=new Uint8Array(N*N), q=new Int32Array(N*N);
    let largest=[];
    for(let start=0;start<N*N;start++){
      if(seen[start]||cell[start*4+3]<115)continue;
      seen[start]=1;q[0]=start;
      let n=1;
      for(let k=0;k<n;k++){
        const p=q[k], x=p%N, y=(p/N)|0;
        for(const d of [[-1,0],[1,0],[0,-1],[0,1]]){
          const a=x+d[0],b=y+d[1];
          if(a<0||a>=N||b<0||b>=N)continue;
          const t=b*N+a;
          if(seen[t]||cell[t*4+3]<115)continue;
          seen[t]=1;q[n++]=t;
        }
      }
      if(n>largest.length)largest=Array.from(q.subarray(0,n));
    }
    if(largest.length<1000)throw Error('Missing sprite in atlas: '+name);
    const allowed=new Uint8Array(N*N);
    let x0=N,y0=N,x1=-1,y1=-1;
    for(const p of largest){
      const x=p%N,y=(p/N)|0;
      x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y);
      // One-pixel fringe preserves semitransparent edges, not noisy flecks.
      for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
        const xx=x+dx,yy=y+dy;
        if(xx>=0&&xx<N&&yy>=0&&yy<N)allowed[yy*N+xx]=1;
      }
    }
    for(let p=0;p<N*N;p++)if(!allowed[p])cell.fill(0,p*4,p*4+4);
    // Register against original gameplay cells, with the pot's original
    // one-pixel top margin. Resizing in premultiplied alpha keeps crisp
    // edges and preserves transparent handle holes.
    const top=name==='pot'?1:0;
    const cropW=x1-x0+1,cropH=y1-y0+1;
    const sprite=convert('-size '+N+'x'+N+' -depth 8 rgba:- -crop '+cropW+'x'+cropH+'+'+x0+'+'+y0+' +repage -filter Lanczos -resize '+w+'x'+(h-top)+'! -depth 8 rgba:-',cell);
    if(sprite.length!==w*(h-top)*4)throw Error('Bad registered sprite: '+name);
    for(let y=0;y<h;y++){
      const start=4*((sy+y)*SH+sx);
      sheet.fill(0,start,start+w*4);
      if(y>=top)sprite.copy(sheet,start,(y-top)*w*4,(y-top+1)*w*4);
    }
  }
};
