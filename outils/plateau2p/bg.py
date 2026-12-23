import cv2,numpy as np,json
S=cv2.imread('a34s.png'); H,W=S.shape[:2]
b=json.load(open('/tmp/p34new.json')); isl34=np.load('isl34.npy')
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
rm=(isl34>0).astype(np.uint8)
rm=cv2.dilate(rm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(71,71)))
acc=rm.copy()
for k in range(0,130,6): acc|=np.roll(rm,k,axis=0)
rm=acc
past={'meadow':(489,547),'jungle':(1753,518),'marsh':(326,731),'desert':(1968,661),'mountain':(1349,1383),'tundra':(967,1272)}
for p in past.values(): cv2.circle(rm,p,75,1,-1)
prot=np.zeros_like(rm)
for f in b['flock']: cv2.circle(prot,P(f),70,1,-1)
C=(int(.398*W),int(.503*H)); cv2.circle(prot,C,292,1,-1)
yy,xx=np.mgrid[0:H,0:W]; rr=np.hypot(xx-C[0],yy-C[1])
hs=cv2.cvtColor(S,cv2.COLOR_BGR2HSV); arr=((hs[:,:,1]<45)&(hs[:,:,2]>195)&(rr>250)&(rr<430)).astype(np.uint8)
arr=cv2.morphologyEx(arr,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); arr=cv2.dilate(arr,np.ones((11,11),np.uint8))
prot|=arr
prot[:,2540:]=1
for c in b['cards']: x,y=P(c); cv2.rectangle(rm,(x-110,y-167),(x+110,y+167),1,-1)
for p in [(1422,289),(2367,44),(2333,711),(1440,230)]: cv2.circle(rm,p,70,1,-1)
hs2=cv2.cvtColor(S,cv2.COLOR_BGR2HSV); wh=((hs2[:,:,1]<40)&(hs2[:,:,2]>215)).astype(np.uint8); wh[:,2540:]=0
rm|=cv2.dilate(wh,np.ones((15,15),np.uint8))
rm[prot>0]=0
np.save('rm.npy',rm)
f=6; s=cv2.resize(S,(W//f,H//f),interpolation=cv2.INTER_AREA); m=cv2.resize(rm,(W//f,H//f),interpolation=cv2.INTER_NEAREST)
m=cv2.dilate(m,np.ones((3,3),np.uint8))
inp=cv2.inpaint(s,m*255,12,cv2.INPAINT_TELEA)
inp=cv2.GaussianBlur(inp,(0,0),8)
up=cv2.resize(inp,(W,H),interpolation=cv2.INTER_CUBIC)
rng=np.random.default_rng(3); N=np.zeros((H,W),np.float32)
for sc,amp in [(160,1),(80,.5),(40,.25),(20,.12)]:
  n=rng.standard_normal((H//sc+2,W//sc+2)).astype(np.float32); N+=amp*cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
N=(N-N.mean())/N.std(); cloud=np.clip((N-0.3)*0.6,0,1)[:,:,None]
up=up.astype(np.float32); up=up*(1-cloud*0.45)+np.float32([235,232,225])*cloud*0.45
T=0
alpha=cv2.GaussianBlur(rm.astype(np.float32),(0,0),10)[:,:,None]
bg=S.astype(np.float32)*(1-alpha)+(up.astype(np.float32)+T*0.9)*alpha
bg=np.clip(bg,0,255)
for c in b['cards']:
  x,y=P(c); x0,y0,x1,y1=x-106,y-163,x+106,y+163
  ya,yb,xa,xb=max(y0,0),min(y1,H),max(x0,0),min(x1,W)
  sub=cv2.GaussianBlur(bg[ya:yb,xa:xb],(0,0),2); bg[ya:yb,xa:xb]=sub*0.8+255*0.2
  fr=np.zeros((H,W),np.float32); cv2.rectangle(fr,(x0+3,y0+3),(x1-3,y1-3),1,6,cv2.LINE_AA); fr=fr[:,:,None]
  bg=bg*(1-fr*0.95)+255*fr*0.95
cv2.imwrite('bg.png',np.clip(bg,0,255).astype(np.uint8))
cv2.imwrite('/tmp/bg.jpg',cv2.resize(np.clip(bg,0,255).astype(np.uint8),None,fx=.45,fy=.45))
