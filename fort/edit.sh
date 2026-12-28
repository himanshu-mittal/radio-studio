#!/bin/bash
set -eu
modules="$(cd "$(dirname "$0")" && pwd)/../node_modules"
if [ ! -d "$modules" ]; then modules="$(cd "$(dirname "$0")" && pwd)/../../node_modules"; fi
cd "$(dirname "$0")"
cp scene.mp4 gate.wav edit/
cp "$modules"/gsap/dist/gsap.min.js edit/
export HYPERFRAMES_BROWSER_PATH=$(command -v chromium) HOME=$PWD/.home XDG_CACHE_HOME=$PWD/.cache
mkdir -p "$HOME"
"$modules"/.bin/hyperframes lint edit
"$modules"/.bin/hyperframes render edit -o "$PWD/final.mp4" --fps 24 --workers 1 --no-browser-gpu --skill hyperframes
