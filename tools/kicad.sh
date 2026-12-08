#!/usr/bin/env bash
# kicad.sh — thin wrapper over kicad-cli that labels outputs with a design version.
# Usage: tools/kicad.sh <version|manifest|erc|drc|netlist|stats|snapshot|explain|locks> [args]
# See tools/README.md. Requires bash, Python 3, coreutils, kicad-cli (git optional;
# rsvg-convert optional for PNG output of `explain`).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KICAD_CLI="${KICAD_CLI:-/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli}"
EVIDENCE_DIR="${EVIDENCE_DIR:-$ROOT/reviews/evidence/runs}"
SNAPSHOT_DIR="${SNAPSHOT_DIR:-$ROOT/visuals/snapshots}"
EXPLAIN_DIR="${EXPLAIN_DIR:-$ROOT/visuals/explanations}"
DATE="$(date +%Y-%m-%d)"

die() { echo "kicad.sh: $*" >&2; exit 1; }
[ -x "$KICAD_CLI" ] || die "kicad-cli not found at $KICAD_CLI (set KICAD_CLI)"

# Filter the harmless Fontconfig warning kicad-cli prints on this machine.
kc() { "$KICAD_CLI" "$@" 2> >(grep -v '^Fontconfig warning' >&2); }

# Version includes recursive schematic sheets and project settings, not only the root.
version_id() { python3 "$ROOT/tools/design_version.py" "$1"; }

need_file() { [ -n "${1:-}" ] && [ -f "$1" ] || die "need an existing file argument"; }
base() { basename "$1" | sed -E 's/\.kicad_(sch|pcb|pro)$//'; }

# Summarise an ERC/DRC JSON report: counts by severity, so nobody has to open the file
# to learn whether the check was clean. kicad-cli exits 0 even with violations.
summary() {
  python3 - "$1" <<'PY'
import json, sys
from collections import Counter
r = json.load(open(sys.argv[1]))
c = Counter()
for s in r.get("sheets", []) or [r]:                     # ERC groups by sheet; DRC is flat
    for key in ("violations", "unconnected_items", "schematic_parity"):
        for v in s.get(key, []):
            c[v.get("severity", "?")] += 1
            c["excluded"] += bool(v.get("excluded"))
print(f"errors={c['error']} warnings={c['warning']} excluded={c['excluded']}")
PY
}

cmd="${1:-}"; shift || true
case "$cmd" in
  version)
    echo "kicad-cli: $(kc version)"
    if [ -n "${1:-}" ]; then need_file "$1"; echo "design version ($1): $(version_id "$1")"; fi
    ;;
  manifest)
    need_file "${1:-}"; mkdir -p "$EVIDENCE_DIR"
    out="$EVIDENCE_DIR/${DATE}-$(version_id "$1")-manifest-$(base "$1").json"
    python3 "$ROOT/tools/design_version.py" --manifest "$1" | tee "$out"
    echo "wrote $out"
    ;;
  erc)
    need_file "${1:-}"; mkdir -p "$EVIDENCE_DIR"
    out="$EVIDENCE_DIR/${DATE}-$(version_id "$1")-erc-$(base "$1").json"
    kc sch erc --format json --severity-all -o "$out" "$1"
    echo "wrote $out"; echo "erc: $(summary "$out")"
    ;;
  drc)
    need_file "${1:-}"; mkdir -p "$EVIDENCE_DIR"
    out="$EVIDENCE_DIR/${DATE}-$(version_id "$1")-drc-$(base "$1").json"
    kc pcb drc --format json --severity-all -o "$out" "$1"
    echo "wrote $out"; echo "drc: $(summary "$out")"
    ;;
  netlist)
    need_file "${1:-}"; mkdir -p "$EVIDENCE_DIR"
    out="$EVIDENCE_DIR/${DATE}-$(version_id "$1")-netlist-$(base "$1").xml"
    kc sch export netlist --format kicadxml -o "$out" "$1"
    echo "wrote $out"
    ;;
  stats)
    need_file "${1:-}"; mkdir -p "$EVIDENCE_DIR"
    out="$EVIDENCE_DIR/${DATE}-$(version_id "$1")-stats-$(base "$1").txt"
    kc pcb export stats -o "$out" "$1"
    echo "wrote $out"
    ;;
  snapshot)
    need_file "${1:-}"; mkdir -p "$SNAPSHOT_DIR"
    ver="$(version_id "$1")"; name="$(base "$1")"
    case "$1" in
      *.kicad_sch)
        tmp="$(mktemp -d)"
        kc sch export svg -o "$tmp" "$1" >/dev/null
        for s in "$tmp"/*.svg; do
          sheet="$(basename "$s" .svg | tr ' ' '_')"
          mv "$s" "$SNAPSHOT_DIR/${DATE}-${ver}-sch-${sheet}.svg"
          echo "wrote $SNAPSHOT_DIR/${DATE}-${ver}-sch-${sheet}.svg"
        done; rmdir "$tmp"
        ;;
      *.kicad_pcb)
        layers="${2:-F.Cu,B.Cu,Edge.Cuts,F.SilkS}"
        out="$SNAPSHOT_DIR/${DATE}-${ver}-pcb-${name}-$(echo "$layers" | tr ',' '+').svg"
        kc pcb export svg -l "$layers" -o "$out" "$1" >/dev/null; echo "wrote $out"
        out="$SNAPSHOT_DIR/${DATE}-${ver}-pcb-${name}-render.png"
        kc pcb render -w 1600 -h 1200 -o "$out" "$1" >/dev/null; echo "wrote $out"
        ;;
      *) die "snapshot needs a .kicad_sch or .kicad_pcb" ;;
    esac
    ;;
  explain)
    # Render a SCRATCH schematic (never the real design) as an explanatory step picture.
    # Usage: explain <scratch.kicad_sch> <topic>  → visuals/explanations/<date>-explain-<topic>.svg/.png
    need_file "${1:-}"; topic="${2:-}"; [ -n "$topic" ] || die "explain needs <scratch.kicad_sch> <topic>"
    case "$(cd "$(dirname "$1")" && pwd)" in "$ROOT/design"*) die "explain must render a scratch copy, not a file under design/" ;; esac
    mkdir -p "$EXPLAIN_DIR"; tmp="$(mktemp -d)"
    kc sch export svg --no-background-color --exclude-drawing-sheet -o "$tmp" "$1" >/dev/null
    n=0
    for s in "$tmp"/*.svg; do
      n=$((n+1)); suffix=""; [ "$n" -gt 1 ] && suffix="-$n"
      out="$EXPLAIN_DIR/${DATE}-explain-${topic}${suffix}.svg"
      # Banner inserted as the last child of <svg>, so it draws on top.
      python3 - "$s" "$out" <<'PY'
import re, sys
svg = open(sys.argv[1]).read()
m = re.search(r'viewBox="([\d.\-]+) ([\d.\-]+) ([\d.\-]+) ([\d.\-]+)"', svg)
x, y, w, h = map(float, m.groups()) if m else (0, 0, 1000, 700)
fs = max(w, h) * 0.018
banner = (f'<rect x="{x}" y="{y}" width="{w}" height="{fs*1.6}" fill="#ffd54a" opacity="0.95"/>'
          f'<text x="{x+fs*0.4}" y="{y+fs*1.15}" font-family="sans-serif" font-size="{fs}" '
          f'font-weight="bold" fill="#000">EXPLANATORY — not the design</text>')
open(sys.argv[2], "w").write(svg.replace("</svg>", banner + "</svg>", 1) if "</svg>" in svg else svg)
PY
      echo "wrote $out"
      if command -v rsvg-convert >/dev/null; then
        rsvg-convert -w 2400 -b white -o "${out%.svg}.png" "$out"; echo "wrote ${out%.svg}.png"
      else echo "rsvg-convert not found; SVG only" >&2; fi
    done
    rm -rf "$tmp"
    ;;
  locks)
    d="${1:-$ROOT/design}"
    found="$(find "$d" -maxdepth 2 \( -name '*.lck' -o -name '_autosave-*' \) 2>/dev/null || true)"
    if [ -n "$found" ]; then echo "EDITOR MAY BE OPEN / unsaved state possible:"; echo "$found"; exit 2
    else echo "no lock or autosave files under $d"; fi
    ;;
  *)
    sed -n '2,3p' "$0"; exit 1 ;;
esac
