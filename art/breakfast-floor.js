// A single world-space grid crosses both painted panels. Clip it against
// the feet and toe kicks only after determining the row and column.
module.exports = function floor(rgb) {
  // The threshold belongs to both rooms. Replace the old painted wedge
  // down to the nosing, including the sliver below the architrave.
  const put=(x,y,color,amount=1)=>{
    const i=3*(1696*y+x);
    for(let c=0;c<3;c++)rgb[i+c]=Math.round(rgb[i+c]*(1-amount)+color[c]*amount);
  };
  const boundary=d=>518+Math.floor(d*1.65);
  const sill=[[83,50,39],[136,82,49],[190,135,80],[200,147,88],[165,106,65],[111,73,51]];
  for(let y=414;y<=440;y++){
    const d=y-414, end=boundary(d), start=Math.max(482,Math.ceil(443+d*1.68));
    for(let x=start;x<end;x++){
      if(y<=417&&x<=516)continue;
      const u=x-end, row=Math.floor(d/7), v=d%7;
      const seam=(u+178+row*43)%97;
      const grain=5*Math.sin(.17*x+4*y)+3*Math.cos(.36*x+y)+3*Math.sin(y*39+x*.05);
      const shade=Math.min(1,d/15)*23-15*Math.exp(-Math.abs(x-514)/12);
      const l=grain+shade+(v===0||seam<2?-28:v===1?10:0)+[0,9,-3,6][row];
      const oak=[110+l,57+l*.72,40+l*.54];
      put(x,y,u>=-6?sill[u+6]:oak,Math.min(1,(x-start+1)/9));
    }
  }
  // Continuous cutaway trim with one datum and regular board joints.
  // Leave the overhanging rug and the end posts in front.
  for(let y=441;y<=449;y++)for(let x=51;x<=1684;x++){
    if(x>=192&&x<=485&&y<=444)continue;
    const j=x>1670?2:(x-51)%51;
    const light=[-36,68,32,7,2,0,-3,-8,-21][y-441]+(j===0?-36:j===1?16:0)
      +3*Math.sin(x*.14+y)+2*Math.sin(x*2.6);
    put(x,y,[136+light,93+light,89+light*.84]);
  }
  // Left, right, first exposed floor pixel, depth of contact shadow.
  const objects = [
    [589,595,418,4],[601,607,425,5],[615,621,418,4],[628,634,423,4],
    [646,654,426,6],[725,732,419,5],[738,747,426,6],
    [783,1023,421,6],[1024,1027,416,3],[1034,1042,424,4],[1047,1053,418,3],
    [1059,1065,424,4],[1071,1143,422,6],[1144,1172,422,5],[1182,1292,422,6],
    [1340,1346,419,4],[1352,1361,427,5],[1391,1412,424,5],
    [1432,1439,419,4],[1443,1451,427,5],[1453,1460,422,4],
    [1469,1477,425,4],[1484,1489,418,3],[1495,1503,425,4],[1566,1629,423,7]
  ];
  for(let y=414;y<=440;y++){
    const dy=y-414, row=Math.floor(dy/9), v=dy%9;
    const left=boundary(dy), right=Math.min(1661,1602+3*dy);
    for(let x=left;x<right;x++){
      const u=x-left, col=Math.floor(u/34), h=u%34;
      const cream=(row+col)%2===0;
      let shadow=Math.max(.28*Math.exp(-dy/3),.37*Math.exp(-(right-x)/11),.25*Math.exp(-u/7));
      let hidden=false;
      for(const [a,b,base,depth] of objects){
        if(x>=a&&x<=b&&y<base){hidden=true;break;}
        const dist=Math.max(a-x,0,x-b);
        if(dist<22)shadow=Math.max(shadow,.5*Math.exp(-dist/5-Math.max(0,y-base)/depth));
      }
      if(hidden || (x>=766+2*dy && x<783) || (x>=1065+dy&&x<1071) ||
         (x>=1173+dy&&x<1182) || (x>=1553+2*dy&&x<1566))continue;
      const tone=cream?[229,190,151]:[163,84,58];
      const grain=4*Math.sin(x*.47+y*2)+3*Math.cos(x*1.7+y*4)+4*Math.sin(col*31+row);
      const edge=(v===0||h<2)?-28:(v===1||h===2)?15:v===8?-10:0;
      const k=3*(1696*y+x);
      for(let c=0;c<3;c++){
        const pigment=tone[c]+grain+edge;
        rgb[k+c]=Math.round(pigment*(1-shadow)+[53,38,47][c]*shadow);
      }
    }
  }
};
