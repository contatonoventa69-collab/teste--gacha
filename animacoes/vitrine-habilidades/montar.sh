#!/bin/bash
# montar.sh: legenda em cada segmento, concatena os 22 e junta o áudio
set -e; cd "$(dirname "$0")"; mkdir -p cap; : > cap/lista.txt
for i in $(seq -w 1 22); do
  ffmpeg -loglevel error -y -i out/s$i.mp4 -loop 1 -t 5 -framerate 30 -i legendas/l$i.png -filter_complex \
   "[0:v]format=yuv420p,setsar=1,fps=30[v];[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[l];[v][l]overlay=0:0:shortest=1,trim=end_frame=150,format=yuv420p[o]" \
   -map "[o]" -an -c:v libx264 -preset medium -crf 17 cap/s$i.mp4
  echo "file 's$i.mp4'" >> cap/lista.txt
done
ffmpeg -loglevel error -y -f concat -safe 0 -i cap/lista.txt -c copy cap/video.mp4
ffmpeg -loglevel error -y -i cap/video.mp4 -i audio/vitrine_audio.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.0:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart vitrine_22_habilidades.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 vitrine_22_habilidades.mp4
