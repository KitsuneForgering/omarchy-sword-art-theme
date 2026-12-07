#!/usr/bin/env bash

set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  exit 1
}

pass() {
  printf 'PASS: %s\n' "$*"
}

require_command() {
  command -v "$1" >/dev/null 2>&1 || fail "required command not found: $1"
}

require_file() {
  local path="$1"

  [[ -f "$path" && ! -L "$path" ]] || fail "required regular file missing: $path"
}

check_png() {
  local path="$1"
  local expected_geometry="$2"
  local alpha_mode="$3"
  local format geometry channels size

  format=$(identify -quiet -format '%m' -- "$path") || fail "cannot read image: $path"
  [[ "$format" == PNG ]] || fail "$path is not a PNG image"

  geometry=$(identify -quiet -format '%wx%h' -- "$path") || fail "cannot read dimensions: $path"
  [[ "$geometry" == "$expected_geometry" ]] || {
    fail "$path has geometry $geometry; expected $expected_geometry"
  }

  channels=$(identify -quiet -format '%[channels]' -- "$path") || fail "cannot read channels: $path"
  channels=${channels,,}
  if [[ "$alpha_mode" == required ]]; then
    [[ "$channels" == *a* ]] || fail "$path must contain an alpha channel"
  else
    [[ "$channels" != *a* ]] || fail "$path must not contain an alpha channel"
  fi

  size=$(stat -c '%s' -- "$path") || fail "cannot read file size: $path"
  if [[ "$path" == preview.png || "$path" == preview-unlock.png ]]; then
    (( size <= 2 * 1024 * 1024 )) || fail "$path is larger than 2 MiB"
  fi
}

require_command identify
require_command stat
require_command python3

required_files=(
  README.md
  LICENSE
  colors.toml
  shell.toml
  unlock.png
  preview.png
  preview-unlock.png
  backgrounds/1-terraco.png
  backgrounds/2-floresta.png
  backgrounds/intros/1-terraco.mp4
  backgrounds/intros/2-floresta.mp4
  backgrounds/3-terraco-animado.mp4
  backgrounds/4-floresta-animado.mp4
)

for path in "${required_files[@]}"; do
  require_file "$path"
done
pass "required theme files are present"

declare -a required_colors=(
  mode
  accent selection muted
  background dark_background darker_background lighter_background
  foreground dark_foreground light_foreground bright_foreground
  red yellow orange green cyan blue magenta brown
  bright_red bright_yellow bright_green bright_cyan bright_blue bright_magenta
)

for key in "${required_colors[@]}"; do
  line_count=$(grep -Ec "^[[:space:]]*${key}[[:space:]]*=" colors.toml || true)
  (( line_count == 1 )) || fail "colors.toml must define $key exactly once"

  value=$(sed -n -E "s/^[[:space:]]*${key}[[:space:]]*=[[:space:]]*\"([^\"]*)\"[[:space:]]*$/\1/p" colors.toml)
  [[ -n "$value" ]] || fail "colors.toml has an invalid value for $key"

  if [[ "$key" == mode ]]; then
    [[ "$value" == dark ]] || fail "colors.toml mode must be dark"
  else
    [[ "$value" =~ ^#[[:xdigit:]]{6}$ ]] || fail "$key must be a #RRGGBB value"
  fi
done
pass "colors.toml contains the complete dark semantic palette"

python3 tests/validate-config.py
pass "TOML syntax and shell surface values are valid"

shopt -s nullglob
backgrounds=(backgrounds/*.png backgrounds/*.jpg backgrounds/*.jpeg)
(( ${#backgrounds[@]} == 2 )) || fail "theme must contain exactly 2 still backgrounds"
for path in "${backgrounds[@]}"; do
  read -r width height < <(identify -quiet -format '%w %h\n' -- "$path") || fail "cannot read image: $path"
  (( width >= 1920 && height >= 1080 )) || fail "$path is smaller than 1920x1080"
done
pass "all backgrounds are at least 1920x1080"

# The shell matches a still with an intro of the same basename. Every still
# has one, and its continuous video is selectable independently. Omarchy has
# no video metadata tool dependency; when ffprobe is available, additionally
# confirm these files advertise an H.264 video stream.
for still in "${backgrounds[@]}"; do
  stem=${still##*/}
  stem=${stem%.*}
  require_file "backgrounds/intros/$stem.mp4"
done
videos=(backgrounds/*.mp4 backgrounds/intros/*.mp4)
(( ${#videos[@]} == 4 )) || fail "theme must contain two loops and two intros"
for video in "${videos[@]}"; do
  [[ -s "$video" ]] || fail "$video is empty"
  if command -v ffprobe >/dev/null 2>&1; then
    codec=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name \
      -of default=noprint_wrappers=1:nokey=1 "$video") || fail "cannot read $video"
    [[ "$codec" == h264 ]] || fail "$video must contain H.264 video"
  fi
done
pass "each still has an intro and the animated backgrounds have video streams"

check_png preview.png 1800x1012 opaque
check_png preview-unlock.png 1920x1080 opaque
check_png unlock.png 800x378 required
pass "selector previews and unlock logo have the expected formats"

printf 'All Sword Art Omarchy theme checks passed.\n'
