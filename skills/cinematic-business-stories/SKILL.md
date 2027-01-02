---
name: cinematic-business-stories
description: Produce an original 3–5 minute Hindi business explainer in Blender with character acting, spatial evidence, grounded financial logic and export checks. Use for long-form episodes and private 3D pilots.
---

# Cinematic business stories

Use with video-director. Work in a new project. For a long episode use 16:9 and 180–300 seconds. A 9:16 pilot is a separate motion study. A production request alone grants no upload or schedule permission. Keep long-form work out of any Shorts queue.

## Write before building

1. Check recent topics. Find one decision a viewer can apply and an observable cost of getting it wrong. Research it from primary evidence. Save brief.md and sources.md with access dates, quotations or data, units, geography, licensing and limits. Use original fictional characters. Separate documented claims, worked assumptions and invented events. Avoid unsupported income, motive and certainty. Check arithmetic including costs, time and denominator. Distinguish revenue, net profit and cash flow.
2. Save story.json with a complete Hindi read and the business question, mechanism, alternative explanation, evidence, caveats and ending. Independently critique it before selecting assets and directing. Aim for about 420–550 spoken Hindi words for four minutes. Measure a natural read. Cut redundant lines before speeding it up.
3. One possible four-minute arc follows. Adapt to the evidence.
   * 0–15 s. A physical constraint, an immediate consequence and a glimpse of a surprising outcome. Establish the owner and location through action.
   * 15–50 s. Rewind to a human observation. Distinguish a count from evidence of actual demand. Show what the owner still needs to verify.
   * 50–105 s. Follow two specific people through the problem. Let a repeated request or overlooked clue change the owner's understanding.
   * 105–165 s. Watch the owner take one practical step. Explain how it works, what it costs and which approvals or operating constraints matter. Compare two options with one legible calculation.
   * 165–210 s. Return to the original pressure. Show the same situation changed. Test one assumption against a downside case. No forced second failure.
   * 210–240 s. Resolve the opening image. Give the viewer one portable decision rule. Do not pad with a second lesson.
4. Use one warm, conversational Hindi narrator. Mark urgency, curiosity, silence and relief. Direct quotes may be performed by the storyteller. Prefer off-screen speech to distracting mouth motion. Where authorized, try full OpenAI Realtime Marin and compare Coral on difficult words. Record in self-contained passages if a long response truncates. Listen to every join and check place names, numbers, foreign words and negatives against the text. Retake errors, normalize levels and retime Hindi VTT after any speed change. Keep audio usage private. Never store keys.

## Build the action in Blender

Save shots.md after the story lock. For each shot write time, change visible to the viewer, camera position, contact points, sound and exit direction. Compose for landscape from scratch. One wide should explain the street, followed by a gesture at human scale, a prop detail and a matched reveal. Cut to a new place or viewpoint when the evidence changes. Give the owner a distinctive silhouette, work clothing, expression and posture. Differentiate passersby in face, height, wardrobe, route and stride. Avoid a row of identical figures. Fit a rig to plausible proportions and use IK targets or equivalent constraints for foot plants and hand contacts. Include attention shifts before gestures, shoulder counter-motion, knee flexion and recovery. Watch silhouettes and prevent wrists from going through counters. Carry grips and object state across cuts.

Build depth with functioning interiors, Hindi shop signs, local products, lit windows, worn edges, street activity and stable sun direction. Use realistic scale, architectural occlusion and contact shadows. Check the first 10 seconds and one difficult interaction at target size before committing to a long render. Reference imagery informs layout and movement, never paste a whole character into a background. Use original or licensed models and record provenance.

## Rendering and evidence

The CPU pilot tested Blender 4.3.2 with articulated mesh hierarchies, packed textures, keyed poses and cameras. Two-sample Cycles showed noise. A separate ModernGL/Mesa pass rendered exported geometry, per-frame world matrices, camera projections and UVs with a directional shadow map. This is a hybrid renderer. Label it accurately. It supports rigid meshes with custom shading and cannot reproduce arbitrary Blender materials, hair or skin deformation. For deforming rigs evaluate meshes per frame or render natively. For new work prefer native 24 fps or better motion. Never interpolate across cuts, visibility changes or camera switches. Avoid matrix blending for large rotations. Inspect screen-space foot travel and prop contacts. Choose native Blender if the export loses acting detail.

Render short numbered sections with restartable manifests, tested storage and a shot budget based on real timing. Preserve the editable scene, voice masters, captions and settings. Use 1920×1080 where practical. Report the actual internal resolution and any upscale. Save an H.264 yuv420p AAC MP4 with faststart and a separate timed UTF-8 Hindi WEBVTT. Only original or cleared sound is allowed. Leave out music if it crowds the words.

Review the exported movie before delivery. Listen through, sample all cuts on both sides, scrub contact sequences at consecutive frames and watch action muted. Log timestamps, defects, repairs and remaining limitations in review.md. Check actor duplicates, scale jumps, clipping, frozen holds, excessive camera moves, screen direction, title safety and subtitle drift. Compare lighting, camera, faces, hands, gait and narration separately with the reference. A clean technical decode does not prove realism. Repair weak shots, recheck and label a draft if an essential check fails. Check runtime, dimensions and audio streams with ffprobe and decode with ffmpeg -v error -xerror -i movie.mp4 -f null -. Keep source notes and project artifacts private unless separately authorized.
