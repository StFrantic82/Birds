import cv2,numpy as np,json
S=cv2.imread('a34s.png'); BG=cv2.imread('bg.png').astype(np.float32); B2=cv2.imread('/home/claude/birds/board2p.jpg')
TER=cv2.imread('terr.png').astype(np.float32)
H,W=S.shape[:2]
b34=json.load(open('/tmp/p34new.json')); b2=json.load(open('/tmp/p2.json')); ids=json.load(open('ids.json'))
isl=np.load('isl2c.npy'); lab=np.load('regions.npy')
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
rng=np.random.default_rng(11)
def noise(sc,shape=(H,W)):
  n=rng.standard_normal((shape[0]//sc+2,shape[1]//sc+2)).astype(np.float32); return cv2.resize(n,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC)
img=BG.copy()
land=(isl>0).astype(np.uint8)
# cliff mask with variable depth
depth=(42+18*noise(90)[0:1,:]).clip(22,70)  # per column
cl=np.zeros((H,W),np.uint8); below=np.zeros((H,W),np.float32)
for k in range(1,72,2):
  sh=np.roll(land,k,axis=0); sh[:k]=0
  ok=(sh>0)&(k<=np.broadcast_to(depth,(H,W)))
  newp=ok&(cl==0)&(land==0); below[newp]=k; cl[ok]=1
cl[land>0]=0
cl=cv2.morphologyEx(cl,cv2.MORPH_CLOSE,el(5))
# drop shadow
sh=cv2.GaussianBlur(np.roll(((land|cl)>0).astype(np.float32),14,axis=0),(0,0),14)[:,:,None]
img=img*(1-0.35*sh)
# cliff color
n1=noise(12)*0.6+noise(40)*0.4; n2=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),(1.5)) 
streak=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(31,3),0)*6
base=np.float32([40,70,108]); dark=np.float32([22,38,62])
t=np.clip(below/np.maximum(np.broadcast_to(depth,(H,W)),1),0,1)[:,:,None]
cc=base*(1-0.55*t)+dark*0.55*t
cc=cc*(1+0.10*n1[:,:,None]+0.12*np.clip(streak,-1.5,1.5)[:,:,None])
a=cv2.GaussianBlur(cl.astype(np.float32),(0,0),1.2)[:,:,None]
img=img*(1-a)+cc*a
# terrain
a=cv2.GaussianBlur(land.astype(np.float32),(0,0),1.2)[:,:,None]
img=img*(1-a)+TER*a
# region lines + outline
bd=np.zeros((H,W),np.uint8)
for dy,dx in ((0,1),(1,0)):
  l2=np.roll(np.roll(lab,dy,0),dx,1); bd|=((lab!=l2)&(lab!=999)&(l2!=999)).astype(np.uint8)
bd[land==0]=0
edge=(cv2.morphologyEx(land,cv2.MORPH_GRADIENT,el(3))>0)&(cv2.dilate(land,el(3))>0)
lines=cv2.dilate(bd,el(6)).astype(np.float32)
outl=cv2.dilate(edge.astype(np.uint8)&land,el(7)).astype(np.float32)
lw=np.maximum(lines,outl); lw[land==0]*=0
shadow=cv2.GaussianBlur(np.roll(cv2.dilate(lw,el(3)),2,0),(0,0),2)[:,:,None]
img=img*(1-0.35*shadow*(land[:,:,None]))
lw=cv2.GaussianBlur(lw,(0,0),0.9)[:,:,None]
img=img*(1-lw)+np.float32([250,252,252])*lw
# sprites
def paste(src,cxy,dxy,r,shape='circle',feather=1.5,scale=1.0):
  global img
  sx,sy=cxy; R=int(r*1.4)+4
  sp=src[sy-R:sy+R,sx-R:sx+R].astype(np.float32)
  m=np.zeros((2*R,2*R),np.float32)
  if shape=='circle': cv2.circle(m,(R,R),r,1,-1,cv2.LINE_AA)
  else:
    pts=np.array([(R,R-r),(R+r,R),(R,R+r),(R-r,R)],np.int32); cv2.fillConvexPoly(m,pts,1,cv2.LINE_AA)
  m=cv2.GaussianBlur(m,(0,0),feather)
  if scale!=1:
    sp=cv2.resize(sp,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA); m=cv2.resize(m,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
  h=sp.shape[0]; x0,y0=dxy[0]-h//2,dxy[1]-h//2
  sm=cv2.GaussianBlur(m,(0,0),4)
  def blend(X0,Y0,src_,mm,dark=False):
    ax0,ay0=max(X0,0),max(Y0,0); ax1,ay1=min(X0+h,W),min(Y0+h,H)
    if ax1<=ax0 or ay1<=ay0: return
    sl=(slice(ay0-Y0,ay1-Y0),slice(ax0-X0,ax1-X0)); mm=mm[sl][:,:,None]
    if dark: img[ay0:ay1,ax0:ax1]*=1-0.35*mm
    else: img[ay0:ay1,ax0:ax1]=img[ay0:ay1,ax0:ax1]*(1-mm)+src_[sl]*mm
  sy0=sy-R; sx0=sx-R
  if sp.shape[:2]!=m.shape[:2]:
    pad=np.zeros(m.shape[:2]+(3,),np.float32); pad[:sp.shape[0],:sp.shape[1]]=sp; sp=pad
  blend(x0,y0+3,None,sm,True); blend(x0,y0,sp,m)
# slots (synthetic squares like 3-4)
ov=np.zeros((H,W),np.float32); bdr=np.zeros((H,W),np.float32)
for r in b2['regions']:
  for s in r['slots']:
    x,y=P(s); cv2.rectangle(ov,(x-17,y-17),(x+17,y+17),1,-1,cv2.LINE_AA); cv2.rectangle(bdr,(x-17,y-17),(x+17,y+17),1,2,cv2.LINE_AA)
img=img*(1-0.30*ov[:,:,None])+255*0.30*ov[:,:,None]
img=img*(1-0.55*bdr[:,:,None])+255*0.55*bdr[:,:,None]
# ruins
rsrc=P([r for r in b34['regions'] if r['ruins']][2]['ruins'][0])
for r in b2['regions']:
  for s in r['ruins']: paste(S,rsrc,P(s),34,'diamond')
# nests
nsrc=P(b34['nests'][10])
for n in b2['nests']: paste(S,nsrc,P(n),31)
# badges
k=lambda t:(t['color'],tuple(t['bonus']))
m34={}
for r in b34['regions']: m34.setdefault(k(r['tree']),r)
for r in b2['regions']:
  m=m34.get(k(r['tree']))
  if m: paste(S,P(m['tree']),P(r['tree']),31)
  else: paste(B2,P(r['tree']),P(r['tree']),29)
# pastilles
p34={'meadow':(489,547),'jungle':(1753,518),'marsh':(326,731),'desert':(1968,661),'mountain':(1349,1380),'tundra':(967,1272)}
picto2={'meadow':(818,216),'desert':(1684,827),'marsh':(318,749),'mountain':(1524,1062),'tundra':(633,1207),'jungle':(1724,138)}
for kk in p34: paste(S,p34[kk],picto2[kk],47,feather=3)
out=np.clip(img,0,255).astype(np.uint8)
# right column: remove outer stars
st=[s for c in ('red','blue') for s in b34['parch'][c]['stars']]
mk=np.zeros((H,W),np.uint8)
for c in ('red','blue'):
  for s in (b34['parch'][c]['stars'][0],b34['parch'][c]['stars'][3]): cv2.circle(mk,P(s),30,255,-1)
out=cv2.inpaint(out,mk,9,cv2.INPAINT_TELEA)
# label 2
box=out[H-70:H,W-130:W].copy(); o34=S[H-70:H,W-130:W]
hs=cv2.cvtColor(o34,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(o34,cv2.COLOR_BGR2GRAY)
ref=cv2.GaussianBlur(o34,(0,0),9)
diff=(np.abs(o34.astype(int)-ref.astype(int)).sum(2)>40).astype(np.uint8)
mk=np.zeros((70,130),np.uint8); ys,xs=np.nonzero(diff[20:,40:]); 
cv2.rectangle(mk,(40+xs.min()-6,20+ys.min()-6),(129,69),255,-1)
box=cv2.inpaint(box,mk,7,cv2.INPAINT_TELEA)
b2c=B2[H-70:H,W-130:W]; h2=cv2.cvtColor(b2c,cv2.COLOR_BGR2HSV)
wat=((h2[:,:,0]>=78)&(h2[:,:,0]<=105)&(h2[:,:,1]>50)).astype(np.float32)
al=cv2.GaussianBlur(1-wat,(0,0),0.8); al[:,:85]=0; al[:28]=0; al=al[:,:,None]
box=np.clip(box*(1-al)+b2c*al,0,255).astype(np.uint8)
out[H-70:H,W-130:W]=box
cv2.imwrite('/tmp/lbl.png',cv2.resize(np.hstack([box,B2[H-70:H,W-130:W],S[H-70:H,W-130:W]]),None,fx=3,fy=3))
cv2.imwrite('board2p_new.png',out)
cv2.imwrite('/tmp/new2p.jpg',cv2.resize(out,None,fx=.45,fy=.45))
