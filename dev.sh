#!/bin/bash
# AinaDara dev server
# Serves the site at http://localhost:8000/

cd "$(dirname "$0")"

PORT="${PORT:-8000}"

echo ""
echo "  AinaDara — local dev server"
echo "  ───────────────────────────"
echo "  Landing:  http://localhost:$PORT/"
echo "  Notes:    http://localhost:$PORT/notes/"
echo ""
echo "  Ctrl+C to stop"
echo ""

python3 -m http.server "$PORT"
