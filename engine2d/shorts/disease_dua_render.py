"""2D render of Short 2: disease du'a (mother/son). python3 render2d.py still t out.png | render"""
import sys, os, json, math, subprocess
sys.path.insert(0, "/home/claude/e2d")
import cairo
from PIL import Image
from chars2d import *
from scenes2d import *
os.chdir("/home/claude/s2")
import overlay2 as OV

FPS = 25; TOTAL = 44.0
TL = {n: (s, e) for n, s, e, c in json.load(open("timeline.json"))}
ENV = {n: envelope(f"proc/{n}.wav") for n in TL}
son = Person("man", skin="medium", top="#5E8FC9", seed=2)
mom = Person("woman", skin="light", top="#A8746C", hijab="#F1E6D2", seed=5)

def talk_of(name, t, start_off=0.0):
    s, e = TL[name]
    if not (s + start_off <= t <= e): return 0.0
    i = int((t - s) * FPS); env = ENV[name]
    return float(env[i]) if i < len(env) else 0.0

def zoom(cr, k, cx, cy):
    cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy)

def surf_to_pil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); cr = cairo.Context(s)
    if t < 6.5:   # son in the office pantry, phone at ear, worried
        cr.save(); zoom(cr, 1 + 0.06 * inout(t / 6.5), VW / 2, 900)
        office_pantry(cr, t)
        cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(40)
        col(cr, h("FFFFFF")); cr.move_to(95, 466); cr.show_text("HEALTH ALERT")
        cr.set_font_size(30); col(cr, h("2A3340")); cr.move_to(95, 540); cr.show_text("New virus cases reported")
        cr.move_to(95, 590); cr.show_text("Doctors urge calm")
        talk = talk_of("m0", t, 1.6)
        son.draw(cr, 560, 1080, 1.75, t, "worried", talk=talk, look=(0.2, 0), arms={"R": arm_phone_ear("R")})
        phone(cr, 560 + 1.75 * 118, 1080 + 1.75 * -100, 1.5, 0.2)
        cr.restore()
    elif t < 28.7:   # mother at the sunny window: on the phone, then du'a hands
        cr.save(); zoom(cr, 1 + 0.08 * inout((t - 6.5) / 22), VW / 2, 950)
        home_window(cr, t)
        dua = t >= 13.0
        if not dua:
            mom.draw(cr, 540, 1150, 1.75, t, "smile", "calm", 0.5, talk=talk_of("m1", t), arms={"L": arm_phone_ear("L")})
            phone(cr, 540 - 1.75 * 118, 1150 + 1.75 * -100, 1.5, -0.2)
        else:
            mom.draw(cr, 540, 1150, 1.75, t, "peaceful", arms={"L": arm_raise_dua("L"), "R": arm_raise_dua("R")})
        cr.restore()
    elif t < 32.6:   # mother points gently, smiling, talking
        cr.save(); zoom(cr, 1.06, VW / 2, 950)
        home_window(cr, t)
        mom.draw(cr, 560, 1150, 1.75, t, "smile", talk=talk_of("m6", t), arms={"R": arm_point("R"), "L": arm_phone_ear("L")})
        phone(cr, 560 - 1.75 * 118, 1150 + 1.75 * -100, 1.5, -0.2)
        cr.restore()
    elif t < 36.4:   # son washes his hands at the pantry sink
        cr.save(); zoom(cr, 1.04 + 0.03 * inout((t - 32.6) / 3.8), VW / 2, 1000)
        office_pantry(cr, t, alert=False)
        son.draw(cr, 540, 1050, 1.75, t, "calm", arms={"L": arm_wash(t, "L"), "R": arm_wash(t + 0.2, "R")})
        # sink + water in front of him
        rrect(cr, 300, 1360, 480, 70, 20, h("9AA6B2")); rect(cr, 520, 1230, 40, 120, h("C0C8D0"))
        for k in range(6):
            yy = 1290 + ((t * 300 + k * 20) % 80)
            ellipse(cr, 540 + math.sin(k) * 6, yy, 5, 9, h("9FD6FF"), 0.8)
        cr.restore()
    else:   # evening: son calm by the window, phone in hand, small smile
        cr.save(); zoom(cr, 1.0 + 0.05 * inout((t - 36.4) / 7.6), VW / 2, 950)
        office_pantry(cr, t, alert=False, evening=True)
        son.draw(cr, 500, 1080, 1.75, t, "calm", "smile", min(1, (t - 36.4) / 3), arms={"R": arm_hold_front("R")})
        phone(cr, 500 + 1.75 * 20, 1080 + 1.75 * 195, 1.3, 0.1, 0.6)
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
