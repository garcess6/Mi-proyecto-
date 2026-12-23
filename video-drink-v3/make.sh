#!/bin/bash
# usage: make.sh A|B   (raw clips and AI voice lines in the scratchpad)
set -e; V=$1; S=/tmp/claude-0/s/532014116860/scratchpad
python3 build.py $S/raw8 $S/raw8/all.json $S/dr3/tts $V
cp edit-$V.json edit.json
python3 base.py $S/raw8 $S/dr3/tts $S/dr3/base-$V.mov
python3 audio.py $S/dr3/base-$V.mov $S/dr3/mix-$V.wav
node render.js $S/dr3/base-$V.mov aquacore-drink-v3-$V.mp4 $S/dr3/mix-$V.wav
