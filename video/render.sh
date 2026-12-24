#!/bin/bash
# Renders a scene twice, so the agenda in the intro shows final chapter times (README, «Render»).
# usage, from video/:  ./render.sh <scenes/…/regel.py> <SceneClass> [preview|final]
#   preview  480p 15 fps, for review
#   final    1080p 60 fps, for YouTube (upload.py)
set -euo pipefail
cd "$(dirname "$0")"
unset VIRTUAL_ENV  # uv run warns when an outer venv is active
scene=$1 cls=$2 kind=${3:-preview}
case $kind in
  preview) timing=(-ql) out=(-ql) ;;
  # chapter times depend on the frame rate, not the resolution, so a fast 480p60 pass records them
  final) timing=(-ql --fps 60) out=(-qh) ;;
  *) echo "kind must be preview or final" >&2; exit 2 ;;
esac
# own LaTeX folder per scene: parallel renders sharing media/Tex delete each other's files
cfg=$(mktemp)
trap 'rm -f "$cfg"' EXIT
printf '[CLI]\ntex_dir = media/Tex/%s\ntext_dir = media/texts/%s\n' "$cls" "$cls" > "$cfg"  # own folders: parallel renders delete each other's files
# no cache: a cached play adds its exact length to the clock, a rendered one whole frames,
# so a mix shifts the chapter times between passes. Retried: ElevenLabs connection drops
run() {
  for attempt in 1 2 3; do
    uv run manim -c "$cfg" --disable_caching "$@" && return 0
    [ "$attempt" = 3 ] && return 1
    echo "manim failed (attempt $attempt), retrying" >&2
  done
}
run "${timing[@]}" "$scene" "$cls"
run "${out[@]}" "$scene" "$cls"
