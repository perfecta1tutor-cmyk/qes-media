"""Rizq du'a Short: one male voice throughout (SILMA TTS, Apache 2.0) + our own synthesised pad, bells and birds. Free."""
import numpy as np, wave, json, sys, subprocess
W = sys.argv[1]; SR = 48000; rng = np.random.default_rng(5)
def rd(n): w = wave.open(f"{W}/{n}.wav"); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
St = dict(a=.12, b=3.85, c=16.75, f=25.45, g=27.8); X = {n: rd(n) for n in St}; D = 32.6; N = int(D * SR); tt = np.arange(N) / SR
R = rd('r'); SG = [(0, 2.66), (3.17, 4.40), (4.73, 6.33)]; R1, R2 = [9.75, 13.05, 14.9], [18.4, 21.7, 23.55]     # the du'a, whole phrases only; only the pauses between them are longer
AR = [R2[0], R2[0] + 1.28, R2[1] + .10, R2[2] + .10]; A1 = [R1[0], R1[0] + 1.28, R1[1] + .10, R1[2] + .10]
v = np.zeros(N)
for n, s in St.items(): i = int(s * SR); v[i:i + len(X[n])] += X[n][:N - i]
rec = np.zeros(N)
for t0s in (R1, R2):
    for t0, (p, q) in zip(t0s, SG):
        x = R[int(p * SR):int(q * SR)].copy(); k = int(.03 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = int(t0 * SR); rec[i:i + len(x)] += x
v += rec      # dry: no echo (Nazz 19 Dec)
env_r = [float(np.sqrt((rec[int(i / 30 * SR):int((i + 1.5) / 30 * SR)] ** 2).mean())) for i in range(int(D * 30))]; mxr = np.percentile([e for e in env_r if e > .01], 92); env_r = [round(min(1, e / mxr), 3) for e in env_r]
ev = [float(np.sqrt((v[int(i / 30 * SR):int((i + 1.5) / 30 * SR)] ** 2).mean())) for i in range(int(D * 30))]; mv = np.percentile([e for e in ev if e > .01], 92); ev = [round(min(1, e / mv), 3) for e in ev]
pad = np.zeros(N)
for k, (t0, ch) in enumerate(((0, (146.8, 220, 261.6)), (3.7, (130.8, 196, 329.6)), (25.1, (174.6, 261.6, 440)), (28.4, (130.8, 261.6, 392)))):
    t1 = [3.7, 9.2, 28.4, D][k]; e = np.clip((tt - t0 + .5) / 1.0, 0, 1) * np.clip((t1 + .5 - tt) / 1.0, 0, 1)
    for f in ch:
        for det, a in ((1, 1), (1.003, .7), (2, .18)): pad += e * a * np.sin(2 * np.pi * f * det * tt + f)
pad *= .011 * (1 + .12 * np.sin(2 * np.pi * .18 * tt))
def bell(t0, f, a=.10):
    i = int(t0 * SR); q = np.arange(int(2.4 * SR)) / SR; s = sum(b * np.sin(2 * np.pi * f * m * q) * np.exp(-q * d) for m, b, d in ((1, 1, 2.2), (2, .4, 3.5), (3.01, .15, 6))) * np.minimum(1, q / .006) * a; j = min(N, i + len(s)); pad[i:j] += s[:j - i]
for t0, f in ((.05, 220), (1.35, 207.65), (2.65, 196)): bell(t0, f, .07)
bell(30.4, 523.25, .06); bell(30.6, 659.25, .06); bell(30.8, 783.99, .06)
for t0 in (5.0, 6.3, 7.4, 25.4, 26.4, 27.4, 28.7, 29.8, 31.4):
    for j in range(int(rng.integers(2, 5))):
        i = int((t0 + j * .13) * SR); n = int(.08 * SR); q = np.arange(n) / SR; f0 = 2900 + 900 * rng.random(); s = np.sin(2 * np.pi * (f0 * q + 5200 * q * q)) * np.sin(np.pi * q / .08) ** 2 * .012; pad[i:i + n] += s[:max(0, N - i)]
env = np.convolve(np.abs(v), np.ones(9600) / 9600, 'same'); pad *= 1 - .45 * np.clip(env / .05, 0, 1); pad *= np.clip((D - tt) / .8, 0, 1) * np.clip(tt / .1, 0, 1)
m = np.clip(v + pad, -1, 1); w = wave.open(f"{W}/raw.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{W}/raw.wav", "-af", "volume=7dB,alimiter=limit=0.8:level=disabled,loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", "-ac", "2", f"{W}/rizq_mix.wav"])
o = lambda s, ws: [round(s + x, 2) for x in ws]
cap = [(0, 3.8, "I have to pay the rent, the school fees, and the car loan.", o(St['a'], [0, .08, .14, .26, .44, .62, 1.2, 1.46, 1.70, 2.6, 2.82, 2.9, 3.12])), (St['b'], 9.5, "After Fajr, the Prophet ﷺ used to say this:", o(St['b'], [0, .28, 1.3, 1.4, 1.85, 4.38, 4.78, 5.10, 5.30])),
       (St['f'], 27.7, "Then do your part, and trust in Allah.", o(St['f'], [0, .18, .32, .48, 1.1, 1.3, 1.54, 1.78])), (St['g'], 29.8, "Save this for tomorrow morning,", o(St['g'], [0, .28, .4, .62, .92])), (29.85, 32.3, "and send it to someone who needs it.", o(St['g'], [2.05, 2.24, 2.5, 2.7, 2.84, 3.18, 3.46, 3.78]))]
json.dump(dict(D=D, ar=AR, cap=cap, cut=[0, 3.5, 5.05, 7.0, 9.55, 16.6, 25.25, 27.75], a1=A1, env=env_r, envv=ev, say=St['c'], bills=[0, 1.45, 2.75], f=St['f']), open("rizq_tl.json", "w"), ensure_ascii=False)
for n in 'abcfg':
    x = X[n]; f = []
    for i in range(0, len(x) - 4096, 4096):
        y = x[i:i + 2048]
        if np.sqrt((y ** 2).mean()) > .05: c = np.correlate(y, y, 'full')[2047:]; l = np.argmax(c[120:600]) + 120; f.append(SR / l)
    print(n, round(len(x) / SR, 2), 'pitch', round(np.median(f)))
