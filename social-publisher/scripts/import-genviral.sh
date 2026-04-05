#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
source "$SCRIPT_DIR/json_store.sh"

QUEUE_FILE="$ROOT_DIR/queue/queue.json"
require_tool(){ command -v "$1" >/dev/null 2>&1 || { echo "Missing required tool: $1" >&2; exit 1; }; }

usage(){ echo "Usage: import-genviral.sh --file <genviral-posts.json>"; }

[ "${1:-}" = "--file" ] || { usage; exit 1; }
INPUT="$2"
[ -f "$INPUT" ] || { echo "File not found: $INPUT"; exit 1; }

require_tool awk
require_tool sed
count=0
now=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

while IFS= read -r obj; do
  [ -z "$obj" ] && continue
  id=$(printf '%s' "$obj" | sed -nE 's/.*"id"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' | head -n1)
  [ -z "$id" ] && id="gv-$(date +%s)-$count"
  platform=$(printf '%s' "$obj" | sed -nE 's/.*"platform"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' | head -n1)
  [ -z "$platform" ] && platform="instagram"
  title=$(printf '%s' "$obj" | sed -nE 's/.*"title"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' | head -n1)
  caption=$(printf '%s' "$obj" | sed -nE 's/.*"caption"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' | head -n1)
  slides=$(printf '%s' "$obj" | sed -nE 's/.*"slides"[[:space:]]*:[[:space:]]*(\[[^]]*\]).*/\1/p')
  [ -z "$slides" ] && slides='[]'
  line="{\"id\":\"$id\",\"status\":\"pending\",\"platform\":\"$platform\",\"account_id\":\"\",\"content_type\":\"slideshow\",\"title\":\"$title\",\"caption\":\"$caption\",\"hashtags\":[],\"slides\":$slides,\"video_path\":\"\",\"scheduled_at\":null,\"sent_at\":null,\"created_at\":\"$now\",\"render_path\":null,\"platform_post_id\":null,\"notes\":\"Imported from Genviral\"}"
  queue_append_object "$QUEUE_FILE" "$line"
  count=$((count+1))
done < <(json_each_object "$INPUT")

echo "Imported $count posts to queue"
