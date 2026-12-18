"""Ep 8 one-story: voice timeline. Out: voice.f32 (48k mono), words.json (global word times), marks.json"""
import numpy as np, soundfile as sf, json, sys, subprocess
W = sys.argv[1]; SR = 48000
L = lambda n: sf.read(f"{W}/{n}.wav")[0].astype(np.float32)
J = lambda n: json.load(open(f"{W}/{n}.wav.json"))
def rms(x): e = np.sqrt((x[:len(x) // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); return np.sqrt((e[e > .02] ** 2).mean())
a, b = L("p10_old"), L("p10b"); c1, c2, k = int(16.28 * SR), int(28.55 * SR), int(10.95 * SR); b = b[:k] * rms(a) / rms(b)
p10 = np.concatenate([a[:c1], np.zeros(int(.12 * SR)), b, np.zeros(int(.22 * SR)), a[c2:]]); o1 = 16.28 + .12; o2 = o1 + 10.95 + .22 - 28.55
j10 = [w for w in J("p10") if w[1] < 16.3] + [[s + o1, e + o1, t] for s, e, t in J("p10b")] + [[s + o2, e + o2, t] for s, e, t in J("p10") if s > 28.55]
intro = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "37.42", "-t", "21.6", "-i", "/home/claude/qes-media/long/ep08_baqarah_58-66_v8.mp4", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
# (name, pause before in s)
SEQ = [("p01", .25), ("INTRO", .9), ("p02", .5), ("p03", .25), ("p04", 1.1), ("p05", 1.0), ("p06", .35), ("p07", .7), ("p08", .9), ("p09", 1.1), ("p10", 1.1), ("p11", .9), ("p12", 1.3), ("p13", 4.2)]
ref = rms(L("p05")); t = 0; out = []; words = []; marks = {}
def add(x): global t; out.append(x); t += len(x) / SR
for n, g in SEQ:
    add(np.zeros(int(g * SR), np.float32))
    if n == "INTRO": marks[n] = (t, t + len(intro) / SR); add(intro * .95); continue
    x = p10 if n == "p10" else L(n); js = j10 if n == "p10" else J(n); x = x * ref / rms(x); end = min(len(x), int((js[-1][1] + .35) * SR)); x = x[:end].copy(); f = int(.05 * SR); x[-f:] *= np.linspace(1, 0, f)
    if n == "p12":      # room to breathe: before the knock, before the word, before her answer
        cuts = [(9.72, 1.5), (13.02, .7), (13.92, 1.1)]; y = []; prev = 0; q = []; sh = 0; nj = []
        for c, p in cuts: y += [x[int(prev * SR):int(c * SR)], np.zeros(int(p * SR), np.float32)]; prev = c
        y.append(x[int(prev * SR):]); x = np.concatenate(y); js = [[s + sum(p for c, p in cuts if s >= c - .05), e + sum(p for c, p in cuts if s >= c - .05), w] for s, e, w in js]
    marks[n] = (t, t + len(x) / SR); words += [[round(t + s, 2), round(t + e, 2), w.strip(), n] for s, e, w in js]; add(x)
add(np.zeros(int(3.2 * SR), np.float32)); v = np.concatenate(out).astype(np.float32); v.tofile(f"{W}/voice.f32"); marks["END"] = (t, t); json.dump(words, open(f"{W}/words.json", "w")); json.dump(marks, open(f"{W}/marks.json", "w")); print({k: tuple(round(z, 2) for z in q) for k, q in marks.items()})
