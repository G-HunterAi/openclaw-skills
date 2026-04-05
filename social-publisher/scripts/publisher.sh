#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
source "$SCRIPT_DIR/json_store.sh"

QUEUE_FILE="$ROOT_DIR/queue/queue.json"
ANALYTICS_FILE="$ROOT_DIR/analytics/log.json"
TEMPLATES_DIR="$ROOT_DIR/templates"
STATE_FILE="$ROOT_DIR/workspace/publisher.env"
[ -f "$STATE_FILE" ] && source "$STATE_FILE"

GREEN='\033[0;32m'; RED='\033[0;31m'; YELLOW='\033[0;33m'; NC='\033[0m'
ok(){ echo -e "${GREEN}$*${NC}"; }
warn(){ echo -e "${YELLOW}$*${NC}"; }
err(){ echo -e "${RED}$*${NC}" >&2; }

require_tool(){
  command -v "$1" >/dev/null 2>&1 || { err "Missing required tool: $1"; exit 1; }
}

confirm(){
  local prompt="$1"
  if [ "${YES:-false}" = "true" ]; then return 0; fi
  read -r -p "$prompt [y/N]: " ans
  [[ "$ans" =~ ^[Yy]$ ]]
}

usage(){
  cat <<USAGE
Commands:
  queue list
  queue add --file <json>
  queue next
  post send --id <id> [--yes]
  post schedule --id <id> --at "YYYY-MM-DD HH:MM" [--yes]
  post status --id <id>
  render slideshow --id <id>
  render preview --id <id>
  template list
  template save --name <n>
  analytics summary
  analytics top
  kill [--yes]
USAGE
}

get_field(){
  local obj="$1" key="$2"
  printf '%s' "$obj" | sed -nE "s/.*\"$key\"[[:space:]]*:[[:space:]]*\"?([^\",}]*)\"?.*/\1/p" | head -n1
}

queue_list(){
  printf '%-22s %-10s %-10s %-20s\n' "ID" "STATUS" "PLATFORM" "SCHEDULED_AT"
  while IFS= read -r obj; do
    printf '%-22s %-10s %-10s %-20s\n' "$(get_field "$obj" id)" "$(get_field "$obj" status)" "$(get_field "$obj" platform)" "$(get_field "$obj" scheduled_at)"
  done < <(json_each_object "$QUEUE_FILE")
}

queue_add(){
  local file="$1"
  [ -f "$file" ] || { err "File not found: $file"; exit 1; }
  local count=0 skipped=0
  while IFS= read -r obj; do
    [ -z "$obj" ] && continue
    local id
    id=$(get_field "$obj" id)
    if [ -n "$id" ] && [ -n "$(queue_find_by_id "$QUEUE_FILE" "$id")" ]; then
      warn "Skipping duplicate id: $id"
      skipped=$((skipped+1))
      continue
    fi
    queue_append_object "$QUEUE_FILE" "$obj"
    count=$((count+1))
  done < <(json_each_object "$file")
  ok "Imported $count posts"
  if [ "$skipped" -gt 0 ]; then
    warn "Skipped $skipped duplicate posts"
  fi
}

queue_next(){
  while IFS= read -r obj; do
    if printf '%s' "$obj" | grep -q '"status"[[:space:]]*:[[:space:]]*"pending"'; then
      echo "$obj"
      return
    fi
  done < <(json_each_object "$QUEUE_FILE")
  warn "No pending post found"
}

schedule_post(){
  local id="$1" at="$2"
  [ "${PUBLISHER_PAUSED:-false}" = "true" ] && { err "PUBLISHER_PAUSED=true. Posting is disabled."; exit 1; }
  confirm "Schedule post $id at $at?" || { warn "Cancelled"; exit 1; }

  local tmp found=0
  tmp=$(mktemp)
  while IFS= read -r obj; do
    if printf '%s' "$obj" | grep -q "\"id\"[[:space:]]*:[[:space:]]*\"$id\""; then
      found=1
      obj=$(printf '%s' "$obj" | sed -E "s/\"status\"[[:space:]]*:[[:space:]]*\"[^\"]*\"/\"status\":\"scheduled\"/")
      obj=$(printf '%s' "$obj" | sed -E "s/\"scheduled_at\"[[:space:]]*:[[:space:]]*(null|\"[^\"]*\")/\"scheduled_at\":\"$at\"/")
    fi
    echo "$obj" >> "$tmp"
  done < <(json_each_object "$QUEUE_FILE")
  [ "$found" -eq 1 ] || { rm -f "$tmp"; err "Post not found: $id"; exit 1; }
  queue_rewrite_objects "$QUEUE_FILE" "$tmp"
  rm -f "$tmp"
  ok "Scheduled $id at $at"
}

template_list(){
  for f in "$TEMPLATES_DIR"/*.json; do
    [ -e "$f" ] || continue
    basename "$f" .json
  done
}

template_save(){
  local name="$1"
  local src="$TEMPLATES_DIR/dr-nora.json"
  local dst="$TEMPLATES_DIR/${name}.json"
  cp "$src" "$dst"
  ok "Saved template: $dst"
}

analytics_summary(){
  local total
  total=$(json_each_object "$ANALYTICS_FILE" | wc -l | tr -d ' ')
  echo "Total sent posts: $total"
}

analytics_top(){
  json_each_object "$ANALYTICS_FILE" | awk '
    {
      id=""; views=0
      if (match($0,/"post_id":"[^"]*"/)) { id=substr($0,RSTART+11,RLENGTH-12) }
      if (match($0,/"views":[0-9]+/)) { views=substr($0,RSTART+8,RLENGTH-8)+0 }
      printf "%s\t%d\n", id, views
    }
  ' | sort -k2 -nr | head -n 10
}

main(){
  require_tool awk
  require_tool sed
  local cmd=${1:-}
  [ -z "$cmd" ] && { usage; exit 1; }
  shift || true

  case "$cmd" in
    queue)
      case "${1:-}" in
        list) queue_list ;;
        add) [ "${2:-}" = "--file" ] || { usage; exit 1; }; queue_add "$3" ;;
        next) queue_next ;;
        *) usage; exit 1 ;;
      esac
      ;;
    post)
      case "${1:-}" in
        send)
          YES=false
          [ "${2:-}" = "--id" ] || { usage; exit 1; }
          id="$3"; [ "${4:-}" = "--yes" ] && YES=true
          confirm "Send post $id now?" || { warn "Cancelled"; exit 1; }
          "$SCRIPT_DIR/post.sh" send --id "$id"
          ;;
        schedule)
          YES=false
          [ "${2:-}" = "--id" ] && [ "${4:-}" = "--at" ] || { usage; exit 1; }
          id="$3"; at="$5"; [ "${6:-}" = "--yes" ] && YES=true
          schedule_post "$id" "$at"
          ;;
        status)
          [ "${2:-}" = "--id" ] || { usage; exit 1; }
          "$SCRIPT_DIR/post.sh" status --id "$3"
          ;;
        *) usage; exit 1 ;;
      esac
      ;;
    render)
      [ "${2:-}" = "--id" ] || { usage; exit 1; }
      "$SCRIPT_DIR/render.sh" "$1" --id "$3"
      ;;
    template)
      case "${1:-}" in
        list) template_list ;;
        save) [ "${2:-}" = "--name" ] || { usage; exit 1; }; template_save "$3" ;;
        *) usage; exit 1 ;;
      esac
      ;;
    analytics)
      case "${1:-}" in
        summary) analytics_summary ;;
        top) analytics_top ;;
        *) usage; exit 1 ;;
      esac
      ;;
    kill)
      YES=false
      [ "${1:-}" = "--yes" ] && YES=true
      confirm "Pause publisher (set PUBLISHER_PAUSED=true)?" || { warn "Cancelled"; exit 1; }
      echo "PUBLISHER_PAUSED=true" > "$STATE_FILE"
      ok "PUBLISHER_PAUSED=true"
      ;;
    *) usage; exit 1 ;;
  esac
}

main "$@"
