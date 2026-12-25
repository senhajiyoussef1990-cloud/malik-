"""petit langage pour écrire les matières"""
import math
import bpy,numpy as np,os
def srgb(h):
    if not isinstance(h,str):return np.array(h,float)
    h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
class N:
    def __init__(s,nom):
        s.m=bpy.data.materials.new(nom);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=next(n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED');s.o=next(n for n in s.t.nodes if n.type=='OUTPUT_MATERIAL')
    def n(s,typ,ent={},sortie=0,**p):
        x=s.t.nodes.new('ShaderNode'+typ)
        for k,v in p.items():setattr(x,k,v)
        for k,v in ent.items():s.met(x.inputs[k],v)
        return x.outputs[sortie]
    def met(s,i,v):
        if isinstance(v,bpy.types.NodeSocket):s.t.links.new(v,i)
        else:
            if isinstance(v,str):v=(*srgb(v),1)
            if hasattr(i.default_value,'__len__') and not hasattr(v,'__len__'):v=[v]*len(i.default_value)
            if hasattr(v,'__len__') and len(v)==3 and hasattr(i.default_value,'__len__') and len(i.default_value)==4:v=(*v,1)
            i.default_value=v
    def bsdf(s,**k):
        for a,v in k.items():s.met(s.b.inputs[a.replace('_',' ')],v)
    def attr(s,nom,sortie='Fac'):return s.n('Attribute',{},sortie,attribute_name=nom)
    def math(s,op,a,b=0.,c=0.,clamp=False):
        x=s.t.nodes.new('ShaderNodeMath');x.operation=op;x.use_clamp=clamp;s.met(x.inputs[0],a);s.met(x.inputs[1],b);s.met(x.inputs[2],c);return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=mode;s.met(x.inputs[0],f);s.met(x.inputs[6],a);s.met(x.inputs[7],b);return x.outputs[2]
    def etale(s,v,a,b,c=0.,d=1.,doux=True):
        x=s.t.nodes.new('ShaderNodeMapRange');x.interpolation_type='SMOOTHSTEP' if doux else 'LINEAR'
        for i,q in enumerate((v,a,b,c,d)):s.met(x.inputs[i],q)
        return x.outputs[0]
    def bruit(s,vec,ech,det=3,rug=.5,dist=0.):return s.n('TexNoise',{'Vector':vec,'Scale':ech,'Detail':det,'Roughness':rug,'Distortion':dist})
    def voro(s,vec,ech,**k):return s.n('TexVoronoi',{'Vector':vec,'Scale':ech},**k)
    def bosse(s,h,force,dist,prec=None):
        e={'Height':h,'Strength':force,'Distance':dist}
        if prec is not None:e['Normal']=prec
        return s.n('Bump',e)
    def image(s,f):
        x=s.t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(f,check_existing=True);x.image.colorspace_settings.name='Non-Color';return x.outputs[0]
    def ech(s,vec,e):return s.n('Mapping',{'Vector':vec,'Scale':e})
TX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'don/mpfb2/textures/')
def peau(clair,fonce,rouge,levres,taches=.3,age=0.,barbe=0.):
    p=N('peau');r=p.attr('repos','Vector');z=p.attr('zones','Color');sep=p.t.nodes.new('ShaderNodeSeparateColor');p.t.links.new(z,sep.inputs[0]);rg,cerne,bb=sep.outputs[0],sep.outputs[1],sep.outputs[2]
    lv=p.image(TX+'mpfb_lips.jpg');ong=p.image(TX+'mpfb_fingernails.jpg');bo=p.image(TX+'mpfb_inside-mouth.jpg')
    lv=p.etale(p.math('ADD',lv,p.math('MULTIPLY',p.math('SUBTRACT',p.bruit(r,500,2),.5),.35)),.30,.72)
    c=p.mix(p.etale(p.bruit(r,14,4,.6),.25,.80,.12,.62),clair,fonce);c=p.mix(p.math('MULTIPLY',p.etale(p.bruit(r,90,4,.65),.40,.72),.30),c,rouge)
    c=p.mix(p.math('MULTIPLY',rg,.62),c,rouge);c=p.mix(p.math('MULTIPLY',cerne,.26),c,p.mix(.45,fonce,'#5a3034'))
    if barbe:c=p.mix(p.math('MULTIPLY',p.math('MULTIPLY',bb,barbe),p.etale(p.bruit(r,1400,1),.3,.6,.55,1.)),c,'#5a4038')
    # taches, grains de beauté
    g=p.math('MULTIPLY',p.etale(p.voro(r,230),.10,.24,1.,0.),p.etale(p.bruit(r,30,2),.52,.66));c=p.mix(p.math('MULTIPLY',g,taches),c,p.mix(.55,fonce,'#3b1a10'))
    g=p.etale(p.voro(r,21),.013,.021,1.,0.);c=p.mix(p.math('MULTIPLY',g,.75*min(1,taches*2)),c,'#3a1a12')
    c=p.mix(p.math('MULTIPLY',lv,.74),c,p.mix(p.etale(p.bruit(r,260,3),.3,.7),levres,p.mix(.35,levres,rouge)));c=p.mix(bo,c,'#8c2f32');c=p.mix(p.math('MULTIPLY',ong,.50),c,'#e6ab98')
    # relief : pores, sillons fins, stries des lèvres
    po=p.voro(r,820,feature='SMOOTH_F1');po=p.etale(po,.05,.42);fin=p.bruit(r,1500,3,.6);sil=p.n('TexVoronoi',{'Vector':p.ech(r,(1,1,.55)),'Scale':620},feature='DISTANCE_TO_EDGE');sil=p.etale(sil,0,.12)
    pv=p.math('SUBTRACT',1.,lv);n=p.bosse(p.bruit(r,70,4),.22,.0012);n=p.bosse(po,p.math('MULTIPLY',p.math('ADD',.17,p.math('MULTIPLY',rg,.20)),pv),.00055,n);n=p.bosse(sil,p.math('MULTIPLY',pv,.14),.00030,n);n=p.bosse(fin,.22,.00022,n)
    st=p.n('TexNoise',{'Vector':p.ech(r,(1,.25,.12)),'Scale':700,'Detail':2.});n=p.bosse(st,p.math('MULTIPLY',lv,.75),.0009,n)
    mz=p.attr('mains','Color');ms=p.t.nodes.new('ShaderNodeSeparateColor');p.t.links.new(mz,ms.inputs[0]);ma=ms.outputs[0];dj=p.math('MULTIPLY',p.math('SUBTRACT',ms.outputs[1],.5),.04)
    dj=p.math('ADD',dj,p.math('MULTIPLY',p.math('SUBTRACT',p.bruit(r,160,2),.5),.0022));env=p.math('EXPONENT',p.math('MULTIPLY',-1.,p.math('POWER',p.math('DIVIDE',dj,.0036),2.)));vag=p.math('MULTIPLY',p.math('SUBTRACT',p.math('COSINE',p.math('MULTIPLY',dj,2*math.pi/.0021)),1.),.5)
    h_=p.math('MULTIPLY',p.math('MULTIPLY',env,vag),ma);h_=p.math('MULTIPLY',h_,p.math('SUBTRACT',1.,ong));n=p.bosse(h_,.55,.0007,n);c=p.mix(p.math('MULTIPLY',p.math('MULTIPLY',env,ma),p.math('MULTIPLY',p.math('MULTIPLY',vag,-1.),.30)),c,p.mix(.6,rouge,'#4a2015'))
    ql=p.n('TexVoronoi',{'Vector':p.ech(r,(1,1,1)),'Scale':760},feature='DISTANCE_TO_EDGE');n=p.bosse(p.etale(ql,0,.14),p.math('MULTIPLY',ma,.35),.00035,n);c=p.mix(p.math('MULTIPLY',p.math('MULTIPLY',ma,p.etale(p.bruit(r,55,3,.6),.42,.7)),.28),c,rouge)
    c=p.mix(p.math('MULTIPLY',ms.outputs[2],.93),c,'#1c0705')
    if age:
        ri=p.n('TexNoise',{'Vector':p.ech(r,(.35,.6,1.5)),'Scale':170,'Detail':5.,'Distortion':.6});n=p.bosse(ri,.55*age,.0022,n);r2=p.n('TexVoronoi',{'Vector':p.ech(r,(1,1,1.6)),'Scale':190},feature='DISTANCE_TO_EDGE');n=p.bosse(p.etale(r2,0,.16),.5*age,.0010,n)
    ru=p.math('ADD',.47,p.math('MULTIPLY',p.math('SUBTRACT',p.bruit(r,240,3),.5),.24));ru=p.math('SUBTRACT',ru,p.math('MULTIPLY',rg,.05));ru=p.math('SUBTRACT',ru,p.math('MULTIPLY',lv,.09));ru=p.math('SUBTRACT',ru,p.math('MULTIPLY',ong,.24));ru=p.math('SUBTRACT',ru,p.math('MULTIPLY',bo,.18))
    p.bsdf(Base_Color=c,Roughness=ru,Normal=n,Specular_IOR_Level=.42,Subsurface_Weight=.55,Subsurface_Scale=.0045,Subsurface_Radius=(1.,.32,.16),Sheen_Weight=.06,Sheen_Roughness=.5);return p.m
def iris(c1,c2,anneau):
    """globe : axe du regard = -Y, rayon ramené à 1"""
    p=N('oeil');v=p.n('TexCoord',{},'Object');s=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(v,s.inputs[0]);x,y,z=s.outputs
    d=p.math('SQRT',p.math('ADD',p.math('MULTIPLY',x,x),p.math('MULTIPLY',z,z)));a=p.math('ARCTAN2',z,x);av=p.math('LESS_THAN',y,0.)
    cb=p.t.nodes.new('ShaderNodeCombineXYZ');p.met(cb.inputs[0],p.math('COSINE',a));p.met(cb.inputs[1],p.math('SINE',a));p.met(cb.inputs[2],p.math('MULTIPLY',d,.6))
    fib=p.bruit(cb.outputs[0],14,6,.7,.3);fi2=p.bruit(cb.outputs[0],38,3,.6);R=.485;PU=.175
    t=p.etale(d,PU,R,doux=False);ci=p.mix(p.etale(p.math('ADD',fib,p.math('MULTIPLY',t,-.12)),.34,.60),c1,c2);ci=p.mix(p.math('MULTIPLY',p.etale(fi2,.5,.72),.4),ci,p.mix(.5,c2,'#f3d9a8'));ci=p.mix(p.math('MULTIPLY',p.etale(d,PU,PU+.09,1.,0.),.5),ci,c1)
    ci=p.mix(p.etale(p.math('ADD',d,p.math('MULTIPLY',fib,.03)),R-.075,R,0.,.93),ci,anneau);ci=p.mix(p.etale(d,PU-.012,PU+.012,1.,0.),ci,'#020101')
    ve=p.bruit(p.ech(v,(1,1,1)),5,6,.75,1.6);ve=p.etale(p.math('ABSOLUTE',p.math('SUBTRACT',ve,.5)),0,.022,1.,0.);sc=p.mix(p.etale(d,.55,1.),'#eee7e0','#dfc3b6');sc=p.mix(p.math('MULTIPLY',ve,p.etale(d,.55,.95,.0,.40)),sc,'#a8453c')
    c=p.mix(p.math('MULTIPLY',av,p.etale(d,R-.012,R+.022,1.,0.)),sc,ci);p.bsdf(Base_Color=c,Roughness=.35,Subsurface_Weight=.15,Subsurface_Scale=.002,Specular_IOR_Level=.3);return p.m
def cornee():
    p=N('cornee');p.bsdf(Base_Color=(1,1,1,1),Roughness=.0,IOR=1.376,Transmission_Weight=1.);lp=p.t.nodes.new('ShaderNodeLightPath');tr=p.n('BsdfTransparent');mx=p.t.nodes.new('ShaderNodeMixShader')
    p.met(mx.inputs[0],p.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']));p.t.links.new(p.b.outputs[0],mx.inputs[1]);p.t.links.new(tr,mx.inputs[2]);p.t.links.new(mx.outputs[0],p.o.inputs[0]);return p.m
def simple(nom,c,r=.5,**k):p=N(nom);p.bsdf(Base_Color=c,Roughness=r,**k);return p.m
def dent():
    p=N('dent');r=p.n('TexCoord',{},'Generated');c=p.mix(p.etale(p.n('SeparateXYZ',{'Vector':r},2),.0,.35),'#e9dcc4','#f3ece0');p.bsdf(Base_Color=c,Roughness=.16,Subsurface_Weight=.25,Subsurface_Scale=.0015,Coat_Weight=.35,Coat_Roughness=.05);return p.m
def poil(nom,mel,roux=.35,rug=.32,gris=0.):
    p=N(nom);h=p.t.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='MELANIN';h.inputs['Melanin'].default_value=mel;h.inputs['Melanin Redness'].default_value=roux;h.inputs['Roughness'].default_value=rug;h.inputs['Radial Roughness'].default_value=.35;h.inputs['Random Color'].default_value=.18+gris;h.inputs['Random Roughness'].default_value=.2;hi=p.t.nodes.new('ShaderNodeHairInfo');p.t.links.new(hi.outputs['Random'],h.inputs['Random'])
    p.t.links.new(h.outputs[0],p.o.inputs[0]);return p.m
