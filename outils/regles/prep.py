# Prépare les images allégées du livret de règles (dossier img/, non versionné), puis lancer : python3 mkpdf.py
from PIL import Image
import shutil, os
R=os.path.dirname(os.path.abspath(__file__)); B=R+'/../../'; D=R+'/img/'; os.makedirs(D,exist_ok=True)
def jpg(src,dst,w,q=82):
    im=Image.open(B+src).convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(D+dst,quality=q,optimize=True)
jpg('board34p.jpg','board34p.jpg',1500)
for c in ['B5','G8','Y14','OB7','OR6','A3','A21']: jpg('cards/%s.jpg'%c,c+'.jpg',360)
jpg('perso2/A02.jpg','perso_A02.jpg',360); jpg('obj/B03_2.jpg','obj_B03.jpg',300); jpg('obj/C02_2.jpg','obj_C02.jpg',300)
pb=Image.open(B+'pboard.png'); pb.resize((1200,round(pb.height*1200/pb.width)),Image.LANCZOS).save(D+'pboard.png',optimize=True)
for f in os.listdir(B+'icons'):
    if not f.startswith('shade'): shutil.copy(B+'icons/'+f,D+f)
