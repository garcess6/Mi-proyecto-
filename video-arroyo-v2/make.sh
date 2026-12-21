#!/bin/bash
# ./make.sh A|B [stills]   (B = podcast-style cold open)
set -e; cd "$(dirname "$0")"; V=$1; S=/tmp/claude-0/s/532014116860/scratchpad; O=$S/v5out; mkdir -p $O
COLD=""; [ "$V" = B ] && COLD="--cold"
python3 build.py $S/v5 $S/transcripts_v5.json $COLD > /dev/null
python3 base.py $S/v5 $O/base$V.mov
python3 broll.py $O/base$V.mov $S/broll5 $O/broll$V.mov
python3 audio.py $O/broll$V.mov $O/mix$V.wav
cp edit.json edit-$V.json
[ "$2" = stills ] && exit 0
node render.js $O/broll$V.mov aquacore-arroyo-v2-$V.mp4 $O/mix$V.wav | tail -1
