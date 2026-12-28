import bpy as b,math,os
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parent/'assets'
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
b.ops.import_scene.gltf(filepath=str(root/'apple.glb'))
for name,c in [('stem',(.18,.044,.01)),('leaf',(.17,.65,.045)),('fruit',(.92,.035,.045))]:
 o=s.objects[name];o.data.materials.clear()
 m=b.data.materials.new(name);m.use_nodes=True;o.data.materials.append(m)
 p=m.node_tree.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=(*c,1);p['Roughness'].default_value=.31
 for f in o.data.polygons:f.use_smooth=True
 if name=='fruit':
  for v in o.data.vertices:
   x,y,z=v.co;v.co=(x*(1+.12*z),y*(1+.12*z),.95*z-.21*math.exp(-10*(x*x+y*y))*(1 if z>0 else -1))
 if name=='leaf':o.scale=(1.35,.48,.55);o.rotation_euler.y=-.38;o.location.z=1.08
 if name=='stem':o.location.z=.97
for obj in list(s.objects):obj.select_set(True)
b.ops.export_scene.gltf(filepath=str(root/'fruit.glb'),export_format='GLB',use_selection=True)
def aim(o):o.rotation_euler=(Vector((0,0,.18))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(0,-6,1.4));s.camera=b.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2.6;aim(s.camera)
for loc,power in [((-3,-4,5),600),((3,2,4),500),((4,-4,0),110)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;aim(o);o.data.energy=power;o.data.size=3
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=320;s.view_settings.view_transform='Standard'
for name,col in [('red',(.8,.027,.038,1)),('green',(.36,.74,.03,1))]:
 p['Base Color'].default_value=col;s.render.filepath=str(root/(name+'.png'));b.ops.render.render(write_still=True)
b.ops.preferences.addon_enable(module='rigify');b.ops.object.armature_basic_human_metarig_add();b.ops.pose.rigify_generate()
b.ops.wm.save_as_mainfile(filepath=str(root/'studio.blend'),compress=True)
