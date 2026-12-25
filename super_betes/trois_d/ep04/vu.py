# vu.py plan:image … sortie.png : planche des images finales (décor + animal)
import sys,cv2,numpy as np,math
def im(a):
    p,i=a.split(':');d='rv_n/'+p;f=cv2.imread(d+'/decor/0040.png')[...,:3].copy();h,w=f.shape[:2];z=[float(x) for x in open(f'{d}/animal/{int(i):04d}.txt').read().split()]
    g=f'{d}/animal/{int(i):04d}';a=cv2.imread(g+('.png' if __import__('os').path.exists(g+'.png') else '.webp'))[...,:3];X,Y=max(0,round(z[0]*w)),max(0,round((1-z[3])*h));a=a[:h-Y,:w-X];f[Y:Y+a.shape[0],X:X+a.shape[1]]=a;return cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA)
L=[im(a) for a in sys.argv[1:-1]];L+=[np.zeros_like(L[0])]*(len(L)%2)
cv2.imwrite(sys.argv[-1],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))
