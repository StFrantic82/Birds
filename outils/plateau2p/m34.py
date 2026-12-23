import cv2,numpy as np,json
A=cv2.imread('/home/claude/work/board/new3_full.png'); H0,W0=A.shape[:2]
W,H=3000,1481
S=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA); cv2.imwrite('a34s.png',S)
b=json.load(open('/tmp/p34new.json'))
ids=json.load(open('ids.json'))
P=lambda o:(int(round(o['x']*W/100)),int(round(o['y']*H/100)))
m=np.zeros((H,W),np.uint8)
for r in b['regions']:
  i=ids[r['island']]
  for p in [r['tree']]+r['slots']+r['ruins']: cv2.circle(m,P(p),78,i,-1)
nests=b['nests']
reg={r['id']:r['island'] for r in b['regions']}
for n in nests: cv2.circle(m,P(n),70,ids[reg[n['adj'][0]]],-1)
out=np.zeros_like(m)
for k,i in ids.items():
  mm=(m==i).astype(np.uint8); mm=cv2.morphologyEx(mm,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(113,113)))
  out[mm>0]=i
np.save('isl34.npy',out)
i2=np.load('isl2.npy')
for k,i in ids.items():
  a=(i2==i); c=a&(cv2.erode((out==i).astype(np.uint8),np.ones((41,41),np.uint8))>0)
  print(k,'2p area',a.sum(),'covered %.2f'%(c.sum()/a.sum()))
vis=S.copy(); 
for k,i in ids.items():
  cnt,_=cv2.findContours((i2==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(vis,cnt,-1,(255,0,255),5)
  cnt,_=cv2.findContours((out==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(vis,cnt,-1,(0,255,255),3)
cv2.imwrite('/tmp/ov.jpg',cv2.resize(vis,None,fx=.45,fy=.45))
