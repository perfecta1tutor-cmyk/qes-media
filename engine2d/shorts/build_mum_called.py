"""P060 'Your Mum Called. You Were Too Busy.' 2D Short (Speko Yousef). 28 Dec 2026."""
import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dua_short import *
from scenes2d import *

D = "/home/claude/p060/lines"; OUT = "/home/claude/p060"
names = [f"p{i}" for i in range(10)]
tl, total = prep_audio(D, names, {"p0": 0.3, "p3": 0.6, "p4": 0.5, "p5": 0.6, "p6": 0.7, "p7": 0.7, "p8": 0.6, "p9": 0.6}, tail=3.2)
talk = talk_env(tl, D)

S = dict(band=("YOUR MUM CALLED.", "YOU WERE TOO BUSY."),
    captions={"p0": "Your mum called. You looked at the screen… and pressed decline.",
              "p1": "Meeting at nine. Deadline at five. I texted her: “Busy. Call you later.”",
              "p2": "Later became tomorrow. Tomorrow became the weekend.",
              "p3": "Then I read a hadith that stopped me.",
              "p5": "Your mother, three times. Before my boss. Before my deadline.",
              "p7": "When I was little and called for her, she never said “I’m busy.”",
              "p8": "So I called her back. Four minutes. She sounded so happy.",
              "p9": "If you can, call her today."},
    )
S["captions"]["p4"] = "“Your mother… your mother… your mother… then your father.”"
S["captions"]["p6"] = "“My Lord, have mercy on them, as they raised me when I was small.”"

import dua_short as ds
_orig_overlay = ds.overlay
HAD = dict(line="p4", intro="A man asked the Prophet ﷺ:", ar=["مَنْ أَحَقُّ النَّاسِ بِحُسْنِ صَحَابَتِي؟", "أُمُّكَ ۔ ثُمَّ أُمُّكَ ۔ ثُمَّ أُمُّكَ ۔ ثُمَّ أَبُوكَ"],
           font=AB, size=62, ref="SAHIH · Bukhari 5971 · Muslim 2548", ref2="meaning in our own words")
VER = dict(line="p6", intro=None, ar=["وَٱخۡفِضۡ لَهُمَا جَنَاحَ ٱلذُّلِّ مِنَ ٱلرَّحۡمَةِ", "وَقُل رَّبِّ ٱرۡحَمۡهُمَا كَمَا رَبَّيَانِي صَغِيرٗا"],
           font=AQ, size=58, ref="Surah Al-Isra 17:24", ref2="Meaning, in our own words")
SK = dict(stroke_width=5, stroke_fill=(0, 0, 0))
def floating(im, t, C):
    s0, e0 = tl[C["line"]]
    a = kk(t, s0 - 0.3) * (1 - kk(t, e0 + 0.4))
    if a <= 0.01: return im
    im = Image.blend(im, im.filter(ImageFilter.GaussianBlur(10)), 0.6 * a).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a); y = 420
    if C["intro"]:
        mixed(d, (VW / 2, y), C["intro"], F(PM, 40), MINT + (al,)); y += 110
    for ln in C["ar"]:
        d.text((VW / 2, y), ln, font=F(C["font"], C["size"]), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar", stroke_width=5, stroke_fill=(0, 0, 0, al)); y += 115
    d.text((VW / 2, y + 10), C["ref"], font=F(PB, 36), fill=WHITE + (al,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, al))
    d.text((VW / 2, y + 62), C["ref2"], font=F(PM, 30), fill=MINT + (al,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, al))
    return im.convert("RGB")
def endcard(im, t):
    s0 = tl["p9"][0] + 0.3; a = kk(t, s0, 0.6)
    if a <= 0.01: return im
    im = im.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
    d.text((VW / 2, 470), "Call her back.", font=F(PB, 76), fill=WHITE + (al,), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, al))
    d.text((VW / 2, 570), "Today.", font=F(PB, 76), fill=GOLD + (al,), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, al))
    d.text((VW / 2, 665), "Send this to someone who needs it.", font=F(PM, 38), fill=MINT + (al,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, al))
    return im.convert("RGB")
def my_overlay(img, t, S_, tl_):
    img = floating(floating(img, t, HAD), t, VER)
    return endcard(_orig_overlay(img, t, S_, tl_), t)
ds.overlay = my_overlay

man = Person("man", skin="medium", top="#3B5B8C", hair="#2B211C", beard=True, seed=5)
mum = Person("woman", skin="medium", top="#7A4E7E", hijab="#E9D6C2", seed=8)
boy = Person("boy", skin="medium", top="#E0703A", hair="#2B211C", seed=11, age="child")

def text_c(cr, s, x, y, size, c, bold=True):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size); ext = cr.text_extents(s); cr.move_to(x - ext.width / 2 - ext.x_bearing, y); col(cr, c); cr.show_text(s)

def big_phone(cr, x, y, t, state):
    """state: 'ring' (incoming MUM), 'dark', 'missed' (3 missed calls), 'call' (on call)."""
    sh = math.sin(t * 40) * 6 if state == "ring" else 0
    cr.save(); cr.translate(x + sh, y)
    rrect(cr, -150, -260, 300, 520, 40, h("111318"))
    scr = {"ring": h("1F2A44"), "dark": h("0B0D12"), "missed": h("1F2A44"), "call": h("1E5A44")}[state]
    rrect(cr, -134, -240, 268, 480, 30, scr)
    if state == "ring":
        ellipse(cr, 0, -110, 62, 62, h("E9D6C2")); text_c(cr, "M", 0, -88, 64, h("7A4E7E"))
        text_c(cr, "Mum", 0, 10, 52, h("FFFFFF")); text_c(cr, "incoming call…", 0, 52, 24, h("9FD6FF"), False)
        ellipse(cr, -70, 160, 40, 40, h("D9443A")); ellipse(cr, 70, 160, 40, 40, h("2EB872"))
        text_c(cr, "Decline", -70, 228, 20, h("FFFFFF"), False); text_c(cr, "Accept", 70, 228, 20, h("FFFFFF"), False)
    elif state == "missed":
        text_c(cr, "3 missed calls", 0, -150, 26, h("9FD6FF"), False)
        for i in range(3):
            rrect(cr, -114, -110 + i * 92, 228, 76, 14, h("2C3A5C")); text_c(cr, "Mum", -40, -62 + i * 92, 30, h("FF8C82"))
            text_c(cr, ("Mon", "Wed", "Sat")[i], 62, -62 + i * 92, 24, h("C9D3DA"), False)
    elif state == "call":
        text_c(cr, "Mum", 0, -40, 52, h("FFFFFF")); text_c(cr, "0:" + f"{int(t) % 60:02d}", 0, 10, 28, h("BFF0D8"), False)
    cr.restore()
    if state == "ring": glow(cr, x, y, 330, h("9FD6FF"), 0.22 + 0.08 * math.sin(t * 12))

def office(cr, t):
    wall(cr, "DDE3EA", "C3CDD8")
    wx, wy = 600, 380   # window with city
    rrect(cr, wx - 12, wy - 12, 404, 424, 10, h("5F6B78"))
    vgrad(cr, wx, wy, 380, 400, h("BFE0F5"), h("E6F3FB"))
    for i in range(5):
        bx = wx + 12 + i * 74; bh = 110 + (i * 53) % 150; rect(cr, bx, wy + 400 - bh, 60, bh, h("9FB3C8"), 0.85)
    # wall calendar
    rrect(cr, 120, 420, 260, 300, 12, h("FFFFFF")); rect(cr, 120, 420, 260, 70, h("C0453A"))

def calendar_day(cr, t):
    s2, e2 = tl["p2"]
    days = ["MON", "TUE", "WED", "THU", "SAT"]
    k = clamp((t - s2) / max(0.1, e2 - s2)); i = 0 if t < s2 else min(len(days) - 1, int(k * len(days)))
    text_c(cr, "DEC", 250, 472, 38, h("FFFFFF"))
    text_c(cr, days[i], 250, 560, 40, h("C0453A")); text_c(cr, str(28 + i if i < 4 else 2), 250, 670, 96, h("2A1F1A"))

def desk(cr, t):
    rect(cr, 0, 1450, VW, 470, h("8A5A35")); rect(cr, 0, 1440, VW, 30, h("A06C42"))
    cr.new_path(); cr.move_to(560, 1500); cr.line_to(960, 1500); cr.line_to(1010, 1560); cr.line_to(510, 1560); cr.close_path(); col(cr, h("6E7681")); cr.fill()
    rrect(cr, 580, 1250, 360, 250, 10, h("2A2F38")); rect(cr, 596, 1266, 328, 218, h("EEF2F6")); rect(cr, 596, 1266, 328, 40, h("3B82F6"))
    for j in range(4): rect(cr, 616, 1330 + j * 34, 240 - (j % 2) * 70, 12, h("9AA6B2"))

def scene(cr, t):
    s1, s3, s4, s7, s8, s9 = (tl[n][0] for n in ("p1", "p3", "p4", "p7", "p8", "p9"))
    if t < s3:      # office: ringing, declined, days pass
        office(cr, t); calendar_day(cr, t)
        e0 = tl["p0"][1]
        man.draw(cr, 330, 1150, 1.05, t, "stressed" if t < s1 else "neutral", look=(0.6, 0.5),
                 arms={"R": [(40, 160), (200, 230)], "L": [(-20, 170), (60, 250)]})
        desk(cr, t)
        if t < 2.8: big_phone(cr, 760, 1000, t, "ring")
        elif t < e0 + 0.3: big_phone(cr, 760, 1000, t, "dark")
        elif t < tl["p2"][0]: phone(cr, 300, 1520, 0.9, 0.2, 0.0)
        else: big_phone(cr, 800, 820, t, "missed")
    elif t < s7:    # evening at home, reading the hadith on his phone
        cr.save(); cr.translate(0, 0)
        home_window(cr, t * 0.3)
        man.draw(cr, 540, 1250, 1.15, t, "worried" if t < tl["p5"][0] else "sad", look=(0, 0.6),
                 arms={"R": arm_hold_front("R", 40), "L": arm_hold_front("L", 40)})
        phone(cr, 540, 1440, 1.2, 0.0, 1.0)
        cr.restore()
    elif t < s8:    # memory: little boy calls, mum turns with a smile
        kitchen_table(cr, t, dusk=False)
        rect(cr, 0, 0, VW, VH, h("FFE8B0"), 0.18)
        mum.draw(cr, 680, 1220, 1.15, t, "smile", look=(-0.6, 0.2), arms={"L": [(-60, 140), (-170, 120)]})
        boy.draw(cr, 260, 1440, 0.95, t, "smile", talk=talk("p7", t) * 0.5, look=(0.6, -0.4), arms={"R": [(60, 60), (110, -80)]})
    else:           # both on the call
        k = clamp((t - s8) / 0.8)
        cr.save(); cr.rectangle(0, 0, VW / 2, VH); cr.clip()
        home_window(cr, t * 0.3)
        man.draw(cr, 290, 1250, 1.0, t, "smile", talk=talk("p8", t) * 0.4, look=(0.3, 0), arms={"R": arm_phone_ear("R")})
        cr.restore()
        cr.save(); cr.rectangle(VW / 2, 0, VW / 2, VH); cr.clip()
        kitchen_table(cr, t, dusk=True)
        mum.draw(cr, 800, 1250, 1.0, t, "smile", "peaceful", 0.4 * k, look=(-0.3, 0), arms={"L": arm_phone_ear("L")})
        cr.restore()
        line(cr, [(VW / 2, 0), (VW / 2, VH)], h("FFFFFF"), 8)

if __name__ == "__main__":
    mix(tl, D, total, f"{OUT}/mix.wav", {"whoosh": [tl["p4"][0] - 0.4, tl["p7"][0] - 0.3]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"{OUT}/still_{tt}.png")
    else:
        print("total", total); print(render(S, tl, total, scene, f"{OUT}/mum_called_v3.mp4", f"{OUT}/mix.wav"))
    print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()})
