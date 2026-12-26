#!/bin/sh
# Put the page and a data folder together with links. usage: stage.sh DATA_DIR OUT_DIR
set -e; W=$(cd "$(dirname "$0")/../web" && pwd); D=$(cd "$1" && pwd); rm -rf "$2"; mkdir -p "$2"
for x in "$D"/*; do ln -s "$x" "$2/$(basename "$x")"; done
for x in "$W"/*; do ln -sfn "$x" "$2/$(basename "$x")"; done
