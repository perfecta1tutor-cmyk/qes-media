"""Soundtrack: v4 takes; commentary swapped to the 192k v2 master where it is the same take; new hook line 2; trimmed sting and chapter gaps."""
import numpy as np, subprocess, sys, json
SR = 48000; D = sys.argv[1]
def L(p, af=None): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
a = L(D + "/v4.wav"); b = L(D + "/v2.wav")
# (from, to, offset of v2 relative to v4): whole commentary blocks, edges placed in pauses
BL = [(37.2, 59.8, .033), (92.6, 163.2, 2.723), (185.2, 222.3, 3.963), (264.0, 319.9, 11.95), (337.6, 374.0, 14.843), (398.2, 439.8, 22.2), (460.7, 568.3, 26.31)]
def fine(s, off):       # refine the offset to the sample
    n = SR * 6; i = int((s + 3) * SR); x = a[i:i + n].mean(1); best = (-1, 0)
    y0 = int((s + 3 + off) * SR); R = 2000; y = b[y0 - R:y0 + n + R].mean(1); from_ = np.fft.irfft(np.fft.rfft(y, 2 * n + 4 * R) * np.conj(np.fft.rfft(x, 2 * n + 4 * R)))[:2 * R]; k = int(from_.argmax()); return (y0 - R + k - i), float(from_[k] / np.sqrt((x ** 2).sum() * (y[k:k + n] ** 2).sum()))
F = int(.04 * SR); w = np.linspace(0, 1, F, dtype=np.float32)[:, None]
for s, e, o in BL:
    d, r = fine(s, o); i, j = int(s * SR), int(e * SR); g = np.sqrt((a[i:j] ** 2).mean() / (b[i + d:j + d] ** 2).mean()); print(s, e, "offset", round(d / SR, 4), "corr", round(r, 3), "gain", round(float(g), 3)); seg = b[i + d:j + d] * g
    seg[:F] = seg[:F] * w + a[i:i + F] * (1 - w); seg[-F:] = seg[-F:] * (1 - w) + a[j - F:j] * w; a[i:j] = seg
n = L(D + "/h2.bin"); nz = np.where(abs(n[:, 0]) > .012)[0]; n = n[max(0, nz[0] - 900):nz[-1] + 3500]
sp = lambda x: np.sqrt(np.mean([v for v in (x[:len(x) // 2400 * 2400, 0].reshape(-1, 2400) ** 2).mean(1) if v > 4e-4])); n *= sp(a[int(8.4 * SR):int(20 * SR)]) / sp(n)
pad = np.resize(np.concatenate([a[int(7.6 * SR):int(8.2 * SR)], a[int(7.6 * SR):int(8.2 * SR)][::-1]]), (len(n) + int(.3 * SR), 2)).copy(); pad[int(.08 * SR):int(.08 * SR) + len(n)] += n
CUT = [(2.28, 4.80, pad), (38.2, 43.3, None), (57.9, 59.5, None), (164.9, 166.5, None), (224.2, 226.0, None), (321.8, 323.4, None), (375.8, 377.4, None), (441.9, 444.3, None)]
out, M, cur, T = [], [], 0.0, 0.0      # M: (out_start, out_end, src_start, src_end)
def add(x, s, e):
    global T
    if out: p = out[-1]; m = int(.05 * SR); q = np.linspace(0, 1, m, dtype=np.float32)[:, None]; x = x.copy(); p[-m:] = p[-m:] * (1 - q * .5); x[:m] = x[:m] * (.5 + q * .5)
    out.append(x); M.append((T, T + len(x) / SR, s, e)); T += len(x) / SR
for s, e, ins in CUT:
    add(a[int(cur * SR):int(s * SR)].copy(), cur, s)
    if ins is not None: add(ins, s, e)
    cur = e
add(a[int(cur * SR):].copy(), cur, len(a) / SR); y = np.concatenate(out); y[-int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))[:, None]
y.astype(np.float32).tofile(D + "/mix.f32"); json.dump(M, open(D + "/map.json", "w")); print("total", T)
f = ["ffmpeg", "-v", "info", "-y", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", D + "/mix.f32"]
r = subprocess.run(f + ["-af", "loudnorm=I=-15:TP=-2.5:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex("{"):])
subprocess.run(f + ["-af", f"loudnorm=I=-15:TP=-2.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", "48000", D + "/ep8.wav"], check=True, capture_output=True)
