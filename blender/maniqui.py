# vértices, pesos y huesos del cuerpo actual en los ejes del juego (x lado, -y delante, z arriba)
import bpy,sys,numpy as np,pickle
f_=sys.argv[-1]=='f'   # f: maniquí femenino (Ada)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='../sala/cuerpo'+'F'*f_+'.glb')
A=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];M=bpy.data.objects['Mannequin'+'_F'*f_];L=lambda v:(v[0],v[2],-v[1])
H={b.name:np.array(L(A.matrix_world@b.head_local)) for b in A.data.bones};P={b.name:b.parent and b.parent.name for b in A.data.bones}
V=np.array([L(M.matrix_world@v.co) for v in M.data.vertices]);G=[g.name for g in M.vertex_groups];W=np.zeros((len(V),len(G)))
for v in M.data.vertices:
    for g in v.groups:W[v.index,g.group]=g.weight
F=[tuple(p.vertices) for p in M.data.polygons];pickle.dump(dict(V=V,W=W,G=G,H=H,P=P,F=F),open('maniqui'+'_f'*f_+'.pkl','wb'));print(V.min(0),V.max(0),len(G))
# manos aligeradas: solo las caras de la mano, soldadas y reducidas
K=[i for i,g in enumerate(G) if any(k in g for k in('hand','thumb','index','middle','ring','pinky'))];ma=W[:,K].sum(1)>.12;ix=np.where(ma)[0];re={a:b for b,a in enumerate(ix)};f=[[re[i] for i in q] for q in F if all(ma[list(q)])]
me=bpy.data.meshes.new('mano');me.from_pydata(V[ix].tolist(),[],f);o=bpy.data.objects.new('mano',me);bpy.context.scene.collection.objects.link(o);gs=[o.vertex_groups.new(name=g) for g in G]
for b,a in re.items():
    pass
for a,b in re.items():
    for j in np.nonzero(W[a])[0]:gs[j].add([b],float(W[a,j]),'REPLACE')
w=o.modifiers.new('w','WELD');w.merge_threshold=.0004;d=o.modifiers.new('d','DECIMATE');d.ratio=.2;e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
Vh=np.array([v.co[:] for v in e.vertices]);Wh=np.zeros((len(Vh),len(G)))
for v in e.vertices:
    for g in v.groups:Wh[v.index,g.group]=g.weight
pickle.dump(dict(V=Vh,W=Wh/Wh.sum(1,keepdims=True),F=[tuple(p.vertices) for p in e.polygons]),open('manos'+'_f'*f_+'.pkl','wb'));print('manos',len(Vh),len(e.polygons))
