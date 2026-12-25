# tpose.py sortie variante_json… : une seule construction, plusieurs réglages
import sys,time,os,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,pose,objets;from mathutils import Vector
a=A.Acteur('MALIK',.15,False);P=a.P;r=objets.telephone()
for o in bpy.data.objects:
    if o.type=='CURVES' or 'chev' in o.name.lower():o.hide_render=True
A.studio(1.5);sc=A.rendu(330,400,8,.1);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'));print('pret',round(time.time()-t0,1))
for j,s in enumerate(sys.argv[2:]):
    T=dict(pose.TEL);T.update(json.loads(s));P.raz();P.torse();pose.jambes(P);pose.bras_repos(P,'L');g=T.get('g',1.);pose.tel_leve(P,g,0,T)
    if T.get('doigt'):pose.doigt_ecran(P,g)
    P.tete();a.p.maj();objets.pose_tel(r,P,T);c=r.matrix_world.translation.copy();print(j,'hors limites',P.controle(),{k:round(v) for k,v in P.r.items() if k.endswith('.R') and not k.startswith(('mcp','ip'))},'tel',[round(v,3) for v in c],'n',[round(v,2) for v in r.matrix_world.col[2][:3]])
    e=Vector((0,a.p.cg[1]-.075,a.p.cg[2]))
    for i,(l,ci,fo) in enumerate((((.0,-2.3,1.45),(0,0,1.45),95),(e,c,40),((c.x+.6,c.y-.55,c.z+.05),c,95))):A.camera(l,ci,fo);sc.render.filepath=f'{sys.argv[1]}{j}{i}.png';bpy.ops.render.render(write_still=True)
print('fini',round(time.time()-t0,1))
