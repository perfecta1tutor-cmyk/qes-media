F=out/dwe_ep01_v12.mp4
[ -f out/dwe_ep01_v12b.mp4 ] && ffmpeg -v error -y -i out/dwe_ep01_v12b.mp4 -i show/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest $F
for p in "1 0 161" "2 160 162" "3 321 162"; do set -- $p; ffmpeg -nostdin -v error -y -ss $2 -t $3 -i $F -vf scale=854:-2,fps=15 -c:v libx264 -preset veryfast -b:v 250k -maxrate 420k -bufsize 900k -c:a aac -b:a 64k -movflags +faststart out/DWE_Ep1_v12_part$1.mp4; done
ffmpeg -nostdin -v error -y -i $F -vf scale=1280:-2 -c:v libx264 -preset veryfast -crf 25 -c:a copy -movflags +faststart out/DWE_Ep1_The_Man_in_Chains_v12.mp4; echo ok > show/outdone
