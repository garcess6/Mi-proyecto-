#!/bin/bash
# ./make.sh A|B   (B = podcast-style cold open)
set -e; V=$1; S=/tmp/claude-0/s/532014116860/scratchpad; O=$S/ae; mkdir -p $O
COLD=""; [ "$V" = B ] && COLD="--cold"
python3 build.py $S/raw6 $S/transcripts6c.json $COLD > /dev/null
python3 base.py $S/raw6 $O/base$V.mov > /dev/null
python3 audio.py $O/base$V.mov $O/mix$V.wav
cp edit.json edit-$V.json
node render.js $O/base$V.mov aquacore-agua-embotellada-$V.mp4 $O/mix$V.wav | tail -1
