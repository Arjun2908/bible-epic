#!/bin/bash
# Puts the finished parts of the Bible film together on an Apple-silicon Mac, beside the painter, for nothing. Everything stays in ~/emmaus-studio.
# Start (in a second Terminal tab):  curl -fsSL https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/films.sh | bash        Stop: Ctrl-C.
set -e; [ "$(uname -sm)" = "Darwin arm64" ] || { echo "This needs a Mac with an Apple chip."; exit 1; }
D="$HOME/emmaus-studio"; mkdir -p "$D/bin"; cd "$D"
F=$(df -g "$D" | awk 'NR==2{print $4}'); [ "$F" -ge 8 ] || { echo "Please free some space first: 8 GB are needed, $F GB are free."; exit 1; }
[ -x bin/uv ] || curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$D/bin" UV_NO_MODIFY_PATH=1 INSTALLER_NO_MODIFY_PATH=1 sh
curl -fsSL "https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/film.py?$(date +%s)" -o film.py
export UV_CACHE_DIR="$D/uv" UV_PYTHON_INSTALL_DIR="$D/python" HF_HOME="$D/models" HF_HUB_DISABLE_TELEMETRY=1
exec caffeinate -i bin/uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with Pillow --with opencv-python-headless --with onnxruntime --with kokoro-onnx --with faster-whisper --with imageio-ffmpeg python film.py < /dev/null
