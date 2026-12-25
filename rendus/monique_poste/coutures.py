# coutures.py plan… : écart permanent entre décor et vignettes (hors animal) -> nt/cout.png
import sys, glob, os, numpy as np, cv2
L=[]
for p in sys.argv[1:]:
    R=f'rv_n/{p}'; D=cv2.imread(glob.glob(f'{R}/decor/0040.*')[0] if not os.path.exists(f'{R}/decor/0040.png') else f'{R}/decor/0040.png')[:,:,:3].astype(np.float32); H,W=D.shape[:2]
    F=sorted(f for f in glob.glob(f'{R}/animal/*.*p*') if os.path.exists(f.rsplit('.',1)[0]+'.txt')); F=[F[int(k)] for k in np.linspace(0,len(F)-1,7)]; S=[]
    for f in F:
        z=list(map(float,open(f.rsplit('.',1)[0]+'.txt').read().split())); A=cv2.imread(f)[:,:,:3].astype(np.float32); x,y=round(z[0]*W),round((1-z[3])*H); C=np.full((H,W),0,np.float32); d=np.abs(A-D[y:y+A.shape[0],x:x+A.shape[1]]).max(2); C[y:y+A.shape[0],x:x+A.shape[1]]=cv2.blur(d,(9,9)); S.append(C)
    M=cv2.resize(np.sort(np.array([cv2.resize(s,(640,360),interpolation=cv2.INTER_AREA) for s in S]),axis=0)[2],(W,H)); print(p,'pixels permanents >12 :',int((M>12).sum()),' >30 :',int((M>30).sum()))
    i=len(F)//2; f=F[i]; z=list(map(float,open(f.rsplit('.',1)[0]+'.txt').read().split())); A=cv2.imread(f)[:,:,:3]; x,y=round(z[0]*W),round((1-z[3])*H); K=D.copy().astype(np.uint8); K[y:y+A.shape[0],x:x+A.shape[1]]=A
    h=np.clip(M*5,0,255).astype(np.uint8); L.append(np.hstack([cv2.resize(K,(800,450),interpolation=cv2.INTER_AREA),cv2.resize(cv2.cvtColor(h,cv2.COLOR_GRAY2BGR),(800,450))]))
cv2.imwrite('nt/cout.png',np.vstack(L))
