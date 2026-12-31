# compare chaque archive poussée (branche distante) aux images locales
import subprocess,tarfile,io,glob,os,cv2,numpy as np,importlib,sys
sys.path.insert(0,'.');M=importlib.import_module('plan_didier_n');B=M.besoin();ko=0
for p,n in sorted(B.items()):
    r=subprocess.run(['git','-C','/home/user/malik-','show',f'origin/rendu-temp-bernard:rendus/{p}.tar'],capture_output=True)
    loc=len(glob.glob(f'rv_n/{p}/animal/*.png'))
    if r.returncode: print(p,'PAS D ARCHIVE besoin',n+1,'local',loc);continue
    T=tarfile.open(fileobj=io.BytesIO(r.stdout));N=set(T.getnames());e=0;man=0;nt=0
    for i in range(n+1):
        a=f'{p}/animal/{i:04d}'
        if a+'.webp' not in N or a+'.txt' not in N: man+=1;continue
        if T.extractfile(a+'.txt').read()!=open(f'rv_n/{a}.txt','rb').read(): nt+=1
        x=cv2.imdecode(np.frombuffer(T.extractfile(a+'.webp').read(),np.uint8),1);y=cv2.imread(f'rv_n/{a}.png')
        e=max(e,999 if x.shape!=y.shape else float(np.abs(x.astype(int)-y).mean()))
    d=cv2.imdecode(np.frombuffer(T.extractfile(f'{p}/decor/0040.png').read(),np.uint8),1);o=cv2.imread(f'rv_n/{p}/decor/0040.png',-1)[...,:3]/257
    print(p,'besoin',n+1,'local',loc,'manquantes',man,'zones différentes',nt,'écart max images %.2f/255'%e,'décor %.2f'%np.abs(d-o).mean(),flush=True)
