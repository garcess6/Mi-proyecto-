#!/bin/bash
set -e; T=/tmp/claude-0/s/532014116860/scratchpad/trialaf; V=/home/user/Mi-proyecto-/video-africa-v2; O=$T/out; mkdir -p $O
mk(){ n=$1; IN=$2; h=$3; PRE=$4; AF=$5; f=$O/africa-trial-$n.mp4
 ffmpeg -loglevel error -y -i $IN -loop 1 -t 3.2 -i $T/hooks/h$h.png -filter_complex \
  "[0:v]$PRE[b];[1:v]format=rgba,fade=t=in:st=0:d=0.15:alpha=1,fade=t=out:st=2.85:d=0.3:alpha=1[h];[b][h]overlay=0:0:eof_action=pass[v];[0:a]$AF[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 23 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart $f; echo "$n done"; }
mk 1 $V/aquacore-africa-v2-B.mp4 0 null anull
mk 2 $V/aquacore-africa-v2-A.mp4 1 null anull
mk 3 $T/Bm.mp4 2 null anull
mk 4 $V/aquacore-africa-v2-A.mp4 3 "scale=1144:2034,crop=1080:1920,eq=contrast=1.08:saturation=0.88,colorbalance=bs=0.06:bm=0.04:rs=-0.03" anull
mk 5 $V/aquacore-africa-v2-B.mp4 4 "setpts=PTS/1.08,eq=contrast=1.05:saturation=1.12,colorbalance=rs=0.03:bs=-0.02" "atempo=1.08"
