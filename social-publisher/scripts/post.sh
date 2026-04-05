#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
source "$SCRIPT_DIR/json_store.sh"

QUEUE_FILE="$ROOT_DIR/queue/queue.json"
ANALYTICS_FILE="$ROOT_DIR/analytics/log.json"
API_BASE="https://api.upload-post.com/api"
STATE_FILE="$ROOT_DIR/workspace/publisher.env"
[ -f "$STATE_FILE" ] && source "$STATE_FILE"

GREEN='\033[0;32m'; RED='\033[0;31m'; YELLOW='\033[0;33m'; NC='\033[0m'
ok(){ echo -e "${GREEN}$*${NC}"; }
warn(){ echo -e "${YELLOW}$*${NC}"; }
err(){ echo -e "${RED}$*${NC}" >&2; }
require_tool(){ command -v "$1" >/dev/null 2>&1 || { err "Missing required tool: $1"; exit 1; }; }

require_env(){
  : "${UPLOAD_POST_API_KEY:?Missing UPLOAD_POST_API_KEY}"
  : "${UPLOAD_POST_PROFILE:?Missing UPLOAD_POST_PROFILE}"
}

get_field(){
  local obj="$1" key="$2"
  printf '%s' "$obj" | sed -nE "s/.*\"$key\"[[:space:]]*:[[:space:]]*\"?([^\",}]*)\"?.*/\1/p" | head -n1
}

replace_field(){
  local obj="$1" key="$2" val="$3"
  if printf '%s' "$obj" | grep -q "\"$key\""; then
    printf '%s' "$obj" | sed -E "s/\"$key\"[[:space:]]*:[[:space:]]*\"?[^\",}]*\"?/\"$key\":\"$val\"/"
  else
    printf '%s' "$obj" | sed -E "s/}\$/,\"$key\":\"$val\"}/"
  fi
}

update_post(){
  local id="$1" status="$2" sent_at="$3" platform_post_id="$4"
  local tmp
  tmp=$(mktemp)
  while IFS= read -r obj; do
    if printf '%s' "$obj" | grep -q "\"id\"[[:space:]]*:[[:space:]]*\"$id\""; then
      obj=$(replace_field "$obj" status "$status")
      [ -n "$sent_at" ] && obj=$(replace_field "$obj" sent_at "$sent_at")
      [ -n "$platform_post_id" ] && obj=$(replace_field "$obj" platform_post_id "$platform_post_id")
    fi
    echo "$obj" >> "$tmp"
  done < <(json_each_object "$QUEUE_FILE")
  queue_rewrite_objects "$QUEUE_FILE" "$tmp"
  rm -f "$tmp"
}

append_analytics(){
  local post_id="$1" platform="$2" sent_at="$3" platform_post_id="$4"
  local line
  line="{\"post_id\":\"$post_id\",\"platform\":\"$platform\",\"sent_at\":\"$sent_at\",\"platform_post_id\":\"$platform_post_id\",\"views\":0,\"likes\":0,\"comments\":0,\"shares\":0,\"last_updated\":\"$sent_at\"}"
  queue_append_object "$ANALYTICS_FILE" "$line"
}

log_failure(){
  local post_id="$1" platform="$2" err_msg="$3"
  local now
  now=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
  append_analytics "$post_id" "$platform" "$now" "failed:${err_msg}"
}

send_post(){
  [ "${PUBLISHER_PAUSED:-false}" = "true" ] && { err "PUBLISHER_PAUSED=true. Posting is disabled."; exit 1; }
  require_tool curl
  local id="$1"
  require_env

  local post
  post=$(queue_find_by_id "$QUEUE_FILE" "$id")
  [ -z "$post" ] && { err "Post not found: $id"; exit 1; }

  local platform title content_type render_path video_path
  platform=$(get_field "$post" platform)
  title=$(get_field "$post" title)
  content_type=$(get_field "$post" content_type)
  render_path=$(get_field "$post" render_path)
  video_path=$(get_field "$post" video_path)

  local response request_id platform_post_id now endpoint
  now=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

  if [ "$content_type" = "slideshow" ] || [ "$content_type" = "video" ]; then
    local file=""
    if [ -n "$render_path" ] && [ "$render_path" != "null" ]; then
      file="$render_path"
    else
      file="$video_path"
    fi
    [ -f "$file" ] || { err "Video file not found: $file"; update_post "$id" failed "" ""; log_failure "$id" "$platform" "video_file_missing"; exit 1; }
    endpoint="upload_videos"
    response=$(curl -sS -X POST "$API_BASE/$endpoint" \
      -H "Authorization: Apikey $UPLOAD_POST_API_KEY" \
      -F "video=@$file" \
      -F "platform[]=$platform" \
      -F "user=$UPLOAD_POST_PROFILE" \
      -F "title=$title")
  else
    local image
    image=$(printf '%s' "$post" | sed -nE 's/.*"image_path"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' | head -n1)
    [ -f "$image" ] || { err "Photo file not found: $image"; update_post "$id" failed "" ""; log_failure "$id" "$platform" "photo_file_missing"; exit 1; }
    endpoint="upload_photos"
    response=$(curl -sS -X POST "$API_BASE/$endpoint" \
      -H "Authorization: Apikey $UPLOAD_POST_API_KEY" \
      -F "photo[]=@$image" \
      -F "platform[]=$platform" \
      -F "user=$UPLOAD_POST_PROFILE" \
      -F "title=$title")
  fi

  request_id=$(printf '%s' "$response" | sed -nE 's/.*"request_id"[[:space:]]*:[[:space:]]*"?([^",}]*)"?.*/\1/p' | head -n1)
  if [ -z "$request_id" ]; then
    err "Upload failed: $response"
    update_post "$id" failed "" ""
    log_failure "$id" "$platform" "upload_failed"
    exit 1
  fi

  local status_response
  status_response=$(curl -sS -G "$API_BASE/uploadposts/status" \
    -H "Authorization: Apikey $UPLOAD_POST_API_KEY" \
    --data-urlencode "request_id=$request_id")

  platform_post_id=$(printf '%s' "$status_response" | sed -nE 's/.*"platform_post_id"[[:space:]]*:[[:space:]]*"?([^",}]*)"?.*/\1/p' | head -n1)
  update_post "$id" sent "$now" "${platform_post_id:-$request_id}"
  append_analytics "$id" "$platform" "$now" "${platform_post_id:-$request_id}"
  ok "Post sent: $id ($platform)"
}

status_post(){
  require_tool curl
  require_env
  local request_id="$1"
  curl -sS -G "$API_BASE/uploadposts/status" -H "Authorization: Apikey $UPLOAD_POST_API_KEY" --data-urlencode "request_id=$request_id"
}

cmd=${1:-}; shift || true
case "$cmd" in
  send)
    [ "${1:-}" = "--id" ] || { err "Usage: post.sh send --id <id>"; exit 1; }
    send_post "$2"
    ;;
  status)
    [ "${1:-}" = "--id" ] || { err "Usage: post.sh status --id <id>"; exit 1; }
    status_post "$2"
    ;;
  *)
    err "Usage: post.sh <send|status> --id <id>"
    exit 1
    ;;
esac
