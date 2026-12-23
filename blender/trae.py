# de un .blend retocado al juego: trae.py archivo.blend → orion3d.npz (luego saca3d.py). Los vértices no movidos conservan su normal
import bpy,sys,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]);q='ada' if 'Ada' in bpy.data.objects else 'orion';o=bpy.data.objects[q.capitalize()];me=o.data;Z=dict(np.load(q+'3d_base.npz'));GN=[str(g) for g in Z['G']];n=len(me.vertices)
R=np.array([v.co[:] for v in me.vertices]);N=np.array([v.normal[:] for v in me.vertices]);vg=[GN.index(g.name) for g in o.vertex_groups];W=np.zeros((n,len(GN)))
for v in me.vertices:
    for g in v.groups:W[v.index,vg[g.group]]=g.weight
assert (W.sum(1)>0).all(),'hay vértices sin peso'
W/=W.sum(1,keepdims=True)
U=np.zeros((n,2));u=me.uv_layers.active.data
for l in me.loops:U[l.vertex_index]=u[l.index].uv
U[:,1]=1-U[:,1];F=[];C=[]
for p in me.polygons:
    f=list(p.vertices);n0=len(F)
    if len(f)<=4:F.append(f+[f[-1]]*(4-len(f)))
    else:F+=[[f[0],f[i],f[i+1],f[i+1]] for i in range(1,len(f)-1)]
    C+=[p.material_index]*(len(F)-n0)
m=min(n,len(Z['R']));ig=np.linalg.norm(R[:m]-Z['R'][:m],axis=1)<1e-4;N[:m][ig]=Z['N'][:m][ig]
np.savez(q+'3d.npz',C=np.array(C),R=R,N=N,U=U,W=W,F=np.array(F),G=Z['G']);print(n,'vértices;',(~ig).sum()+n-m,'cambiados')
