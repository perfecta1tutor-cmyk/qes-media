"""Sound bed, all synthesised here: one soft pad from start to finish, the room's clock, evening outside, and the place each memory happens in. Voice on top. Out: mix.wav"""
import os, sys, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import film as X
W = X.W; SR = 48000; v = np.fromfile(W + "/voice.f32", np.float32); N = len(v); rng = np.random.default_rng(8); bus = np.zeros((N, 2), np.float32)
so = lambda k, f: butter(2, f, k, fs=SR, output="sos"); lp = lambda x, f: sosfilt(so("low", f), x); hp = lambda x, f: sosfilt(so("high", f), x); bp = lambda x, a, b: sosfilt(so("band", [a, b]), x)
nz = lambda n: rng.normal(0, 1, n); norm = lambda x: x / (np.sqrt((x ** 2).mean()) + 1e-9); db = lambda d: 10 ** (d / 20)
def lfo(n, f, lo, hi): return lo + (hi - lo) * (.5 + .5 * np.sin(2 * np.pi * f * np.arange(n) / SR + rng.random() * 6))
def put(t, x, d, fi=.01, fo=.05, pan=0.):
    i = int(t * SR)
    if i < 0 or i >= N: return
    x = x[:N - i].copy(); a, b = min(int(fi * SR), len(x) // 2), min(int(fo * SR), len(x) // 2); x[:a] *= np.linspace(0, 1, a); x[len(x) - b:] *= np.linspace(1, 0, b); x = x * db(d); bus[i:i + len(x), 0] += x * (1 - max(0, pan)); bus[i:i + len(x), 1] += x * (1 + min(0, pan))
S = X.SH; seg = [(a, min(S[i + 1][0], X.END), x[0], x[1]) for i, (a, x) in enumerate(S[:-1])]
def spans(test):
    o = []
    for a, b, k, f in seg:
        if test(k, f):
            if o and a - o[-1][1] < .05: o[-1][1] = b
            else: o.append([a, b])
    return o
sea_ = (X.s3.sh0, X.sea_fish, X.net_in, X.s3.netc, X.s3.sh_net2, X.sea_still, X.s3.steps); water_ = (X.s2.springs, X.s2.sp2, X.s2.pool)
out_ = (X.p2g, X.gate_open, X.emptytown, X.ways)
IN0, IN1 = X.IN0, X.IN1
# the room: air + clock, continuing very softly underneath the memories, so we never leave the table
n = N; air = norm(lp(nz(n), 420)); g = np.full(n, db(-58)); 
for a, b in spans(lambda k, f: k in ("cu", "full") and f not in out_): g[int(a * SR):int(b * SR)] = db(-50)
k = int(.5 * SR); g = np.convolve(np.pad(g[::480], 60, mode="edge"), np.ones(50) / 50, "same")[60:-60]; g = np.interp(np.arange(n), np.arange(len(g)) * 480, g); bus += (air * g)[:, None]
tk = lambda f: (np.sin(2 * np.pi * f * np.arange(int(.03 * SR)) / SR) + .5 * nz(int(.03 * SR))) * np.exp(-np.arange(int(.03 * SR)) / SR * 190)
for j in range(int(N / SR)):
    t = j + .35
    if IN0 - .3 < t < IN0 + 7.9 or t > X.P13 - .8 or t > X.M["p12"][0] + 2: continue
    put(t, tk(2100 if j % 2 else 1700), -41 if any(a <= t < b for a, b in spans(lambda k, f: k == "cu" or (k == "full" and f not in out_))) else -49, pan=.25)
# evening outside: crickets slowly arriving
cr_ = np.zeros(N); t = 205.
while t < X.END - 1:
    d = .42; m = int(d * SR); q = np.arange(m) / SR; i = int(t * SR); c = np.sin(2 * np.pi * 4300 * q) * (np.sin(2 * np.pi * 27 * q) > 0) * np.hanning(m); cr_[i:i + m] += c[:max(0, N - i)][:m]; t += .8 + rng.random() * .9
put(0, cr_, -47, pan=-.3)
wind = lambda m: sum(norm(bp(nz(m), f * .85, f * 1.15)) * lfo(m, s, .08, 1) ** 2 for f, s in ((260, .11), (430, .17), (720, .07))) * .5
for a, b in spans(lambda k, f: (k == "past" and f not in sea_ + water_) or f in out_): m = int((b - a + .6) * SR); put(a - .2, wind(m), -37, .5, .7)
for a, b in spans(lambda k, f: f in sea_): m = int((b - a + .8) * SR); put(a - .3, norm(lp(nz(m), 650)) * lfo(m, .16, .35, 1) + norm(bp(nz(m), 900, 5200)) * lfo(m, .16, .02, .4), -35, .6, .8)
for a, b in spans(lambda k, f: f in water_): m = int((b - a + .8) * SR); put(a - .1, norm(bp(nz(m), 500, 3800)) * lfo(m, 1.7, .6, 1) + .6 * norm(bp(nz(m), 1500, 2600)) * lfo(m, 5.3, .1, 1), -35, .5, .8)
# one-off sounds in the room
s_ = X.s_; T1 = s_("So he typed")
for i in range(16): put(T1 + .1 + i * .195, hp(nz(int(.02 * SR)), 1500) * np.exp(-np.arange(int(.02 * SR)) / SR * 260), -33)
w = int(.35 * SR); q = np.linspace(0, 1, w); put(T1 + 4.3, np.sin(2 * np.pi * np.cumsum(500 + 900 * q) / SR) * np.sin(np.pi * q) ** 2, -33)
gl = s_("His dad slid"); w = int(1.5 * SR); put(gl, norm(bp(nz(w), 700, 2400)) * np.linspace(1, 0, w) ** 1.2, -38, .05, .3); ding = lambda f, d=1.1: sum(a * np.sin(2 * np.pi * f * r * np.arange(int(d * SR)) / SR) * np.exp(-np.arange(int(d * SR)) / SR * z) for r, a, z in ((1, 1, 7), (2.76, .5, 11), (5.4, .25, 18))); put(gl + 1.45, ding(1500), -36)
put(s_("Dinner was"), ding(2300, .5), -36); put(s_("Dinner was") + .35, ding(2700, .4), -40)
put(s_("Rayyan turned his phone") + 1.0, lp(nz(int(.12 * SR)), 900) * np.exp(-np.arange(int(.12 * SR)) / SR * 40), -27); put(s_("He put the phone") + .5, lp(nz(int(.12 * SR)), 900) * np.exp(-np.arange(int(.12 * SR)) / SR * 40), -28)
for j in range(11): put(s_("The hall felt") + .2 + j * .62, lp(nz(int(.14 * SR)), 260) * np.exp(-np.arange(int(.14 * SR)) / SR * 34), -24 - (j > 7) * 3)
kd = lambda: (np.sin(2 * np.pi * 170 * np.arange(int(.16 * SR)) / SR) + .7 * lp(nz(int(.16 * SR)), 1200)) * np.exp(-np.arange(int(.16 * SR)) / SR * 38); KT = s_("He knocked") - 1.35
for z in (0, .30, .60): put(KT + z, kd(), -20)
do = s_("She had already") - .45; w = int(1.0 * SR); q = np.arange(w) / SR; put(do, bp(np.sign(np.sin(2 * np.pi * np.cumsum(38 + 26 * np.sin(q * 3)) / SR)) + .3 * nz(w), 500, 1600) * np.sin(np.pi * q), -40, .1, .3)
# the pad: the same four chords all evening, warmer at the end
pad = np.zeros((N, 2)); CH = [(146.8, 220.0, 293.7, 370.0), (123.5, 220.0, 293.7, 370.0), (98.0, 196.0, 293.7, 392.0), (110.0, 220.0, 277.2, 329.6)]; L = 9.0; j = 0; t = 0.
while t < X.END:
    m = int((L + 3) * SR); q = np.arange(m) / SR; e = np.minimum(1, q / 3) * np.minimum(1, (L + 3 - q) / 3); i = int(t * SR)
    for c in (0, 1): x = sum(np.sin(2 * np.pi * f * (1 + (.0013 if c else -.0013)) * q + f) * a + .22 * np.sin(4 * np.pi * f * q + c) * a for f, a in zip(CH[j % 4], (1, .6, .5, .35))); z = (x * e)[:max(0, N - i)]; pad[i:i + len(z), c] += z
    t += L; j += 1
pad = np.stack([lp(pad[:, c], 900) for c in (0, 1)], 1); pad /= np.sqrt((pad ** 2).mean()); lv = np.interp(np.arange(N) / SR, [0, 8, IN0 - .5, IN0, IN1 - 6, IN1, 225, 250, X.M["p12"][0], s_("She had already"), X.P13, X.END - 3, X.END], [-60, -40, -40, -70, -70, -40, -40, -38, -37, -31, -32, -34, -60]); bus += (pad * db(lv)[:, None]).astype(np.float32)
# duck the bed a little under speech
e = np.sqrt(np.convolve(v[::48] ** 2, np.ones(120) / 120, "same")); e = np.clip(e / .05, 0, 1); e = np.convolve(e, np.ones(250) / 250, "same"); d = 1 - .35 * np.interp(np.arange(N), np.arange(len(e)) * 48, e)
room = np.exp(-np.arange(int(.35 * SR)) / SR * 16) * nz(int(.35 * SR)); room /= np.sqrt((room ** 2).sum()); wet = fftconvolve(v, lp(room, 3500))[:N]; a0, a1 = int(IN0 * SR), int(IN1 * SR); wet[a0:a1] = 0
y = v[:, None] + wet[:, None] * .05 + bus * d[:, None] * 2.2; y.astype(np.float32).tofile(W + "/mix.f32"); ff = ["ffmpeg", "-y", "-v", "info", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", W + "/mix.f32"]
r = subprocess.run(ff + ["-af", "loudnorm=I=-15:TP=-2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex("{"):]); subprocess.run(ff + ["-af", f"loudnorm=I=-15:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", "48000", W + "/mix.wav"], check=True, capture_output=True); print(j["input_i"], j["input_tp"], "knock at", KT)
