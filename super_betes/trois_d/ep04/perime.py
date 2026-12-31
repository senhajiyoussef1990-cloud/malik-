# perime.py plan [effacer] : images dont la zone calculée ne couvre pas les acteurs
import sys,os
p=sys.argv[1];n=k=0;L=[]
for l in open(f'zz/{p}.txt'):
    if not l.startswith('ZONE'): continue
    a=l.split();i=int(a[1]);z=[float(x) for x in a[2:]];g=f'rv_n/{p}/animal/{i:04d}'
    if not os.path.exists(g+'.txt') or not (os.path.exists(g+'.png') or os.path.exists(g+'.webp')): continue
    o=[float(x) for x in open(g+'.txt').read().split()];n+=1;e=.004
    if z[0]<o[0]-e or z[1]>o[1]+e or z[2]<o[2]-e or z[3]>o[3]+e:
        L.append(i)
        if len(sys.argv)>2: [os.path.exists(g+x) and os.remove(g+x) for x in('.png','.webp','.txt')]
print(p,n,'images,',len(L),'à refaire',L[:3],L[-3:])
