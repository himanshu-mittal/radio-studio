# Directing action and spoken Hindi

## Plan one change the viewer can see
Give each actor an intention. Put the eyes on the evidence before moving a hand. Use independent blink phases, a restrained head turn and one decisive gesture. Choose a pivot in the prop's local coordinates. Drive forearm and prop from the same target, then close fingers over the grip. Check wrist, prop and counter depth on both sides of a cut. Limit audio-driven mouth opening to the character actually speaking. A narrator over a silent reaction needs a closed mouth.

For a fictional florist, the hand lowers a phone in resignation. A caller interrupts. Hold the hand still for a beat, raise the phone to the ear and turn attention to the customer. Later show the courier take one bunch. The pickup is visible, so shorten the spoken sentence to “रीना ने फ़ोन उठाया।” Keep the reveal about flower colours for the character. Repeating a pose with a zoom alone does not show a decision.

## Recording and checking
1. Freeze spoken text separately from abbreviated Roman captions. In the recording script spell out amounts, countable objects and units. Preserve accurate orthography in the Hindi subtitles even if a temporary pronunciation hint is needed for synthesis.
2. Record two versions of a disputed thought in context. Prefer an ordinary Hindi paraphrase over forcing a borrowed word. Keep the exact statement when changing it would change the business decision. Retain original takes. Record voice, intention, actual duration and edit points. Never use private reference voices as training or guide audio.
3. Listen without the script. If the owner has authorized model use, an audio model can provide a second check on the original mix. Ask it to report every amount and unit, any indistinct words, abrupt cuts and emotional shifts. Do not include expected numbers in this first request. Compare the response against the ledger. Speech recognition errors can resemble bad pronunciation. Audition suspected passages before deciding. Never record a model as a human listener.
4. Cut in silence, leave a breath after the loss, match adjacent speech levels and protect consonant tails. If a thought runs long, shorten it before speeding it up. Update every dependent timestamp including dialogue animation. Recheck the actual encoded audio. Preserve the old project and attach a new hash to every revision.

## Local verification
Save a JSON array of visible actions. Windows are seconds and roi is normalized left, top, width, height from the upper left. For example, use the following with a phone staged on the left.

```json
[{"window":[51,53.4],"roi":[0.22,0.32,0.17,0.22],"action":"Lower phone"}]
```

From this skill directory run

```sh
python3 performance.py movie.mp4 story.json timed.hi.vtt actions.json
python3 quality.py movie.mp4 frames.jsonl review.json
```

Use a plain UTF-8 WEBVTT with HH:MM:SS.mmm timestamps, no cue IDs or markup. Each story beat's say field supplies the verbatim spoken text. The checker ignores punctuation, preserves Hindi vowel marks and flags omitted words, substitutions and overlaps. A text match says nothing about what was actually recorded.

The motion check decodes eight frames per second and compares each 64 by 64 grayscale crop to the first. If less than 2.5 percent of pixels change by more than 18 levels across all comparisons, inspect for a frozen pose. These are screening heuristics. Keep overlays out of the crop. Camera motion can fool this check and a subtle glance may trigger a warning. Inspect the frames and contact points yourself. Tested with GSAP 3.15.1, SVG sprites, FFmpeg and a 24 fps portrait render. Python standard library only.

Read performance.json framing alongside the muted cut. The check samples the middle 48% of the frame twice per second and groups similar low-resolution colour layouts. If one group exceeds half the samples, inspect the three reported times and replace redundant views with meaningful action from another angle. Large overlays or zooms can conceal repetition and consistent palettes can trigger false alarms. This is advisory only. Always verify entrance continuity and the before/after action visually.
