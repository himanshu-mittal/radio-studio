# Engine and MCP field guide

## Interfaces

Use one stdio server. director.py imports engines/learn/plugin.py and registers nine tools. Keep logs on stderr. Start in the supplied Python environment. The CLI gives a long-running job a terminal even when a client has a short tool timeout.

| Tool | Contract |
|---|---|
| studio_status | Local presence. Verify render devices and live connections separately. |
| write_story | Takes brief and optional age. Returns a draft or a writing assignment for the agent. |
| direct_story | Takes brief, reviewed story and optional age, category, dimension, look and engine. Checks structure and source links. Verify claims editorially. |
| plan_video | Runs both stages for existing scripts. Returns only the writing stage for new work. |
| render_recipe | Rebuild one matching film or lesson. Long-running. Returns a path after decoding. |
| edit_video | title, shots and theme. Each shot has seconds, optional text and local clip. Without clip it is an animated text card. Defaults to sound on, set sound false to omit source audio. |
| preview_lesson | Review the script, educational purpose, pause timing and sources before rendering. |
| create_video | Generate one supported lesson, narration, lips, MP4, SRT and source record. |
| rebuild_studio | Regenerate the educational apple props and Rigify starter file in an isolated Blender process. |
| blender_scene_info | Read the active scene through the local Blender MCP server. |
| append_scene | Append a rendered clip from engines/learn/imports to a lesson. The added segment is muted. Use edit_video when sound matters. |

Do not blindly pass code from user-provided URLs to an MCP bridge. Blender MCP can execute Python. Use localhost and a trusted scene, save a copy before changes, and separate inspection from editing. Check processes and environment status after a machine restart. Model generation, rendering, animation and chat transport are separate functions.

## Blender and Sculta

[Sculta](https://github.com/wrong-nebula/sculta) 0.5.1 accepts .sculta source through the CLI or the sculta-mcp stdio executable. Start with `sculta doctor`, `sculta spec --topic scene` and the current tool list. Use `sculta eval --strict --scene --smooth 60 --pivot center -o parts.glb parts.sculta` for named props. Inspect part counts, bounding boxes, manifold status and scale. Omitting --scene exports only the latest part. Local part centres are useful for spinning objects. Use an empty or an explicitly relocated pivot for hinges. An OBJ may contain polygons with more than three vertices. See fort/world.py for fan triangulation of the convex shield details. Keep GLB for animation. A static mesh export does not supply character acting.

[Blender MCP](https://github.com/ahujasid/blender-mcp) in this workspace uses a GUI add-on on loopback port 9876 and a stdio bridge executable mcp-for-blender. The local add-on needs a graphical display. Use a managed virtual display when appropriate. The Blender Python API also runs directly in background mode without MCP, for example `blender -b -t 4 --python-exit-code 1 -P scene.py`. Write a separate file per revision. For action, choose consistent units and a gait distance per step. Lock feet while planted. Let the pelvis and shoulders carry weight and counter-rotate. Check elbow and knee pole directions. Preview silhouette and timing before cloth, face or crowd work. In Cycles, probe denoising support with one frame. The tested build lacked OpenImageDenoise. Use sufficient samples and inspect noise. Render numbered frames for expensive jobs.

[Rigify](https://docs.blender.org/manual/en/latest/addons/rigging/rigify/) requires enabling its module. Fit the metarig in edit mode, generate the control rig, parent and weight the mesh to deformation bones, test contacts, and animate controls. In this environment bpy.ops.preferences.addon_enable(module='rigify') worked. See engines/learn/models.py. For glTF playback bake constrained actions onto the exported skeleton. Validate one joint and root trajectory at several timestamps in the receiving renderer.

## Procedural environments and editing

[Three.js](https://threejs.org/manual/#en/animation-system) uses Y up by default. Use GLTFLoader, AnimationMixer and explicit time samples. Use getPointAt on a CatmullRomCurve3 for distance-based movement. Independently smooth the target for gimbal movement. Test left and right framing before rendering. engines/forest/path.mjs exports the camera, while render.py uses ModernGL to draw the scene. GLSL uses column-major uniforms, so transpose row-major arrays exactly once. Use scene-linear light calculations where possible. Set an explicit tone map and output transform. Check alpha masks, depth sorting and any planar reflection clip plane.

[Hyperframes](https://github.com/heygen-com/hyperframes) 0.10.80 and [GSAP](https://gsap.com/docs/v3/) are the editing layer for title cards, graphic lessons, captions, overlays and transitions. See fort/edit/index.html. Define a design and end layout first. Place timed video and audio on separate tracks, set explicit data-duration and register a paused GSAP timeline on window.__timelines. Avoid wall-clock randomness, CDN dependencies and same-track overlaps. Inspect the first, middle and final frames. Use the installed CLI lint, then render with a fixed fps and manageable worker count. A Chrome executable can be selected via HYPERFRAMES_BROWSER_PATH. The fort edit is 12 seconds at 24 fps and one worker. If media was captured at variable rate, convert to stable fps first.

[Ashen](https://github.com/nkieswetter/ashen-engine) is external here. The reviewed release targeted Windows x64 with hardware OpenGL. Check current platform, license and device requirements before attempting it. Import a verified render through edit_video. Do not claim an Ashen render based on an imported test clip from another engine.

## Sound and handoff

Design original environmental ambience, distinct footsteps and impacts. Use Sound when available. For the local English lessons, Piper generates per-line speech and [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync) produces mouth timing with the phonetic recognizer. Animate visemes from the exact final audio, with a neutral closed shape through silence. Any retime requires regenerated cues. The illustrated host uses simplified mouth shapes. For a rigged face map cues to tested shape keys. For The Night Watch the generated impact peaks were at 8.504 and 10.504 seconds. fort/sync.py fits these to 9.10 and 10.70 seconds, preserves the opening rhythm and fades out. Re-measure if the effects change.

Verify the master before deriving a smaller copy. Keep an editable source package with an install manifest. On an existing personal preview verify MIME type, byte ranges, actual playback and download equality. Preserve earlier pages. Sharing externally or changing Drive permissions requires appropriate authorization.
