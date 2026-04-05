#!/usr/bin/env bash
set -euo pipefail

json_each_object() {
  local file="$1"
  awk '
    BEGIN { in_obj=0; depth=0; obj="" }
    {
      line=$0 "\n"
      for (i=1; i<=length(line); i++) {
        c=substr(line,i,1)
        if (!in_obj) {
          if (c=="{") {
            in_obj=1
            depth=1
            obj="{" 
          }
        } else {
          obj=obj c
          if (c=="{") depth++
          if (c=="}") depth--
          if (depth==0) {
            gsub(/^[[:space:]]+|[[:space:]]+$/, "", obj)
            print obj
            in_obj=0
            obj=""
          }
        }
      }
    }
  ' "$file"
}

json_escape() {
  local s="$1"
  s=${s//\\/\\\\}
  s=${s//\"/\\\"}
  s=${s//$'\n'/\\n}
  printf '%s' "$s"
}

queue_append_object() {
  local file="$1"
  local object="$2"
  local tmp
  tmp=$(mktemp)
  if ! grep -q '{' "$file"; then
    printf '[\n%s\n]\n' "$object" > "$tmp"
  else
    {
      echo "["
      local first=1
      while IFS= read -r existing; do
        if [ $first -eq 1 ]; then
          printf '  %s\n' "$existing"
          first=0
        else
          printf '  ,%s\n' "$existing"
        fi
      done < <(json_each_object "$file")
      printf '  ,%s\n' "$object"
      echo "]"
    } > "$tmp"
  fi
  mv "$tmp" "$file"
}

queue_rewrite_objects() {
  local file="$1"
  local input="$2"
  local tmp
  tmp=$(mktemp)
  {
    echo "["
    local first=1
    while IFS= read -r obj; do
      [ -z "$obj" ] && continue
      if [ $first -eq 1 ]; then
        printf '  %s\n' "$obj"
        first=0
      else
        printf '  ,%s\n' "$obj"
      fi
    done < "$input"
    echo "]"
  } > "$tmp"
  mv "$tmp" "$file"
}

queue_find_by_id() {
  local file="$1"
  local id="$2"
  json_each_object "$file" | awk -v id="$id" '
    $0 ~ "\"id\"[[:space:]]*:[[:space:]]*\"" id "\"" { print; exit }
  '
}
