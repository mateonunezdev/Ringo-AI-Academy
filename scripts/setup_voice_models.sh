#!/usr/bin/env bash
# Codex prepared reproducible optional model setup. No Ringo path is required.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/voice/{piper,vosk}
stage=$(mktemp -d data/voice/.setup.XXXXXX)
trap 'find "$stage" -depth -delete' EXIT

fetch() {
  local url=$1 dst=$2 sha=$3 max=$4
  if [[ ! -e "$dst" ]]; then
    curl -fsSL --retry 2 --max-time 150 --max-filesize "$max" "$url" -o "$stage/file"
    printf '%s  %s\n' "$sha" "$stage/file" | sha256sum -c
    mv "$stage/file" "$dst"
  fi
  printf '%s  %s\n' "$sha" "$dst" | sha256sum -c
}

piper=https://huggingface.co/rhasspy/piper-voices/resolve/main
en=en_US-ljspeech-medium
es=es_ES-carlfm-x_low
fetch "$piper/en/en_US/ljspeech/medium/$en.onnx" "data/voice/piper/$en.onnx" \
  6f52a751e2349abe7a76735eb09dc1875298c77ea2342ffd2fef79ff81b87f22 64000000
fetch "$piper/en/en_US/ljspeech/medium/$en.onnx.json" "data/voice/piper/$en.onnx.json" \
  141d612cc0a95ed7efc1ca936b845c2364967f2e9217c5dbfcf69fc4d6c65860 10000
fetch "$piper/es/es_ES/carlfm/x_low/$es.onnx" "data/voice/piper/$es.onnx" \
  d69677323a907cd4963f42b29c20a98b5d6bfa7f3e64df339915e4650c00d125 29000000
fetch "$piper/es/es_ES/carlfm/x_low/$es.onnx.json" "data/voice/piper/$es.onnx.json" \
  d9bdfa9ff01eb2bc9e62e7d2593939d1e4c4d8eb7cf75f972731539d12399966 10000

vosk() {
  local name=$1 sha=$2
  if [[ -f "data/voice/vosk/$name/am/final.mdl" ]]; then return; fi
  fetch "https://alphacephei.com/vosk/models/$name.zip" "$stage/$name.zip" "$sha" 42000000
  unzip -q "$stage/$name.zip" -d "$stage"
  mv -T "$stage/$name" "data/voice/vosk/$name"
}
vosk vosk-model-small-en-us-0.15 30f26242c4eb449f948e42cb302dd7a686cb29a3423a8367f99ff41780942498
vosk vosk-model-small-es-0.42 09b239888f633ef2f0b4e09736e3d9936acfd810bc65d53fad45261762c6511f
