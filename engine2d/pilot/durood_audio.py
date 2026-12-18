"""assemble Sarah's lines (line 4, the salawat, plays again after line 10), -14 LUFS"""
import numpy as np, soundfile as sf, json, sys, subprocess
W = sys.argv[1]; SR = 48000; O = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 4, 11]; G = [.10, .12, .20, .15, .18, .22, .28, .25, .08, .08, .22, .20, .30]
t = 0; T = []; L = []
for i, g in zip(O, G): x, _ = sf.read(f"{W}/l{i:02d}.wav"); t += g; T.append((round(t, 3), round(t + len(x) / SR, 3))); L.append(x); t += len(x) / SR
D = t + .9; m = np.zeros(int(D * SR))
for (a, b), x in zip(T, L): i = int(a * SR); m[i:i + len(x)] += x
sf.write(f"{W}/raw.wav", m, SR); json.dump(dict(T=T, D=D), open(f"{W}/T.json", "w"))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "durood_mix.wav"]); print(D, T)
