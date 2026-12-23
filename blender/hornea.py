# oclusión horneada en Cycles + orion.blend (malla, esqueleto y pesos) para retocar a mano
import bpy,numpy as np,pickle,math
Z=np.load('orion3d.npz');MQ=pickle.load(open('maniqui.pkl','rb'));bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;T=Z['T'];Dp=Z['D']
def malla(n,P,F):
    me=bpy.data.meshes.new(n);F=[f for f in (tuple(dict.fromkeys(f)) for f in F.tolist()) if len(f)>2];me.from_pydata(P.tolist(),[],F);uv=me.uv_layers.new(name='uv');li=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',li);u=Z['U'][li];uv.data.foreach_set('uv',np.c_[u[:,0],1-u[:,1]].ravel().astype(np.float32));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
F=Z['F'];tf=T[F[:,0]];iz=(Dp[F].mean(1)[:,0]>0)&np.isin(tf,['brazo','pierna','puno','tobillera','rodillera','codera','bota','bolsa','bolsilla','arnes','copa','mano']);no=iz|np.isin(tf,['mechon','mano'])
o=malla('hornear',Dp,F[~no]);malla('resto',Dp,F[no])
im=bpy.data.images.new('ao',1024,1024);m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=im;m.node_tree.nodes.active=t;o.data.materials.append(m)
sc.render.engine='CYCLES';sc.cycles.samples=48;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=.22
bpy.context.view_layer.objects.active=o;o.select_set(True);sc.render.bake.margin=8;bpy.ops.object.bake(type='AO');im.filepath_raw='../blender/ao.png';im.file_format='PNG';im.save()
# .blend
for x in list(bpy.data.objects):bpy.data.objects.remove(x)
o=malla('Orion',Z['R'],F);tx=bpy.data.images.load('../blender/orion3d_color.png');tx.pack();m=bpy.data.materials.new('Orion');m.use_nodes=True;n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=tx;m.node_tree.links.new(n.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);o.data.materials.append(m)
A=bpy.data.armatures.new('Esqueleto');ao=bpy.data.objects.new('Esqueleto',A);sc.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT');H,P=MQ['H'],MQ['P'];hj={}
for k,p in P.items():hj.setdefault(p,[]).append(k)
for k in H:
    e=A.edit_bones.new(k);e.head=H[k];c=hj.get(k);e.tail=H[c[0]] if c and np.linalg.norm(H[c[0]]-H[k])>.005 else H[k]+np.array([0,0,.05])
for k,p in P.items():
    if p:A.edit_bones[k].parent=A.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT');G=[o.vertex_groups.new(name=str(g)) for g in Z['G']];W=Z['W']
for i,j in zip(*np.nonzero(W>1e-4)):G[j].add([int(i)],float(W[i,j]),'REPLACE')
o.modifiers.new('Esqueleto','ARMATURE').object=ao;o.parent=ao;bpy.ops.wm.save_as_mainfile(filepath='../blender/orion.blend',compress=True)
