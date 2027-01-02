"""Blender background check for world-space PC2 actor meshes with identity transforms.

blender -b scene.blend --python-exit-code 1 -P verify_pc2.py -- casts.json
Manifest maps object names to [first zero-based sample, last inclusive, vertex count].
Use a 1-based scene with no extra deformers after Mesh Cache.
"""
import json
import struct
import sys
from pathlib import Path

import bpy
import numpy as np


def verify(manifest):
    scene = bpy.context.scene
    root = Path(bpy.data.filepath).resolve().parent
    actors = json.loads(Path(manifest).read_text())
    if not actors:
        raise ValueError("Empty actor manifest")
    checks = 0
    for name, (first, last, size) in actors.items():
        obj = bpy.data.objects[name]
        modifier, = [m for m in obj.modifiers if m.type == 'MESH_CACHE']
        path = Path(bpy.path.abspath(modifier.filepath)).resolve()
        if not modifier.filepath.startswith('//') or root not in path.parents:
            raise ValueError(f"{name} needs a portable in-project path")
        with path.open('rb') as stream:
            signature, version, vertices, start, step, samples = struct.unpack('<12siiffi',stream.read(32))
        if (signature, version, vertices, start, step, samples) != (b'POINTCACHE2'+bytes(1),1,size,0.,1.,last-first+1):
            raise ValueError(f"{name} unexpected cache header")
        if size <= 0 or samples <= 0 or path.stat().st_size != 32+12*size*samples:
            raise ValueError(f"{name} unexpected cache size")
        cache = np.memmap(path, dtype='<f4', offset=32, mode='r', shape=(samples,3*size))
        for frame in sorted({first, (first+last)//2, last}):
            scene.frame_set(frame+1)
            mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
            points = np.empty(3*size, dtype='f')
            mesh.vertices.foreach_get('co', points)
            error = float(np.max(np.abs(points-cache[frame-first])))
            if not np.isfinite(error) or error > 1.e-5 or obj.hide_render or obj.hide_viewport:
                raise ValueError(f"{name} scene frame {frame+1} visibility or position error {error}")
            checks += 1
    print(f"Verified {len(actors)} actor clips at {checks} sample poses")


if __name__ == '__main__':
    verify(sys.argv[sys.argv.index('--')+1])
