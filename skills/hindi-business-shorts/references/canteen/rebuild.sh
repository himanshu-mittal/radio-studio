#!/usr/bin/env bash
# Run inside a private copy of the canteen folder with voice.wav from the project kit
set -eu
test -s voice.wav
npm install --ignore-scripts gsap@3.15.1 puppeteer-core@25.19.0
for dir in . improved ledger; do
  mkdir -p "$dir/runs"
  cp node_modules/gsap/dist/gsap.min.js "$dir/"
done
bash movie.sh
(cd improved && bash insert.sh)
(cd ledger && node render.cjs film | ffmpeg -v error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -c:v libx264 -threads 2 -crf 15 -preset veryfast -pix_fmt yuv420p ledger.mp4)
bash finish.sh
