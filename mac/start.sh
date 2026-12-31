#!/bin/bash
# Paints for the Bible film on an Apple-silicon Mac, for nothing. Everything stays in ~/emmaus-studio: delete that folder and nothing is left.
# Start:  curl -fsSL https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/start.sh | bash        Stop: Ctrl-C. Start again at any time; it goes on where it was.
set -e; [ "$(uname -sm)" = "Darwin arm64" ] || { echo "This needs a Mac with an Apple chip."; exit 1; }
D="$HOME/emmaus-studio"; mkdir -p "$D/bin"; cd "$D"
F=$(df -g "$D" | awk 'NR==2{print $4}'); N=40; grep -q " in [0-9]* s\. " log.txt 2>/dev/null && N=6      # the painter is already on this Mac
[ "$F" -ge $N ] || { echo "Please free some space first: $N GB are needed, $F GB are free."; exit 1; }
[ -x bin/uv ] || curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$D/bin" UV_NO_MODIFY_PATH=1 INSTALLER_NO_MODIFY_PATH=1 sh
curl -fsSL "https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/studio.py?$(date +%s)" -o studio.py
export UV_CACHE_DIR="$D/uv" UV_PYTHON_INSTALL_DIR="$D/python" HF_HOME="$D/models" HF_HUB_DISABLE_TELEMETRY=1
exec caffeinate -i bin/uv run --no-project --python 3.12 --with mflux==0.25.0 python studio.py < /dev/null
