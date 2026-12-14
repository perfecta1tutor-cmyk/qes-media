import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
SRC, DST = sys.argv[1], sys.argv[2]
os.makedirs(DST, exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FR = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
if not os.path.exists(FR):
    FR = F
AR = ['/tmp/claude-0/-home-claude-qes-media/3af12326-c1bf-5564-b9a5-b97e46f929c9/scratchpad/fonts/Amiri-Regular.ttf']
CREAM = (253, 246, 227); GOLD = (242, 196, 90); NAVY = (12, 20, 33)
# (start, end, step label, arabic, transliteration, meaning)
STEPS = [
    (1, 24, "Step 1 · Stand facing the qibla", "", "Make the intention in your heart", ""),
    (25, 88, "Step 2 · Takbir", "اللّٰهُ أَكْبَر", "Allahu Akbar", "Allah is the Greatest"),
    (89, 140, "Step 3 · Hands on the chest", "", "Right hand over left, then recite Al-Fatiha", ""),
    (141, 214, "Step 4 · Ruku' (bowing)", "سُبْحَانَ رَبِّيَ الْعَظِيم", "Subhana Rabbiyal-'Adhim (3x)", "Glory be to my Lord, the Most Great"),
    (215, 268, "Step 5 · Rise from ruku'", "سَمِعَ اللّٰهُ لِمَنْ حَمِدَه", "Sami'allahu liman hamidah", "Allah hears the one who praises Him"),
    (269, 400, "Step 6 · Sujood (prostration)", "سُبْحَانَ رَبِّيَ الْأَعْلَى", "Subhana Rabbiyal-A'la (3x)", "Glory be to my Lord, the Most High"),
]
fb = ImageFont.truetype(F, 30); fs = ImageFont.truetype(F, 34); fm = ImageFont.truetype(FR, 24)
fa = ImageFont.truetype(AR[0], 44); fc = ImageFont.truetype(F, 22)
try:
    from PIL import features
    RAQM = features.check('raqm')
except Exception:
    RAQM = False
files = sorted(glob.glob(os.path.join(SRC, 'f_*.png')))
for p in files:
    n = int(os.path.basename(p)[2:6])
    im = Image.open(p).convert('RGB').resize((1280, 720), Image.LANCZOS)
    d = ImageDraw.Draw(im, 'RGBA')
    st = next(s for s in STEPS if s[0] <= n <= s[1])
    # top-left counter
    oc = 0 if n > 140 else -640
    d.rounded_rectangle((24, 664 + oc, 24 + d.textlength("RAK'AH 1 of 2", font=fc) + 32, 704 + oc), radius=14, fill=(12, 20, 33, 200))
    d.text((40, 670 + oc), "RAK'AH 1 of 2", font=fc, fill=GOLD)
    # bottom panel
    oy = 0 if n > 140 else 516
    d.rounded_rectangle((40, 18 + oy, 1240, 186 + oy), radius=22, fill=(12, 20, 33, 215))
    d.text((70, 30 + oy), st[2], font=fb, fill=GOLD)
    y = 78 + oy
    if st[3] and RAQM:
        d.text((1210, 74 + oy), st[3], font=fa, fill=CREAM, anchor='ra', direction='rtl')
    d.text((70, y), st[4], font=fs, fill=CREAM)
    if st[5]:
        d.text((70, y + 50), st[5], font=fm, fill=(210, 205, 190))
    d.text((1256, 700), "QURAN EXPLAINED SIMPLY", font=ImageFont.truetype(F, 16), fill=GOLD, anchor='rs')
    im.save(os.path.join(DST, os.path.basename(p)))
print(len(files), 'frames, raqm', RAQM)
