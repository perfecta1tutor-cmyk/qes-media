"""Storyboard frame sketches (SVG -> PNG) for Yasin Ep A and Ep B. No sacred figures are drawn."""
import random, pathlib, asyncio
from playwright.async_api import async_playwright

W, H = 640, 360
OUT = pathlib.Path(__file__).parent / "png"; OUT.mkdir(exist_ok=True)
NAVY, NAVY7, GOLD, CREAM, MINT, PARCH, INK = "#0A1A2E", "#16395A", "#E8C06A", "#F6EEDC", "#7ED3C3", "#E9DCC0", "#3C2414"

def sky(top, bottom, id_="sky"):
    return f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient><radialGradient id="glow"><stop offset="0" stop-color="#FFD58A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD58A" stop-opacity="0"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#{id_})"/>'

def stars(n=60, seed=1, ymax=200):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,ymax)}" r="{r.choice([0.6,0.8,1.1])}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))

def man(x, y, s=1.0, fill="#05101E", sword=False, back=False):
    # generic ordinary man silhouette (an opponent / townsman), head-wrap, robe
    g = f'<g transform="translate({x},{y}) scale({s})" fill="{fill}">'
    g += '<circle cx="0" cy="-92" r="11"/><path d="M-12 -96 Q0 -112 12 -96 Z"/>'
    g += '<path d="M-16 -80 Q0 -86 16 -80 L22 0 L-22 0 Z"/>'
    if sword: g += '<rect x="16" y="-70" width="3" height="52" transform="rotate(18 17 -70)"/>'
    return g + '</g>'

def torch(x, y):
    return f'<circle cx="{x}" cy="{y-8}" r="38" fill="url(#glow)"/><rect x="{x-2}" y="{y}" width="4" height="26" fill="#2a1a0e"/><path d="M{x-6} {y} Q{x} {y-22} {x+6} {y} Z" fill="#FFB347"/>'

def house_row(base, col="#0D1F33", seed=2):
    r = random.Random(seed); s = ""; x = -10
    while x < W:
        w = r.randint(60, 120); h = r.randint(60, 130)
        s += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col}"/>'
        if r.random() < .5: s += f'<rect x="{x+w//2-5}" y="{base-h+20}" width="10" height="14" fill="{GOLD}" opacity=".55"/>'
        x += w
    return s

def card(text, sub, bg=PARCH, fg=INK, accent=GOLD):
    return (f'<rect x="80" y="110" width="480" height="140" rx="22" fill="{bg}" opacity=".92"/>'
            f'<rect x="80" y="110" width="8" height="140" fill="{accent}"/>'
            f'<text x="110" y="165" font-family="Lora, Georgia, serif" font-size="17" fill="{fg}">{text}</text>'
            f'<text x="110" y="215" font-family="Poppins, sans-serif" font-size="15" font-weight="600" fill="{fg}" opacity=".75">{sub}</text>')

def door(x, y, w=90, h=150, lit=False):
    s = f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+8}" fill="#3a2a1c"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5b3b22"/>'
    s += "".join(f'<line x1="{x+i}" y1="{y}" x2="{x+i}" y2="{y+h}" stroke="#3f2816" stroke-width="2"/>' for i in range(15, w, 15))
    if lit: s += f'<rect x="{x+w//2-1}" y="{y}" width="3" height="{h}" fill="#FFD58A" opacity=".8"/>'
    return s

def ground(y, col):
    return f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{col}"/>'

def mountains(base, col, seed=3, peaks=5):
    r = random.Random(seed); pts = [f"0,{base}"]; step = W / peaks
    for i in range(peaks + 1):
        pts.append(f"{i*step + r.randint(-20,20):.0f},{base - r.randint(60,150)}")
        pts.append(f"{i*step + step/2:.0f},{base - r.randint(10,50)}")
    pts.append(f"{W},{base}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'

def camel(x, y, s=1, fill="#2a1c10"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{fill}"><ellipse cx="0" cy="-40" rx="38" ry="18"/><ellipse cx="-8" cy="-56" rx="14" ry="12"/>'
            f'<path d="M30 -46 Q48 -70 56 -78 L64 -76 Q58 -60 40 -36 Z"/><ellipse cx="62" cy="-80" rx="9" ry="6"/>'
            f'<rect x="-28" y="-30" width="5" height="30"/><rect x="-14" y="-30" width="5" height="30"/><rect x="14" y="-30" width="5" height="30"/><rect x="26" y="-30" width="5" height="30"/></g>')

def footprints(x0, y0, x1, y1, n=9, col="#3a2a18", op=.6):
    s = ""
    for i in range(n):
        t = i / (n - 1); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t; sc = 1 - t * .6
        dx = 7 * sc * (1 if i % 2 else -1)
        s += f'<ellipse cx="{x+dx:.0f}" cy="{y:.0f}" rx="{4*sc:.1f}" ry="{8*sc:.1f}" fill="{col}" opacity="{op}"/>'
    return s

def label(t):
    return ""
def _label_unused(t):
    return f'<rect x="16" y="16" width="{len(t)*8+24}" height="26" rx="13" fill="{NAVY}" opacity=".75"/><text x="28" y="34" font-family="Poppins, sans-serif" font-size="13" font-weight="600" fill="{MINT}">{t}</text>'

F = {}
# ---------------- Episode A ----------------
F["a01"] = sky("#06101F", "#14304D") + stars(40) + house_row(300, "#0B1C2F") + ground(300, "#1a1410") + door(275, 150, lit=True) + torch(230, 210) + torch(395, 210) + man(200, 320, 1.0, sword=True) + man(430, 322, 1.05, sword=True) + man(470, 330, .9) + label("A1–A3 · COLD OPEN · across the street")
F["a02"] = sky("#2B2A4A", "#C98B5A") + mountains(260, "#3B2E3E", 4) + house_row(300, "#4A3A3A", 5) + ground(300, "#6B513A") + f'<rect x="300" y="235" width="40" height="40" fill="#1E1E1E"/>' + label("A4–A6 · Makkah at dusk + map")
F["a03"] = sky("#140D08", "#2A1A0E") + "".join(f'<circle cx="{x}" cy="180" r="70" fill="url(#glow)"/><rect x="{x-6}" y="178" width="12" height="10" fill="{GOLD}"/>' for x in (200, 320, 440)) + f'<rect x="120" y="190" width="400" height="14" fill="#3a2414"/>' + man(150, 330, 1.2, "#0a0604") + man(260, 340, 1.25, "#0a0604") + man(380, 340, 1.25, "#0a0604") + man(490, 330, 1.2, "#0a0604") + label("A7–A8c · the council + Quran 8:30")
F["a04"] = sky("#06101F", "#14304D") + stars(30, 4) + card("Ibn Ishaq  ←  Yazid ibn Ziyad  ←  Muhammad ibn Ka'b", "EARLY SEERAH REPORT · MURSAL (a gap in the chain)") + label("A9–A9c · the source, shown honestly")
F["a05"] = sky("#06101F", "#0E2440") + door(275, 120, 90, 180) + f'<text x="320" y="70" text-anchor="middle" font-family="Amiri, serif" font-size="30" fill="{GOLD}">وَجَعَلْنَا مِن بَيْنِ أَيْدِيهِمْ سَدًّا</text><text x="320" y="335" text-anchor="middle" font-family="Lora, serif" font-size="15" fill="{CREAM}">"…and covered them over, so they do not see."  Yasin 36:9</text>' + label("A10 · empty doorway + verse type")
F["a06"] = sky("#1A2440", "#E3A86B") + house_row(290, "#2A2230", 7) + ground(290, "#4a3826") + man(150, 330, .9) + man(200, 335, .95) + man(500, 330, .9) + f'<circle cx="560" cy="250" r="30" fill="#FFD58A" opacity=".6"/>' + label("A11–A13 · they wait; dawn comes")
F["a07"] = sky("#F4D9A0", "#E9C98A") + house_row(320, "#C9A777", 9) + ground(320, "#D8B98A") + door(270, 190, 100, 130) + f'<rect x="440" y="250" width="70" height="60" rx="18" fill="#7A5230"/><rect x="440" y="262" width="70" height="8" fill="{MINT}"/>' + label("A13b–A13d · midday visit · food bag (Bukhari 3905)")
F["a08"] = sky("#E9B97A", "#F2D7A8") + mountains(260, "#B07F55", 11) + ground(260, "#D9B07A") + f'<rect x="60" y="215" width="200" height="45" fill="#9C7A55"/>' + camel(330, 300, 1.2) + camel(470, 305, 1.1) + label("A14–A15 · two camels ready (Bukhari 3905)")
F["a09"] = (f'<rect width="{W}" height="{H}" fill="{PARCH}"/><circle cx="330" cy="250" r="8" fill="{INK}"/><text x="345" y="256" font-family="Poppins" font-size="16" font-weight="600" fill="{INK}">Makkah</text>'
            f'<polygon points="300,330 330,300 360,330" fill="#8B6A48"/><text x="370" y="330" font-family="Poppins" font-size="15" fill="{INK}">Mount Thawr (south)</text>'
            f'<text x="330" y="60" font-family="Poppins" font-size="16" font-weight="600" fill="{INK}">Yathrib (north) ↑</text><path d="M330 250 L330 310" stroke="{GOLD}" stroke-width="4" stroke-dasharray="8 6"/><path d="M330 240 L330 80" stroke="{INK}" stroke-width="2" stroke-dasharray="3 6" opacity=".5"/>') + label("A16–A17 · map: south first, then north")
F["a10"] = (f'<rect width="{W}" height="{H}" fill="#0A0806"/><path d="M90 360 Q100 80 320 60 Q540 80 550 360 Z" fill="#F2D7A8"/><path d="M90 360 Q100 80 320 60 Q540 80 550 360 Z" fill="url(#g2)" />'
            f'<defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7E3B8"/><stop offset="1" stop-color="#C79A64"/></linearGradient></defs>'
            f'<ellipse cx="240" cy="300" rx="70" ry="10" fill="#000" opacity=".35"/><ellipse cx="380" cy="310" rx="80" ry="12" fill="#000" opacity=".35"/>'
            f'<path d="M200 300 L230 160 L250 300 Z" fill="#000" opacity=".28"/><path d="M350 310 L380 150 L410 310 Z" fill="#000" opacity=".28"/>') + label("A18–A21 · from inside the cave: shadows pass")
F["a11"] = sky("#F5B66E", "#FCE2B5") + f'<circle cx="500" cy="200" r="34" fill="#FFF1C9"/>' + mountains(250, "#C48B5A", 13, 4) + ground(250, "#E2B37C") + footprints(120, 340, 470, 255, 12, "#9A6A40", .8) + footprints(150, 345, 490, 258, 12, "#9A6A40", .6) + label("A22–A24 · north to Yathrib · Makkah at dawn")
F["a12"] = sky("#BCD3E0", "#F3E7CF") + house_row(300, "#B7A386", 15) + ground(300, "#CDB38D") + door(275, 150, 90, 150) + f'<rect x="282" y="157" width="76" height="143" fill="#F6E6C4"/>' + f'<rect x="420" y="270" width="160" height="50" rx="12" fill="{NAVY}" opacity=".85"/><text x="500" y="300" text-anchor="middle" font-family="Poppins" font-size="13" font-weight="600" fill="{GOLD}">FULL SURAH YASIN ▶</text>' + label("A25–A28 · lesson: plan, then trust · end card")

# ---------------- Episode B ----------------
F["b01"] = sky("#C9A47A", "#EED7B0") + f'<rect x="0" y="150" width="{W}" height="90" fill="#B08A62"/>' + "".join(f'<rect x="{x}" y="130" width="22" height="22" fill="#B08A62"/>' for x in range(0, W, 44)) + f'<polygon points="250,360 390,360 335,240 305,240" fill="#D9B98E"/>' + man(320, 330, .75, "#2A1C10") + label("B1–B3 · the long road · a man runs (from behind)")
F["b02"] = sky("#9FC2D6", "#F1E1C2") + mountains(270, "#B49473", 21, 3) + f'<rect x="170" y="200" width="300" height="70" fill="#C2A57E"/>' + "".join(f'<rect x="{x}" y="188" width="14" height="14" fill="#C2A57E"/>' for x in range(170, 470, 28)) + ground(270, "#D2B58C") + label("B4 · the town, unnamed (36:13)")
F["b03"] = sky("#DCC09A", "#F0DFC2") + f'<rect x="0" y="120" width="{W}" height="150" fill="#A9845C"/><path d="M270 270 L270 170 Q320 130 370 170 L370 270 Z" fill="#5b3b22"/>' + "".join(man(x, 128, .45, "#3A2616") for x in (120, 160, 450, 500, 540)) + ground(270, "#D6BB93") + footprints(250, 350, 300, 275, 7, "#8a6a48") + footprints(380, 350, 340, 275, 7, "#8a6a48") + label("B5–B8 · footprints to a shut gate (36:14–17)")
F["b04"] = sky("#5A3B2E", "#C27A4C") + ground(260, "#8A6040") + "".join(man(x, 330 + (i % 2) * 8, .95 + (i % 3) * .05, "#1E120A") for i, x in enumerate(range(60, 620, 60))) + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#9b8a76"/>' for x, y in ((140, 300), (330, 305), (470, 298))) + label("B9–B11 · the town hardens (36:18–19)")
F["b05"] = sky("#E9C38E", "#F6E3C2") + ground(230, "#D7B587") + f'<polygon points="0,360 640,360 360,230 280,230" fill="#E7CBA0"/>' + f'<ellipse cx="300" cy="330" rx="14" ry="6" fill="#3A2616" opacity=".5"/><path d="M290 300 L300 250 L330 245 L320 300 Z" fill="#5A3E26"/><rect x="200" y="300" width="40" height="26" rx="6" fill="#8B6A48"/>' + label("B12–B13 · he drops his basket and runs (36:20)")
F["b06"] = sky("#2A2038", "#7A4E3C") + ground(270, "#4A3428") + "".join(man(x, 300, .8, "#140c08") for x in (80, 130, 180, 460, 510, 560)) + "".join(torch(x, 190) for x in (100, 540)) + man(320, 345, 1.3, "#2E2018") + label("B14–B16b · 'My people, follow the messengers'")
F["b07"] = f'<rect width="{W}" height="{H}" fill="#3A2A20"/>' + "".join(f'<circle cx="{320 + 140*__import__("math").cos(a/9*6.28):.0f}" cy="{180 + 90*__import__("math").sin(a/9*6.28):.0f}" r="16" fill="#140c08"/>' for a in range(9)) + f'<circle cx="320" cy="180" r="14" fill="#6B4A32"/>' + f'<rect x="520" y="0" width="120" height="{H}" fill="#000"/>' + label("B17–B18 · from high above · cut to black")
F["b08"] = sky("#BFD3DE", "#F4E6CC") + house_row(250, "#C8AE88", 23) + ground(250, "#D9BF98") + f'<ellipse cx="330" cy="300" rx="40" ry="10" fill="#000" opacity=".15"/><path d="M300 300 L310 270 L350 270 L360 300 Z" fill="#8B6A48"/>' + label("B19–B19b · empty square at dawn · the basket")
F["b09"] = sky("#F7D9A8", "#FFF3DC") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="22" fill="#fff" opacity=".8"/>' for x, y, rx in ((140, 270, 110), (330, 290, 140), (520, 265, 100))) + f'<text x="320" y="120" text-anchor="middle" font-family="Lora, serif" font-size="20" fill="{INK}">"If only my people knew how my Lord has forgiven me…"</text><text x="320" y="152" text-anchor="middle" font-family="Poppins" font-size="14" font-weight="600" fill="{INK}" opacity=".7">Yasin 36:26–27</text>' + label("B20–B22 · his welcome: verse over sky only")
F["b10"] = sky("#3B2B3E", "#A76A4C") + f'<rect x="60" y="210" width="90" height="70" fill="#4A3030"/><rect x="200" y="190" width="60" height="90" fill="#4A3030"/><rect x="290" y="230" width="140" height="50" fill="#4A3030"/><rect x="470" y="200" width="80" height="80" fill="#4A3030"/>' + ground(280, "#6A4A36") + label("B23–B25b · one Blast · silent ruins (36:28–32)")
F["b11"] = f'<rect width="{W}" height="{H}" fill="#F3EDE4"/><rect x="250" y="40" width="150" height="290" rx="22" fill="#1d1d1f"/><rect x="260" y="60" width="130" height="250" rx="8" fill="#fff"/>' + "".join(f'<rect x="{270 if i%2 else 300}" y="{75+i*36}" width="{80}" height="24" rx="10" fill="{"#DCF8C6" if i%2 else "#E9E9EB"}"/>' for i in range(6)) + label("B26–B28 · today: the family group chat")
F["b12"] = sky("#BFE0E6", "#F5EBD3") + ground(240, "#C9A878") + "".join(f'<path d="M{x} 250 q4 -18 8 0" stroke="#5E9E4E" stroke-width="3" fill="none"/>' for x in range(40, 600, 22)) + f'<path d="M380 300 L470 290 L475 300 L385 312 Z" fill="#EDE3CF"/><circle cx="378" cy="306" r="9" fill="#EDE3CF"/><circle cx="476" cy="294" r="9" fill="#EDE3CF"/>' + label("B29–B32 · signs · the bone (36:79) · end card")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H})
        for k, body in F.items():
            await pg.set_content(f'<html><head><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600&family=Lora&family=Amiri&display=swap" rel="stylesheet"></head><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg></body></html>')
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=str(OUT / f"{k}.png"))
        await b.close()
asyncio.run(main())
print(len(F), "frames")
