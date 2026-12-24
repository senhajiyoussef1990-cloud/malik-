# comp.py sortie largeur colonnes plan:image ... : décor + animal
import sys,os; from PIL import Image
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[]
for a in sys.argv[4:]:
    p,i=a.split(':'); d='rv_n/'+p; f=Image.open(d+'/decor/0040.png').convert('RGB'); b=f'{d}/animal/{int(i):04d}'
    if not os.path.exists(b+'.txt'): print('absent',a); continue
    z=[float(v) for v in open(b+'.txt').read().split()]; q=b+'.png' if os.path.exists(b+'.png') else b+'.webp'
    f.paste(Image.open(q).convert('RGB'),(round(z[0]*f.width),round((1-z[3])*f.height))); I.append(f.resize((w,round(w*f.height/f.width)),Image.LANCZOS))
h=I[0].height; P=Image.new('RGB',(c*w,-(-len(I)//c)*h))
for k,m in enumerate(I): P.paste(m,(k%c*w,k//c*h))
P.save(o,quality=92)
