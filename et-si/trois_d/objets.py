"""objets de l'épisode : téléphone, carte bancaire, radio (dimensions réelles, en mètres)"""
import bpy,bmesh,math,numpy as np
import noeuds as M
from mathutils import Matrix,Vector
def rond(nom,w,h,e,r,m,bis=.0012,seg=10):
    """plaque aux coins ronds, centrée, épaisseur e selon z"""
    b=bmesh.new();v=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1):a=math.radians(a0+90*i/seg);v.append(b.verts.new((cx+r*math.cos(a),cy+r*math.sin(a),-e/2)))
    f=b.faces.new(v);q=bmesh.ops.extrude_face_region(b,geom=[f]);bmesh.ops.translate(b,verts=[x for x in q['geom'] if isinstance(x,bmesh.types.BMVert)],vec=(0,0,e));bmesh.ops.recalc_face_normals(b,faces=b.faces)
    me=bpy.data.meshes.new(nom);b.to_mesh(me);b.free();o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if bis:d=o.modifiers.new('b','BEVEL');d.width=bis;d.segments=4;d.limit_method='ANGLE';d.angle_limit=math.radians(50)
    me.shade_smooth();return o
def telephone(ecran=(.96,.97,1.),force=1.):
    """écran = plan z>0 ; renvoie (racine, coins de l'écran en repère local)"""
    r=bpy.data.objects.new('tel',None);bpy.context.collection.objects.link(r);W,H,E=.0725,.150,.0082
    p=M.N('dos');p.bsdf(Base_Color='#1c2733',Roughness=.32,Metallic=.0,Coat_Weight=.5,Coat_Roughness=.12);al=M.simple('alu','#3b4652',.28,Metallic=1.);ver=M.simple('verre','#05070a',.06)
    L=[rond('coque',W,H,E,.0115,p.m,.0026),rond('cadre',W+.0006,H+.0006,E*.45,.0118,al,.0008),rond('vitre',W-.0022,H-.0022,.0006,.0105,ver,.0002)];L[2].location.z=E/2
    e=M.N('ecran');n=e.t.nodes.new('ShaderNodeEmission');n.inputs[0].default_value=(*ecran,1);n.inputs[1].default_value=force;o=[q for q in e.t.nodes if q.type=='OUTPUT_MATERIAL'][0];e.t.links.new(n.outputs[0],o.inputs[0]);w,h=W-.0060,H-.0060;s=rond('ecran',w,h,.0002,.0085,e.m,0);s.location.z=E/2+.0005;L.append(s)
    bl=rond('bloc',.030,.032,.0020,.008,p.m,.0008);bl.location=(-.0175,.054,-E/2-.0009);L.append(bl)
    for x,y in((-.0245,.0615),(-.0105,.0615),(-.0245,.0465)):
        for ra,z,m in((.0056,.0024,al),(.0044,.0028,ver)):bpy.ops.mesh.primitive_cylinder_add(radius=ra,depth=.001,location=(x,y,-E/2-z),vertices=40);q=bpy.context.object;q.data.materials.append(m);L.append(q)
    for y,l in((.030,.012),(.012,.012)):q=rond('bouton',.0012,l,.0024,.0005,al,0);q.location=(-W/2-.0004,y,0);L.append(q)
    for q in L:q.parent=r
    r['coins']=[-w/2,h/2,w/2,h/2,w/2,-h/2,-w/2,-h/2];r['z']=E/2+.0007;return r
def coins(r):
    c=list(r['coins']);return np.array([list(r.matrix_world@Vector((c[2*i],c[2*i+1],r['z']))) for i in range(4)])
def pose_tel(r,P,T,c='R'):
    """pose le téléphone dans la main : a = angle de l'axe long par rapport aux doigts, d = distance paume, df/dk = glissement"""
    o,f,n,k=__import__('pose').repere_main(P,c);a=math.radians(T.get('a',22));y=(f*math.cos(a)+k*math.sin(a)).normalized();z=(n+f*T.get('bf',0)+k*T.get('bk',0));z=(z-y*z.dot(y)).normalized();x=y.cross(z);r.matrix_world=Matrix.Translation(o+n*T.get('d',.030)+f*T.get('df',.045)+k*T.get('dk',0))@Matrix((x,y,z)).transposed().to_4x4();bpy.context.view_layer.update()
