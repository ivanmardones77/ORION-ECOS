# retoque de Orion dentro de Blender: guantes continuos y flequillo más corto a los lados. Vale igual en vivo que sin ventana
import bpy,bmesh,numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
ORI='Orion' in bpy.data.objects;o=bpy.data.objects['Orion' if ORI else 'Ada'];me=o.data;assert not me.get('guantes'),'ya retocado';me['guantes']=1;N0=len(me.vertices)-1108;M0=13159   # las manos del maniquí son los últimos 1108 vértices
V=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',V);V=V.reshape(-1,3);GN=[g.name for g in o.vertex_groups];W=np.zeros((len(V)-N0,len(GN)))
for i in range(N0,len(V)):
    for g in me.vertices[i].groups:W[i-N0,g.group]=g.weight
H=V[N0:].copy();dom=np.array(GN)[W.argmax(1)]
# separa los dedos mientras se funden (si no, corazón y anular se sueldan); luego vuelven a su sitio
SEP=np.array([{'index':-.004,'middle':-.0025,'ring':.0025,'pinky':.004}.get(g.split('_')[0],0) for g in GN])*(1 if H[dom=='pinky_02_l'][:,1].mean()>H[dom=='index_02_l'][:,1].mean() else -1);H[:,1]+=W@SEP
# ---- flequillo: mechones 0-7, más corto cuanto más al lado
for k,(q,atras) in {0:(.96,0),1:(.95,0),2:(.92,.004),3:(.88,.014),4:(.84,.026),5:(1,0),6:(.9,.01),7:(.84,.026)}.items() if ORI else ():
    a=M0+77*k;v=V[a:a+77];z0=1.722;d=np.clip(z0-v[:,2],0,None);t=d/d.max();v[:,2]+=d*(1-q);v[:,1]+=atras*t
me.vertices.foreach_set('co',V.ravel())
# ---- guantes
def casco(bm,P):
    b=bmesh.new()
    for p in P:b.verts.new(p)
    r=bmesh.ops.convex_hull(b,input=b.verts);bmesh.ops.delete(b,geom=[x for x in b.verts if not x.link_faces],context='VERTS');b.faces.ensure_lookup_table();m={v:bm.verts.new(v.co) for v in b.verts}
    for f in b.faces:bm.faces.new([m[v] for v in f.verts])
    b.free()
caras=[];vs=[];ps=[];n0=0
for l,s in(('r',-1),('l',1)):
    bm=bmesh.new();sel=lambda n:H[dom==n+'_'+l];h=sel('hand');casco_=lambda P:casco(bm,P)
    ix=np.where((H[:,0]*s)>0)[0];old={i:k for k,i in enumerate(ix)}   # la mano original entera
    vv=[bm.verts.new(H[i]) for i in ix]
    for p in me.polygons:
        if all(i>=N0 and (i-N0) in old for i in p.vertices):bm.faces.new([vv[old[i-N0]] for i in p.vertices])
    mu=h[np.argsort(h[:,0]*s)[:60]];c=mu.mean(0);casco_(np.r_[c+(mu-c)*.95,c+(mu-c)*.9-[s*.045,0,0]])   # muñeca hasta dentro del puño
    for f in('index','middle','ring','pinky','thumb'):
        A=[sel(f'{f}_0{i}') for i in(1,2,3)];ej=[x.mean(0) for x in A]
        for a,b in((0,1),(1,2)):
            d=ej[b]-ej[a];d/=np.linalg.norm(d);pa=(A[a]-ej[a])@d;pb=(A[b]-ej[b])@d;casco_(np.r_[A[a][pa>np.quantile(pa,.45)],A[b][pb<np.quantile(pb,.55)]])
        pa=(A[0]-ej[0])@(d0:=(ej[1]-ej[0])/np.linalg.norm(ej[1]-ej[0]));bs=A[0][pa<np.quantile(pa,.5)];c=bs.mean(0);casco_(np.r_[bs,c+(bs-c)*.85-d0*.016])   # nudillo dentro de la palma
    t=bpy.data.meshes.new('tmp');bm.to_mesh(t);bm.free();to=bpy.data.objects.new('tmp',t);bpy.context.scene.collection.objects.link(to)
    r=to.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.0021;q=to.modifiers.new('s','CORRECTIVE_SMOOTH');q.factor=.5;q.iterations=7;q.smooth_type='SIMPLE';q.use_only_smooth=True;k=to.modifiers.new('d','DECIMATE');k.ratio=.075
    dg=bpy.context.evaluated_depsgraph_get();e=to.evaluated_get(dg);x=e.to_mesh();P=np.array([v.co[:] for v in x.vertices]);Nn=np.array([v.normal[:] for v in x.vertices]);F=[tuple(p.vertices) for p in x.polygons];E=np.array([z.vertices[:] for z in x.edges]);e.to_mesh_clear();bpy.data.objects.remove(to);bpy.data.meshes.remove(t)
    P=P+Nn*.0011
    kd=KDTree(len(ix))
    for j,i in enumerate(ix):kd.insert(H[i],j)
    kd.balance();w=np.zeros((len(P),len(GN)))
    for a,p in enumerate(P):
        for _,j,d in kd.find_n(p,4):w[a]+=W[ix[j]]/(d+.001)
    w/=w.sum(1,keepdims=True);P[:,1]-=w@SEP
    for _ in range(3):
        S=w.copy();n=np.ones(len(P));np.add.at(S,E[:,0],w[E[:,1]]);np.add.at(S,E[:,1],w[E[:,0]]);np.add.at(n,E[:,0],1);np.add.at(n,E[:,1],1);w=S/n[:,None]
    z=np.sort(w,1)[:,-4][:,None];w[w<z]=0;w/=w.sum(1,keepdims=True)
    vs.append((P,Nn,w));caras+=[tuple(i+n0 for i in f) for f in F];n0+=len(P)
P=np.concatenate([a[0] for a in vs]);Nn=np.concatenate([a[1] for a in vs]);w=np.concatenate([a[2] for a in vs])
bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.verts[i] for i in range(N0,len(bm.verts))],context='VERTS');dl=bm.verts.layers.deform.verify();uv=bm.loops.layers.uv.active;nv=[]
for a,p in enumerate(P):
    v=bm.verts.new(p);nv.append(v)
    for g in np.nonzero(w[a])[0]:v[dl][int(g)]=float(w[a,g])
for f in caras:
    q=[nv[i] for i in f]
    if bm.faces.get(q):continue   # la reducción puede repetir una cara
    c=bm.faces.new(q);c.smooth=True
    for lp,i in zip(c.loops,f):lp[uv].uv=((2048-40)/2048,1-(2048-72+4+56*np.clip(Nn[i][2]*.9+.6,0,1))/2048)
bm.to_mesh(me);bm.free();me.update();print('guantes',len(P),'vértices',len(caras),'triángulos')
