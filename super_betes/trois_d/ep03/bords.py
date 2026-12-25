# bords.py plans… : écart moyen (niveaux sur 255) entre la zone animée et le décor le long de chaque bord, et largeur sans animal
import sys, cv2, glob, os, numpy as np
for p in sys.argv[1:]:
    d=f'rv_n/{p}'; F=cv2.imread(d+'/decor/0040.png',-1)[...,:3].astype(np.float32); F=F/257 if F.max()>255 else F; H,W=F.shape[:2]; M={k:[0,0,999] for k in 'GDHB'}
    for f in sorted(glob.glob(d+'/animal/*.png'))[::6]:
        a=cv2.imread(f)[...,:3].astype(np.float32); z=[float(v) for v in open(f[:-3]+'txt').read().split()]; X,Y=round(z[0]*W),round((1-z[3])*H); h,w=a.shape[:2]; h=min(h,H-Y); w=min(w,W-X); D=cv2.GaussianBlur(a[:h,:w]-F[Y:Y+h,X:X+w],(0,0),4); fort=np.abs(D).max(2)>45
        for k,ok,E,A in (('G',X>3,D[:,2],fort.any(0)),('D',X+w<W-3,D[:,-3],fort.any(0)[::-1]),('H',Y>3,D[2],fort.any(1)),('B',Y+h<H-3,D[-3],fort.any(1)[::-1])):
            if ok: e=np.abs(E).mean(1); e=cv2.blur(e[:,None],(1,41)).max(); v=int(np.argmax(A)) if A.any() else 999; m=M[k]; M[k]=[max(m[0],e),(int(os.path.basename(f)[:4]) if e>m[0] else m[1]),min(m[2],v)]
    print(p,W,H,{k:(round(float(v[0]),1),v[1],v[2]) for k,v in M.items() if v[1] or v[0]})
