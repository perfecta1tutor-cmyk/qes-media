cd "$(dirname "$0")"; rm -f out/ok; python3 patch5.py || exit 1
X="-c:v libx264 -preset fast -b:v 1560k -maxrate 6M -bufsize 12M -passlogfile p8"
ffmpeg -v error -y -i sg/m5.mp4 $X -pass 1 -an -f null /dev/null
ffmpeg -v error -y -i sg/m5.mp4 -i mix.wav -map 0:v -map 1:a $X -pass 2 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest out/ep08_one_word_v5.mp4 && echo ok > out/ok
