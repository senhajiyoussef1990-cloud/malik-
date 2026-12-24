# ecl.py : repère les éclats (petites taches nettes qui apparaissent d'une image à l'autre) dans tous les plans calculés
import cv2,glob,numpy as np,sys
for d in sorted(glob.glob('rv_n/*/')):
    p=d.split('/')[1]
    if len(sys.argv)>1 and p not in sys.argv[1:]: continue
    A=None;R=[]
    for f in sorted(glob.glob(d+'animal/*.png')+glob.glob(d+'animal/*.webp')):
        a=cv2.imread(f,0); z=[float(v) for v in open(f.rsplit('.',1)[0]+'.txt').read().split()]; X,Y=round(z[0]*1920),round((1-z[3])*1080)
        c=np.zeros((1080,1920),np.uint8); m=c.copy(); h=min(a.shape[0],1080-Y); w=min(a.shape[1],1920-X); c[Y:Y+h,X:X+w]=a[:h,:w]; m[Y:Y+h,X:X+w]=1
        t=cv2.medianBlur(c,21).astype(np.int16)-c.astype(np.int16)
        if A is not None: R.append((f[-8:-4],int(((abs(t-A[0])>38)&(m&A[1]>0)).sum())))
        A=(t,m)
    print(p,' '.join(f'{i}:{n}' for i,n in R))
