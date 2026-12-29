---
name: blender-realism
description: Direct realistic cinematic 3D studies, character encounters and environmental effects in Blender on CPU, with motion checks and shot review.
---
Start with the video-director workflow. Research and save the story, stakes, ending and the role of each action before tool selection. Keep independent film experiments out of any publishing queue. Read repos.md for licensing and tested limits.

## Reference pass
Watch silent first. Log timestamp, frame size, subject scale, camera height, direction of travel, key light, depth layers, materials and what continues moving after the action. Distinguish edits from actual motion. Screen capture fps can include repeated frames. Ignore interface overlays. Use references as evidence for choices, never as production plates unless authorized.

## Blocking
Write each beat with frame in/out, intent, support foot, center of mass, contact pair, expected gap and aftermath. Give the audience a wide frame showing geography and relative size. Motivate a low three-quarter shot by a shift in power. Contrast stillness with acceleration. Keep screen direction across cuts. Cut close only when gesture or gaze changes the story. Return wide for landing and recovery.
Use metric scale. Build full geometry and fit the skeleton before animation. Check shoulder weights, jaw and hands in extreme poses. Plant world-space IK targets from heel strike to toe roll. Use knee poles, pelvic transfer and shoulder counter-rotation. Release the planted foot before travel. In flight separate physical time from editorial retiming. Check root height against z0 + vz*t - 4.905*t² in real seconds. Let trailing fabric and hair lag, settle and clear limbs. Use substeps and collision proxies for fast hits. Label hand keyed effects, procedural surfaces and simulations separately.
For CPU, block in Workbench then test a cropped Cycles CPU frame at target size. Budget from measured seconds per frame. Bake bodies, cloth or Mantaflow independently before final sampling. Pack textures and include relative point caches. Reopen the file from a clean directory and sample first, contact and last frames. A point cache is playback data and has no editable bone controls.

## Finish and acceptance
Separate planes by value and atmospheric falloff. Ground characters with shadows, material roughness variation, edge light and local bounce. Skin needs believable eyes, anatomy and fine detail. Check fur silhouettes, cloth thickness and surface wear at full resolution. Tie particles to actual impacts and gravity. Match grain, shutter and exposure across cuts.
Run motion_qa.py on world-space samples. Review flagged frames plus at least four frames either side of every contact at native fps and quarter speed. Example for frames 75–83 at 24 fps

    ffmpeg -i film.mp4 -vf "trim=start_frame=75:end_frame=84,scale=480:-2,tile=3x3" -frames:v 1 contact.jpg

Repeat with a crop around hands, faces, knees and soles. Inspect occlusion, duplicate bodies, joint flips, sliding, interpenetration and prop grip. Check cuts for continuity, impact readability and recovery, then play end to end without sound. Reject broken contacts or visible pops. Report limitations of the evidence. Use “motion study” until both performance and surface detail withstand close-ups. Verify duration, decode, aspect, rights and delivery links.
