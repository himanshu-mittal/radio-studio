---
name: video-director
description: Create and verify original videos for different audiences. Use for animation, cinematic 3D and realistic scenes, historical action, jungle and water, society flyovers, educational lessons, and choosing between Blender, Sculta, Three.js, Hyperframes or other tools.
---

# Video director

The bundle root is two directories above this file's directory. In the original workspace use /path/to/radio-studio. Use the linked MCP tools when registered. The equivalent CLI is .venv/bin/python director.py in the bundle. Use the Python functions directly if an MCP client has a short timeout.

## Direct the project

For Hindi business Shorts read ../hindi-business-shorts/SKILL.md and its release standard before drafting.

1. Read the current brief, supplied material and constraints. Identify subject, purpose, audience, age, learning objective, aspect ratio, timing, dialogue, language, visual treatment and delivery. Resolve explicit requests first. Ask only about missing decisions that materially change the output. Use the user's language. For a sample use 16:9, 24 fps and about 10–12 seconds when unspecified.
2. Read references/writing.md first and references/learning.md for teaching. Start the project folder. Research, write, review and save story.json before choosing any tools or shots. Use write_story for a draft or writing brief. Have the agent author missing material. Submit the reviewed story to direct_story. Read references/direction.md and references/tools.md. Read references/learning.md for any teaching goal, even with a cinematic environment. For a realistic request read references/realism.md. Treat the rule-based route as a recommendation. Preserve explicit exclusions and engine, aesthetic and dimensional choices. Separate a scene's subject from its visual style. Reconcile conflicting instructions with the user if necessary.
3. Inspect references by examining actual frames when possible. Separate what the footage shows from what a creator claims. Learn transferable methods. Design new characters, locations, camera paths and events. Never copy a protected film sequence or import outside clips as your own work. Record source and license for every external asset. Do not embed private school material in exports.
4. Call studio_status. Check actual engine startup, assets, memory, GPU availability, sound path, and formats. A connection is proven by a successful request. Respect pinned tools. If unavailable, explain the constraint and make useful progress without silently changing the requested look or method.
5. In that project folder save a shot list with time ranges, what changes on screen, camera and sound. State which facts are sourced and what is illustrative. For complex 3D, block the action and check at least three key frames before detailed work. Preserve earlier files. For an explicit approval checkpoint pause there. Otherwise review and continue yourself.
6. Produce the film. A matching render_recipe rebuilds a specific baseline. For different subjects, copy the relevant engine directory into projects and edit geometry, path, action, sound, materials and script for the brief. Never give a baseline as the answer to an unrelated request. A null recipe means author new shots with the applicable tools, not stop. Use edit_video for assembling local footage and animated text, or author the full Hyperframes composition. Use the appropriate Sound workflow for speech, effects or original music when available. Use no music when none is needed.
7. Verify actual motion, first and last frame, cut points, text margins, physical contacts and source notes. Use ffprobe for streams, duration, resolution and fps. Decode with ffmpeg -v error -xerror -i movie.mp4 -f null -. Check the mix and time visible impacts to transients. Test the delivered file and give a working viewing link. Report limitations, including missing tools, fictional history, approximate maps, panoramas or simplified rigs.

## Durable knowledge

Maintain reusable recipes and factual observations in references/ and engine sources. Retain user preferences only at their requested scope. When adding a technique, record what was tested, dependency versions, evidence, known limitations and an original reproducible example. Update tests.py and the release archive when the rules change. Do not save secrets, account links, private prompts or transient access URLs.

For cinematic character work and CPU simulation, follow [Blender realism](../blender-realism/SKILL.md) after saving the story.
