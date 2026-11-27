#!/bin/bash
# Double-click to run the course locally at http://localhost:8000
# Always uses port 8000, so your saved progress always lives at the same address.
cd "$(dirname "$0")"
URL="http://localhost:8000"
if lsof -i :8000 >/dev/null 2>&1; then
  echo "Port 8000 is already in use, most likely by a course window that's still running."
  echo "Opening $URL. If the page doesn't load, close the other Terminal window that is using port 8000 and try again."
  open "$URL"
  exit 0
fi
echo "Coding Screen Bootcamp is running at $URL"
echo "Keep this window open while you study. Close it (or press Ctrl+C) to stop."
(sleep 1; open "$URL") &
python3 -m http.server 8000
