"""'Papa, Don't Go!' v14: less repetition (new 'next morning' storybook still), plain dark hadith card, his real 'Papa, don't go!' in the first second.
TJSON=canva_T2.json python3 canv2.py base | stills out.jpg t... | render out.mp4"""
import os, sys, subprocess, json
os.environ.setdefault("TJSON", "canva_T2.json")
import numpy as np
from PIL import Image
import fam, canv
T, D = fam.T, fam.D
def segs():
    S = []
    def add(kind, a, b, d, dk=0): S.append((kind, a, b, d, dk))
    e = lambda i: T[i][0] - .15          # each shot ends just before the next line starts
    add("s1", 0.0, 10.0, e(2))                                   # morning: grab, cry, kneel, hug begins (his voice at 0.2 s)
    add("s1", 10.0, 12.0, 3.0); add("s1", 12.0, 15.0, e(3) - e(2) - 3.0)   # hug ends, Papa leaves; he stays at the door
    add("s2", 1.0, 5.6, e(4) - e(3))                             # evening: door opens, he runs with the car
    add("s2", 5.6, 10.3, e(5) - e(4))                            # Papa kneels, takes the car
    add("dark", 0, 0, e(6) - e(5))                               # hadith: plain dark card, no figures
    add("still_in", 0, 0, e(7) - e(6))                           # NEW: next morning, Papa kneels to his height (push in)
    add("still_dark", 0, 0, e(9) - e(7))                         # du'a card over the darkened new still
    add("still_out", 0, 0, e(10) - e(9))                         # then go: he's in the best hands (pull back)
    add("s2", 10.3, 13.0, e(11) - e(10))                         # first five minutes: the toy car
    add("s2", 13.0, 15.0, D - e(11))                             # the hug
    return S
def build():
    S = segs(); ins = ["-i", "canva/canva_s1.mp4", "-i", "canva/canva_s2.mp4", "-loop", "1", "-framerate", "30", "-t", "40", "-i", "canva/still_kneel.jpg", "-i", "canva/sujood.mp4"]; fc = []
    for i, (k, a, b, d, _) in enumerate(S):
        n = int(round(d * 30))
        if k in ("s1", "s2"):
            idx = 0 if k == "s1" else 1; f = d / (b - a)
            fc.append(f"[{idx}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{f:.4f},fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=end_frame={n},setsar=1[v{i}]")
        elif k == "dark":
            fc.append(f"[3:v]fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1[v{i}]")     # hand-drawn quiet masjid, nobody shown
        else:
            z = {"still_in": "1+0.10*on/%d" % n, "still_dark": "1.06", "still_out": "1.12-0.10*on/%d" % n}[k]
            ch = f"[2:v]trim=end_frame={n},scale=1152:2048,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
            if k == "still_dark": ch += ",boxblur=8:2,eq=brightness=-0.32:saturation=0.6"
            fc.append(ch + f",setsar=1[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1:a=0[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[out]", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", "canva/base2.mp4"], check=True)
from PIL import ImageDraw
def frame(im, t):
    out = canv.frame(im, t)
    if 0.15 < t < 1.55:      # his own words, first second
        d = ImageDraw.Draw(out, "RGBA"); fam.bubble(d, t, .15, 1.55, "Papa, don’t go!", 380, 820)
    return out
if __name__ == "__main__":
    if sys.argv[1] == "base": build(); print([round(x[3], 2) for x in segs()], round(sum(x[3] for x in segs()), 2), D)
    elif sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:])); out = []
        for t in ts:
            b = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", "canva/base2.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            out.append(frame(Image.frombuffer("RGB", (1080, 1920), b, "raw", "RGB", 0, 1), t))
        c = 6; r = (len(out) + c - 1) // c; z = (360, 640); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(out)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "canva_mix2.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
        for i, im in enumerate(canv.frames("canva/base2.mp4")): p.stdin.write(frame(im, i / 30).tobytes())
        p.stdin.close(); p.wait()
