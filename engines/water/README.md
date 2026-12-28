# The Missing Drop

Read story.json first for the IB references, facts, original wording, pauses and teaching goal. shots.json describes direction. time.json links narration to 24 fps frame ranges. Keep these in sync with film.py when rewriting. voice.wav is the timed Piper read. voice.py can generate another read with the lesson voice installed. Recheck timing after synthesis. The original Sound rain and the forest engine's ambient recording are mixed in mix.sh. No music.

Three.js builds the leaf, optical bead mesh and camera transforms. ModernGL renders the surfaces and ray marches the cloud volume. The stream uses the original forest engine, including its Poly Haven environment and scans. See ../forest/README.md for credits. The canopy tilt samples that panorama. Time lapse, large drops and a simplified collision illustrate processes that happen at different scales. Water vapour itself remains invisible. Use DejaVu Serif for the end title.

Rebuild from the bundle root with .venv/bin/python director.py render water-cycle --age 5. The recipe reuses the recorded performance so timings stay consistent. The film in films/ is ready to watch.
