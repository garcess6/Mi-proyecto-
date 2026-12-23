#!/bin/bash
# ./make.sh A|B   (B = podcast-style cold open)
set -e; V=$1; S=/tmp/claude-0/s/532014116860/scratchpad; O=$S/t2; mkdir -p $O
COLD=""; [ "$V" = B ] && COLD="--cold"
python3 build.py $S/redo4 $S/transcripts_redo4.json $S/transcripts_cut4.json $COLD > /dev/null
python3 base.py $S/redo4 $O/base$V.mov
python3 broll.py $O/base$V.mov $S/broll/dl $O/broll$V.mov
python3 audio.py $O/broll$V.mov $O/mix$V.wav
cp edit.json edit-$V.json
[ "$2" = stills ] && exit 0
node render.js $O/broll$V.mov aquacore-tier-list-v2-$V.mp4 $O/mix$V.wav | tail -1
