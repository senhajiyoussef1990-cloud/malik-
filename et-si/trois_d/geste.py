"""geste.py nom : simule le tissu d'un geste, buste et tête immobiles (une seule fois par personnage)"""
import sys,time;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,os,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import jouer as J,acteur as A,pose
from scipy.ndimage import gaussian_filter1d
nom,qui=sys.argv[1],os.environ.get('QUI','MALIK');D=f'bib/{qui}';os.makedirs(D,exist_ok=True);M,H_=28,8;n=M+H_
a=A.Acteur(qui,.15);R=a.p.A;N=J.N0+n;sc=bpy.context.scene;sc.frame_end=N;a.h.m.point_cache.frame_end=N;cach=[q for q in bpy.data.objects if q.type!='ARMATURE']
for q in cach:q.hide_viewport=True
def duo(g):pose.tel_leve(a.P,J.rampe(g,0,1));pose.doigt_ecran(a.P,g)
G=dict(pouce=lambda g:pose.pouce_leve(a.P,'L',g),tel=lambda g:pose.tel_leve(a.P,g),doigt=duo);import objets;TEL=objets.telephone() if nom in('tel','doigt') else None;TM=[]
def poser(g):
    a.P.raz();a.P.torse();pose.jambes(a.P);pose.bras_repos(a.P,'R' if nom=='pouce' else 'L');G[nom](g);a.P.tete()
OS=[];a.P.raz();a.cle(1)
for i in range(n):
    poser(J.rampe(i,0,M-1));b=a.P.controle();assert not b,(i,b);TEL and (objets.pose_tel(TEL,a.P,pose.TEL),TM.append(np.array(TEL.matrix_world)));OS.append([np.array(q.matrix_basis) for q in R.pose.bones])
    if i==0:a.cle(J.N0-3);a.cle(J.N0)
    a.cle(J.N0+1+i)
sc.frame_set(2);sc.frame_set(1);bpy.context.view_layer.update()
for q in cach:q.hide_viewport=q not in(a.p.o,a.h.o)
o=a.h.o;mt=o.modifiers['tissu']
for m in o.modifiers:
    if m.name not in('os','tissu'):m.show_viewport=False
def lit():e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.zeros(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',c);return c.reshape(-1,3)
T=[];SK=[]
for k in range(1,N+1):
    sc.frame_set(k)
    if k>J.N0:T.append(lit())
mt.show_viewport=False
for k in range(J.N0+1,N+1):sc.frame_set(k);SK.append(lit())
T,SK=np.array(T),np.array(SK);E=np.array([e.vertices for e in o.data.edges]);D_=T-SK;l=np.linalg.norm(D_,axis=2);D_*=(np.tanh(l/.03)*.03/(l+1e-9))[...,None];D_=gaussian_filter1d(D_,1.6,axis=0,mode='nearest');cn=np.bincount(E.ravel(),minlength=D_.shape[1])[:,None]+1e-9
for i in range(n):
    q=D_[i];m=np.zeros_like(q);np.add.at(m,E[:,0],q[E[:,1]]);np.add.at(m,E[:,1],q[E[:,0]]);D_[i]=.6*q+.4*m/cn
T=(SK+D_).astype(np.float32);print('secousse max mm',(np.linalg.norm(np.diff(T,2,axis=0),axis=2).max()*1000).round(2));np.savez_compressed(f'{D}/{nom}.npz',T=T[:M+1],OS=np.array(OS,np.float32)[:M+1],v0=a.h.v0,tel=np.array(TM)[:M+1]);print('fini',round(time.time()-t0,1))
