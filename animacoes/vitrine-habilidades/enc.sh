#!/bin/bash
# enc.sh sNN : junta frames/sNN/f%04d.png em out/sNN.mp4 (30 fps, 5 s) e apaga os PNGs
set -e; cd "$(dirname "$0")"
ffmpeg -y -loglevel error -framerate 30 -i frames/$1/f%04d.png -frames:v 150 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p out/$1.mp4
rm -rf frames/$1; echo "out/$1.mp4"
