#!/bin/bash
# usage: make.sh A|B   (B = podcast-style cold open)
set -e; cd "$(dirname "$0")"; S=/tmp/claude-0/s/532014116860/scratchpad; V=$1; O=$S/af2; mkdir -p $O
COLD=""; [ "$V" = B ] && COLD="--cold IMG_3403.mov:1.5:5.95"
python3 build_edit.py transcripts.json $S/redo3 clips.json $S/tts_af $COLD > /dev/null
cp edit.json edit-$V.json
python3 base.py $S/redo3 $S/tts_af $O/base$V.mov
python3 audio.py $O/base$V.mov $O/mix$V.wav
[ "$2" = stills ] && exit 0
node render.js $O/base$V.mov aquacore-africa-v2-$V.mp4 $O/mix$V.wav | tail -1
