# planche.py DOSSIER SORTIE.jpg : planche de toutes les images (une ligne par plan)
import sys,glob,os,collections
from PIL import Image, ImageDraw
D=sys.argv[1]; g=collections.OrderedDict()
for f in sorted(glob.glob(D+'/*.png')):
    k=os.path.basename(f).rsplit('_',1)[0]; g.setdefault(k,[]).append(f)
w,h=256,448; n=max(len(v) for v in g.values())
c=Image.new('RGB',(n*w+120,len(g)*h),'white'); d=ImageDraw.Draw(c)
for r,(k,v) in enumerate(g.items()):
    d.text((8,r*h+h//2),k,fill='black')
    for i,f in enumerate(v): c.paste(Image.open(f).resize((w,h)),(120+i*w,r*h)); d.text((124+i*w,r*h+4),str(i),fill='yellow')
c.save(sys.argv[2],quality=85)
