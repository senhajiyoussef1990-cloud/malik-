"""prise2.py : bras gauche, index tendu juste devant l'écran (sur le lien), sans toucher la main droite"""
import sys,time,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,pose,objets;from scipy.optimize import least_squares
a=A.Acteur('MALIK',.15,False);P=a.P;r=objets.telephone()
for o in bpy.data.objects:
    if o.type!='ARMATURE' and o is not r:o.hide_viewport=True
P.raz();P.torse();pose.jambes(P);pose.tel_leve(P,1.);objets.pose_tel(r,P,pose.TEL);I=np.array(r.matrix_world.inverted());L=lambda p:np.array(p)@I[:3,:3].T+I[:3,3];b=P.A.pose.bones;D=pose.DOIGT;x0=np.array([*D['haut'],*D['avant'],*D['doigts'],*D['paume']])
ce=np.array(r.matrix_world.translation);oe=np.array([0,a.p.cg[1]-.03,a.p.cg[2]])
def dep(v):return dict(D,haut=tuple(v[:3]),avant=tuple(v[3:6]),doigts=tuple(v[6:9]),paume=tuple(v[9:12]))
def res(v):
    pose.doigt_ecran(P,1.,0,dep(v));t=L(b['finger2-3.L'].tail);R=list((t-np.array([-.004,-.017,.016]))*300);d=L(b['finger2-1.L'].head)-t;d/=np.linalg.norm(d)
    # la main vient d'en bas à gauche, au-dessus de l'écran, sans cacher le message
    R+=list((d-np.array([-.62,-.62,.48]))*4);w=L(b['wrist.L'].head);R.append(min(0,w[2]-.03)*60);R+=[P.r['poignet_lat.L']*.03,P.r['poignet_flex.L']*.02,max(0,abs(P.r['pronation.L'])-60)*.1];R+=list((v-x0)*.5)
    for q in P.controle():R.append(3.)
    return np.array(R+[0]*(40-len(R)))
s=least_squares(res,x0,max_nfev=30,diff_step=.01);T=dep(s.x);res(s.x);print('coût',round(s.cost,3),'limites',P.controle(),{k:round(v) for k,v in P.r.items() if k.endswith('.L') and not k.startswith(('mcp','ip'))},'bout',L(b['finger2-3.L'].tail).round(3),round(time.time()-t0,1));json.dump({k:np.array(v).tolist() for k,v in T.items()},open('doigt.json','w'))
