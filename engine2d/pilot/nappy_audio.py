"""assemble the 14 recorded lines: short natural gaps, soft pour + drip sounds (synthesised), -14 LUFS"""
import numpy as np, soundfile as sf, json, sys, subprocess
from scipy.signal import butter, sosfilt
W = sys.argv[1]; SR = 48000; G = [.10, .05, .05, .05, .10, .22, .12, .12, .12, .22, .05, .05, .10, .12]   # gap BEFORE each line
t = 0; T = []; L = []
for i in range(14): x, _ = sf.read(f"{W}/l{i:02d}.wav"); t += G[i]; T.append((round(t, 3), round(t + len(x) / SR, 3))); L.append(x); t += len(x) / SR
D = t + .9; m = np.zeros(int(D * SR))
for (a, b), x in zip(T, L): i = int(a * SR); m[i:i + len(x)] += x
rng = np.random.default_rng(4); n = rng.standard_normal(len(m)); f = sosfilt(butter(2, [500, 3800], "band", fs=SR, output="sos"), n); tt = np.arange(len(m)) / SR
a, b = T[7][0] + .9, T[7][1] + .2; env = np.clip((tt - a) / .25, 0, 1) * np.clip((b - tt) / .5, 0, 1); m += f * env * .05 * (1 + .35 * np.sin(tt * 34) * np.sin(tt * 11))
def drip(at, fr=900, g=.10): i = int(at * SR); u = np.arange(int(.11 * SR)) / SR; m[i:i + len(u)] += g * np.sin(2 * np.pi * (fr * u + 2600 * u * u)) * np.exp(-u * 42)
for k, q in enumerate((2.35, 2.75, 3.1)): drip(T[1][0] + q, 820 + 90 * k)
drip(b + .12, 760, .07); sf.write(f"{W}/raw.wav", m, SR); json.dump(dict(T=T, D=D), open(f"{W}/T.json", "w"))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", f"{W}/mix.wav"]); print(D, T)
