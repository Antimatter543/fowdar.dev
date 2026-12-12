#!/usr/bin/env bash
# Copy the browser duel ("Play vs the agent") from the private hytale-rl repo's build into public/duel/.
#   (cd ~/Projects/hytale-rl/web && bash tools/build_play.sh)   # first: builds web/dist
#   bash scripts/duel_sync.sh
set -euo pipefail
SRC="${1:-$HOME/Projects/hytale-rl/web/dist}"
DST="$(cd "$(dirname "$0")/.." && pwd)/public/duel"
[ -f "$SRC/index.html" ] && [ -f "$SRC/weights/duel.bin" ] || { echo "no build at $SRC" >&2; exit 1; }
mkdir -p "$DST"
mkdir -p "$DST/app"
cp -r "$SRC/index.html" "$SRC/weights" "$SRC/vendor" "$DST/"
# one minified bundle: smaller, and the port's source comments (private repo internals) stay out of the public site
"$(dirname "$DST")/../node_modules/.bin/esbuild" "$SRC/app/main.js" --bundle --minify --format=esm --external:three --outfile="$DST/app/main.js" --log-level=warning
du -sh "$DST" | cut -f1
