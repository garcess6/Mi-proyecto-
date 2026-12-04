#!/bin/bash
# usage: render.sh <dir> <OutName> <END>
S=/tmp/claude-0/-home-user-Mi-proyecto-/bd192502-d037-5f3e-b8e2-7f0a1da04b82/scratchpad; V=$S/$1; E=$3
cd $V/proj; i=0; : > $V/list.txt
O=$2; for r in "0 15" "15 30" "30 45" "45 $E"; do set -- $r; i=$((i+1)); timeout 1500 npx hyperframes render --start $1 --end $2 -o $V/part$i.mp4 > $V/render$i.log 2>&1; echo "file 'part$i.mp4'" >> $V/list.txt; done
cd $V && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k $O && echo "DONE $O"
