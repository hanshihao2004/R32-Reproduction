#!/bin/bash
set -e
for p in processor{0..7}; do mkdir B/$p; cp -r A/$p/{constant,800} B/$p; done
cd B
bash replay.sh
