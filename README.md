# Radio Studio

![A low camera glides over a forest stream](films/stream.jpg)

[Watch the 10-second forest demo](https://github.com/himanshu-mittal/radio-studio/raw/refs/heads/main/films/understory.mp4) · [Download Radio Studio](https://github.com/himanshu-mittal/radio-studio/archive/refs/heads/main.zip)

Radio Studio is a Codex skill and local MCP server for making short films. Start with the audience and a story. Decide what viewers need to see in each shot. Then choose the renderer.

The forest example uses a Three.js camera path, ModernGL water and CC0 scans. Explore the [scene and asset credits](engines/forest/README.md), [water cycle story](engines/water/story.json) and [shot list](engines/water/shots.json).

## Hindi business Shorts in 1.4
Use [the Hindi Shorts skill](skills/hindi-business-shorts/SKILL.md) with the video director. The shorts_standard MCP tool exposes the rubric and a blank review. [Performance checks](skills/hindi-business-shorts/references/performance.md) compare Hindi subtitles to the script and sample planned actions in the rendered movie. Run the checks locally with Python 3 and FFmpeg. A model review cannot authorize publication.

For optional speech use a runtime OPENAI_API_KEY or the configured macOS helper. Run `python3 narration_test.py --check` for an offline setup check. Generation consumes API quota. Keep recordings, credentials and channel results outside the plugin.

## Quick start

Use Linux x86-64 with Python 3.12, venv, Node 22+, npm, FFmpeg, Chromium and EGL with OpenGL 3.3. Review the installer before running it.

```bash
git clone https://github.com/himanshu-mittal/radio-studio.git
cd radio-studio
bash install.sh
.venv/bin/python director.py status
.venv/bin/python director.py render stream
```

For narrated lessons run `bash install.sh --lessons`. To include the Survey of India map, install poppler-utils and use `bash install.sh --map` instead. Review the source terms before distributing any derived materials.

For Codex, open this folder and ask it to use [the video director skill](skills/video-director/SKILL.md). To register the local MCP server, run

```bash
codex mcp add radio-studio -- "$PWD/.venv/bin/python" "$PWD/director.py"
```

Use this full server only in trusted local projects. It can launch processes and edit local files. See [private tunnel setup](CONNECT.md) for the smaller interface. The samples use fixed stories. New films require an authoring agent to develop the script and build the shots.

## Write, then direct

Open /studio/water for The Missing Drop. The film and source ledger are bundled under films/ and engines/water/. Rebuild with DejaVu Serif installed. The script adapts IB early-years guidance and subject science into an original age-five mystery.

Use write_story with brief and age. For an unfamiliar topic the agent researches and writes story.json using skills/video-director/references/writing.md. Check every factual claim. Call direct_story with the brief, story object and any style preferences. The checks enforce structure and reference IDs. The author verifies the evidence. The planning page previews this sequence. For a custom story on disk use the following from the bundle root.

    .venv/bin/python -c 'import json,director; print(director.direct_story("Explain in 3D",json.load(open("story.json"))))'

## Try these requests

- Make an original, stylized 3D scene at a Maratha hill fort with one shield block.
- Explain how a river curves around a rock to a six-year-old in realistic 3D.
- Use a flat 2D illustration to teach four plus three. Count on from four.
- Show my society from a drone. Use the supplied site plan and mark uncertain geometry.

## Commands

    .venv/bin/python director.py status
    .venv/bin/python director.py plan "Explain a jungle river" --age 6 --dimension 3d --look realistic
    .venv/bin/python director.py render water-cycle --age 5
    .venv/bin/python director.py render fort
    .venv/bin/python director.py render stream
    .venv/bin/python director.py render flyover
    .venv/bin/python director.py render lesson --topic addition --age 5
    .venv/bin/python tests.py
    node serve.cjs

The local preview is http://127.0.0.1:3060/studio/. Run `python3 release.py` to enable local ZIP downloads. The planner only returns a recommendation. In chat the skill can write custom scene code or edit a project using the MCP tools. render_recipe produces the named sample, not an arbitrary film. The lesson topics are addition, multiplication, india, transport and wars. English age levels are original PYP-informed choices. Explicit style or tool choices supersede defaults.

## Examples and checks

The Night Watch is a fictional 12-second encounter, not a historical reconstruction. The cast is procedurally animated. It uses Sculta shield details, a ModernGL scene, a Hyperframes title, GSAP and generated sound effects. Understory uses Three.js for the camera, a photographic panorama and 3D foreground geometry. Gurugram is schematic. See engines/forest/README.md for Poly Haven credits and engines/learn/assets for font and voice information. Verify third-party terms before distributing derived work.

The skill guides retain shot planning, historical and classroom source review, a Blender continuity script, rendering methods and QA. The application does not update itself or store personal prompts. Add new methods deliberately and version the source bundle.
