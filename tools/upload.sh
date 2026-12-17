#!/bin/bash
# Puts the game live: tools/upload.sh "What changed". Refuses if the version wasn't raised in both places.
set -e
cd "$(dirname "$0")/.."; git fetch -q origin main
a=$(grep -oP 'VER=\K\d+' index.html); b=$(grep -oP 'warmword-v\K\d+' sw.js); c=$(git show origin/main:sw.js | grep -oP 'warmword-v\K\d+')
echo "game $a, updater $b, live $c"
[ "$a" = "$b" ] && [ "$b" -gt "$c" ] || { echo "Raise VER in index.html and warmword-v in sw.js to the same new number."; exit 1; }
[ -n "$1" ] || { echo "Say what changed."; exit 1; }
git add -A; git commit -qm "Version $a: $1"; git push origin HEAD:main; echo "Live in a minute or two."
