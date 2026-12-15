#!/usr/bin/env bash
# Usage: ./add-footage.sh F1 /path/to/clip.mp4
# Puts a clip into a footage slot (F1, F2 or F3). The clip is cropped to 1920x1080 and
# converted to 30fps frames. A clip shorter than its slot holds its last frame.
# Then re-render with: node render.mjs  (and mux, see README-footage.md)
set -euo pipefail
slot="$1"; clip="$2"; here="$(cd "$(dirname "$0")" && pwd)"
case "$slot" in F1|F2|F3) ;; *) echo "slot must be F1, F2 or F3"; exit 1;; esac
out="$here/footage/$slot"; mkdir -p "$out"; find "$out" -name '*.jpg' -delete
ffmpeg -loglevel error -i "$clip" -an -vf "fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -q:v 3 "$out/%04d.jpg"
python3 - "$here" <<'PY'
import json,os,re,sys
h=sys.argv[1];t=open(f'{h}/timing.js').read()
foot={s:len([f for f in os.listdir(f'{h}/footage/{s}') if f.endswith('.jpg')]) for s in ['F1','F2','F3'] if os.path.isdir(f'{h}/footage/{s}')}
t=re.sub(r'window.__FOOT=\{.*?\};','window.__FOOT='+json.dumps(foot)+';',t);open(f'{h}/timing.js','w').write(t);print('footage slots:',foot)
PY
