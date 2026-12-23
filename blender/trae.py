# de un .blend retocado al juego: trae.py archivo.blend → orion3d.npz (luego saca3d.py). Los vértices no movidos conservan su normal
import bpy,sys,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]);o=bpy.data.objects['Orion'];me=o.data;Z=dict(np.load('orion3d_base.npz'));GN=[str(g) for g in Z['G']];n=len(me.vertices)
R=np.array([v.co[:] for v in me.vertices]);N=np.array([v.normal[:] for v in me.vertices]);vg=[GN.index(g.name) for g in o.vertex_groups];W=np.zeros((n,len(GN)))
for v in me.vertices:
    for g in v.groups:W[v.index,vg[g.group]]=g.weight
assert (W.sum(1)>0).all(),'hay vértices sin peso'
W/=W.sum(1,keepdims=True)
U=np.zeros((n,2));u=me.uv_layers.active.data
for l in me.loops:U[l.vertex_index]=u[l.index].uv
U[:,1]=1-U[:,1];F=[]
for p in me.polygons:
    q=list(p.vertices)
    if len(q)<=4:F.append(q+[q[-1]]*(4-len(q)))
    else:F+=[[q[0],q[i],q[i+1],q[i+1]] for i in range(1,len(q)-1)]
m=min(n,len(Z['R']));ig=np.linalg.norm(R[:m]-Z['R'][:m],axis=1)<1e-4;N[:m][ig]=Z['N'][:m][ig]
np.savez('orion3d.npz',R=R,N=N,U=U,W=W,F=np.array(F),G=Z['G']);print(n,'vértices;',(~ig).sum()+n-m,'cambiados')
