cd "$(dirname "$0")"; rm -f out/ok sg/1.mp4
ffmpeg -v error -y -i sg/1b.mp4 -frames:v 2130 -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -an sg/p1.mp4
ffmpeg -v error -y -i sg/1b.mp4 -vf "trim=start_frame=2240,setpts=PTS-STARTPTS" -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -an sg/p3.mp4
ffmpeg -v error -y -i sg/4.mp4 -frames:v 1986 -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -an sg/p5.mp4
ffmpeg -v error -y -i sg/4.mp4 -vf "trim=start_frame=2616,setpts=PTS-STARTPTS" -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -an sg/p7.mp4
for i in p1 1p p3 2 3 p5 4p p7; do echo "file sg/$i.mp4"; done > sg.txt
X="-c:v libx264 -preset fast -b:v 1560k -maxrate 6M -bufsize 12M -passlogfile p8"
ffmpeg -v error -y -f concat -safe 0 -i sg.txt $X -pass 1 -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i sg.txt -i mix.wav -map 0:v -map 1:a $X -pass 2 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest out/ep08_one_word_v2.mp4 && echo ok > out/ok
