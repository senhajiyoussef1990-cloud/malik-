import sys;sys.path.insert(0,'.');sys.path.insert(0,'../3d')
import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos
from mathutils import Vector
o,co,V,asy=H.creer('malik',**persos.JEUNE);print('asym avant',asy[0],'sans miroir',asy[1],'taille',co[:13380,2].max())
A=H.squelette(o,co);m=bpy.data.materials.new('argile');m.use_nodes=True;b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];b.inputs['Base Color'].default_value=(.45,.24,.14,1);b.inputs['Roughness'].default_value=.5;b.inputs['Subsurface Weight'].default_value=.1;b.inputs['Subsurface Scale'].default_value=.01
bl=bpy.data.materials.new('b');bl.use_nodes=True
for g in o['groupes']:o.data.materials.append(m if g=='body' else bl)
s=o.modifiers.new('s','SUBSURF');s.render_levels=2
z=co[13606:13614].mean(0)[2];import salon;sc=bpy.context.scene
def lampes():
    import salon as L;L.lampe((-1.2,-1.6,z+.7),(0,0,z),.9,.9,45,(1,.95,.88));L.lampe((1.6,-1.2,z+.1),(0,0,z),1.4,1.4,12,(.85,.92,1));L.lampe((1,1.2,z+.7),(0,0,z),.5,1,40,(1,.9,.75))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.5,.55,.6,1);bg.inputs[1].default_value=.4
lampes();sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.render.resolution_x=420;sc.render.resolution_y=520;sc.view_settings.view_transform='AgX'
i=0
for mi,vues in(({},((0,-1.6),(1.05,-1.2),(1.6,0))),(dict(mouthSmile=.7,cheekSquint=.4,jawOpen=.12,mouthUpperUp=.2),((0,-1.6),)),(dict(browInnerUp=.8,eyeWide=.3,mouthFrown=.3,jawOpen=.08),((0,-1.6),))):
    for k in o.data.shape_keys.key_blocks:k.value=0
    H.mimique(o,**mi)
    for x,y in vues:
        c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);q.location=(x,y,z);q.rotation_euler=(Vector((0,-.05,z-.02))-q.location).to_track_quat('-Z','Y').to_euler();c.lens=135;sc.camera=q;sc.render.filepath=f'{sys.argv[1]}{i}.png';bpy.ops.render.render(write_still=True);i+=1
