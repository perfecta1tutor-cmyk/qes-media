"""2D render of Short 1: 'You ask Allah for directions 17 times a day' (1:6)."""
import sys, os, json, math, subprocess
sys.path.insert(0, "/home/claude/e2d")
import cairo
from PIL import Image
from chars2d import *
from scenes2d import *
os.chdir("/home/claude/s1")
import overlay as OV

FPS = 25; TOTAL = 40.0
TL = {n: (s, e) for n, s, e, c in json.load(open("timeline.json"))}
ENV = {n: envelope(f"proc/{n}.wav") for n in TL}
man = Person("man", skin="tan", top="#7FAEE0", cap=True, seed=4)

def zoom(cr, k, cx, cy): cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy)
def surf_to_pil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); cr = cairo.Context(s)
    # expression arc: worried (job offer) -> noticing -> calm -> peaceful (really asking) -> smile
    if t < 5.2: ex, ex2, k = "worried", None, 0
    elif t < 12.5: ex, ex2, k = "worried", "surprised", min(1, (t - 5.2) / 1.5) * 0.6
    elif t < 18.9: ex, ex2, k = "calm", None, 0
    elif t < 27.3: ex, ex2, k = "calm", "peaceful", min(1, (t - 18.9) / 2)
    elif t < 31.3: ex, ex2, k = "peaceful", None, 0
    else: ex, ex2, k = "peaceful", "smile", min(1, (t - 31.3) / 1.5)
    if t < 12.5: zk, cy = 1.0 + 0.12 * inout(t / 12.5), 860
    elif t < 18.9: zk, cy = 1.12 - 0.08 * inout((t - 12.5) / 6.4), 900
    elif t < 31.3: zk, cy = 1.04 + 0.14 * inout((t - 18.9) / 12.4), 800
    else: zk, cy = 1.18 - 0.14 * inout((t - 31.3) / 8.7), 900
    cr.save(); zoom(cr, zk, VW / 2, cy)
    prayer_room(cr, t)
    # his phone on the mat, lit with the job offer until he 'really asks'
    lit = 1.0 if t < 27.3 else max(0.0, 1 - (t - 27.3) / 2)
    cr.save(); cr.translate(820, 1640); cr.rotate(0.5); rrect(cr, -40, -70, 80, 140, 14, h("111318")); rrect(cr, -32, -60, 64, 120, 10, h("9FD6FF"), 0.3 + 0.6 * lit); cr.restore()
    if lit > 0: glow(cr, 820, 1640, 120, h("9FD6FF"), 0.25 * lit)
    man.draw(cr, 540, 1330, 1.6, t, ex, ex2, k, look=(0, 0.3) if t < 5.2 else (0, 0),
             arms={"L": arm_fold("L"), "R": arm_fold("R")})
    cr.restore()
    return surf_to_pil(s)

if __name__ == "__main__":
    if sys.argv[1] == "still":
        t = float(sys.argv[2]); OV.frame(int(t * FPS), frame(t)).save(sys.argv[3]); sys.exit()
    N = int(TOTAL * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "v2d.mp4"], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(OV.frame(i, frame(i / FPS)).tobytes())
    p.stdin.close(); print("rc", p.wait())
