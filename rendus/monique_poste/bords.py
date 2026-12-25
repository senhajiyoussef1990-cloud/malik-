# premier et dernier photogramme de chaque prise, recadrés comme dans le film
import subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
from plan_mimi_n import *
J=[]
for a,b,p,d,m,v,c0,c1,o in S:
    n=round(b*24)-round(a*24); J+= [(a,p,d,c0),(a,p,int(d+(n-1)*v),c1)]
W=sorted(set((p,i) for _,p,i,_ in J)); P={}
for p,i in W: P.setdefault(p,[]).append(i)
def f(p): subprocess.run(['../v/bin/python','mimi_nature.py',f'nt/b/{p}',p,'tout',','.join(map(str,P[p]))],env=dict(os.environ,LEGER='1',ECHELLE='.3',DENS='.12',SPP='3',REFAIRE='1',OMP_NUM_THREADS='1'),capture_output=True)
with ThreadPoolExecutor(4) as e: list(e.map(f,P))
w,h=300,169; I=Image.new('RGB',(6*w,-(-len(J)//6)*h)); D=ImageDraw.Draw(I)
for k,(a,p,i,c) in enumerate(J):
    q=f'nt/b/{p}/{i:04d}.png'
    if not os.path.exists(q): print('manque',q); continue
    m=Image.open(q).convert('RGB'); X,Y=m.size; z=c[2]; m=m.crop((int((c[0]-z/2)*X),int((c[1]-z/2)*Y),int((c[0]+z/2)*X),int((c[1]+z/2)*Y))).resize((w,h),3); I.paste(m,(k%6*w,k//6*h)); D.text((k%6*w+3,k//6*h+2),f'{a} {p} {i}',fill='white')
I.save('nt/bords.png')
