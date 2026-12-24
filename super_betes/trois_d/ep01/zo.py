# zo.py plan x y l h "images" : gros plan sur la même région au fil des images
import cv2,sys,os,numpy as np; R=os.environ.get('R','rv_n')
p,x,y,l,h=sys.argv[1],*map(int,sys.argv[2:6]); I=sys.argv[6].split(); c=4; w=480; H=w*h//l; P=np.zeros((H*-(-len(I)//c),w*c,3),np.uint8)
for n_,i in enumerate(I):
    k=n_
    f=f'{R}/{p}/animal/{int(i):04d}'; a=next(im_ for e in ('.png','.webp') if (im_:=cv2.imread(f+e)) is not None); z=[float(v) for v in open(f+'.txt').read().split()]; X,Y=round(z[0]*1920),round((1-z[3])*1080); d=cv2.imread(f'{R}/{p}/decor/0040.png'); d[Y:Y+a.shape[0],X:X+a.shape[1]]=a; q=cv2.resize(d[y:y+h,x:x+l],(w,H)); cv2.putText(q,i,(8,30),0,1,(255,255,255),2); k=int(k); P[k//c*H:k//c*H+H,k%c*w:k%c*w+w]=q
cv2.imwrite(sys.argv[7],P)
