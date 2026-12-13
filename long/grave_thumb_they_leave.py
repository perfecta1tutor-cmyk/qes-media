import sys, random
from PIL import Image, ImageDraw, ImageFont

MODE, OUT = sys.argv[1], sys.argv[2]
K = 2  # supersample
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
CREAM = (253, 246, 227); GOLD = (242, 196, 90); NAVY = (12, 20, 33)
SOIL = (94, 63, 43); SOIL_DARK = (78, 52, 35); MOUND = (122, 86, 56)
GRASS = (38, 74, 62); STONE = (240, 236, 226); LINE = (40, 32, 26)
SKIN = (222, 177, 135); SHROUD = (246, 242, 232); FOLD = (200, 196, 186)
CHAMBER = (26, 21, 17)
random.seed(11)

if MODE == "long":
    W, H = 1280, 720
    GROUND = 318
    TEXT = [[("THEY LEAVE AFTER", CREAM)], [("BURYING YOU.", CREAM)], [("WHAT NEXT?", GOLD)]]
    TX, TY, TMAXW, TSIZE, TALIGN = 36, 18, 640, 80, "left"
    MOUND_X, MOUND_W = 560, 330
    PEOPLE = [(900, 1.0), (990, 0.92), (1085, 0.86), (1170, 0.80), (1240, 0.74)]
    PH = 170
    CHB = (330, GROUND + 70, 1010, H - 22)
else:
    W, H = 1080, 1920
    GROUND = 1060
    TEXT = [[("THEY LEAVE", CREAM)], [("AFTER", CREAM)], [("BURYING YOU.", CREAM)], [("WHAT NEXT?", GOLD)]]
    TX, TY, TMAXW, TSIZE, TALIGN = 0, 120, 980, 140, "center"
    MOUND_X, MOUND_W = 300, 420
    PEOPLE = [(640, 1.0), (760, 0.92), (870, 0.85), (970, 0.78), (1050, 0.72)]
    PH = 230
    CHB = (50, GROUND + 90, 1030, GROUND + 560)

W2, H2 = W * K, H * K
c = Image.new("RGB", (W2, H2), SOIL)
d = ImageDraw.Draw(c)
k = lambda v: int(v * K)

# sky
for y in range(k(GROUND)):
    t = y / k(GROUND)
    d.line([(0, y), (W2, y)], fill=(int(10 + 16 * t), int(16 + 20 * t), int(30 + 30 * t)))
for _ in range(int(W * GROUND / 7000)):
    x, y = random.randint(0, W), random.randint(4, GROUND - 60)
    d.ellipse((k(x), k(y), k(x) + 4, k(y) + 4), fill=(230, 225, 200))
# soil
for _ in range(int(W * (H - GROUND) / 2500)):
    x, y = random.randint(0, W), random.randint(GROUND + 16, H)
    r = random.randint(2, 6)
    d.ellipse((k(x), k(y), k(x + r), k(y + r)), fill=SOIL_DARK)
d.rectangle((0, k(GROUND), W2, k(GROUND + 14)), fill=GRASS)

# fresh grave mound with batu nisan
mh = 38 if MODE == "long" else 50
d.pieslice((k(MOUND_X - MOUND_W / 2), k(GROUND - mh), k(MOUND_X + MOUND_W / 2), k(GROUND + mh)), 180, 360, fill=MOUND)
for sx in (MOUND_X - MOUND_W / 2 + 24, MOUND_X + MOUND_W / 2 - 24):
    sh = 74 if MODE == "long" else 96
    d.rounded_rectangle((k(sx - 13), k(GROUND - sh), k(sx + 13), k(GROUND + 4)), radius=k(9), fill=STONE, outline=LINE, width=k(2))
# loose fresh soil bits on the mound
for _ in range(18):
    x = random.uniform(MOUND_X - MOUND_W / 2.6, MOUND_X + MOUND_W / 2.6)
    y = GROUND - random.uniform(4, mh * 0.8)
    r = random.uniform(3, 6)
    d.ellipse((k(x), k(y), k(x + r), k(y + r)), fill=(98, 68, 44))

# people walking away (seen from behind, no faces)
ROBES = [(205, 205, 200), (60, 72, 98), (180, 182, 178), (88, 96, 84), (150, 150, 160)]
for i, (px, s) in enumerate(PEOPLE):
    h = PH * s
    base = GROUND + 4 - (i * 3)
    top = base - h
    w = h * 0.34
    robe = ROBES[i % len(ROBES)]
    # legs (mid-stride)
    lx = px
    d.polygon([(k(lx - w * 0.18), k(base - h * 0.2)), (k(lx - w * 0.05), k(base - h * 0.2)),
               (k(lx - w * 0.22), k(base)), (k(lx - w * 0.38), k(base))], fill=(50, 44, 40))
    d.polygon([(k(lx + w * 0.05), k(base - h * 0.2)), (k(lx + w * 0.18), k(base - h * 0.2)),
               (k(lx + w * 0.34), k(base - 2)), (k(lx + w * 0.18), k(base - 2))], fill=(50, 44, 40))
    # robe
    d.polygon([(k(lx - w * 0.36), k(top + h * 0.22)), (k(lx + w * 0.36), k(top + h * 0.22)),
               (k(lx + w * 0.5), k(base - h * 0.16)), (k(lx - w * 0.5), k(base - h * 0.16))], fill=robe)
    d.rounded_rectangle((k(lx - w * 0.42), k(top + h * 0.18), k(lx + w * 0.42), k(top + h * 0.42)), radius=k(w * 0.2), fill=robe)
    # arms
    d.rounded_rectangle((k(lx - w * 0.56), k(top + h * 0.22), k(lx - w * 0.38), k(top + h * 0.58)), radius=k(w * 0.09), fill=robe)
    d.rounded_rectangle((k(lx + w * 0.38), k(top + h * 0.22), k(lx + w * 0.56), k(top + h * 0.58)), radius=k(w * 0.09), fill=robe)
    # head from behind (hair) + cap on some
    hr = w * 0.27
    hy = top + hr + 2
    d.ellipse((k(lx - hr), k(hy - hr), k(lx + hr), k(hy + hr)), fill=(40, 30, 24))
    if i % 2 == 0:
        d.chord((k(lx - hr), k(hy - hr * 1.05), k(lx + hr), k(hy + hr * 0.6)), 180, 360, fill=(245, 243, 236))
    else:
        d.chord((k(lx - hr), k(hy - hr * 1.05), k(lx + hr), k(hy + hr * 0.5)), 180, 360, fill=(30, 30, 34))

# footprints from the grave towards the people
fx0, fx1 = MOUND_X + MOUND_W / 2 + 14, PEOPLE[0][0] - 40
n = 7
for j in range(n):
    x = fx0 + (fx1 - fx0) * j / (n - 1)
    y = GROUND + 4 + (j % 2) * 5
    d.ellipse((k(x), k(y), k(x + 12), k(y + 4)), fill=(30, 58, 48))

# the lahd: burial chamber right under the mound
x0, y0, x1, y1 = CHB
d.rounded_rectangle((k(x0), k(y0), k(x1), k(y1)), radius=k(26), fill=CHAMBER, outline=GOLD, width=k(5))

# the shrouded body lying on its side, face showing, scared
cy = y1 - (y1 - y0) * 0.38
bl = (x1 - x0) * 0.80
bx0 = x0 + (x1 - x0) * 0.06
bh = (y1 - y0) * 0.36
bx1 = bx0 + bl
d.rounded_rectangle((k(bx0), k(cy - bh / 2), k(bx1 - bh * 0.6), k(cy + bh / 2)), radius=k(bh / 2), fill=SHROUD, outline=LINE, width=k(3))
for t in (0.12, 0.30, 0.48, 0.66):
    xx = bx0 + (bl - bh * 0.6) * t
    d.arc((k(xx - bh * 0.25), k(cy - bh / 2), k(xx + bh * 0.25), k(cy + bh / 2)), 290, 70, fill=FOLD, width=k(4))
# foot tie
d.line([(k(bx0 + bh * 0.35), k(cy - bh / 2)), (k(bx0 + bh * 0.35), k(cy + bh / 2))], fill=FOLD, width=k(5))
d.polygon([(k(bx0 + bh * 0.05), k(cy - bh * 0.15)), (k(bx0 - bh * 0.25), k(cy - bh * 0.35)), (k(bx0 - bh * 0.2), k(cy))], fill=SHROUD, outline=LINE)
# head wrapped in the shroud
hr = bh * 0.78
hx = bx1 - hr * 0.55
hy = cy - bh * 0.18
d.ellipse((k(hx - hr), k(hy - hr), k(hx + hr), k(hy + hr)), fill=SHROUD, outline=LINE, width=k(3))
d.arc((k(hx - hr * 0.85), k(hy - hr * 0.85), k(hx + hr * 0.85), k(hy + hr * 0.85)), 200, 300, fill=FOLD, width=k(5))
d.polygon([(k(hx + hr * 0.95), k(hy - hr * 0.2)), (k(hx + hr * 1.35), k(hy - hr * 0.5)), (k(hx + hr * 1.3), k(hy - hr * 0.05))], fill=SHROUD, outline=LINE)
# face
fr = hr * 0.66
d.ellipse((k(hx - fr * 0.92), k(hy - fr), k(hx + fr * 0.92), k(hy + fr)), fill=SKIN)
# raised worried eyebrows (inner ends up)
for sgn in (-1, 1):
    ex = hx + sgn * fr * 0.36
    inner, outer = ex - sgn * fr * 0.18, ex + sgn * fr * 0.18
    d.line([(k(inner), k(hy - fr * 0.56)), (k(outer), k(hy - fr * 0.42))], fill=LINE, width=k(5))
# wide eyes looking up (towards the footsteps)
er = fr * 0.2
for sgn in (-1, 1):
    ex, ey = hx + sgn * fr * 0.36, hy - fr * 0.12
    d.ellipse((k(ex - er), k(ey - er), k(ex + er), k(ey + er)), fill=(255, 255, 255), outline=LINE, width=k(3))
    d.ellipse((k(ex - er * 0.42), k(ey - er * 0.85), k(ex + er * 0.42), k(ey - er * 0.05)), fill=LINE)
# open mouth
d.ellipse((k(hx - fr * 0.13), k(hy + fr * 0.30), k(hx + fr * 0.13), k(hy + fr * 0.66)), fill=LINE)
# sweat drops
for (ox, oy, s) in ((-1.05, -0.55, 1.0), (1.05, -0.35, 0.8)):
    sx, sy = hx + ox * fr, hy + oy * fr
    r = fr * 0.10 * s
    d.ellipse((k(sx - r), k(sy), k(sx + r), k(sy + 2 * r)), fill=(150, 205, 240))
    d.polygon([(k(sx - r * 0.9), k(sy + r * 0.6)), (k(sx + r * 0.9), k(sy + r * 0.6)), (k(sx), k(sy - r * 1.4))], fill=(150, 205, 240))

# headline
size = TSIZE
while True:
    f = ImageFont.truetype(F, k(size))
    if max(sum(d.textlength(t, font=f) for t, _ in ln) for ln in TEXT) <= k(TMAXW):
        break
    size -= 2
y = TY
for ln in TEXT:
    tw = sum(d.textlength(t, font=f) for t, _ in ln)
    x = k(TX) if TALIGN == "left" else (W2 - tw) / 2
    for t, col in ln:
        d.text((x + k(5), k(y) + k(5)), t, font=f, fill=(0, 0, 0))
        d.text((x, k(y)), t, font=f, fill=col)
        x += d.textlength(t, font=f)
    y += int(size * 1.06)
print("font", size, "text bottom", y)

if MODE != "long":
    sf = ImageFont.truetype(F, k(40)); tag = "QURAN EXPLAINED SIMPLY"
    d.text(((W2 - d.textlength(tag, font=sf)) / 2, k(1790)), tag, font=sf, fill=GOLD)

c = c.resize((W, H), Image.LANCZOS)
c.save(OUT, quality=92)
print(OUT)
