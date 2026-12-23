import cv2,numpy as np,json
from skimage.segmentation import watershed
B=cv2.imread('/home/claude/birds/board2p.jpg'); H,W=B.shape[:2]
b=json.load(open('/tmp/p2.json'))
hsv=cv2.cvtColor(B,cv2.COLOR_BGR2HSV)
# water: cyan hue ~ 85-100 (opencv), sat>60
water=((hsv[:,:,0]>=78)&(hsv[:,:,0]<=105)&(hsv[:,:,1]>70)).astype(np.uint8)
water=cv2.morphologyEx(water,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
land=1-water
n,lab,st,cen=cv2.connectedComponentsWithStats(land)
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
isl={}
for r in b['regions']:
  for p in [r['tree']]+r['slots']:
    x,y=P(p); l=lab[y,x]
    isl.setdefault(r['island'],set()).add(l)
print({k:list(v) for k,v in isl.items()})
mask=np.zeros((H,W),np.uint8); ids={}
for i,(k,v) in enumerate(sorted(isl.items())):
  for l in v:
    if l: mask[lab==l]=i+1
  ids[k]=i+1
# fill holes per island
out=np.zeros_like(mask)
for k,i in ids.items():
  m=(mask==i).astype(np.uint8)
  m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
  ff=np.pad(m,1); h,w=ff.shape; fm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,fm,(0,0),2); m=(ff[1:-1,1:-1]!=2).astype(np.uint8)
  out[m>0]=i
np.save('isl2.npy',out); json.dump(ids,open('ids.json','w'))
vis=B.copy(); vis[out==0]//=3
cv2.imwrite('/tmp/isl2.jpg',cv2.resize(vis,None,fx=.45,fy=.45))
