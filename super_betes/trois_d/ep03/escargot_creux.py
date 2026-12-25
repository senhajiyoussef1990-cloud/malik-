# escargot_creux.py : éclaire le creux tout noir de la coquille du plan r_escargot (intérieur brun, plus clair vers le bord)
import cv2,glob,os,numpy as np
D='rv_n/r_escargot/animal/';S='/tmp/claude-0/s/007560231208/scratchpad/';rg=np.random.default_rng(3)
N=cv2.GaussianBlur(rg.random((500,500)).astype(np.float32),(0,0),14);N=(N-N.mean())/N.std();o=[]
for f in sorted(glob.glob(S+'esc_orig/*.webp')):
    a=cv2.imread(f).astype(np.float32);m=(a.max(2)<16).astype(np.uint8);k,l,st,c=cv2.connectedComponentsWithStats(m)
    q=[i for i in range(1,k) if 540<st[i][1]<610 and st[i][4]>9000];assert len(q)==1,(f,q)
    x,y,w,h=st[q[0]][:4];M=cv2.morphologyEx((l==q[0]).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))
    X1=x+w;d=np.full(M.shape,999.,np.float32)
    for r in range(y,y+h):
        z=np.flatnonzero(M[r]);d[r,z]=z.max()-z                  # distance au bord de la coquille
    d=cv2.GaussianBlur(np.minimum(d,300),(0,0),4);yy=np.clip((np.arange(M.shape[0])-y)/h,0,1)[:,None]
    e=np.exp(-d/75)*(1-.55*yy);t=np.zeros(M.shape,np.float32);H,W=min(500,M.shape[0]-y),min(500,M.shape[1]-X1+350);t[y:y+H,X1-350:X1-350+W]=N[:H,:W]
    F=np.dstack([48*e+7,64*e+9,86*e+11])*(1+.13*t)[...,None]
    a+=F*cv2.GaussianBlur(M.astype(np.float32),(0,0),1.3)[...,None];b=np.clip(a,0,255).round().astype(np.uint8)
    cv2.imwrite(D+os.path.basename(f),b,[cv2.IMWRITE_WEBP_QUALITY,97])
    if os.path.basename(f)[:4] in('0000','0035','0069'):o.append(cv2.resize(b[y-150:y+h+150,X1-481:X1+200],(700,460)))
cv2.imwrite(S+'e.jpg',np.hstack(o))
