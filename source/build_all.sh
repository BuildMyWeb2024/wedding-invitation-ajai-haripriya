#!/bin/sh
# Rebuilds both editions from source/. Run from the repo root:  sh source/build_all.sh
# MAIN site (/) = sky-blue edition.  Pink edition lives at /pink.  One shared admin at /admin.
set -e
python3 source/make_blue.py source/img source/music.mp3 source/index.src.html index.html
mkdir -p pink
python3 -I source/build.py source/img source/music.mp3 source/index.src.html pink/index.html
rm -rf blue
