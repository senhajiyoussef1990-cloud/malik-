# vois.sh sortie plan... : 3 images définitives par plan (décor + animal)
cd /tmp/b3d/a; ../v/bin/python - "$@" <<'P'
import cv2,glob,sys,numpy as np
L=[]
for p in sys.argv[2:]:
    B=cv2.imread(f'rv_n/{p}/decor/0040.png'); H,W=B.shape[:2]; F=sorted(glob.glob(f'rv_n/{p}/animal/*.png')); O=[]
    for f in (F[2],F[len(F)//2],F[-3]):
        x0,x1,y0,y1=map(float,open(f[:-3]+'txt').read().split()); A=cv2.imread(f); I=B.copy(); X,Y=max(0,round(x0*W)),max(0,round((1-y1)*H)); A=A[:H-Y,:W-X]; I[Y:Y+A.shape[0],X:X+A.shape[1]]=A; O.append(cv2.resize(I,(800,450),interpolation=cv2.INTER_AREA))
    L.append(np.hstack(O))
cv2.imwrite(sys.argv[1],np.vstack(L))
P
