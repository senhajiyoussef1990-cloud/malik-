# entre.py : image du milieu entre deux images voisines, reconstruite d'après le mouvement (plans presque immobiles)
import cv2, numpy as np
def lis(f): z=[float(v) for v in open(f+'.txt').read().split()]; a=cv2.imread(f+'.png'); return a,round(z[0]*1920),round((1-z[3])*1080)
def toile(f,d): a,X,Y=lis(f); t=d.copy(); t[Y:Y+a.shape[0],X:X+a.shape[1]]=a; return t,(X,Y,X+a.shape[1],Y+a.shape[0])
def milieu(A,B):
    g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in (A,B)]; D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=D.calc(*g,None); b=D.calc(*g[::-1],None)
    f,b=(cv2.GaussianBlur(x,(0,0),4) for x in (f,b)); H,W=g[0].shape; gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    r=lambda I,F:cv2.remap(I,gx-.5*F[...,0],gy-.5*F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return ((r(A,f)+r(B,b))/2).round().clip(0,255).astype(np.uint8), float(np.percentile(np.hypot(f[...,0],f[...,1]),99.5))
