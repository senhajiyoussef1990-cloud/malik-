import subprocess, tarfile, io, sys, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
D='/home/user/malik-'
L='''sandrine:s_face s_large s_abri s_degel_p;kevin:k_sourire k_profil k_nage k_marche;bernard:b_face b_profil b_tas b_croise;jeanclaude:jc_face jc_jeune jc_gros jc_large jc_surgit jc_oeil;gerard:g_tete g_marche g_gros g_dos g_large;josiane:jo_nage jo_dessous jo_tortue jo_banc;ginette:g_face g_large g_detente g_vol;fabrice:f_leve f_miette f_pendu;bruno:b_face b_plage b_nage b_marche s_saute s_profil s_gface'''
J=[(l.split(':')[0],p) for l in L.split(';') for p in l.split(':')[1].split()]
def un(j):
    b,p=j; d=subprocess.run(['git','-C',D,'show',f'origin/rendu-temp-{b}:rendus/{p}.tar'],capture_output=True).stdout
    if not d: print('absent',b,p); return
    try:
        T=tarfile.open(fileobj=io.BytesIO(d)); N=T.getnames(); I=lambda n: cv2.imdecode(np.frombuffer(T.extractfile(n).read(),np.uint8),1)
        f=I(f'{p}/decor/0040.png'); W=sorted(n for n in N if n.endswith('.webp')); n=W[len(W)//2]; a=I(n); z=[float(v) for v in T.extractfile(n[:-4]+'txt').read().split()]; h,w=f.shape[:2]; X,Y=round(z[0]*w),round((1-z[3])*h); f[Y:Y+a.shape[0],X:X+a.shape[1]]=a; cv2.imwrite(f'brut/{b}_{p}.png',f)
    except Exception as e: print(b,p,e)
with ThreadPoolExecutor(3) as E: list(E.map(un,J))
from calque import plan,R,glob
for p,q in [('n_portrait',.35),('n_vient',.9),('k_portrait',.4),('k_face',.5),('k_garde',.5),('k_alerte',.5),('k_creuse',.5),('v_face',.35),('v_fin',.5),('v_araignee',.5),('j_portrait',.5),('j_fleur',.5),('j_butine',.5),('j_face',.5),('c_portrait',.1),('c_nid',.5),('c_geant',.5),('c_seul',.5),('m_rascg',.35),('m_face',.1),('m_gros',.4),('m_poisson',.5),('m_yeux',.6),('n_renardg',.5),('n_face',.5)]:
    try: cv2.imwrite(f'brut/ep2_{p}.png',plan(p,int(len(glob.glob(R+p+'/animal/*.txt'))*q))[0].clip(0,255).astype(np.uint8))
    except Exception as e: print(p,e)
