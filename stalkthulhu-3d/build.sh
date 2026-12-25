#!/bin/bash
# Renders 960 frames (16 s at 60 fps), makes the sound, and joins them.
set -e
cd "$(dirname "$0")"
[ -d node_modules/three ] || npm install
for k in 0 1 2 3; do node shoot.cjs frames $((k*240)) $((k*240+240)) fr & done; wait
[ "$(ls fr/*.jpg | wc -l)" -eq 960 ] || { echo "Some frames are missing. Run this again."; exit 1; }
python3 snd.py
ffmpeg -v error -y -framerate 60 -i fr/%04d.jpg -i snd.wav -filter_complex "[0:v]format=gbrp,split[a][b];[b]scale=360:640,curves=all='0/0 0.6/0 1/0.9',gblur=sigma=9,scale=720:1280[g];[a][g]blend=all_mode=screen:all_opacity=0.55,scale=1080:1920:flags=lanczos,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -t 16 -movflags +faststart stalkthulhu-3d.mp4
