#!/bin/bash
# Descarga el material de stock (licencia Pexels: uso gratuito, también comercial) a broll/.
# Créditos — Thirty Story (tz_*), cottonbro studio (champagne), Melike B (xmas_table),
# Pavel Danilyuk (xmas_toast), Jenum (river_woman), Sharon Nakabirwa (uganda),
# Zikria Wakeel (man_drinks_river), Şeyhmus Kino (child_pump), Cemrecan Yurtman (pour_water), Qarim Zam (african_road),
# Nicola Narracci (microbes), Timur Weber (ice_glass), PresetsPix (boiling_fire), Vanessa Garcia (teapot_flame), Diana (espresso)
set -e
cd "$(dirname "$0")/.." && mkdir -p broll && cd broll
while read -r name url; do [ -f "$name.mp4" ] || curl -sSL -o "$name.mp4" "$url"; done <<'LIST'
tz_dirty_drinking https://videos.pexels.com/video-files/27257234/12104102_1920_1080_24fps.mp4
tz_dirty_source https://videos.pexels.com/video-files/26986993/12042519_1920_1080_24fps.mp4
tz_women_jerrycans https://videos.pexels.com/video-files/26798382/12009144_1920_1080_24fps.mp4
tz_woman_well https://videos.pexels.com/video-files/27247532/12102165_1920_1080_24fps.mp4
tz_child_clean https://videos.pexels.com/video-files/27247531/12102161_1920_1080_24fps.mp4
champagne https://videos.pexels.com/video-files/6289659/6289659-hd_1080_2048_25fps.mp4
xmas_table https://videos.pexels.com/video-files/29878084/12827817_1080_1920_25fps.mp4
xmas_toast https://videos.pexels.com/video-files/5871139/5871139-hd_1080_1920_30fps.mp4
river_woman https://videos.pexels.com/video-files/39526744/16840276_1080_1920_30fps.mp4
uganda https://videos.pexels.com/video-files/28115192/12302771_1080_1920_30fps.mp4
man_drinks_river https://videos.pexels.com/video-files/38513142/16355919_1080_1920_60fps.mp4
child_pump https://videos.pexels.com/video-files/34364025/14558269_1080_1920_25fps.mp4
pour_water https://videos.pexels.com/video-files/36601366/15518184_1080_1920_25fps.mp4
african_road https://videos.pexels.com/video-files/29774474/12794360_1080_1920_30fps.mp4
microbes https://videos.pexels.com/video-files/34912747/14789318_1080_1920_30fps.mp4
ice_glass https://videos.pexels.com/video-files/8676982/8676982-hd_1080_1920_30fps.mp4
boiling_fire https://videos.pexels.com/video-files/37118373/15724407_1080_1920_60fps.mp4
teapot_flame https://videos.pexels.com/video-files/6319530/6319530-hd_1080_1920_25fps.mp4
espresso https://videos.pexels.com/video-files/28911071/12513085_1080_1920_30fps.mp4
LIST
echo "broll listo"
