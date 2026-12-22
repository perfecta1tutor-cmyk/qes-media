"""Background for the Nasa'i 1141 card: a quiet masjid, a prayer mat, a tiny pair of child's sandals beside it.
Nobody is shown (no depiction of the Prophet or his grandsons). python3 sujood_bg.py seconds out.mp4"""
import sys, subprocess, math, random
from multiprocessing import Pool
import cairo
from PIL import Image
from cast3 import h, lerp, seg, path, paint, stroke, ell, glow, sh
from gentle import surf, img, vg, rr, dust, cam, vignette
from durood import hall, arch, GOLD
DUR = float(sys.argv[1]); OUT = sys.argv[2]
def mat(cr):
    cr.save(); cr.translate(540, 1650); cr.scale(1, .36)
    rr(cr, -260, -620, 520, 1240, 30); paint(cr, h("2F6F6A"), lw=4); rr(cr, -220, -580, 440, 1160, 22); cr.set_source_rgb(*h("3D8C85")); cr.fill()
    arch(cr, 0, -180, 300, 380); cr.set_source_rgba(*GOLD, .85); cr.set_line_width(12); cr.stroke()
    for y in (-500, 500): cr.rectangle(-220, y - 8, 440, 16); cr.set_source_rgba(*GOLD, .6); cr.fill()
    cr.restore()
def sandals(cr, x, y, s):     # a small child's pair, left beside the mat
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q, r in ((-1, -.12), (1, .1)):
        cr.save(); cr.translate(q * 34, 0); cr.rotate(r)
        ell(cr, 0, 0, 24, 46); paint(cr, h("E9B04A"), lw=3, hi=1.15)
        stroke(cr, [(-20, -14), (0, -26), (20, -14)], h("C0392B"), 7); stroke(cr, [(-18, 14), (18, 14)], h("C0392B"), 6)
        cr.restore()
    cr.restore()
def frame(i):
    t = i / 30; k = t / DUR; s, cr = surf()
    cam(cr, 1.0 + .10 * k, 540, 1450); hall(cr, t, 1420); mat(cr); sandals(cr, 840, 1700, 1.2)
    glow(cr, 540, 1500, 520, h("FFE3A0"), .25 + .05 * math.sin(t * 1.5)); dust(cr, t, 30, .55)
    cr.identity_matrix(); cr.set_source_rgba(.06, .03, .05, .52); cr.paint()      # darkened so the card reads on top
    im = img(s); im.putalpha(255); return Image.alpha_composite(im, vignette()).convert("RGB").tobytes()
if __name__ == "__main__":
    n = int(round(DUR * 30))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(frame, range(n), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
