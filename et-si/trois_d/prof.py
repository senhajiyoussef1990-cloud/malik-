import sys,time,os;sys.argv=['images.py','essai','0','0','1',os.environ.get('E','.6667'),'8'];exec(open('images.py').read());import time
etat(5);sc.render.threads=4
def r(nom,spp=8,b=None):
    t=time.time();sc.cycles.samples=spp;sc.cycles.adaptive_threshold=.05;R=sc.render;R.use_border=b is not None
    if b:R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=b;R.use_crop_to_border=True
    R.filepath=os.getcwd()+f'/prof_{nom}.png';bpy.ops.render.render(write_still=True);print(nom,round(time.time()-t,1),flush=True)
r('un',1);r('huit',8);r('bouche',32,(.38,.52,.66,.71))
sc.render.use_persistent_data=True;r('p1',1,(.38,.52,.66,.71));r('p2',32,(.38,.52,.66,.71))
for p in a.p.P:p.o.hide_render=True
r('chauve',8)
