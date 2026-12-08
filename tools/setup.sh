#!/usr/bin/env bash
# Fetch the sources a build needs (none are committed): CST Pāli (romn XML, and the flattened text in cstall/),
# tipitaka.lk (Buddha Jayanthi) and pitaka.lk-archive (A. P. de Zoysa: it holds no Vinaya, checked 2026-12-07; kept so
# that the check can be repeated), sparsely, into ../sources.
# Usage, from the repository root:  bash tools/setup.sh [--dpd] [--en]
#   --dpd: also build dpd/dpd.db for the study guides
#   --en:  also fetch SuttaCentral's bilara-data (Bhikkhu Brahmali's English Vinaya, for the later English edition)
# Idempotent; pulls the latest of each (run it before building or reporting errors). Prints the --bjt=… path.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="${AUTOPILOT_SRC:-$ROOT/../sources}"
mkdir -p "$SRC"
sparse_clone () {  # url dir path...
  local url="$1" dir="$2"; shift 2
  if [ ! -d "$dir/.git" ]; then
    git clone --depth 1 --filter=blob:none --sparse "$url" "$dir"
  else
    git -C "$dir" pull --ff-only --depth 1 >/dev/null 2>&1 || true
  fi
  git -C "$dir" sparse-checkout set "$@"
}
sparse_clone https://github.com/VipassanaTech/tipitaka-xml "$SRC/tipitaka-xml" romn
# every Vinaya file (vin…: mūla, aṭṭhakathā, ṭīkā and the other Vinaya works), and the Abhidhamma and Visuddhimagga
# for the bands
CST_NAMES="$(cd "$SRC/tipitaka-xml/romn" && ls vin*.xml | sed 's/\..*//' | tr '\n' ' ') abh01m abh01a abh02m abh02a abh03m2 abh03m3 abh07t e0101n e0102n"
python3 "$ROOT/tools/cst_to_text.py" "$SRC/tipitaka-xml/romn" "$ROOT/cstall" $CST_NAMES >/dev/null
sparse_clone https://github.com/pathnirvana/tipitaka.lk "$SRC/tipitaka.lk" public/static/text
sparse_clone https://github.com/pathnirvana/pitaka.lk-archive "$SRC/pitaka.lk-archive" main/text/sinh-aps
SHOW="tipitaka-xml tipitaka.lk pitaka.lk-archive"
for a in "$@"; do
  if [ "$a" = "--dpd" ] && [ ! -f "$ROOT/dpd/dpd.db" ]; then   # the Digital Pāḷi Dictionary, for the study guides
    sparse_clone https://github.com/digitalpalidictionary/dpd-db "$SRC/dpd-db" db/backup_tsv db/inflections
    python3 "$ROOT/tools/dpd_build.py" "$SRC/dpd-db"
  fi
  if [ "$a" = "--en" ]; then
    sparse_clone https://github.com/suttacentral/bilara-data "$SRC/bilara-data" translation/en/brahmali/vinaya root/pli/ms/vinaya
    SHOW="$SHOW bilara-data"
  fi
done
for d in $SHOW; do echo "$d $(git -C "$SRC/$d" log -1 --format='%h %ci')"; done
echo "BJT=$SRC/tipitaka.lk/public/static/text"
echo "PLK=$SRC/pitaka.lk-archive/main/text/sinh-aps"
echo "export CST_ROMN=$SRC/tipitaka-xml/romn"
echo "cstall: $(ls "$ROOT/cstall" | wc -l) files"
