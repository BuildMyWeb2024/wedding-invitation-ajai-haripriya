#!/bin/sh
# Rebuilds both editions from source/. Run from the repo root:  sh source/build_all.sh
set -e
python3 -I source/build.py source/img source/music.mp3 source/index.src.html index.html
mkdir -p blue
python3 source/make_blue.py source/img source/music.mp3 source/index.src.html blue/index.html
