"""prise.py : règle les doigts pour qu'ils touchent le téléphone sans le traverser (limites humaines respectées)"""
import sys,time,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,pose,objets;from mathutils import Vector;from scipy.optimize import least_squares
a=A.Acteur('MALIK',.15,False);P=a.P;r=objets.telephone()
for o in bpy.data.objects:
    if o.type not in('ARMATURE',) and o is not r:o.hide_viewport=True
W,H,E=.0731,.1506,.0084;B=dict(pose.TEL,avant=(.44,-.78,.38),doigts=(.16,-.50,.84),paume=(.14,.82,.52));b=P.A.pose.bones;c='R'
def th(p):
    q=[]
    for i in range(3):az,el=p[2*i:2*i+2];q.append((np.cos(el)*np.cos(az),np.sin(el),np.cos(el)*np.sin(az)))
    return q
def deplie(v):return dict(B,a=v[0],d=v[1],df=v[2],dk=v[3],bf=v[4],bk=v[5],flex=[(v[6+3*i],v[7+3*i],v[8+3*i]) for i in range(4)],pouce=[tuple(map(float,q)) for q in th(v[18:24])],ecart=v[24],doigts=tuple(v[25:28]),paume=tuple(v[28:31]),avant=tuple(v[31:34]))
def sdf(p):q=np.abs(p)-np.array([W,H,E])/2;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)
RA={1:(.0105,.0098,.0088),2:(.0088,.0078,.0070),3:(.009,.008,.0072),4:(.0085,.0075,.0068),5:(.0076,.0066,.006)};n=0
x0=np.array([24,.030,.034,0,0,0]+[14,24,14,18,34,22,20,40,26,24,44,28]+[.75,.55,.45,.45,.25,.35]+[1.]+[.16,-.50,.84]+[.14,.82,.52]+[.44,-.78,.38]);sc=np.array([10,.01,.015,.015,.2,.2]+[15]*12+[.4]*6+[3]+[.3]*9)
lo=np.array([5,.018,.01,-.03,-.4,-.4]+[0,4,2]*4+[-.6,-.3]*3+[-2]+[-.4,-.95,.4]+[-.5,.4,.0]+[.1,-1,.1]);hi=np.array([42,.05,.07,.03,.4,.4]+[60,85,55]*4+[1.5,1.2]*3+[5]+[.7,-.05,1.]+[.6,1.,1.]+[.8,-.5,.7])
P.raz();P.torse();pose.jambes(P);pose.bras_repos(P,'L')
def res(u):
    global n;n+=1;v=u*sc;T=deplie(v);pose.tel_leve(P,1.,0,T);objets.pose_tel(r,P,T);I=np.array(r.matrix_world.inverted());L=lambda p:np.array(p)@I[:3,:3].T+I[:3,3];R=[]
    for f in range(1,6):
        for j in(1,2,3):
            q=b[f'finger{f}-{j}.{c}'];h,t=L(q.head),L(q.tail);k=np.linspace(.1,.92,4)[:,None];pt=h+(t-h)*k;R+=list(np.minimum(sdf(pt)-RA[f][j-1],0)*900)
        t=L(b[f'finger{f}-3.{c}'].tail)
        if f==1:R+=list((t-np.array([W/2+.0085,.012,.004]))*np.array([1,.25,1])*220)
        elif f==2:R+=[(sdf(t)-.0065)*220,max(0,t[2]+E/2)*300]
        else:R+=[(t[0]+W/2+.0055)*220,(t[2]-(-.001))*110]
    w=b[f'wrist.{c}'].head
    for nm in('finger2-1','finger3-1','finger4-1','finger5-1'):R.append(min(0,sdf(L(b[f'{nm}.{c}'].head))-.013)*900)
    R+=[(v[8+3*i]-.6*v[7+3*i])*.12 for i in range(4)]+[(v[6+3*i]-v[9+3*i])*.05+.25 if v[6+3*i]>v[9+3*i]+8 else 0 for i in range(3)];m=r.matrix_world;ce=np.array(m.translation);oe=np.array([0,a.p.cg[1]-.03,a.p.cg[2]])-ce;oe/=np.linalg.norm(oe);nz=np.array(m.col[2][:3]);ny=np.array(m.col[1][:3]);R+=list((nz-oe)*5)+[(ny[0]-.03)*7]+list((ce-np.array([-.055,-.335,1.375]))*22)
    q=[np.array(z) for z in T['pouce']];g=[np.degrees(np.arccos(np.clip(q[i]@q[i+1],-1,1))) for i in(0,1)];R+=[max(0,g[0]-24)*.12,max(0,g[1]-20)*.12,max(0,q[1][1]-q[0][1]-.1)*3,max(0,q[2][1]-q[1][1]-.1)*3,(P.r['poignet_lat.R']+5)*.04,(P.r['poignet_flex.R'])*.02];R+=list((v-x0)/sc*.12);R+=[max(0,abs(P.r['poignet_lat.R'])-20)*.3];return np.array(R)
s=least_squares(res,x0/sc,bounds=(lo/sc,hi/sc),max_nfev=30,diff_step=.02);T=deplie(s.x*sc);R=res(s.x);print('traverse max',R[:0].size,min(R[i] for k in range(5) for i in range(0))if 0 else '');print('coût',s.cost.round(3),'éval',n,round(time.time()-t0,1),'limites',P.controle());
T={k:(np.array(v).round(4).tolist() if not isinstance(v,(int,float)) else round(float(v),4)) for k,v in T.items()};json.dump(T,open('prise.json','w'));print(json.dumps(T))
