import cv2,numpy as np,sys
c=cv2.VideoCapture('rapide.mp4');I=[]
while True:
    ok,f=c.read()
    if not ok:break
    I.append(f[545:725,360:600])
a,b=int(sys.argv[1]),int(sys.argv[2]);L=I[a:b];cv2.imwrite('z.jpg',np.vstack([np.hstack(L[k:k+8]) for k in range(0,len(L)//8*8,8)]))
