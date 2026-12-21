#!/bin/bash
# Run from RTD02. Require explicit geometry and duration, never start the mesh queue.
set -eu
case "${1:-}" in emptyM|smxC) ;; *) echo "Specify emptyM or smxC and physical duration in seconds";exit 2;; esac
python3 -s -c 'import sys; assert 0 < float(sys.argv[1]) <= 3000' "${2:?duration required}"
bash perf/bench.sh "$1" 10 tuned "$2" "opt$(date +%s)"
