cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; rm -f sg/done
N=$(python3 -c "import tl;print(int(tl.DUR*30))"); A=$((N/4)); B=$((N/2)); C=$((3*N/4))
(python3 render.py 0 $A sg/1.mp4; python3 render.py $B $C sg/3.mp4) & (python3 render.py $A $B sg/2.mp4; python3 render.py $C $N sg/4.mp4) & wait
for i in 1 2 3 4; do echo "file sg/$i.mp4"; done > sg.txt; echo ok > sg/done
