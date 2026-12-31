# pl.sh plan:image … : planche d'essais nt/ -> v.jpg
cd /tmp/b3d/a; ../v/bin/python -c "
import cv2,numpy as np,sys
L=[]
for a in sys.argv[1:]:
    p,i=a.split(':');x=cv2.imread(f'nt/{p}/{int(i):04d}.png');L.append(np.zeros((540,960,3),np.uint8) if x is None else cv2.resize(x,(960,540)))
L+=[L[0]*0]*(len(L)%2);cv2.imwrite('v.jpg',np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))" "$@"
