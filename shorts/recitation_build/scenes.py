# Vertical 1080x1920 night scenes, drawn locally (no people, no copied art).
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1920
rng = np.random.default_rng(7)

def grad(top, bot, h=H, w=W):
    t = np.linspace(0, 1, h)[:, None, None]
    return (np.array(top, np.float32)[None, None] * (1 - t) + np.array(bot, np.float32)[None, None] * t) * np.ones((1, w, 1), np.float32)

def glow(cx, cy, rad, color, power=2.0):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / rad
    return ((1 / (1 + d ** power))[:, :, None] * np.array(color, np.float32)[None, None]).astype(np.float32)

def mask_from(draw_fn, blur=0):
    im = Image.new('L', (W, H), 0); draw_fn(ImageDraw.Draw(im))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(im).astype(np.float32) / 255

def put(f, m, col):
    return f * (1 - m[:, :, None]) + m[:, :, None] * np.array(col, np.float32)

def moon(f, cx, cy, r, color=(232, 228, 205), crescent=False):
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.clip(r + 1.5 - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2), 0, 1)
    if crescent:
        b = np.clip(r * 0.92 + 1.5 - np.sqrt((xx - cx - r * 0.45) ** 2 + (yy - cy + r * 0.15) ** 2), 0, 1)
        a = np.clip(a - b, 0, 1)
    f = f + glow(cx, cy, r * 2.6, (26, 26, 30), 1.7)
    return put(f, a, color), a

class Stars:
    def __init__(self, n, ymax, seed, xmin=0, xmax=W):
        r = np.random.default_rng(seed)
        self.x = r.integers(max(2, xmin), min(W - 2, xmax), n); self.y = (r.random(n) ** 1.5 * ymax).astype(int) + 2
        self.b = r.random(n) ** 3 * 190 + 30; self.k = r.uniform(0.3, 1.2, n); self.ph = r.random(n) * 6.28
    def draw(self, f, t, mask=None):
        v = self.b * (0.65 + 0.35 * np.sin(2 * np.pi * self.k * t + self.ph))
        if mask is not None: v = v * mask[self.y, self.x]
        for dx, dy, w in ((0, 0, 1), (1, 0, .35), (-1, 0, .35), (0, 1, .35), (0, -1, .35)):
            np.add.at(f, (self.y + dy, self.x + dx), (v * w)[:, None] * np.array([0.9, 0.93, 1.0], np.float32))

def hills(seed, base, amp):
    r = np.random.default_rng(seed); x = np.arange(W)
    y = base + sum(amp / (i + 1) * np.sin(x / W * 2 * np.pi * (i + 1) * r.uniform(.6, 1.4) + r.uniform(0, 6)) for i in range(5))
    return (np.arange(H)[:, None] > y[None, :]).astype(np.float32)

def clouds(seed, y0, y1):
    rc = np.random.default_rng(seed); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(12):
        x = rc.integers(0, W); y = rc.integers(y0, y1); w = rc.integers(140, 320); h = rc.integers(25, 55)
        for ox in (-W, 0, W): d.ellipse([x + ox - w, y - h, x + ox + w, y + h], fill=int(rc.integers(80, 180)))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(40))).astype(np.float32) / 255

# ---------------- scenes: each returns fr(t_seconds) -> float32 HxWx3 ----------------
def sky():
    base = grad((4, 7, 18), (16, 24, 48))
    base, a = moon(base, 905, 430, 64)
    hl = hills(3, 1560, 70); hl2 = hills(5, 1680, 50)
    st = Stars(900, 1560, 11); ct = clouds(23, 250, 700)
    def fr(t):
        f = base.copy(); st.draw(f, t, (1 - hl) * (1 - a))
        c = np.roll(ct, int(t * 9), 1)
        f = f * (1 - 0.55 * c[:, :, None]) + c[:, :, None] * np.array([24, 27, 36], np.float32)
        f = put(f, hl, (8, 10, 18)); f = put(f, hl2, (3, 4, 9))
        return f
    return fr

def rain():
    r = np.random.default_rng(5)
    base = grad((8, 12, 24), (12, 16, 28))
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for _ in range(45):
        x, y = r.integers(0, W), r.integers(500, 1700); rad = int(r.integers(20, 65))
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=[(80, 62, 30), (30, 48, 80), (55, 42, 66), (28, 62, 66)][r.integers(0, 4)])
    base = base + np.asarray(im.filter(ImageFilter.GaussianBlur(26))).astype(np.float32) * 0.6
    beads = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(beads)
    for _ in range(1300):
        x, y = r.integers(0, W), r.integers(0, H); rr = int(r.choice([1, 1, 2, 2, 3]))
        bd.ellipse([x - rr, y - rr, x + rr, y + rr], fill=int(r.integers(30, 90)))
    beads = np.asarray(beads).astype(np.float32) / 255
    base = base * (1 - 0.3 * beads[:, :, None]) + beads[:, :, None] * np.array([70, 80, 95], np.float32)
    frame = mask_from(lambda d: (d.rectangle([0, 0, W, 34], fill=255), d.rectangle([0, H - 34, W, H], fill=255),
                                 d.rectangle([0, 0, 34, H], fill=255), d.rectangle([W - 34, 0, W, H], fill=255),
                                 d.rectangle([0, 930, W, 966], fill=255)), 2)
    N = 40; dx = r.integers(40, W - 40, N); sp = r.uniform(120, 420, N); ph = r.random(N) * (H + 120)
    spr = {}
    for s in (3, 4, 5):
        a = Image.new('L', (4 * s, 70), 0); dd = ImageDraw.Draw(a)
        dd.rectangle([2 * s - 1, 0, 2 * s, 58], fill=40); dd.ellipse([s, 56 - s, 3 * s, 56 + s], fill=150)
        spr[s] = np.asarray(a.filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255
    sz = r.choice([3, 4, 5], N)
    def fr(t):
        f = base.copy()
        for i in range(N):
            y = int((ph[i] + t * sp[i]) % (H + 120)) - 70; s = spr[sz[i]]; h, w = s.shape; x0 = dx[i] - w // 2
            y0, y1 = max(0, y), min(H, y + h)
            if y1 <= y0: continue
            ss = s[y0 - y:y1 - y]
            f[y0:y1, x0:x0 + w] = f[y0:y1, x0:x0 + w] * (1 - 0.4 * ss[:, :, None]) + ss[:, :, None] * np.array([95, 105, 120], np.float32)
        return put(f, frame, (5, 6, 9))
    return fr

def lantern():
    base = grad((5, 6, 12), (12, 10, 12))
    win = mask_from(lambda d: d.rectangle([120, 260, 960, 1560], fill=255))
    skyl = grad((6, 9, 24), (14, 20, 40)); st = Stars(380, 1560, 31, 120, 960)
    bars = mask_from(lambda d: (d.rectangle([525, 260, 555, 1560], fill=255), d.rectangle([120, 895, 960, 925], fill=255)))
    sill = mask_from(lambda d: d.rectangle([40, 1560, 1040, 1620], fill=255))
    lx, ly = 760, 1460
    body = mask_from(lambda d: (d.rectangle([lx - 70, ly - 150, lx + 70, ly + 70], fill=255),
                                d.polygon([(lx - 92, ly - 150), (lx + 92, ly - 150), (lx, ly - 232)], fill=255),
                                d.ellipse([lx - 18, ly - 266, lx + 18, ly - 228], outline=255, width=7),
                                d.rectangle([lx - 96, ly + 70, lx + 96, ly + 94], fill=255)))
    glass = mask_from(lambda d: (d.rectangle([lx - 56, ly - 136, lx + 56, ly + 58], fill=255)))
    flame = mask_from(lambda d: d.ellipse([lx - 14, ly - 62, lx + 14, ly + 10], fill=255), 6)
    G = glow(lx, ly - 25, 230, (120, 70, 28), 1.8)
    def fr(t):
        fl = 0.86 + 0.06 * np.sin(2 * np.pi * 1.7 * t) + 0.04 * np.sin(2 * np.pi * 3.1 * t + 1) + 0.03 * np.sin(2 * np.pi * 6.3 * t + 2)
        s = skyl.copy(); st.draw(s, t)
        f = base * (1 - win[:, :, None]) + s * win[:, :, None]
        f = put(f, bars, (10, 9, 10))
        f = f + G * fl
        f = f * (1 - sill[:, :, None]) + sill[:, :, None] * (np.array([24, 17, 12], np.float32) + G * fl * 0.6)
        f = put(f, body, (14, 11, 9))
        f = f * (1 - glass[:, :, None]) + glass[:, :, None] * np.array([125, 72, 28], np.float32) * fl
        return f + flame[:, :, None] * np.array([255, 190, 110], np.float32) * fl
    return fr

def mosque():
    base = grad((5, 8, 22), (22, 30, 58)); base += glow(540, 1500, 520, (30, 26, 20), 1.6)
    base, a = moon(base, 900, 450, 56, crescent=True)
    st = Stars(800, 1400, 41)
    def sil(d):
        g = 1500
        d.rectangle([0, g, W, H], fill=255)
        d.rectangle([300, 1260, 780, g], fill=255)                 # prayer hall
        d.ellipse([370, 1050, 710, 1390], fill=255)                # main dome
        d.rectangle([536, 990, 544, 1060], fill=255)               # finial
        d.ellipse([200, 1230, 330, 1360], fill=255); d.ellipse([750, 1230, 880, 1360], fill=255)
        d.rectangle([200, 1295, 330, g], fill=255); d.rectangle([750, 1295, 880, g], fill=255)
        for mx in (120, 960):                                      # minarets
            d.rectangle([mx - 26, 880, mx + 26, g], fill=255); d.rectangle([mx - 40, 1000, mx + 40, 1024], fill=255)
            d.polygon([(mx - 26, 880), (mx + 26, 880), (mx, 790)], fill=255)
    m = mask_from(sil)
    wins = mask_from(lambda d: [d.rounded_rectangle([x, 1380, x + 34, 1460], radius=16, fill=255) for x in range(360, 740, 70)], 2)
    def fr(t):
        f = base.copy(); st.draw(f, t, (1 - m) * (1 - a))
        f = put(f, m, (5, 6, 12))
        return f + wins[:, :, None] * np.array([150, 105, 45], np.float32) * (0.9 + 0.05 * np.sin(t * 1.3))
    return fr

def mushaf():
    base = grad((8, 7, 10), (16, 12, 10)); G = glow(540, 1180, 420, (95, 62, 28), 1.7)
    stand = mask_from(lambda d: (d.polygon([(330, 1600), (370, 1600), (760, 1260), (720, 1260)], fill=255),
                                 d.polygon([(750, 1600), (710, 1600), (320, 1260), (360, 1260)], fill=255),
                                 d.rectangle([300, 1590, 780, 1612], fill=255)))
    page_l = mask_from(lambda d: d.polygon([(200, 1060), (540, 1120), (540, 1330), (190, 1270)], fill=255), 1)
    page_r = mask_from(lambda d: d.polygon([(880, 1060), (540, 1120), (540, 1330), (890, 1270)], fill=255), 1)
    lines = mask_from(lambda d: ([d.line([(230, 1100 + k * 22 - 0), (515, 1150 + k * 22)], fill=120, width=3) for k in range(7)],
                                 [d.line([(565, 1150 + k * 22), (850, 1100 + k * 22)], fill=120, width=3) for k in range(7)]), 1)
    cover = mask_from(lambda d: d.polygon([(180, 1270), (540, 1335), (900, 1270), (905, 1285), (540, 1352), (175, 1285)], fill=255))
    st = Stars(120, 700, 51)
    def fr(t):
        fl = 0.92 + 0.04 * np.sin(2 * np.pi * 0.7 * t) + 0.02 * np.sin(2 * np.pi * 2.3 * t)
        f = base.copy(); st.draw(f, t); f = f + G * fl
        f = put(f, stand, (30, 18, 10))
        f = f * (1 - cover[:, :, None]) + cover[:, :, None] * np.array([70, 22, 20], np.float32) * fl
        f = f * (1 - page_l[:, :, None]) + page_l[:, :, None] * np.array([205, 182, 140], np.float32) * fl
        f = f * (1 - page_r[:, :, None]) + page_r[:, :, None] * np.array([215, 192, 150], np.float32) * fl
        return np.roll(f - lines[:, :, None] * 60 * fl, 300, 0)
    return fr

def palms():
    base = grad((4, 6, 18), (34, 30, 52)); base += glow(540, 1520, 600, (40, 26, 22), 1.5)
    base, a = moon(base, 160, 440, 44)
    st = Stars(1000, 1450, 61)
    d1 = hills(8, 1520, 60); d2 = hills(9, 1640, 45)
    def palm(d, x, y, h, lean):
        pts = [(x + lean * (k / 20) ** 1.6 + (-9 + k * 0.2), y - h * k / 20) for k in range(21)]
        for k in range(20): d.line([pts[k], pts[k + 1]], fill=255, width=int(22 - k * 0.6))
        tx, ty = pts[-1]
        for ang in np.linspace(-2.9, -0.25, 7).tolist() + [0.2, 0.55]:
            L = 230
            for s in range(30):
                p = s / 30; xx = tx + np.cos(ang) * L * p; yy = ty + np.sin(ang) * L * p + 120 * p * p
                d.ellipse([xx - 18 * (1 - p) - 3, yy - 8, xx + 18 * (1 - p) + 3, yy + 8], fill=255)
    m = mask_from(lambda d: (palm(d, 260, 1620, 560, 70), palm(d, 820, 1660, 700, -90), palm(d, 640, 1640, 420, 40)))
    def fr(t):
        f = base.copy(); st.draw(f, t, (1 - d1) * (1 - a) * (1 - m))
        f = put(f, d1, (14, 11, 20)); f = put(f, d2, (6, 5, 10))
        return put(f, m, (3, 3, 7))
    return fr

SCENES = dict(sky=sky, rain=rain, lantern=lantern, mosque=mosque, mushaf=mushaf, palms=palms)
