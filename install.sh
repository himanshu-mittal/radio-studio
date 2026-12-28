#!/bin/bash
set -eu
cd "$(dirname "$0")"
for exe in python3 ffmpeg ffprobe node npm; do command -v "$exe" >/dev/null; done
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm ci --ignore-scripts --no-audit --no-fund
.venv/bin/python configure.py
mkdir -p projects engines/learn/{imports,output}
if [ "${1:-}" = "--map" ]; then
 command -v pdftoppm >/dev/null
 mkdir -p engines/learn/tools
 curl -fsSL https://surveyofindia.gov.in/UserFiles/files/26m_india_N.pdf -o engines/learn/tools/india.pdf
 pdftoppm -singlefile -scale-to 1600 -png engines/learn/tools/india.pdf engines/learn/assets/map
fi
if [ "${1:-}" = "--lessons" ] || [ "${1:-}" = "--map" ]; then
 (cd engines/learn; mkdir -p tools
 base=https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium
 curl -fsSL "$base.onnx" -o tools/voice.onnx
 curl -fsSL "$base.onnx.json" -o tools/voice.onnx.json
 curl -fsSL https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip -o tools/r.zip
 sha256sum -c downloads.sha256; unzip -qo tools/r.zip -d tools)
fi
.venv/bin/python tests.py
