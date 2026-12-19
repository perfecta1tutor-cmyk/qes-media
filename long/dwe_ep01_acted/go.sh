cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1; rm -f show/done
python3 show/rs.py 2079 2930 show/a.mp4 & python3 show/rs.py 2930 3765 show/b.mp4 & wait
printf "file a.mp4\nfile b.mp4\n" > show/l.txt
ffmpeg -v error -y -f concat -safe 0 -i show/l.txt -ss 69.3 -t 56.2 -i mix.wav -map 0:v -map 1:a -af "afade=t=in:d=0.3,afade=t=out:st=55.6:d=0.6" -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest out/DWE_Ep1_acted_sample_v2.mp4; echo $? > show/done
