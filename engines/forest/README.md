# Understory

A ten-second tracking shot along a forest stream. The camera uses Three.js Catmull–Rom splines and a 50° perspective projection. A separate ModernGL renderer reads the camera track and builds the scene from glTF meshes, with a mirrored view for reflections, refracted pebbles, flowing surface normals, circular disturbances, shadow mapping, wind, drifting particles and depth-based focus. The distant forest is an equirectangular photograph. The soundtrack is generated forest ambience.

## Rebuild

Use a Linux machine with EGL, OpenGL 3.3 or later, Python 3.12 and FFmpeg with libx264. Run these commands inside the extracted directory.

    python -m venv .venv
    .venv/bin/python -m pip install moderngl numpy Pillow
    mkdir -p frames
    .venv/bin/python film.py
    bash encode.sh

The camera is already baked into camera.json. To change it install three@0.188.0 with npm, edit path.mjs and run node path.mjs. Use a fresh frames folder after changing the scene or camera. The render script reuses existing numbered frames.

## Credits

All environment assets are [CC0 from Poly Haven](https://polyhaven.com/license).

- [Mossy Forest](https://polyhaven.com/a/mossy_forest) by Greg Zaal
- [Fern 02](https://polyhaven.com/a/fern_02) by Rob Tuytel and Rico Cilliers
- [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01) and [Rock Moss Set 02](https://polyhaven.com/a/rock_moss_set_02) by Kless Gyzen
- [Ganges River Pebbles](https://polyhaven.com/a/ganges_river_pebbles) by Amal Kumar

Reference for the water-level camera idea: [BadRobo82 on X](https://x.com/BRobo82/status/1243998605842755585). No footage from that post is used.
