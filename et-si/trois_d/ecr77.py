import time;t=time.time();import os
from multiprocessing import get_context
from hab import ecrans,tm,FPS
S=[s['start'] for s in tm['scenes']];Q=tm['cues'];N=round(tm['duration']*FPS)
def ecr():
    os.makedirs('ep77/ecr',exist_ok=True);L=[(n,n,20.,5.) for n in('faux','vrai','n1','n2','inconnu','alerte')]
    for k in range(N):
        T=k/FPS
        if S[2]<=T<S[2]+Q['numeros3']:L.append((f'nom{k}','vrain',T,T-S[2]))
        if S[5]<=T<S[5]+Q['recevoir6']:L.append((f'adr{k}','adr',T,T-S[5]))
    return L
L=ecr()
with get_context('fork').Pool(3) as P:P.map(ecrans,[L[i::3] for i in range(3)])
print(len(L),'ecrans',round(time.time()-t,1),'s')
