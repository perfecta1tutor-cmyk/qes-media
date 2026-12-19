cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1; rm -rf show/p show/fdone; mkdir -p show/p
r(){ python3 show/rs2.py $1 $2 show/p/$3.mp4 && echo $3 >> show/p/log; }
(r 0 2400 a; r 4800 7200 c; r 9600 12000 e) & (r 2400 4800 b; r 7200 9600 d; r 12000 14485 f) & wait
for i in a b c d e f; do echo "file p/$i.mp4"; done > show/pl.txt
ffmpeg -v error -y -f concat -safe 0 -i show/pl.txt -i show/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/dwe_ep01_v12.mp4; echo $? > show/fdone
