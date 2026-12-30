"""The near halves of things the cat sits in, for Breakfast time and Over the rooftops: python3 art/near.py -> level1/near.png, page/near.png
They are cut out of the finished pictures, so run this again after home.png or town.png has changed. The game draws them over the cat while it sits
between the arms or the end boards, but not while it walks past in front (see lane in near.js). Curtain call and Behind the walls paint their own.
The shapes are in level positions."""
import cv2,numpy as np,sys
THINGS={
 'level1':('home.png',-36,{
  'left arm of the couch':[(316,376),(322,376),(337,381),(338,387),(336,396),(334,422),(319,422),(319,398),(314,390)],
  'right arm of the couch':[(424,376),(432,376),(444,382),(445,390),(444,398),(442,422),(429,422),(429,398),(424,390)]}),
 'page':('town.png',-96,{
  'left arm of the armchair':[(313,866),(317,861),(331,861),(333,866),(333,902),(333,931),(319,931),(319,906),(313,898)],
  'right arm of the armchair':[(376,866),(380,862),(389,862),(393,868),(393,931),(377,931)],
  'headboard post':[(359,466),(362,463),(367,463),(369,466),(369,575),(358,576),(358,472)],
  'footboard post':[(530,507),(539,507),(539,575),(530,576)]}),
}
names = sys.argv[1:] or list(THINGS)
if any(n not in THINGS for n in names): raise SystemExit("Usage: python art/near.py [level1|page]")
for folder in names:
    pic,left,parts=THINGS[folder]
    im=cv2.imread(f'{folder}/{pic}'); m=np.zeros(im.shape[:2],np.uint8)
    for p in parts.values(): cv2.fillPoly(m,[np.array([(x-left,y) for x,y in p])],255)
    q=np.dstack([im,m]); q[m==0]=0; cv2.imwrite(f'{folder}/near.png',q); print(folder,int((m>0).sum()))
