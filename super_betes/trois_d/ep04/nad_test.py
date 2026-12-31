from arthro import *
studio.BR=(.3,.36,.25)
PLANS=dict(cote=dict(cl='moyen',p=(-6,-7,4),c=(0,-.1,.1),f=60,d=.05,fl=(0,-.4,.2)),haut=dict(cl='moyen',p=(0,-3,10),c=(0,-.2,.1),f=60,d=.05,fl=(0,0,.4)),face=dict(cl='gros',p=(-1.6,-7,1.4),c=(0,-.8,.1),f=110,d=.05,fl=(0,-1,.1)),ins=dict(cl='moyen',p=(-6,-9,5),c=(0,.5,.2),f=50,d=.05,fl=(0,0,.2)))
PC=PLANS[PLAN];ETAT['cl']=PC['cl']
from darwin import *
ciel((.2,.22,.16),(.9,.95,.95),1.);lampe((-5,-6,8),(0,0,0),2,500,(1,.95,.88));lampe((5,6,6),(0,0,0),3,900,(1,.9,.75))
maille('s',np.array([(-40,-40,-.62),(40,-40,-.62),(40,40,-.62),(-40,40,-.62)],float),[(0,1,2,3)],matiere('sol',(.25,.22,.17),.9))
camera(PC,(30,190))
if PLAN=='ins':
    A=Libellule();B=Ephemere()
    def pose(t): A.pose(t,qz(.3),(-.8,0,.4),1.);B.pose(t,qz(-.4),(2,-1,.3),.4)
else:
    D=Darwin()
    def pose(t):
        P={(c,k):V3(c*(1.0,1.75,1.45,1.35)[k],(-2.75,-1.75,-.35,1.35)[k],-.6) for c in(-1,1) for k in range(4)}
        D.pose(t,np.eye(3),(0,0,0),P)
rendu(pose,[bpy.data.objects['s']] if 0 else [o for o in bpy.data.objects if o.name!='s' and o.type in('MESH','CURVES')])
