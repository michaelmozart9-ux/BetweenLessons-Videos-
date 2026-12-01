import sys, json, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/betweenlessons-videos-/kit")
from plib import *
from scipy.signal import resample_poly
S = json.load(open("segs.json")); DUR = S["dur"]
v, sr = sf.read("voice.wav"); v = resample_poly(v, 2, 1).astype(np.float32)
mus = np.zeros(int((DUR + 1) * SR), np.float32)
# Gymnopedie No. 1 (Satie, 1888, public domain) - accompaniment + opening melody, 3/4 at 66 bpm
beat = 60 / 66; bar = 3 * beat
MEL = [(None,), ("F#5", 1, 1), ("A5", 2, 1), ("G5", 3, 1), ("F#5", 4, 1), ("C#5", 5, 1), ("B4", 6, 1), ("C#5", 7, 1), ("D5", 8, 1), ("A4", 9, 3), ("F#4", 12, 12)]
t, b = 0.6, 0
while t < DUR + 1:
    A = b % 2 == 0
    piano(mus, P("G2" if A else "D2"), t, bar * 0.95, 0.42)
    for n in (["B3", "D4", "F#4"] if A else ["A3", "C#4", "F#4"]): piano(mus, P(n), t + beat, beat * 1.9, 0.30)
    if b % 16 == 4:
        for m in MEL[1:]: piano(mus, P(m[0]), t + m[1] * beat, m[2] * beat * 0.95, 0.40)
    t += bar; b += 1
mus = reverb(mus, wet=0.3)
# duck music under the voice
env = np.ones_like(mus); vv = np.zeros_like(mus); vv[:min(len(v), len(vv))] = np.abs(v[:len(vv)])
k = int(0.25 * SR); sm = np.convolve(vv, np.ones(k) / k, mode="same")
env = np.where(sm > 0.01, 0.32, 0.7).astype(np.float32); env = np.convolve(env, np.ones(k) / k, mode="same")
mix = mus * env * 0.55
mix[:len(v)] += v[:len(mix)] * 1.0
for s in S["segs"][1:]: add(mix, whoosh(0.45), s["t0"] - 0.35, 0.010)
master(mix, DUR, "audio.wav")
print("ok", DUR)
