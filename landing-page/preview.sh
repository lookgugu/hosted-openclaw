#!/bin/bash
# Quick preview of landing page

PORT=8000
DIR=$(dirname "$0")

echo "🚀 Starting local preview server..."
echo ""
echo "   Landing page: http://localhost:$PORT"
echo ""
echo "Press Ctrl+C to stop"
echo ""

cd "$DIR" && python3 -m http.server $PORT
