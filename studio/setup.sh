#!/bin/bash
# Prepares the video tools. Run from studio/:  bash setup.sh && . v/bin/activate
set -e
cd "$(dirname "$0")"
python3 -m venv --system-site-packages v; . v/bin/activate
pip install -q kokoro-onnx soundfile cairocffi pocketsphinx scipy numpy opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices.bin ] || curl -fsSL -o voices.bin $B/voices-v1.0.bin
[ -s k.onnx ] || curl -fsSL -o k.onnx $B/kokoro-v1.0.onnx
mkdir -p ~/.fonts && curl -fsSL -o ~/.fonts/ArchivoBlack.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/archivoblack/ArchivoBlack-Regular.ttf && fc-cache -f
curl -fsSL -o ~/.fonts/CabinSketch.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/cabinsketch/CabinSketch-Bold.ttf && curl -fsSL -o ~/.fonts/CabinCondensed.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/cabincondensed/CabinCondensed-Bold.ttf && fc-cache -f  # chalk letters, hans.py
curl -fsSL -o ~/.fonts/DelaGothic.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/delagothicone/DelaGothicOne-Regular.ttf && fc-cache -f  # poster letters, scar.py
curl -fsSL -o ~/.fonts/LilitaOne.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/lilitaone/LilitaOne-Regular.ttf && fc-cache -f  # paper letters, falls.py
curl -fsSL -o ~/.fonts/Barlow-ExtraBold.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/barlow/Barlow-ExtraBold.ttf && fc-cache -f  # sign letters, strike.py
curl -fsSL -o ~/.fonts/Jersey10.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/jersey10/Jersey10-Regular.ttf && fc-cache -f  # pixel letters, wallet.py
gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm 2>/dev/null
echo READY
