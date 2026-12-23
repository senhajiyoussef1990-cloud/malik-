"""parle.py NN OUT : pour chaque plan parlé, 8 temps consécutifs de la vraie vidéo (zone du visage), pris au milieu de la réplique"""
import sys,json,cv2,numpy as np,types
sys.path.insert(0,'/home/user/malik-/manga/anime/local');import os;os.chdir('/home/user/malik-/manga/anime/local');cv2.setNumThreads(2)
from levres import visages
from PIL import Image,ImageDraw
from serie import dossier,video;n,o=sys.argv[1:3];E=json.load(open(f'{dossier(n)}/travail/episode.json'));B=json.load(open(f'../ep{n}/bouches/bouches.json'));T=json.load(open(f'../ep{n}/bouches/pistes.json'))
v=cv2.VideoCapture(f'../ep{n}/{video(n)}.mp4');f=v.get(5);L=[p for p in E['plans'] if B.get(p['id']) and p['id'] in T]
if len(sys.argv)>3: L=[p for p in L if p['id'] in sys.argv[3].split(',')]
c=112;S=Image.new('RGB',(2*(8*c+10),-(-len(L)//2)*c))
for i,p in enumerate(L):
    s=T[p['id']];k=max(range(max(1,len(s)-8)),key=lambda q:len(set(s[q:q+8]))-.01*q);t0=p['debut']+p['voixDebut'];box=None
    for q in range(8):
        n0=round((t0+(k+q+.5)/12)*f)
        if q==0: v.set(1,n0)   # une seule recherche par plan, puis lecture suivie
        else: [v.grab() for _ in range(n0-n1-1)]
        ok,a=v.read();n1=n0
        if not ok: break
        im=Image.fromarray(a[:,:,::-1])
        if box is None:
            V=visages(im);
            if not V: break
            x0,y0,x1,y1=V[0];w=x1-x0;box=(int(x0+.12*w),int(y0+.3*(y1-y0)),int(x0+.88*w),int(y0+.3*(y1-y0)+.76*w))
        S.paste(im.crop(box).resize((c,c),Image.LANCZOS),((i%2)*(8*c+10)+q*c,i//2*c))
    ImageDraw.Draw(S).text(((i%2)*(8*c+10)+2,i//2*c+1),p['id']+' '+s[k:k+8],fill='magenta')
S.save(o,quality=92);print(S.size,len(L))
