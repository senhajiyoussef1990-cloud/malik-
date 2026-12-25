import cProfile,pstats,essai_rapide as X,compose as C,numpy as np,time
b=C.Biblio();f=C.cv2.imread('fond2.png').astype(np.float32);b.image(X.P[0],f);t=time.time();p=cProfile.Profile();p.enable()
for i in range(40,64):b.image(X.P[i],f)
p.disable();print((time.time()-t)/24);pstats.Stats(p).sort_stats('tottime').print_stats(9)
