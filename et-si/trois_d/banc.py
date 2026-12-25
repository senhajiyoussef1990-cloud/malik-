import time,numpy as np
from multiprocessing import Pool
def f(_):
    t=time.time();s=0
    for i in range(6000000):s+=i*i
    a=time.time()-t;x=np.ones(30_000_000,np.float32);t=time.time()
    for _ in range(6):y=x*1.01
    return round(a,2),round(time.time()-t,2)
print('1 proc',f(0));print('4 proc',Pool(4).map(f,range(4)))
