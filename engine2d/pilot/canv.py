"""'Papa, Don't Go!' final: Canva storybook footage (canva/base.mp4) + fam.py captions/cards + canva_mix.wav.
python3 canv.py out.mp4 | stills out.jpg t..."""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
import fam
T = fam.T
fam.MARK = [(0, T[1][0] + 2.5, "7:30 AM"), (T[3][0], T[3][0] + 3.0, "6:45 PM"), (T[6][0], T[6][0] + 3.0, "THE NEXT MORNING")]
_b = fam.bubble
POS = {"Papa, don’t go!": (380, 820), "Papa!": (330, 860)}
fam.bubble = lambda d, t, a0, b0, s, x, y: _b(d, t, a0, b0, s, *POS.get(s, (x, y)))
W, H = 1080, 1920
TOPG = np.zeros((H, W, 4), np.uint8); a = np.clip(1 - np.arange(H) / 720, 0, 1) ** 1.2 * 235; TOPG[..., 3] = a[:, None].astype(np.uint8)
TOPG = Image.fromarray(TOPG, "RGBA")
BOTG = np.zeros((H, W, 4), np.uint8); a = np.clip((np.arange(H) - 1640) / 280, 0, 1) * 150; BOTG[..., 3] = a[:, None].astype(np.uint8); BOTG = Image.fromarray(BOTG, "RGBA")
def frame(im, t):
    im = im.convert("RGBA"); im = Image.alpha_composite(im, TOPG); im = Image.alpha_composite(im, BOTG)
    return fam.overlay(im, t).convert("RGB")
def frames(path):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1)
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:])); out = []
        for t in ts:
            b = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", "canva/base.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            out.append(frame(Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1), t))
        c = 6; r = (len(out) + c - 1) // c; z = (360, 640); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(out)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", "canva_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", sys.argv[1]], stdin=subprocess.PIPE)
        for i, im in enumerate(frames("canva/base.mp4")): p.stdin.write(frame(im, i / 30).tobytes())
        p.stdin.close(); p.wait()
