#!/bin/bash
# usage: ./check.sh story1 story2 ...   size, length, loudness, black/frozen/silent parts, and one picture every 3 s in work/<id>_film.jpg
cd "$(dirname "$0")"
for s in "$@"; do f=out/$s.mp4; echo "== $s"
 ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 $f
 ffmpeg -hide_banner -nostats -i $f -vf "blackdetect=d=0.3:pix_th=0.05,freezedetect=n=0.0005:d=1.5" -af "silencedetect=n=-50dB:d=1,ebur128=peak=true" -f null - 2>&1 | grep -E "black_start|freeze_start|silence_start|^ +(I:|Peak:)"
 ffmpeg -v error -y -i $f -vf "fps=1/3,scale=216:-1,tile=10x2" -frames:v 1 work/${s}_film.jpg
done
