import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]);I=[];Z=[]
while True:
    ok,f=c.read()
    if not ok:break
    I.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA));Z.append(f[130:1330:1,230:760] if len(Z)<999 else None)
v=np.array([np.abs(I[i+1].astype(int)-2*I[i].astype(int)+I[i-1]).mean() for i in range(1,len(I)-1)]);print(len(I),'médiane',np.median(v).round(2),'suspects',[(int(i)+1,round(float(v[i]),2)) for i in np.where(v>3*np.median(v))[0]])
g=lambda L,w,h:np.vstack([np.hstack([cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) for x in L[k:k+8]]) for k in range(0,len(L)//8*8,8)])
cv2.imwrite('s.jpg',g(I[34:66:2],230,409));cv2.imwrite('z.jpg',g([z[330:700,120:420] for z in Z[56:88]],230,284))
