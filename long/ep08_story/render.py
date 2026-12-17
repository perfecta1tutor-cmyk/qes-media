import sys, importlib; import s3; from kit import *
D, OUT = sys.argv[1], sys.argv[2]; M = json.load(open(D + "/map.json")); SH.sort(key=lambda x: x[0]); TOT = M[-1][1]; N = int(TOT * 25)
def src(t):
    for a, b, s, e in M:
        if t < b: return s + (t - a) * (e - s) / (b - a)
    return M[-1][3] - .05
def part(x):
    i0, i1, o = x
    if os.path.exists(o + ".ok"): return o
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "25", "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "50", o], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(src(i / 25)).tobytes())
    p.stdin.close(); assert p.wait() == 0; open(o + ".ok", "w").close(); return o
if __name__ == "__main__":
    os.makedirs(D + "/seg", exist_ok=True); st = 500
    with Pool(2) as P: segs = P.map(part, [(i, min(N, i + st), f"{D}/seg/s{i:06d}.mp4") for i in range(0, N, st)], chunksize=1)
    open(D + "/seg/l.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", D + "/seg/l.txt", "-i", D + "/ep8.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True); print("DONE", TOT)
