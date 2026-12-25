"""biblio.py corps geste k n | visage k n | geo : images de base du personnage, calculées une seule fois"""
import sys,os,time,json,math;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,decor,humain as H;from mathutils import Vector,Matrix
quoi=sys.argv[1];qui=os.environ.get('QUI','MALIK');D=f'bib/{qui}';Z=1.674;ECH=1.0
# bouches et yeux de base ; les intermédiaires sont obtenus par déformation
BOU={'repos':{},'serre':dict(mouthPress=.5),'petit':dict(jawOpen=.10,mouthLowerDown=.08),'moyen':dict(jawOpen=.22,mouthLowerDown=.1),'a':dict(jawOpen=.36,mouthLowerDown=.12),'grand':dict(jawOpen=.52,mouthLowerDown=.15),'e':dict(jawOpen=.16,mouthStretch=.28,mouthSmile=.15),'i':dict(jawOpen=.08,mouthStretch=.38,mouthSmile=.2),'ou':dict(mouthPucker=.75,mouthFunnel=.25,jawOpen=.07),'o':dict(mouthFunnel=.45,mouthPucker=.32,jawOpen=.18),'ch':dict(mouthFunnel=.55,jawOpen=.05),'f':dict(mouthRollLower=.45,mouthUpperUp=.12,jawOpen=.05),'souri':dict(mouthSmile=.55,cheekSquint=.35),'sourit':dict(mouthSmile=.6,cheekSquint=.4,jawOpen=.16,mouthUpperUp=.25),'triste':dict(mouthFrown=.55,mouthShrugLower=.25)}
for x,j in(('0',0),('1',.05),('2',.10),('3',.16),('4',.23),('5',.31),('6',.40),('7',.50)):BOU['s'+x]=dict(jawOpen=j,mouthLowerDown=j*.25,mouthSmile=.28,cheekSquint=.25) # parler en souriant, 8 ouvertures
BOU.update(r1=dict(mouthFunnel=.25,mouthPucker=.18,mouthSmile=.2,jawOpen=.05),r2=dict(mouthFunnel=.25,mouthPucker=.18,mouthSmile=.2,jawOpen=.14),r3=dict(mouthFunnel=.25,mouthPucker=.18,mouthSmile=.2,jawOpen=.27),r4=dict(mouthPucker=.42,mouthFunnel=.14,mouthSmile=.2,jawOpen=.05),t1=dict(mouthStretch=.16,mouthSmile=.28,cheekSquint=.25,jawOpen=.09),t2=dict(mouthStretch=.16,mouthSmile=.28,cheekSquint=.25,jawOpen=.22),m1=dict(mouthPress=.25,mouthSmile=.28,cheekSquint=.25),f1=dict(mouthRollLower=.28,mouthUpperUp=.08,mouthSmile=.28,cheekSquint=.25,jawOpen=.05))
YEU={'ouvert':{},'mi':dict(eyeBlink=.45),'presque':dict(eyeBlink=.78),'ferme':dict(eyeBlink=1.05),'grand':dict(eyeWide=.7,browInnerUp=.3),'plisse':dict(eyeSquint=.7,cheekSquint=.6),'bas':dict(regard=[0,-15]),'basmi':dict(regard=[0,-15],eyeBlink=.42)}
# TETE=15 : seconde bibliothèque du visage, tête vraiment penchée vers ce que tiennent les mains
TETE=float(os.environ.get('TETE',0));DS=D
if TETE:
    D=D+'_penche';os.makedirs(D,exist_ok=True);BOU={k:BOU[k] for k in('repos','souri','triste','serre')};YEU={k:YEU[k] for k in('bas','basmi','ferme')}
sc=A.rendu(int(1080*ECH/2)*2,int(1920*ECH/2)*2,8,.04);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','2'));sc.view_settings.exposure=.3
decor.salon();decor.lumieres(Z);q=A.camera((.07,-2.42,Z-.17),(.022,0,Z-.235),92)
if quoi=='fond':
    d=q.data.dof;d.use_dof=True;d.aperture_fstop=2.2;d.focus_distance=2.33;sc.cycles.samples=40;sc.render.filepath=os.path.abspath(sys.argv[2]);bpy.ops.render.render(write_still=True);print('fini fond',time.time()-t0);sys.exit()
for o in bpy.data.objects:
    if o.type!='CAMERA':o.visible_camera=False
sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
a=A.Acteur(qui);decor.reflet(a.p.cg[2],[k for g,k,p,r in a.p.oe]);o=a.h.o
for n in('os','tissu'):o.modifiers.remove(o.modifiers[n])
R=sc.render;W,Hh=R.resolution_x,R.resolution_y
def etat(g,i,m):
    for b,M_ in zip(a.p.A.pose.bones,g['OS'][i]):b.matrix_basis=Matrix(M_.tolist())
    if TETE:
        B_=a.p.A.pose.bones
        for n_,w_ in(('neck02',.15),('neck03',.25),('head',.60)):
            bpy.context.view_layer.update();b=B_[n_];h_=b.matrix.translation.copy();b.matrix=Matrix.Translation(h_)@Matrix.Rotation(math.radians(TETE*w_),4,'X')@Matrix.Translation(-h_)@b.matrix
        bpy.context.view_layer.update()
    for b in a.p.o.data.shape_keys.key_blocks[1:]:b.value=0
    
    if TEL:TEL.matrix_world=Matrix(g['tel'][i].tolist())
    m=dict(m);a.p.regard(*m.pop('regard',[0,0]));H.mimique(a.p.o,**m);o.data.vertices.foreach_set('co',np.array(g['T'][i]).ravel());o.data.update();a.p.maj();a.h.maj()
def rend(f,spp,seuil,b=None):
    if os.path.exists(f):return
    t=time.time();sc.cycles.samples=spp;sc.cycles.adaptive_threshold=seuil;R.use_border=b is not None
    if b:R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=b[0]/W,b[2]/W,1-b[3]/Hh,1-b[1]/Hh
    R.filepath=f+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(f+'.tmp.png',f);print(f,round(time.time()-t,1),flush=True)
def cam():
    """matrice de projection monde -> pixels"""
    dg=bpy.context.evaluated_depsgraph_get();return np.array(q.calc_matrix_camera(dg,x=W,y=Hh)@q.matrix_world.inverted())
def proj(P,M):
    h=np.c_[P,np.ones(len(P))]@M.T;return np.stack([(h[:,0]/h[:,3]+1)/2*W,(1-h[:,1]/h[:,3])/2*Hh],1)
GE={'corps':sys.argv[2] if len(sys.argv)>2 else '','pov':'doigt'}.get(quoi,'pouce');g0=np.load(f'{DS}/{GE}.npz');g0=dict(g0);TEL=None
if GE in('tel','doigt'):
    import objets;TEL=objets.telephone((.80,.90,1.),1.6);TEL.rotation_mode='QUATERNION'
assert np.abs(g0['v0']-a.h.v0).max()<1e-5
def boites():
    etat(g0,0,{});M=cam();T_=a.p._tete();z=a.p.cg[2];y=a.p.cg[1]-.03;P=lambda x,dz:proj(np.array([list(T_@Vector((x,y,z+dz)))]),M)[0]
    b=lambda x,h,l:[int(P(-x,h)[0])//2*2,int(P(0,h)[1])//2*2,int(P(x,h)[0])//2*2,int(P(0,l)[1])//2*2];return dict(tete=b(.125,.175,-.175),bouche=b(.092,-.022,-.168),yeux=b(.092,.075,-.050))
if quoi=='corps':
    nom,k,n=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);bx=boites()
    for i in range(k,len(g0['T']),n):etat(g0,i,{});R.resolution_x=1520;rend(f'{D}/l_{nom}_{i:02d}.png',7,.05) # image large : les bras restent entiers quand on recule
if quoi=='visage':
    k,n=int(sys.argv[2]),int(sys.argv[3]);bx=boites();L=[('tete',f'{D}/tete.png',{})]+[('bouche',f'{D}/b_{x}.png',m) for x,m in BOU.items()]+[('yeux',f'{D}/y_{x}.png',m) for x,m in YEU.items()]
    for z_,f,m in [l for l in L if not os.path.exists(l[1])][k::n]:etat(g0,0,m);rend(f,int(os.environ.get('SPPV',48)),.012,bx[z_])
if quoi=='pov':
    # par ses yeux : téléphone en main (0), puis la seule main gauche avec l'index tendu (1)
    from bpy_extras.object_utils import world_to_camera_view as WV
    etat(g0,-1,{});e=Vector((-.012,a.p.cg[1]-.075,a.p.cg[2]-.02));c=TEL.matrix_world.translation.copy();y=(TEL.matrix_world.to_3x3()@Vector((0,1,0))).normalized();q.location=e;dv=(c-y*.004-e).normalized();up=(y-dv*y.dot(dv)).normalized();up=(up+.35*(Vector((0,0,1))-dv*dv.z).normalized()).normalized();rt=dv.cross(up).normalized();up=rt.cross(dv);q.rotation_euler=Matrix((rt,up,-dv)).transposed().to_euler();q.data.lens=float(os.environ.get('LENS',35))
    A.L.lampe(tuple(e+Vector((-.45,.05,.45))),tuple(c),.6,.6,5.5,(1,.95,.88));bpy.context.view_layer.update()
    json.dump([[round(v[0]*W,2),round((1-v[1])*Hh,2)] for v in(WV(sc,q,Vector(p)) for p in objets.coins(TEL))],open(f'{D}/pov.json','w'))
    for k in map(int,sys.argv[2:]):
        if 1:
            for ob in(a.p.o,a.h.o):
                gi={z.index for z in ob.vertex_groups if z.name.endswith('.L') and z.name.startswith(('lowerarm','upperarm','wrist','finger','metacarpal','shoulder'))};w=np.array([sum(z.weight for z in v.groups if z.group in gi) for v in ob.data.vertices]);vg=ob.vertex_groups.new(name='gauche');[vg.add([int(j)],1.,'REPLACE') for j in np.where(w>.5)[0]];m=ob.modifiers.new('gauche','MASK');m.vertex_group='gauche';m.invert_vertex_group=k==0
                ob.modifiers.move(ob.modifiers.find('gauche'),0) if ob is a.h.o else None
            if k==1:
                for ob in [TEL]+list(TEL.children):ob.hide_render=True
        rend(f"{D}/pov{k}.png",int(os.environ.get('SPP',48)),.012)
if quoi=='geo':
    from mathutils.bvhtree import BVHTree
    bx=boites();M=cam();ob=a.p.o
    for m in ob.modifiers:
        if m.type in('SUBSURF','MASK'):m.show_viewport=False
    def lit():bpy.context.view_layer.update();e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.zeros(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',c);return c.reshape(-1,3).astype(float)
    C0=lit();me=ob.data;bv=BVHTree.FromPolygons([tuple(p) for p in C0],[tuple(f.vertices) for f in me.polygons if f.material_index==0]);cp=q.matrix_world.translation;vis=[]
    for i in range(13380):
        if C0[i,2]<a.p.cg[2]-.30:continue
        d=Vector(C0[i])-cp;L_=d.length;h=bv.ray_cast(cp,d.normalized())
        if h[0] is not None and h[3]>L_-.0035:vis.append(i)
    vis=np.array(vis);K={}
    for kb in me.shape_keys.key_blocks[1:]:
        kb.value=1.;K[kb.name]=(lit()[vis]-C0[vis]).astype(np.float32);kb.value=0.
    w=np.zeros(len(vis));gi={g.index:g.name for g in ob.vertex_groups}
    for j,i in enumerate(vis):w[j]=sum(g.weight*(1. if gi[g.group].startswith(('head','jaw','eye','oris','levator','temporalis','orbicularis','special','tongue','risorius')) else .75 if gi[g.group]=='neck03' else .45 if gi[g.group]=='neck02' else .2 if gi[g.group]=='neck01' else 0) for g in me.vertices[i].groups)
    ch=a.p.P[2].h;pc=np.zeros(len(ch.points)*3,np.float32);ch.points.foreach_get('position',pc);pc=pc.reshape(-1,3)[::997].astype(float)
    np.savez(f'{D}/geo.npz',P=C0[vis],vis=vis,w=np.clip(w,0,1),noms=list(K),K=np.array(list(K.values())),M=M,cheveux=pc,pivot=np.array(a.p.h['neck02']),tissu=a.h.v[::7]);T_=a.p._tete();c=a.p.cg;ir=[proj(np.array([list(T_@Vector((sx*c[0]+dx,c[1]-a.p.re,c[2])))for dx in(0,.0061)]),M) for sx in(1,-1)];json.dump(dict(iris=[[p[0].tolist(),float(abs(p[1,0]-p[0,0]))] for p in ir],oeil=float(a.p.re),W=W,H=Hh,boites=bx,bouches=BOU,yeux=YEU),open(f'{D}/bib.json','w'));print(len(vis),'points visibles',bx,'poids',w.min(),w.max())
print('fini',quoi,round(time.time()-t0,1))
