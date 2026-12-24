# vois.py "plan:image ..." : images composées (décor + zone animée) en planche nt/vois.png
import sys,cv2,numpy as np
L=[x.split(':') for x in sys.argv[1].split()]; c=2 if len(L)<5 else 3; w=1920//c; h=w*9//16; P=np.zeros((h*-(-len(L)//c),1920,3),np.uint8)
for k,(p,i) in enumerate(L):
    d=cv2.imread(f'rv_n/{p}/decor/0040.png'); a=next(x for e in ('png','webp') if (x:=cv2.imread(f'rv_n/{p}/animal/{int(i):04d}.{e}')) is not None); z=[float(v) for v in open(f'rv_n/{p}/animal/{int(i):04d}.txt').read().split()]; H,W=d.shape[:2]; X,Y=round(z[0]*W),round((1-z[3])*H); d[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    P[k//c*h:k//c*h+h,k%c*w:k%c*w+w]=cv2.resize(d,(w,h),interpolation=cv2.INTER_AREA)
cv2.imwrite('nt/vois.png',P)
