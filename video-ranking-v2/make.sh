#!/bin/bash
# usage: make.sh A|B   (B = podcast-style cold open)
set -e; cd "$(dirname "$0")"; S=/tmp/claude-0/s/532014116860/scratchpad; V=$1
COLD=""; [ "$V" = B ] && COLD="--cold IMG_3391.mov:8.5:12.0"
python3 build_edit.py transcripts.json $S/redo1 clips.json $S/tts_rank $COLD > /dev/null
python3 base.py $S/redo1 $S/tts_rank $S/v1r/base$V.mov
python3 audio.py $S/v1r/base$V.mov $S/v1r/mix$V.wav
node render.js $S/v1r/base$V.mov aquacore-ranking-v2-$V.mp4 $S/v1r/mix$V.wav | tail -1
cp edit.json edit-$V.json
