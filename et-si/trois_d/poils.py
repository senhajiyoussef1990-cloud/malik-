"""poils attachés à la peau : chaque racine suit son triangle, donc suit mimiques et mouvements"""
import bpy,numpy as np
def evalue(o,niv=2):
    s=o.modifiers.get('s');
    if s:s.levels=niv
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();n=len(m.vertices);v=np.zeros(n*3,np.float32);m.vertices.foreach_get('co',v);t=np.zeros(len(m.loop_triangles)*3,np.int32);m.loop_triangles.foreach_get('vertices',t);k=np.zeros(len(m.loop_triangles),np.int32);m.loop_triangles.foreach_get('material_index',k);nn=np.zeros(n*3,np.float32);m.vertices.foreach_get('normal',nn);e.to_mesh_clear();return v.reshape(-1,3).astype(float),t.reshape(-1,3),k,nn.reshape(-1,3).astype(float)
def u(a):return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def repere(v,t,nn,tri,ba):
    T=t[tri];P=(v[T]*ba[:,:,None]).sum(1);n=u((nn[T]*ba[:,:,None]).sum(1));x=v[T[:,1]]-v[T[:,0]];x=u(x-(x*n).sum(1,keepdims=True)*n);return P,np.stack([x,np.cross(n,x),n],1)
class Poils:
    def __init__(s,nom,o,ev,tri,ba,pts,rad,mat):
        s.o=o;s.tri=tri;s.ba=ba;P,R=repere(ev[0],ev[1],ev[3],tri,ba);s.loc=np.einsum('nij,nkj->nki',R,pts-P[:,None]);n,k=pts.shape[:2]
        h=bpy.data.hair_curves.new(nom);h.add_curves([k]*n);h.materials.append(mat);rad=np.broadcast_to(rad,(n,k)).astype(np.float32);h.points.foreach_set('radius',rad.ravel());h.points.foreach_set('position',pts.astype(np.float32).ravel());s.h=h;s.ob=bpy.data.objects.new(nom,h);bpy.context.collection.objects.link(s.ob)
    def suit(s,ev):
        P,R=repere(ev[0],ev[1],ev[3],s.tri,s.ba);p=P[:,None]+np.einsum('nij,nki->nkj',R,s.loc);s.h.points.foreach_set('position',p.astype(np.float32).ravel());s.h.update_tag()
def seme(ev,masque,N,rng):
    """tire N racines, densité proportionnelle au masque (par sommet) × aire"""
    v,t,k,nn=ev;a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1);w=a*masque[t].mean(1)*(k==0);tri=rng.choice(len(t),N,p=w/w.sum());r=np.sqrt(rng.random(N));q=rng.random(N);ba=np.stack([1-r,r*(1-q),r*q],1);return tri,ba
