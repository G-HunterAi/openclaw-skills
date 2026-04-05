#!/usr/bin/env bash
# import-dr-nora.sh — Import Dr. Nora scripts into publisher queue
# Handles both plan.json (script-1) and script.json (scripts 2-40) formats

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
QUEUE_FILE="$ROOT_DIR/queue/queue.json"

source "$SCRIPT_DIR/json_store.sh"

CONTENT_DIR="${1:-/Users/hk/cc/workspace/dr-nora-content}"
PLATFORM="${2:-tiktok}"

GREEN='\033[0;32m'; YELLOW='\033[1;33m'; NC='\033[0m'
ok()   { printf "${GREEN}%s${NC}\n" "$*"; }
warn() { printf "${YELLOW}%s${NC}\n" "$*"; }

added=0; skipped=0

for script_dir in "$CONTENT_DIR"/script-*/; do
  script_name=$(basename "$script_dir")
  queue_id="dr-nora-${script_name}-${PLATFORM}"

  # Skip if already in queue
  existing=$(queue_find_by_id "$QUEUE_FILE" "$queue_id" 2>/dev/null || true)
  if [ -n "$existing" ]; then
    warn "Skipped (already queued): $queue_id"
    ((skipped++)) || true
    continue
  fi

  # ── FORMAT 1: plan.json ─────────────────────────────────────────────────
  if [ -f "$script_dir/plan.json" ]; then
    slides=$(python3 - "$script_dir/plan.json" <<'PYEOF'
import json, sys
with open(sys.argv[1]) as f: plan = json.load(f)
slides = []
for scene in plan.get("scenes", []):
    caption = scene.get("caption", "")
    slides.append({
        "image_path": "null_image",
        "headline": caption[:80],
        "body": ""
    })
print(json.dumps(slides))
PYEOF
)
    title=$(python3 -c "import json; d=json.load(open('$script_dir/plan.json')); print(d.get('title','Dr. Nora Content')[:80])" 2>/dev/null || echo "Dr. Nora Content")

  # ── FORMAT 2: script.json ───────────────────────────────────────────────
  elif [ -f "$script_dir/script.json" ]; then
    slides=$(python3 - "$script_dir/script.json" <<'PYEOF'
import json, sys

with open(sys.argv[1]) as f: s = json.load(f)

slides = []

# Hook → first slide
hook = s.get("hook", "")
if hook:
    # First sentence as headline, rest as body
    dot = hook.find(". ")
    if dot > 0 and dot < 120:
        slides.append({"image_path": "null_image", "headline": hook[:dot+1], "body": hook[dot+2:200]})
    else:
        slides.append({"image_path": "null_image", "headline": hook[:100], "body": ""})

# Lines → one slide each
for line in s.get("lines", []):
    text = line.get("text", "")
    dot = text.find(". ")
    if dot > 0 and dot < 120:
        headline = text[:dot+1]
        body = text[dot+2:250]
    else:
        headline = text[:100]
        body = ""
    slides.append({"image_path": "null_image", "headline": headline, "body": body})

# Outro → last slide
outro = s.get("outro", "")
if outro:
    slides.append({"image_path": "null_image", "headline": outro[:100], "body": ""})

print(json.dumps(slides))
PYEOF
)
    title=$(python3 -c "import json; d=json.load(open('$script_dir/script.json')); print(d.get('title','Dr. Nora Content')[:80])" 2>/dev/null || echo "Dr. Nora Content")

  else
    warn "No plan.json or script.json in $script_name — skipping"
    ((skipped++)) || true
    continue
  fi

  # Build queue item JSON
  item=$(python3 - "$queue_id" "$PLATFORM" "$title" "$slides" <<'PYEOF'
import json, sys
qid, platform, title, slides_json = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
item = {
    "id": qid,
    "platform": platform,
    "status": "pending",
    "content_type": "slideshow",
    "title": title,
    "slides": json.loads(slides_json),
    "render_path": None,
    "video_path": None,
    "scheduled_at": None,
    "sent_at": None,
    "platform_post_id": None
}
print(json.dumps(item))
PYEOF
)

  queue_append_object "$QUEUE_FILE" "$item"
  ok "Queued: $queue_id"
  ((added++)) || true
done

echo ""
echo "Done: $added added, $skipped skipped"
