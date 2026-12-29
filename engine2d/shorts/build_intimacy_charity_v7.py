"""v7 (G-C294 FIX + owner hand clarity): seated geometry, held hands on laps, r7 trimmed. Tue 29 Dec 19:00 'You Get Rewarded for THAT? | Intimacy in Islam' (ChatGPT G-MATURE-INTIMACY-PILOT-PRIORITY, owner-approved G-OWNER-APPROVED-TODAY-ZINA-JAN06).
Mature couple 2D: engine2d/mature.py (adult-proportion variant of the approved chibi cast, no chin strap). Fully clothed, dinner-table conversation, no suggestive visuals.
Speko Munsit Huda (wife), Jad (husband), Yousef MSA (narrator). Source: Sahih Muslim 1006 (own paraphrase). Cover frame = first 0.5 s."""
import sys, os, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *
from mature import MaturePerson

D = "/home/claude/ip/v7"; OUT = "/home/claude/ip/intimacy_charity_v7.mp4"; FPS = 30; SR = 48000; COVER = 0.5
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
SCRIPT = {"r0": "Psst... honey. Did you know... intimacy between us counts as charity?", "r1": "Charity? Since when are you so generous?",
          "r2": "It's a real hadith, my love. Sahih Muslim. The Prophet (peace be upon him) said: in the intimacy between husband and wife, there is charity.",
          "r3": "Really? Didn't the Companions ask how?", "r4": "They did! He said: if it were done in a forbidden way, it would be a sin. So when it's done lawfully... there's reward.",
          "r5": "So in Islam, it's nothing to be shy or ashamed about?", "r5b": "Not at all. It's part of a marriage built on love, kindness and respect.",
          "r6": "So... every time I hold your hand, I'm earning reward?", "r7": "Every kind thing you do for me counts.",
          "r8": "Then let's keep our marriage... full of charity.", "r9": "Deal."}
ORDER = [("r0", 0.3), ("r1", 0.3), ("r2", 0.25), ("r3", 0.3), ("r4", 0.25), ("r5", 0.35), ("r5b", 0.25), ("r6", 0.35), ("r7", 0.25), ("r8", 0.35), ("r9", 0.2)]
AUD = {n: load(f"{D}/{n}.wav") for n, _ in ORDER}
tl = {}; t = COVER
for n, g in ORDER: t += g; tl[n] = (t, t + len(AUD[n]) / SR); t = tl[n][1]
TOTAL = round(t + 2.6, 2)
def T(n): return tl[n][0]
def E(n): return tl[n][1]
def env(n):
    a = AUD[n]; w = SR // FPS; m = len(a) // w; e = np.sqrt((a[:m * w].reshape(m, w) ** 2).mean(1)); e /= e.max() + 1e-6
    return np.clip((e - 0.1) * 1.7, 0, 1)
ENV = {n: env(n) for n, _ in ORDER}
def talk(n, t):
    s, e = tl[n]
    if not (s <= t <= e): return 0.0
    i = int((t - s) * FPS); return float(ENV[n][i]) if i < len(ENV[n]) else 0.0
def talks(names, t): return max(talk(n, t) for n in names)
WIFE_L = ["r0", "r2", "r4", "r5b", "r7", "r9"]; HUS_L = ["r1", "r3", "r5", "r6", "r8"]
def words_for(n):
    s, e = tl[n]; ws = SCRIPT[n].split(); L = [len(w) + 1 for w in ws]; tot = sum(L); out = []; c = s
    for w, l in zip(ws, L): d = (e - s) * l / tot; out.append((w, c, c + d)); c += d
    return out
WT = {n: words_for(n) for n, _ in ORDER}

HUS = MaturePerson("husband", 5, shirt=h("2F5D4E"), plaid=h("2F5D4E"), hair=h("2E211A"), beard=h("2E211A"), trousers=h("3A3F4A"))
WIFE = MaturePerson("wife", 8, hijab=h("E9DCC6"), hijab2=h("D6C4A6"), vest=h("A85A4A"), dress=h("C9705C"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)

TY = 1330   # table top
def table(cr, x0=-400, x1=1500):
    rr(cr, x0, TY, x1 - x0, 50, 14); fill_ink(cr, h("A0703F")); cr.rectangle(x0 + 20, TY + 50, x1 - x0 - 40, 900); col(cr, h("8A5A35")); cr.fill()
    stroke(cr, [(x0 + 20, TY + 50), (x1 - 20, TY + 50)], lw=6)
def dishes(cr):
    for x in (360, 720):
        ell(cr, x, TY + 4, 110, 26); fill_ink(cr, h("FFFFFF"), lw=5); ell(cr, x, TY, 70, 14); col(cr, h("EFE7D8")); cr.fill()
    rr(cr, 520, TY - 90, 40, 90, 10); fill_ink(cr, h("CFE6F2"), lw=5)   # glass
    ell(cr, 540, TY - 8, 60, 12); col(cr, (0, 0, 0), 0.12); cr.fill()
def lamp_glow(cr, t, a=0.22):
    g = cairo.RadialGradient(540, 700, 0, 540, 700, 900); g.add_color_stop_rgba(0, 1, 0.8, 0.5, a); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    cr.set_source(g); cr.paint()
def phone_h(cr, x, y, lit=1.0):
    rr(cr, x - 36, y - 64, 72, 128, 12); fill_ink(cr, h("22262E"), lw=5); rr(cr, x - 28, y - 54, 56, 104, 8); col(cr, h("BFE0F5"), 0.6 + 0.4 * lit); cr.fill()
    for j in range(4): rr(cr, x - 20, y - 40 + j * 18, 40 - (j % 2) * 12, 7, 3); col(cr, h("7A8794")); cr.fill()

# v7 seated geometry: torso drawn above the hip and clipped; lap (thighs seen from the front), knees and shins drawn
# in front of the seat; spouses hold hands resting on their laps, hands joined to sleeves.
SEAT = 1745; SY = 1565; HIP = SEAT - 280; FLOOR = 1735
WCOL = h("C9705C"); HCOL = h("3A3F4A")
def couple(cr, t, wexpr, hexpr, wlook=(0.5, 0.1), hlook=(-0.5, 0.1), wphone=False, hands=True, lean=0.8, wx=455, hx=680):
    mid = (wx + hx) / 2; hy_ = HIP + 12
    # arms relative to shoulder (shoulder = x +- 82, SEAT-585+26)
    shy = SEAT - 585 + 26
    w_sh = wx + 82; h_sh = hx - 82
    warms = {"R": [((w_sh + mid) / 2 - w_sh + 10, 150), (mid - 14 - w_sh, hy_ - shy)], "L": [(-30, 150), (40, hy_ - shy)]}
    harms = {"L": [((h_sh + mid) / 2 - h_sh - 10, 150), (mid + 10 - h_sh, hy_ - 4 - shy)], "R": [(30, 150), (-40, hy_ - shy)]}
    c = h("5E6E8A"); c2 = h("53627C")
    rr(cr, 540 - 420, SY - 330, 840, 300, 40); fill_ink(cr, c)                                   # sofa back
    rr(cr, 250, SY - 280, 120, 90, 24); fill_ink(cr, h("E8C27A")); rr(cr, 720, SY - 280, 120, 90, 24); fill_ink(cr, h("D6A0B0"))
    rr(cr, 540 - 430, HIP - 30, 860, 90, 30); fill_ink(cr, c2)                                   # seat cushion top (behind lap)
    for P, x, ex, lk, nm, ar in ((WIFE, wx, wexpr, wlook, WIFE_L, warms), (HUS, hx, hexpr, hlook, HUS_L, harms)):
        cr.save(); cr.rectangle(-2000, -3000, 6000, 3000 + HIP - 15); cr.clip()
        P.draw(cr, x, SEAT, 1.0, t, ex, look=lk, talk=talks(nm, t), arms=ar, tilt=0)
        cr.restore()
    rr(cr, 540 - 440, HIP + 40, 880, FLOOR - HIP - 70, 30); fill_ink(cr, c)                     # seat front down to the floor
    for sx in (-1, 1): rr(cr, 540 + sx * 440 - 55, SY - 250, 110, FLOOR - SY + 230, 40); fill_ink(cr, c)   # armrests
    ell(cr, 540, FLOOR + 6, 470, 20); col(cr, (0, 0, 0), 0.18); cr.fill()
    # wife: skirt over lap and knees, falling to the ankles; shoes
    cr.new_path(); cr.move_to(wx - 100, HIP - 20); cr.line_to(wx + 100, HIP - 20); cr.line_to(wx + 108, HIP + 70)
    cr.line_to(wx + 92, FLOOR - 40); cr.line_to(wx - 92, FLOOR - 40); cr.line_to(wx - 108, HIP + 70); cr.close_path(); fill_ink(cr, WCOL)
    stroke(cr, [(wx - 104, HIP + 70), (wx + 104, HIP + 70)], c=h("A85A4A"), lw=6)               # knee line of the lap
    for sx in (-1, 1): ell(cr, wx + sx * 40, FLOOR - 30, 38, 18); fill_ink(cr, h("6B4430"), lw=6)
    # husband: thighs toward camera (short), knees, shins to the floor, shoes
    for sx in (-1, 1):
        rr(cr, hx + sx * 44 - 46, HIP - 20, 92, 100, 34); fill_ink(cr, HCOL)
        pill(cr, (hx + sx * 46, HIP + 70), (hx + sx * 46, FLOOR - 40), 70, HCOL)
        rr(cr, hx + sx * 46 - 42, FLOOR - 52, 84, 36, 16); fill_ink(cr, h("6B4430"), lw=6)
    # arms on top of the lap (sleeves joined to shoulders), then joined hands
    for P, x, arms, tl_ in ((WIFE, wx, warms, 0.03), (HUS, hx, harms, -0.02)):
        sw = 88; sleeve = WCOL if P is WIFE else h("2F5D4E")
        for side, sx in (("L", -1), ("R", 1)):
            if side not in arms: continue
            sh = (x + sx * (sw - 6), shy); pts = arms[side]
            el = (sh[0] + pts[0][0], sh[1] + pts[0][1]); hd = (sh[0] + pts[1][0], sh[1] + pts[1][1])
            pill(cr, sh, el, 44, sleeve); pill(cr, el, hd, 40, sleeve)
            if not ((P is WIFE and side == "R") or (P is HUS and side == "L")): ell(cr, hd[0], hd[1], 24, 26); fill_ink(cr, SKIN, lw=6)
    ell(cr, mid - 14, hy_ + 6, 26, 24); fill_ink(cr, SKIN, lw=6)                                # her hand, resting
    cr.new_path(); cr.move_to(mid - 20, hy_ - 22); cr.curve_to(mid + 30, hy_ - 30, mid + 42, hy_ + 6, mid + 34, hy_ + 22)
    cr.curve_to(mid + 10, hy_ + 34, mid - 30, hy_ + 22, mid - 34, hy_ + 4); cr.close_path(); fill_ink(cr, SKIN, lw=6)   # his hand over hers
    for k in range(3): stroke(cr, [(mid - 20 + k * 14, hy_ - 10), (mid - 26 + k * 14, hy_ + 14)], lw=3)

def room(cr, t):
    cr.rectangle(-600, -800, VW + 1200, 2000); col(cr, h("7D5E6E")); cr.fill()                        # dusky rose wall
    for i in range(14): stroke(cr, [(-300 + i * 120, -800), (-300 + i * 120, 1180)], c=h("735566"), lw=10)
    cr.rectangle(-600, 1180, VW + 1200, 2200); col(cr, h("6A4A3A")); cr.fill()
    # window with night sky + moon, closed curtains half drawn
    rr(cr, 300, 260, 480, 560, 12); fill_ink(cr, h("1F2A4A")); ell(cr, 640, 380, 44, 44); col(cr, h("F4EBC8")); cr.fill(); ell(cr, 660, 370, 40, 40); col(cr, h("1F2A4A")); cr.fill()
    for k in range(9): ell(cr, 340 + (k * 97) % 420, 300 + (k * 61) % 460, 4, 4); col(cr, (1, 1, 1), 0.8); cr.fill()
    for sx in (-1, 1): rr(cr, 540 + sx * 250 - 90, 220, 180, 700, 40); fill_ink(cr, h("B05A6A"))
    # fairy lights garland across the curtain rail
    for k in range(16):
        x = 250 + k * 38; y = 225 + 30 * math.sin(k / 15 * math.pi); a = 0.6 + 0.4 * math.sin(t * 3 + k)
        g = cairo.RadialGradient(x, y, 0, x, y, 26); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55 * a); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0); cr.set_source(g); cr.paint()
        ell(cr, x, y, 7, 9); col(cr, h("FFE6A0")); cr.fill()
    # bedside-style lamp on a side table (no bed in shot), framed photo, plant
    rr(cr, 900, 1260, 160, 260, 12); fill_ink(cr, h("5A3A2A")); stroke(cr, [(980, 1260), (980, 1150)], lw=8)
    cr.new_path(); cr.move_to(920, 1150); cr.line_to(1040, 1150); cr.line_to(1010, 1060); cr.line_to(950, 1060); cr.close_path(); fill_ink(cr, h("F3D9A0"))
    g = cairo.RadialGradient(980, 1110, 0, 980, 1110, 520); g.add_color_stop_rgba(0, 1, 0.78, 0.45, 0.35); g.add_color_stop_rgba(1, 1, 0.78, 0.45, 0); cr.set_source(g); cr.paint()
    rr(cr, 40, 560, 170, 210, 8); fill_ink(cr, h("E9DCC6")); ell(cr, 125, 665, 46, 56); col(cr, h("C98B8B")); cr.fill()
    lamp_glow(cr, t, 0.18)
    cr.rectangle(-600, -800, VW + 1200, 3000); col(cr, h("2A1420"), 0.18); cr.fill()
def s_two(t, wexpr, hexpr, z=1.2, cx=540, cy=1180, **kw):
    s, cr = surf(); cam(cr, cx, cy, z); room(cr, t); couple(cr, t, wexpr, hexpr, **kw); return topil(s)
def s_close(t, who, expr, look, emo=None, phone=False):
    x = 500 if who == "w" else 640
    s, cr = surf(); cam(cr, x, SEAT - 720, 1.75); room(cr, t)
    couple(cr, t, expr if who == "w" else "soft", expr if who == "h" else "soft", wlook=look if who == "w" else (0.5, 0), hlook=look if who == "h" else (-0.5, 0), wphone=phone)
    if emo == "!": mark(cr, x + 130, SEAT - 860, "!")
    if emo == "?": mark(cr, x + 130, SEAT - 860, "?")
    return topil(s)
def s_phone_insert(t):
    s, cr = surf(); cam(cr, 400, SEAT - 600, 4.2); room(cr, t); couple(cr, t, "shocked", "soft", wphone=False)
    return topil(s)
def s_hands(t):
    s, cr = surf(); cam(cr, 567, HIP - 260, 1.5); room(cr, t); couple(cr, t, "happy", "happy", wlook=(0.6, 0.1), hlook=(-0.6, 0.1)); return topil(s)

def lean_at(t, a, b): return clamp((t - a) / 0.6) * (1 - clamp((t - b) / 0.6))
def plate(t):
    if t < COVER: return cover()
    if t < T("r0") + 2.2: return s_close(t, "w", "happy", (0.6, 0), phone=False)
    if t < T("r1") - 0.15: return s_two(t, "happy", "soft", z=1.45, cy=1060, wphone=False, lean=lean_at(t, T("r0") + 2.2, 99), wx=455, hx=680)
    if t < T("r2") - 0.15: return s_close(t, "h", "happy", (-0.6, 0))
    if t < T("r2") + 4.5: return s_close(t, "w", "happy", (0.6, 0), phone=False)
    if t < T("r3") - 0.15: return s_two(t, "soft", "soft", z=1.3, cy=1120, wphone=False, wx=455, hx=680)
    if t < T("r4") - 0.15: return s_close(t, "h", "shocked", (-0.6, 0))
    if t < T("r5") - 0.15: return s_close(t, "w", "happy", (0.6, 0))
    if t < T("r5b") - 0.15: return s_close(t, "h", "soft", (-0.6, 0.2))
    if t < T("r6") - 0.15: return s_two(t, "happy", "smile", z=1.45, cy=1060, wx=455, hx=680)
    if t < T("r7") - 0.1: return s_hands(t)
    if t < T("r8") - 0.2: return s_close(t, "w", "happy", (0.6, 0))
    if t < T("r9") - 0.1: return s_two(t, "peace", "peace", z=1.3, cy=1120, hands=True, lean=1.0, wx=455, hx=680)
    return s_two(t, "happy", "happy", z=1.35, cy=1100, hands=True, lean=1.0, wx=455, hx=680)

# ---------- overlay ----------
GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; ANT = GF + "ofl/anton/Anton-Regular.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
YEL = (255, 213, 74); WHITE = (255, 255, 255); MINT = (127, 224, 194); GOLD = (232, 194, 106)
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
def captions(d, t):
    for n, (s, e) in tl.items():
        if not (s - 0.05 <= t <= e + 0.25): continue
        ws = WT[n]; chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 66
        while d.textlength(line, font=F(PB, fs)) > 940 and fs > 40: fs -= 2
        f = F(PB, fs); x = VW / 2 - d.textlength(line, font=f) / 2; y = 1730
        for w, a, b in cur:
            wu = w.upper(); txt(d, (x, y), wu, f, YEL if a - 0.02 <= t < b + 0.02 else WHITE, anchor="lm"); x += d.textlength(wu + " ", font=f)
        return
def hadith(d, t):
    a = clamp((t - T("r2") - 2.0) / 0.4) * (1 - clamp((t - E("r4") - 0.3) / 0.4))
    if a <= 0: return
    al = int(255 * a); d.rounded_rectangle((90, 110, VW - 90, 400), 36, fill=(20, 14, 10, int(170 * a)))
    txt(d, (VW / 2, 190), "وَفِي بُضْعِ أَحَدِكُمْ صَدَقَةٌ", F(AB, 72), GOLD + (al,), direction="rtl", language="ar")
    txt(d, (VW / 2, 290), "SAHIH \u00b7 Muslim 1006", F(PB, 40), WHITE + (al,), sw=5); txt(d, (VW / 2, 345), "meaning in our own words", F(PM, 30), MINT + (al,), sw=4)
def pill_tags(d, lines, al=255, y0=150):
    for i, (s, fg, bg) in enumerate(lines):
        f = F(PB, 56); w = d.textlength(s, font=f); y = y0 + i * 104
        d.rounded_rectangle((VW / 2 - w / 2 - 34, y - 46, VW / 2 + w / 2 + 34, y + 46), 46, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
        d.text((VW / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    a = 1 - clamp((t - (T("r1") + 0.3)) / 0.4)
    if a > 0: pill_tags(d, (("PSST... HONEY", (120, 40, 60), (255, 255, 255)), ("EVEN THAT IS CHARITY?", (255, 255, 255), (150, 50, 70))), int(255 * a))
    hadith(d, t)
    a = clamp((t - (E("r9") + 0.3)) / 0.4)
    if a > 0:
        txt(d, (VW / 2, 220), "KEEP YOUR MARRIAGE", F(PB, 78), WHITE + (int(255 * a),), sw=7); txt(d, (VW / 2, 320), "FULL OF CHARITY.", F(PB, 78), YEL + (int(255 * a),), sw=7)
        txt(d, (VW / 2, 1730), "Share with someone who needs this", F(PB, 46), WHITE + (int(255 * a),), sw=5)
    captions(d, t)
    d.text((VW - 40, 1840), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

_cover = None
def cover():
    global _cover
    if _cover is not None: return _cover
    s, cr = surf(); cam(cr, 540, 1120, 1.35); room(cr, 0.3)
    couple(cr, 0.3, "happy", "shocked", wlook=(0.6, 0), hlook=(-0.6, 0), wphone=False, lean=0.8, wx=455, hx=680); mark(cr, 860, SEAT - 860, "?!")
    im = topil(s).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 1330, VW, VH), fill=(0, 0, 0, 235))
    txt(d, (VW / 2, 1460), "EVEN THAT COUNTS", F(ANT, 128), WHITE, sw=7)
    txt(d, (VW / 2, 1630), "AS CHARITY?", F(ANT, 150), YEL, sw=7)
    txt(d, (VW / 2, 1775), "the hadith many couples never heard", F(PB, 40), (255, 150, 160), sw=4)
    _cover = im.convert("RGB"); return _cover
def frame(t): return cover() if t < COVER else overlay(plate(t), t)

# ---------- audio ----------
def tone(f, n, dec, g):
    tt = np.arange(int(n * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g).astype(np.float32)
def pop(): tt = np.arange(int(0.09 * SR)) / SR; f = np.linspace(900, 420, len(tt)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * 0.22).astype(np.float32)
def ding(): return tone(1568, 0.7, 6, 0.06) + tone(2349, 0.7, 6, 0.03)
def whoosh():
    rng = np.random.default_rng(5); n = rng.standard_normal(int(0.5 * SR)).astype(np.float32); n = np.convolve(n, np.ones(40) / 40, mode='same')
    return n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * 0.22
def room_tone(n):
    rng = np.random.default_rng(3); x = rng.standard_normal(n).astype(np.float32); x = np.convolve(x, np.ones(300) / 300, mode='same'); return x * 0.04
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0): i = int(s * SR); o[i:i + len(a)] += g * a[:max(0, len(o) - i)]
    put(room_tone(len(o)), 0)
    for n, (s, e) in tl.items(): put(AUD[n], s)
    put(pop(), T("r1") - 0.1); put(whoosh(), T("r2") + 1.8); put(ding(), T("r7") - 0.2); put(ding(), E("r9") + 0.3)
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        cols = 6; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (360 * cols, 640 * rows))
        for k, m in enumerate(ims): sh.paste(m, ((k % cols) * 360, (k // cols) * 640))
        sh.save(sys.argv[2], quality=88); print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()}, TOTAL)
    elif len(sys.argv) > 1 and sys.argv[1] == "cover":
        cover().save(sys.argv[2], quality=92)
    else:
        audio("/home/claude/ip/mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "/home/claude/ip/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r, TOTAL)
