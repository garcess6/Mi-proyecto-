#!/bin/bash
# Montaje "Same night. Two pours." — pantalla partida + cierre a pantalla completa.
# Uso: bash reel/montaje-dos-copas.sh en|fr
set -e
L=${1:-en}
cd "$(dirname "$0")/.."
B=broll; W=$(mktemp -d)

# 1) Overlay transparente (texto) renderizado con Playwright
node -e '
const {chromium}=require("playwright");const path=require("path");
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto("file://"+path.resolve("reel/overlay-dos-copas.html")+"?lang='$L'");
const n=15*30;for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);
await p.screenshot({path:"'$W'/o"+String(i).padStart(4,"0")+".png",omitBackground:true});}
await b.close();})();'

# 2) Pistas de video: mitades 1080x960 (arriba Navidad, abajo Tanzania) + cierre 1080x1920
HALF_P="crop=1080:960:0:(ih-960)/2,setsar=1,fps=30"          # fuentes verticales
HALF_L="crop=ih*1.125:ih,scale=1080:960,setsar=1,fps=30"     # fuentes horizontales
FULL_L="crop=ih*9/16:ih,scale=1080:1920,setsar=1,fps=30"
ffmpeg -v error -y \
  -ss 1.0 -t 3.9 -i $B/champagne.mp4 \
  -ss 0.5 -t 3.3 -i $B/xmas_table.mp4 \
  -ss 2.0 -t 3.0 -i $B/xmas_toast.mp4 \
  -ss 2.0 -t 3.9 -i $B/tz_dirty_drinking.mp4 \
  -ss 2.0 -t 6.3 -i $B/tz_dirty_source.mp4 \
  -ss 2.0 -t 4.8 -i $B/tz_women_jerrycans.mp4 \
  -framerate 30 -i $W/o%04d.png \
  -f lavfi -t 15 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "
   [0]scale=1080:-2,$HALF_P[a0];[1]scale=1080:-2,$HALF_P[a1];[2]scale=1080:-2,$HALF_P[a2];
   [a0][a1][a2]concat=n=3:v=1[top];
   [3]$HALF_L,eq=saturation=0.85[b0];[4]$HALF_L,eq=saturation=0.85[b1];
   [b0][b1]concat=n=2:v=1[bot];
   [top][bot]vstack,trim=0:10.2,setpts=PTS-STARTPTS[split];
   [5]$FULL_L,eq=saturation=0.8[full];
   [split][full]concat=n=2:v=1,trim=0:15,setpts=PTS-STARTPTS[base];
   [base][6]overlay=format=auto,scale=1080:1920,format=yuv420p[v]" \
  -map "[v]" -map 7:a -shortest -c:v libx264 -crf 19 -preset medium -c:a aac -movflags +faststart \
  videos/2026-12-dos-copas-$L.mp4
rm -rf $W
echo "OK -> videos/2026-12-dos-copas-$L.mp4"
