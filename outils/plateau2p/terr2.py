import cv2,numpy as np,json
S=cv2.imread('a34s.png')
isl34_=np.load('isl34.npy')
hsv=cv2.cvtColor(S,cv2.COLOR_BGR2HSV)
white=((hsv[:,:,1]<50)&(hsv[:,:,2]>195)).astype(np.uint8)*255
white=cv2.dilate(white,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); white[isl34_==0]=0
clean=cv2.inpaint(S,white,5,cv2.INPAINT_TELEA).astype(np.float32)
H,W=S.shape[:2]; ids=json.load(open('ids.json')); isl2=np.load('isl2c.npy'); isl34=np.load('isl34.npy')
b34=json.load(open('/tmp/p34new.json'))
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
em=np.zeros((H,W),np.uint8)
for r in b34['regions']:
  cv2.circle(em,P(r['tree']),40,1,-1)
  for s in r['slots']: x,y=P(s); cv2.rectangle(em,(x-29,y-29),(x+29,y+29),1,-1)
  for s in r['ruins']: cv2.circle(em,P(s),50,1,-1)
for n in b34['nests']: cv2.circle(em,P(n),40,1,-1)
PS=90; ST=56
win=np.hanning(PS+2)[1:-1].astype(np.float32); win=np.maximum(np.outer(win,win),1e-3)[:,:,None]
rng=np.random.default_rng(7)
OUT=np.zeros((H,W,3),np.float32)
for k,i in ids.items():
  V=cv2.erode((isl34==i).astype(np.uint8),el(31))
  bad=((V==0)|(em>0)).astype(np.float32)
  if k!='mountain':
    brown=((hsv[:,:,0]<22)&(hsv[:,:,1]>90)&(hsv[:,:,2]<150)).astype(np.float32)
    bad=bad+0.8*brown
  I=cv2.integral(bad)
  sumw=lambda y,x:I[y+PS,x+PS]-I[y,x+PS]-I[y+PS,x]+I[y,x]
  allc=[(sumw(y,x),y,x) for y in range(0,H-PS,6) for x in range(0,W-PS,6)]
  allc=[c for c in allc if c[0]<0.5*PS*PS]; allc.sort(); allc=allc[:250]; print(k,'worst bad frac %.2f'%(allc[-1][0]/PS/PS)); cand=[(y,x) for _,y,x in allc]
  print(k,len(cand))
  terr=np.zeros((H,W,3),np.float32); wsum=np.zeros((H,W,1),np.float32)
  T=cv2.dilate((isl2==i).astype(np.uint8),el(31))
  ys,xs=np.nonzero(T); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
  for cy in range(y0-PS//2,y1,ST):
    for cx in range(x0-PS//2,x1,ST):
      yy,xx=min(max(cy,0),H-PS),min(max(cx,0),W-PS)
      if T[yy:yy+PS,xx:xx+PS].sum()==0: continue
      sy,sx=cand[rng.integers(len(cand))]
      p=clean[sy:sy+PS,sx:sx+PS]
      if rng.random()<.5: p=p[:,::-1]
      if rng.random()<.5: p=p[::-1]
      terr[yy:yy+PS,xx:xx+PS]+=p*win; wsum[yy:yy+PS,xx:xx+PS]+=win
  q=terr/np.maximum(wsum,1e-6)
  Vin=(cv2.erode((isl34==i).astype(np.uint8),el(41))*(cv2.dilate(em,el(9))==0)).astype(np.float32)
  a=cv2.GaussianBlur(Vin,(0,0),6)[:,:,None]
  comb=clean*a+q*(1-a)
  OUT[T>0]=comb[T>0]
cv2.imwrite('terr.png',np.clip(OUT,0,255).astype(np.uint8))
cv2.imwrite('/tmp/terr.jpg',cv2.resize(np.clip(OUT,0,255).astype(np.uint8),None,fx=.45,fy=.45))
