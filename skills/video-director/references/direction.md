# Directing by subject

A teaching goal can use any location. A 3D film can be stylized. Realism concerns scale, materials, contact, light and movement. 2D realism can use original photography, observational illustration and compositing. A user can force dimension, look or engine independently.

| Brief | Best starting point | Change before reusing |
|---|---|---|
| History, action, fort | fort/world.py and render.py. Sculta details, articulated characters, GPU-style instancing through ModernGL. | Verify period, sides and location. Establish geography before close action. Build a specific conflict and payoff. |
| Forest, river, wildlife | engines/forest. Three.js camera and custom GLSL. | Check location, species, scale, light direction and water depth. Add animal rigs in Blender when needed. |
| City, housing society, aerial travel | engines/city. Blender scene, metre coordinates and a moving 3D camera. | Get maps, site plans and current photos. Verify anchors. Use several elevations. Label an approximate reconstruction. |
| Human acting, dialogue | Blender, Rigify, a skinned model, shape keys and Rhubarb. | Validate eye lines, hand contact and expression first. A skeleton alone does not animate a character. |
| Teaching | engines/learn for the five supported lesson families. | Use age and prior knowledge. Change the demonstration and assessment. Project 3D lessons onto real manipulatives or model the environment. |
| Explainers, diagrams, charts, slides, typography | Hyperframes and GSAP, optionally rendered video plates | Manage hierarchy, visual focus and timing. Use readable text and honest axes. |
| Stylized 2D story | Draw an original layered rig in SVG or Grease Pencil. Animate joints and camera with GSAP or Blender. | Check hands and silhouettes. Avoid scale-only motion on a still. |

## Current scene recipes

**The Night Watch** is an invented Maratha hill-fort encounter. No named historical person or battle is claimed. At 24 fps frames 0–95 establish the setting, 96–191 track a group along the wall and 192–287 show a shield defence. For variants update fort/world.py animate and actor, then render.py camera, lights, sparks and shader. Torches use a fixed 11-light array. Change both the CPU list and GLSL array size together. Actor space faces local +X with Z up. Keep both feet, sword point, shield centre and both wrists as visible checks. The left fighter's extended blade should meet the shield near x=.2 at 9.1 and 10.7 seconds. Check one frame either side. An angular change moves the tip more than the wrist. Review the view from two directions. Separate repeated blows by anticipation and recovery. This version uses procedural joint positions, fixed cloth shapes and stylized materials. For naturalistic faces or close combat replace with fitted skeletal rigs, weight-painted garments, constrained weapon grips, foot locks and secondary motion. Use non-graphic framing.

**Understory** travels roughly six metres in ten seconds. Edit path.mjs for the eye and target splines. Generate camera.json with node, then render every frame in an empty frames directory. Keep the near bank as 3D geometry. The canopy is a distant panoramic photograph. Place the closest fern to enter and leave the view, never obscure the entire opening. Match the mirrored camera to water level, perturb the reflection UVs with the time-dependent normal, use angle-dependent reflection and vary bottom visibility with depth. Anchor ripples to actual disturbances. Verify reflections do not show below-plane geometry. Paint light and shadows across foliage, then introduce restrained mist, fine floating particles and river ambience. See the forest README for Poly Haven CC0 credits.

**Gurugram** uses city.json boxes and trees with the route.py camera. The .blend holds geometry and keyframes. The external renderer supplies windows, shader lighting and title graphics. Changes in the .blend do not automatically propagate. Change both or export one source of truth. For new locations use local east and north metres relative to an agreed origin. Short distances can use 111320 times longitude difference times cosine of latitude and approximately 111000 times latitude difference. Verify orientation, scale and building extents. For longer routes use an appropriate projected CRS. This is visual preproduction rather than flight guidance.

## Mixed briefs

For a realistic river lesson for a six-year-old use a real 3D shot, ask which side water will move around, pause, then show the result with one minimal overlay. For an illustrated historical story use an original map and timelines. Keep sources separate from dramatized lines. For a realistic housing society do not merely recolor the placeholder blocks. Model the actual architecture, materials, trees, street widths and sun angle. For a real-time request test the scene in the target browser and capture from an explicit clock.
