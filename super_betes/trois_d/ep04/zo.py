# zo.py plan:image:x0:y0:x1:y1(fractions) … sortie : agrandit un morceau du composite plein format
import sys,cv2,numpy as np,os
L=[]
for a in sys.argv[1:-1]:
    p,i,*c=a.split(':');c=[float(v) for v in c];d='rv_n/'+p;f=cv2.imread(d+'/decor/0040.png')[...,:3].copy();h,w=f.shape[:2]
    g=f'{d}/animal/{int(i):04d}';z=[float(x) for x in open(g+'.txt').read().split()];A=cv2.imread(g+('.png' if os.path.exists(g+'.png') else '.webp'))[...,:3]
    X,Y=max(0,round(z[0]*w)),max(0,round((1-z[3])*h));A=A[:h-Y,:w-X];f[Y:Y+A.shape[0],X:X+A.shape[1]]=A
    print(a,z,A.shape,f.shape);k=f[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)];L.append(cv2.resize(k,(960,int(960*k.shape[0]/k.shape[1]))))
H=max(x.shape[0] for x in L);L=[cv2.copyMakeBorder(x,0,H-x.shape[0],0,0,0) for x in L];L+=[np.zeros_like(L[0])]*(len(L)%2)
cv2.imwrite(sys.argv[-1],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))
