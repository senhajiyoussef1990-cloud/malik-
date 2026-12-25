import sys;sys.path[:0]=['.','../3d'];import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos,acteur as A,noeuds as M
f=persos.MALIK;o,co,_,_=H.creer('x',f['macros'],f['details'],('body',));o.data.materials.append(M.simple('p','#b8b0a8'));o.modifiers.new('s','SUBSURF').render_levels=1;A.studio(1.5);sc=A.rendu(360,360,8)
A.camera((.7,-1.6,1.4),(0,0,1.3),90);sc.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
