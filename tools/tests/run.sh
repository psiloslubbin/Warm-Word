#!/bin/bash
# Plays the game in a real browser. Needs: pip install playwright pillow, and Chrome (or set CHROME=/path).
# Run everything, or name some: tools/tests/run.sh scoring hints
cd "$(dirname "$0")"; mkdir -p out; fail=0; list="$*"; [ -z "$list" ] && list=$(ls *.py | sed 's/\.py//')
for t in $list; do
  (cd out && timeout 300 python3 ../$t.py > $t.log 2>&1)
  if grep -qE "^ERR|Traceback|OVER |mismatches [1-9]|total ok False|fits False" out/$t.log || [ ! -s out/$t.log ]; then echo "FAIL $t (see tools/tests/out/$t.log)"; fail=1; else echo "ok   $t"; fi
done
exit $fail
