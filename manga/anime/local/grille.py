"""grille.py OUT ep:cle ... : bas du visage avec coordonnées (échelle 1,5) pour placer une bouche à la main"""
import json,sys,numpy as np
from PIL import Image,ImageDraw
L=sys.argv[2:];S=Image.new('RGB',(700*len(L),700))
for i,a in enumerate(L):
    e,k=a.split(':');im=Image.open(f'../ep{e}/nettes/{k}.jpg').convert('RGB');q=json.load(open(f'../ep{e}/bouches/points.json'))[k];s=im.width/Image.open(f'../ep{e}/images/{k}.jpg').width/1.5;F=q['F'];C=np.mean(q['p'],0)
    r=.38*F;b=[C[0]-r,C[1]-r,C[0]+r,C[1]+r];z=im.crop([int(t*s) for t in b]).resize((700,700),Image.LANCZOS);d=ImageDraw.Draw(z);p=20 if F<450 else 50
    for t in range(int(b[0]//p*p+p),int(b[2]),p): x=(t-b[0])/2/r*700;d.line((x,0,x,700),fill=(0,200,0));d.text((x+2,2),str(t),fill='yellow')
    for t in range(int(b[1]//p*p+p),int(b[3]),p): y=(t-b[1])/2/r*700;d.line((0,y,700,y),fill=(0,200,0));d.text((2,y+2),str(t),fill='yellow')
    d.text((60,20),a,fill='magenta');S.paste(z,(700*i,0))
S.save(sys.argv[1])
