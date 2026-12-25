import cv2, numpy as np, glob, os
R='/tmp/claude-0/s/010040596427/scratchpad/b3d/ep2/rv_n/'
def lit(f): x=cv2.imread(f,-1); return x[...,:3].astype(np.float32)/(257 if x.dtype==np.uint16 else 1)
def plan(p,i):   # (image complète, décor)
    f=lit(R+p+'/decor/0040.png'); h,w=f.shape[:2]; b=R+p+f'/animal/{i:04d}'; a=lit(b+('.webp' if os.path.exists(b+'.webp') else '.png')); z=[float(v) for v in open(b+'.txt').read().split()]; X,Y=round(z[0]*w),round((1-z[3])*h); g=f.copy(); g[Y:Y+a.shape[0],X:X+a.shape[1]]=a; return g,f
