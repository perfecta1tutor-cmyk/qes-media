#!/bin/bash
# Ep5 v2 QA scan. Usage: bash qa_scan_v2.sh ep5_master_v2.mp4 outdir
# Produces: sha256, loudness, silence/black/freeze, OCR of every 0.5 s (legacy Ep4 text check),
# a contact sheet of every scene cut (crossfade-remnant check), 4:45-5:15 1 fps sheet,
# and <7 MB 360p review segments covering the full runtime (Drive-connector sized).
set -e
IN="$1"; O="${2:-qa_v2}"; mkdir -p "$O/fr"
sha256sum "$IN" | tee "$O/sha256.txt"
ffmpeg -hide_banner -nostats -i "$IN" -af ebur128=peak=true,silencedetect=n=-45dB:d=2 \
  -vf blackdetect=d=0.5:pix_th=0.1,freezedetect=n=0.003:d=4 -f null - 2>&1 \
  | grep -E "silence_start|black_start|freeze_start|  I:|Peak:" | tee "$O/av.txt"
# OCR (caption band cropped off)
ffmpeg -hide_banner -loglevel error -y -i "$IN" -vf "fps=2,crop=iw:ih*0.8:0:0" "$O/fr/f%04d.png"
ls "$O"/fr/*.png | xargs -P 8 -I{} sh -c 'tesseract {} - --psm 11 -l eng 2>/dev/null | tr "\n" " " > {}.txt'
grep -liE "SCHOLAR|TABLE|VIEWS|Kathir|CAME DOWN|Tafsir|GALILEE|JUDEA|JERUSALEM" "$O"/fr/*.txt | sed 's/.*f0*\([0-9]*\).png.txt/\1/' \
  | awk '{printf "LEGACY TEXT at %.1f s\n", ($1-1)/2}' | tee "$O/legacy_text.txt"
[ -s "$O/legacy_text.txt" ] || echo "legacy text: none" | tee "$O/legacy_text.txt"
# every cut, 3 frames after it would show a crossfade ghost
ffmpeg -hide_banner -loglevel error -y -i "$IN" -vf "select='gt(scene,0.25)',scale=320:-1,drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=8x8" -vsync vfr -frames:v 1 "$O/cuts.jpg"
ffmpeg -hide_banner -loglevel error -y -ss 285 -t 30 -i "$IN" -vf "fps=1,scale=320:-1,drawtext=text='%{pts\:hms\:285}':x=3:y=3:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=6x5" -frames:v 1 "$O/sheet_445_515.jpg"
ffmpeg -hide_banner -loglevel error -y -i "$IN" -vf "fps=1/4,scale=240:-1,tile=10x12" -frames:v 1 "$O/contact_full.jpg"
# review segments: 360p, ~2 min each, small enough for the Drive connector
ffmpeg -hide_banner -loglevel error -y -i "$IN" -vf scale=-2:360 -c:v libx264 -preset veryfast -crf 30 -c:a aac -b:a 64k \
  -f segment -segment_time 120 -reset_timestamps 1 "$O/review_360p_part%d.mp4"
ls -la "$O"/review_360p_part*.mp4
