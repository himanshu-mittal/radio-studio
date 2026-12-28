#!/usr/bin/env bash
set -euo pipefail
set +x
umask 077
cd "$(dirname "$0")"
client="$PWD/.tunnel/tunnel-client"
if [[ ! -x $client ]]; then client=$(command -v tunnel-client) || { echo "Install the official tunnel-client. See CONNECT.md."; exit 1; }; fi
[[ -x .venv/bin/python ]] || { echo 'Run bash install.sh --lessons first'; exit 1; }
id=${CONTROL_PLANE_TUNNEL_ID:-}
if [[ -z $id ]]; then read -rp "Platform tunnel ID: " id; fi
[[ $id =~ ^tunnel_[a-zA-Z0-9_-]+$ ]] || { echo 'Invalid tunnel ID'; exit 1; }
profile=(--profile radio-studio --profile-dir "$PWD/.tunnel/live")
"$client" init --force --sample sample_mcp_stdio_local "${profile[@]}" --tunnel-id "$id" --mcp-command "$PWD/.venv/bin/python $PWD/radio.py"
if [[ -z ${CONTROL_PLANE_API_KEY:-} ]]; then
 read -rsp "Runtime API key (hidden): " CONTROL_PLANE_API_KEY
 echo
fi
[[ -n $CONTROL_PLANE_API_KEY ]] || exit 1
export CONTROL_PLANE_API_KEY
"$client" doctor "${profile[@]}" --explain
exec "$client" run "${profile[@]}"
