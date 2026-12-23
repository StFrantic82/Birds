import cv2,numpy as np,json
from skimage.segmentation import watershed
S=cv2.imread('a34s.png'); BG=cv2.imread('bg.png').astype(np.float32); B2=cv2.imread('/home/claude/birds/board2p.jpg')
H,W=S.shape[:2]
b34=json.load(open('/tmp/p34new.json')); b2=json.load(open('/tmp/p2.json')); ids=json.load(open('ids.json'))
isl2=np.load('isl2.npy'); isl34=np.load('isl34.npy')
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
# --- 1. clean pictogram bumps
picto2={'meadow':(818,216),'desert':(1684,827),'marsh':(318,749),'mountain':(1524,1062),'tundra':(633,1207),'jungle':(1724,138)}
for k,i in ids.items():
  m=(isl2==i).astype(np.uint8); mo=cv2.morphologyEx(m,cv2.MORPH_OPEN,el(91))
  d=np.zeros_like(m); cv2.circle(d,picto2[k],95,1,-1)
  m=np.where(d>0,mo,m); isl2[(isl2==i)&(m==0)]=0
np.save('isl2c.npy',isl2)
# --- 2. clean 3-4 terrain
em=np.zeros((H,W),np.uint8)
for r in b34['regions']:
  cv2.circle(em,P(r['tree']),36,255,-1)
  for s in r['slots']: x,y=P(s); cv2.rectangle(em,(x-23,y-23),(x+23,y+23),255,-1)
  for s in r['ruins']: cv2.circle(em,P(s),42,255,-1)
for n in b34['nests']: cv2.circle(em,P(n),38,255,-1)
hsv=cv2.cvtColor(S,cv2.COLOR_BGR2HSV)
white=((hsv[:,:,1]<50)&(hsv[:,:,2]>195)).astype(np.uint8)*255
white=cv2.dilate(white,el(7)); white[isl34==0]=0
em=cv2.bitwise_or(em,white)
clean=cv2.inpaint(S,em,7,cv2.INPAINT_TELEA)
cv2.imwrite('clean34.png',clean)
terr=np.zeros_like(S)
for k,i in ids.items():
  V=cv2.erode((isl34==i).astype(np.uint8),el(45))
  T=cv2.dilate((isl2==i).astype(np.uint8),el(25))
  dist,lab=cv2.distanceTransformWithLabels((1-V),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
  zy,zx=np.nonzero(V==1)  # zero pixels of (1-V) in raster order
  ys,xs=np.nonzero(T)
  L=lab[ys,xs]-1; qy,qx=zy[L],zx[L]
  sy=np.clip(2*qy-ys,0,H-1); sx=np.clip(2*qx-xs,0,W-1)
  ok=V[sy,sx]==1; sy=np.where(ok,sy,qy); sx=np.where(ok,sx,qx)
  terr[ys,xs]=clean[sy,sx]
cv2.imwrite('terr.png',terr)
# --- 3. regions by watershed on path-likeness
pd=np.load('pathd.npy'); pathness=np.exp(-(pd/16)**2).astype(np.float32); pathness=cv2.GaussianBlur(pathness,(0,0),3)
mk=np.zeros((H,W),np.int32)
for r in b2['regions']:
  for p in [r['tree']]+r['slots']+r['ruins']: cv2.circle(mk,P(p),10,r['id'],-1)
mk[cv2.dilate((isl2==0).astype(np.uint8),el(3))>0]=999
lab=watershed(pathness,mk)
np.save('regions.npy',lab)
