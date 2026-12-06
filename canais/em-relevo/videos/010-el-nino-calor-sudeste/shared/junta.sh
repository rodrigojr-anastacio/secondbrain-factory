#!/bin/bash
# Junta as 6 partes (sem recodificar) e põe o áudio (mix.wav com compressor + loudnorm uma vez). Uso: shared/junta.sh (na pasta do vídeo ou qualquer lugar)
set -e; V=$(cd "$(dirname "$0")/.." && pwd); cd $V
for i in 0 1 2 3 4 5 6; do echo "file '$V/out/p$i.mp4'"; done > work/concat.txt
ffmpeg -v error -y -f concat -safe 0 -i work/concat.txt -c copy work/junto.mp4
ffmpeg -v error -y -i work/junto.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af "acompressor=threshold=-20dB:ratio=3:attack=20:release=250,loudnorm=I=-15:TP=-1.5:LRA=7" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart out/video.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 out/video.mp4
