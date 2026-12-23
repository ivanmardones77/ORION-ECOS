# render rápido de Ada: ver_ada.py salida.png [D|R] [cabeza]
import bpy,sys,numpy as np,math
from mathutils import Vector
a=sys.argv;Z=dict(np.load('ada3d.npz'));import os;from PIL import Image as I_;c=I_.open('ada_caras.png');e=int(os.environ.get('E','0'));q=c.copy();q.paste(c.crop((e%4*300,e//4*400,e%4*300+300,e//4*400+400)),(0,0));q.save('/tmp/cara_e.png');P=Z['D' if len(a)<3 or a[2]=='D' else 'R'];cab='cabeza' in a
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
F=[tuple(dict.fromkeys(f)) for f in Z['F'].tolist()];F=[f for f in F if len(f)>2];me=bpy.data.meshes.new('orion');me.from_pydata(P.tolist(),[],F);uv=me.uv_layers.new(name='uv');li=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',li);u=Z['U'][li];u=np.c_[u[:,0],1-u[:,1]];uv.data.foreach_set('uv',u.ravel().astype(np.float32));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('orion',me);sc.collection.objects.link(o)
im=bpy.data.images.load('//'+'ada3d_color.png' if 0 else '../blender/ada3d_color.png');m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=im;bs=nt.nodes['Principled BSDF'];nt.links.new(t.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.7;me.materials.append(m)
m2=m.copy();[n for n in m2.node_tree.nodes if n.type=='TEX_IMAGE'][0].image=bpy.data.images.load('/tmp/cara_e.png');me.materials.append(m2);T=Z['T']
for p in me.polygons:p.material_index=int(T[p.vertices[0]]=='cara')
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.88,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
s=bpy.data.lights.new('s','SUN');s.energy=2.2;so=bpy.data.objects.new('s',s);so.rotation_euler=(math.radians(50),0,math.radians(-35));sc.collection.objects.link(so)
c=bpy.data.cameras.new('c');c.lens=85;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=False;sc.render.resolution_x=430 if not cab else 560;sc.render.resolution_y=900 if not cab else 560;sc.view_settings.view_transform='Standard'
an=[0,-40,-90,180,-140] if len(a)<5 else [0]
for i,g in enumerate([0,-40,-90,180] if not cab else [0,40,65,90,130,-50]):
    r=math.radians(g);d=4.9 if not cab else 1.35;tg=Vector((0,0,.92 if not cab else 1.62));co.location=tg+Vector((math.sin(r)*d,-math.cos(r)*d,.05));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'/tmp/vv{i}.png';bpy.ops.render.render(write_still=True)
