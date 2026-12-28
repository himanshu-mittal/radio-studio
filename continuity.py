"""Capture a Blender shot contract or compare a refined file against it. Does not save the scene."""
import bpy,sys,json,pathlib
mode,filename,*names=sys.argv[sys.argv.index('--')+1:]
if mode not in ('record','check'):raise ValueError('Use record or check')
p=pathlib.Path(filename)
scene=bpy.context.scene
ref=json.loads(p.read_text()) if mode=='check' else {}
anchors=ref.get('anchors',names)
if not scene.camera:raise ValueError('Set the active camera first')
r=scene.render
report={'anchors':anchors,'unit_metres':scene.unit_settings.scale_length,'fps':r.fps/r.fps_base,'size':[r.resolution_x,r.resolution_y,r.resolution_percentage,r.pixel_aspect_x,r.pixel_aspect_y],'events':sorted([[m.name,m.frame] for m in scene.timeline_markers]),'frames':{}}
for f in range(scene.frame_start,scene.frame_end+1):
 scene.frame_set(f)
 cam=scene.camera
 def layout(obj):
  return [round(float(x),4) for row in obj.matrix_world for x in row]+[round(x,4) for x in obj.dimensions]
 c=cam.data
 report['frames'][str(f)]={'camera':[cam.name,c.type,c.lens,c.sensor_width,c.sensor_height,c.sensor_fit,c.shift_x,c.shift_y,c.ortho_scale,*layout(cam)],'objects':{n:layout(scene.objects[n]) for n in anchors}}
if mode=='record':
 with p.open('x') as dst:json.dump(report,dst)
else:
 changed=[k for k in report if k!='frames' and report[k]!=ref[k]]
 frames=[k for k in set(report['frames'])|set(ref['frames']) if report['frames'].get(k)!=ref['frames'].get(k)]
 if changed or frames:raise ValueError('Changed settings '+str(changed)+' and frames '+str(sorted(map(int,frames))[:12]))
print('Verified',len(report['frames']),'camera frames and',len(anchors),'anchors')
