#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
source "$SCRIPT_DIR/json_store.sh"

QUEUE_FILE="$ROOT_DIR/queue/queue.json"
RENDER_DIR="$ROOT_DIR/workspace/renders"
PREVIEW_DIR="$ROOT_DIR/workspace/previews"
BG_DIR="$ROOT_DIR/workspace/backgrounds"

GREEN='\033[0;32m'; RED='\033[0;31m'; NC='\033[0m'
ok(){ echo -e "${GREEN}$*${NC}"; }
err(){ echo -e "${RED}$*${NC}" >&2; }
require_tool(){ command -v "$1" >/dev/null 2>&1 || { err "Missing required tool: $1"; exit 1; }; }

# Generate a dark background PNG if no image provided
make_bg(){
  require_tool ffmpeg
  mkdir -p "$BG_DIR"
  local bg="$BG_DIR/dark-1080x1920.png"
  [ -f "$bg" ] && { printf '%s' "$bg"; return; }
  ffmpeg -y -f lavfi -i "color=c=#0d0d0d:size=1080x1920:rate=1" \
    -frames:v 1 "$bg" -loglevel error
  printf '%s' "$bg"
}

extract_slides(){
  local obj="$1"
  printf '%s' "$obj" | awk '
    BEGIN{RS="\\{\"image_path\""}
    NR>1{
      chunk="{\"image_path\"" $0
      img="";h="";b=""
      if (match(chunk,/"image_path"[[:space:]]*:[[:space:]]*"[^"]*"/)) { img=substr(chunk,RSTART,RLENGTH); sub(/.*"image_path"[[:space:]]*:[[:space:]]*"/,"",img); sub(/"$/,"",img) }
      if (match(chunk,/"headline"[[:space:]]*:[[:space:]]*"[^"]*"/)) { h=substr(chunk,RSTART,RLENGTH); sub(/.*"headline"[[:space:]]*:[[:space:]]*"/,"",h); sub(/"$/,"",h) }
      if (match(chunk,/"body"[[:space:]]*:[[:space:]]*"[^"]*"/)) { b=substr(chunk,RSTART,RLENGTH); sub(/.*"body"[[:space:]]*:[[:space:]]*"/,"",b); sub(/"$/,"",b) }
      if (h != "") printf "%s\t%s\t%s\n", img,h,b
    }
  '
}

# Escape text for ffmpeg drawtext (remove special chars)
esc(){ printf '%s' "$1" | tr "':=\`\\\\" "    " | cut -c1-72; }

render(){
  require_tool ffmpeg
  local mode="$1" id="$2"
  local post; post=$(queue_find_by_id "$QUEUE_FILE" "$id")
  [ -z "$post" ] && { err "Post not found: $id"; exit 1; }

  local duration=${SLIDE_DURATION_SECONDS:-4}
  local transition=0.3
  local out_dir="$RENDER_DIR"
  [ "$mode" = "preview" ] && out_dir="$PREVIEW_DIR"
  mkdir -p "$out_dir"

  local dark_bg; dark_bg=$(make_bg)

  # Build inputs + filter for each slide
  local args=() filters="" count=0

  while IFS=$'\t' read -r image headline body; do
    [ -z "$headline" ] && continue
    local h b img
    h=$(esc "$headline")
    b=$(esc "$body")

    # Use real image or fall back to dark background
    if [ -n "$image" ] && [ "$image" != "null_image" ] && [ -f "$image" ]; then
      img="$image"
    else
      img="$dark_bg"
    fi

    args+=( -loop 1 -t "$duration" -i "$img" )
    filters+="[$count:v]scale=1080:1920:force_original_aspect_ratio=2,crop=1080:1920"
    filters+=",drawtext=font='Arial':fontsize=60:fontcolor=white:text='${h}':x=(w-text_w)/2:y=220:shadowcolor=black@0.9:shadowx=2:shadowy=2"
    if [ -n "$b" ]; then
      filters+=",drawtext=font='Arial':fontsize=38:fontcolor=#4fc3f7:text='${b}':x=(w-text_w)/2:y=h-260:shadowcolor=black@0.9:shadowx=2:shadowy=2"
    fi
    filters+=",drawtext=font='Arial':fontsize=26:fontcolor=white@0.45:text='Dr. Nora  LuxLifeRx.com':x=(w-text_w)/2:y=h-70"
    filters+=",format=yuv420p[v$count];"
    count=$((count+1))
  done < <(extract_slides "$post")

  [ $count -eq 0 ] && { err "No slides found for post $id"; exit 1; }

  # Build xfade chain
  local final_pad
  if [ $count -eq 1 ]; then
    final_pad="[v0]"
  else
    local off
    off=$(awk "BEGIN { printf \"%.2f\", $duration - $transition }")
    filters+="[v0][v1]xfade=transition=fade:duration=$transition:offset=$off[x1];"
    local i=2 idx=2
    while [ $i -lt $count ]; do
      local cur_off
      cur_off=$(awk "BEGIN { printf \"%.2f\", ($duration - $transition) * $idx }")
      filters+="[x$((idx-1))][v$i]xfade=transition=fade:duration=$transition:offset=$cur_off[x$idx];"
      i=$((i+1)); idx=$((idx+1))
    done
    final_pad="[x$((count-1))]"
  fi

  # Add preview watermark
  if [ "$mode" = "preview" ]; then
    filters+="${final_pad}drawtext=font='Arial':text='PREVIEW':fontcolor=white@0.2:fontsize=110:x=(w-text_w)/2:y=(h-text_h)/2[out]"
    final_pad="[out]"
  fi

  local output="$out_dir/${id}.mp4"
  local tmp_output="${output%.mp4}_raw.mp4"

  # Pass 1: render video
  if ! ffmpeg -y "${args[@]}" \
    -filter_complex "$filters" \
    -map "$final_pad" \
    -r 30 -c:v libx264 -preset fast -crf 23 -pix_fmt yuv420p \
    "$tmp_output" -loglevel error; then
    err "FFmpeg render failed"; exit 1
  fi

  # Pass 2: add silent audio + faststart (required for Telegram/TikTok playback)
  if ! ffmpeg -y -i "$tmp_output" \
    -f lavfi -i "anullsrc=r=44100:cl=stereo" \
    -c:v copy -c:a aac -b:a 64k -shortest \
    -movflags +faststart \
    "$output" -loglevel error; then
    err "Audio mux failed"; exit 1
  fi

  rm -f "$tmp_output"
  [ -f "$output" ] || { err "Output not created"; exit 1; }
  ok "Rendered → $output"

  # Update queue: set render_path + status=rendered
  python3 - "$QUEUE_FILE" "$id" "$output" <<'PYEOF'
import json, sys
qfile, qid, rpath = sys.argv[1], sys.argv[2], sys.argv[3]
with open(qfile) as f: q = json.load(f)
for item in q:
    if item.get("id") == qid:
        item["render_path"] = rpath
        item["status"] = "rendered"
with open(qfile, "w") as f: json.dump(q, f, indent=2)
PYEOF

  printf '%s\n' "$output"
}

cmd=${1:-}; shift || true
case "$cmd" in
  slideshow) [ "${1:-}" = "--id" ] || { usage; exit 1; }; render slideshow "$2" ;;
  preview)   [ "${1:-}" = "--id" ] || { usage; exit 1; }; render preview   "$2" ;;
  *) printf 'Usage:\n  render.sh slideshow --id <id>\n  render.sh preview --id <id>\n'; exit 1 ;;
esac
