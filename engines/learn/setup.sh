#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p tools output imports
for exe in ffmpeg ffprobe curl unzip python3; do command -v "$exe" >/dev/null; done
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
base=https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium
curl -fsSL "$base.onnx" -o tools/voice.onnx
curl -fsSL "$base.onnx.json" -o tools/voice.onnx.json
curl -fsSL https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip -o tools/r.zip
sha256sum -c downloads.sha256
unzip -qo tools/r.zip -d tools
.venv/bin/python - <<'PY'
import json,pathlib
p=pathlib.Path.cwd()
data={'mcpServers':{'radio-lessons':{'command':str(p/'.venv/bin/python'),'args':[str(p/'plugin.py')]}}}
(p/'.mcp.json').write_text(json.dumps(data,indent=2))
PY
