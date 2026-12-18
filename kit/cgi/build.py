# "Guess the instrument: Carol of the Bells" (Leontovych 1916, public domain). Bell motif Bb A Bb G, G minor.
# Sneak peek of round 6 (8-bit, no reveal) -> 6 rounds: piano, music box, organ, church bells, synth, 8-bit -> G minor chord (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def env_ad(n, a=0.004, k=4.0):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t * k)
def musicbox(m, d):
    t = T(d + 0.6); f = hz(m + 12)
    y = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*9) + 0.15*np.sin(2*np.pi*5.2*f*t)*np.exp(-t*14)
    return (y * env_ad(len(t), 0.002, 5.5) * 0.55).astype(np.float32)
def organ(m, d):
    t = T(d + 0.08); f = hz(m); y = sum(w*np.sin(2*np.pi*f*h*t) for h, w in [(0.5,.5),(1,1),(2,.6),(3,.35),(4,.3),(6,.15),(8,.12)])
    e = np.minimum(1, t/0.015) * np.clip((d + 0.08 - t)/0.08, 0, 1); return (y * e * 0.22 * (1 + 0.04*np.sin(2*np.pi*5.5*t))).astype(np.float32)
def bell(m, d):
    t = T(2.2); f = hz(m - 12)
    y = sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r, a, k in [(0.5,.6,1.2),(1,1,1.6),(1.19,.55,2.2),(1.5,.35,2.6),(2,.45,3),(2.52,.25,4),(3.0,.2,5),(4.07,.12,6)])
    return (y * np.minimum(1, t/0.002) * 0.42).astype(np.float32)
def saw(m, d):
    t = T(d + 0.25); out = 0
    for det in (-0.12, 0.12):
        f = hz(m + det) ; out = out + sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-k/7) for k in range(1, 24))
    e = np.minimum(1, t/0.03) * np.where(t < d, 1, np.exp(-(t-d)*10)); return (out * e * 0.18).astype(np.float32)
def chip(m, d):
    t = T(d); f = hz(m + 12); ph = (f*t) % 1; y = np.where(ph < 0.25, 1.0, -1.0)
    e = np.where(t < d*0.85, 1, 0.0); return (y * e * 0.16).astype(np.float32)
INST = ["piano", "musicbox", "organ", "bell", "saw", "chip"]
FN = {"musicbox": musicbox, "organ": organ, "bell": bell, "saw": saw, "chip": chip}
MOT = [(70, 2), (69, 1), (70, 1), (67, 2)]
U = 1/6.0   # eighth = 1/6 s, one bar = 1 s
mix = np.zeros(int(22*SR), np.float32)
TARGET = 0.10
def play(inst, t0, bars, bass=True):
    global mix
    keep = mix; mix = np.zeros_like(keep)
    ons = []; tt = t0
    for b in range(bars):
        if bass:
            bm = [55, 53, 51, 50][b % 4] - 12
            if inst == "piano": piano(mix, bm, tt, 6*U, 0.45)
            elif inst != "chip": add(mix, FN[inst](bm, 6*U*0.95), tt, 0.45 if inst != "bell" else 0.3)
            else: add(mix, chip(bm - 12, 6*U*0.9), tt, 0.7)
        for m, d in MOT:
            if inst == "piano": piano(mix, m, tt, d*U*1.1, 0.85)
            else: add(mix, FN[inst](m, d*U), tt, 1.0)
            ons.append(round(tt, 3)); tt += d*U
    seg = mix[int(t0*SR):int(tt*SR)]; r = float(np.sqrt(np.mean(seg**2))) or 1
    keep += mix * (TARGET / r); mix = keep
    return ons, tt
t = 0.0
peek_on, _ = play("chip", 0.0, 1)        # sneak peek, 1 bar, no reveal
PEEK = 1.0; add(mix, whoosh(0.35), PEEK - 0.2, 0.02); t = PEEK + 0.15
R = []
for i, inst in enumerate(INST):
    st = t; bars = 2
    ons, t = play(inst, t, bars)
    R.append(dict(inst=inst, st=round(st, 3), rev=round(st + 1.0, 3), on=[round(o - st, 3) for o in ons]))
    add(mix, pop(1200), st + 1.0, 0.05)
    t += 0.15
END = round(t - 0.15, 3)
# final G minor chord: piano + organ + bells + chip together
for m in [43, 50, 55, 58, 62, 67, 70]: piano(mix, m, END, 1.5, 0.7)
for m in [55, 58, 62]: add(mix, organ(m, 1.3), END, 0.35)
add(mix, bell(67, 1.4), END, 0.5); add(mix, sparkle(), END, 0.04)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.18, dec=0.4)
finish(mix, DUR, HERE, dict(peek=PEEK, rounds=R, end=END))
print("ok", DUR, [r["st"] for r in R])
