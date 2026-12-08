#!/bin/bash
# folha.sh <video> <intervalo_s> <saida.jpg> : grade de quadros com timestamp (para escolher recortes)
in="$1"; iv="$2"; out="$3"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
n=$(python3 -c "import math;print(max(1,math.ceil($dur/$iv)))")
cols=8; rows=$(( (n+cols-1)/cols ))
ffmpeg -v error -y -i "$in" -vf "fps=1/$iv,scale=320:-2,drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7,tile=${cols}x${rows}" -frames:v 1 -q:v 4 "$out"
