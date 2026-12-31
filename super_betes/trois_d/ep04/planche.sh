# planche.sh sortie plan:image... : planche des essais (2 colonnes)
o=$1; shift; A=(); for x in "$@"; do A+=(nt/${x%:*}/$(printf %04d ${x#*:}).png); done
../v/bin/python - $o "${A[@]}" <<'P'
import sys,cv2,numpy as np
L=[cv2.imread(f) for f in sys.argv[2:]]; h,w=L[0].shape[:2]; L=[cv2.resize(x,(w,h)) if x is not None else np.zeros((h,w,3),np.uint8) for x in L]; L+=[L[0]*0]*(len(L)%2); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))
P
