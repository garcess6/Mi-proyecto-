#!/bin/bash
# 30 trial variants: 5 styles x 6 hooks
set -e; T=/tmp/claude-0/s/532014116860/scratchpad/trial; V=/home/user/Mi-proyecto-/video-ranking-v2; O=$T/out; mkdir -p $O
n=0
for st in B A M G F; do
 case $st in
  B) IN=$V/aquacore-ranking-v2-B.mp4; PRE="null"; AF="anull";;
  A) IN=$V/aquacore-ranking-v2-A.mp4; PRE="null"; AF="anull";;
  M) IN=$T/Bm.mp4; PRE="null"; AF="anull";;
  G) IN=$V/aquacore-ranking-v2-B.mp4; PRE="scale=1144:2034,crop=1080:1920,eq=contrast=1.08:saturation=0.88,colorbalance=bs=0.06:bm=0.04:rs=-0.03"; AF="anull";;
  F) IN=$V/aquacore-ranking-v2-B.mp4; PRE="setpts=PTS/1.08,eq=contrast=1.05:saturation=1.12,colorbalance=rs=0.03:bs=-0.02"; AF="atempo=1.08";;
 esac
 for h in 0 1 2 3 4 5; do n=$((n+1)); f=$(printf "%s/ranking-trial-%02d.mp4" $O $n)
  [ -s $f ] && continue
  ffmpeg -loglevel error -y -i $IN -loop 1 -t 3.2 -i $T/hooks/h$h.png -filter_complex \
   "[0:v]$PRE[b];[1:v]format=rgba,fade=t=in:st=0:d=0.15:alpha=1,fade=t=out:st=2.85:d=0.3:alpha=1[h];[b][h]overlay=0:0:eof_action=pass[v];[0:a]$AF[a]" \
   -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 23 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart $f
  echo "$n $st h$h done"
 done
done
