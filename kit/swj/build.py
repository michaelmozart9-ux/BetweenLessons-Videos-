# "Spot the wrong note: Jingle Bells" easy -> impossible. 4 rounds: octave -> 3 semitones -> 1 semitone -> a quarter tone (a note BETWEEN two piano keys).
# 1 s sneak peek of round 4 (cut before the wrong note). Ends on C major (loops to the first E). Jingle Bells (Pierpont, 1857) = public domain.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from plib import smp
# melody in 8ths: (midi, start8, len8)  "jingle bells, jingle bells, jingle all the way"
MEL = [(64,0,1),(64,1,1),(64,2,2),(64,4,1),(64,5,1),(64,6,2),(64,8,1),(67,9,1),(60,10,1.5),(62,11.5,.5),(64,12,2)]
ROUNDS = [(7, 79, "easy", "an octave too high"), (4, 67, "medium", "3 semitones too high"), (9, 61, "hard", "a semitone too low"), (5, 63.5, "impossible", "between 2 piano keys 🤯")]
E8 = 0.2; PLAY = 12.6 * E8; GUESS, SHOW = 0.75, 0.75; RL = PLAY + GUESS + SHOW; PEEK = 1.0; T0 = PEEK + 0.15
def pn(tr, m, t, d, v):
    if abs(m - round(m)) < 1e-6: piano(tr, int(m), t, d, v); return
    base = int(np.ceil(m)); r = 2 ** ((m - base) / 12)  # r<1: lower pitch, stretch
    s = smp(base); L = int(min(len(s) / r - 1, (d + 0.4) * SR)); y = np.interp(np.arange(L) * r, np.arange(len(s)), s).astype(np.float32)
    r0 = int(d * SR)
    if r0 < L: y[r0:] *= np.exp(-np.arange(L - r0) / SR / 0.14)
    y[-400:] *= np.linspace(1, 0, 400); add(tr, y * (v ** 1.5), t, 0.9)
DUR = T0 + len(ROUNDS) * RL + 1.4
mix = np.zeros(int((DUR + 1) * SR), np.float32); notes = []; accents = []; st = []
def play(t0, wi, wm, cut=None, sec=-1, lh=False):
    for j, (m, s8, l8) in enumerate(MEL):
        t = t0 + s8 * E8
        if cut is not None and t >= t0 + cut - 0.01: continue
        mm = wm if j == wi else m; pn(mix, mm, t, l8 * E8 * 1.1, 0.82); notes.append(dict(m=float(mm), t=round(t, 3), d=round(l8 * E8, 3), s=sec, j=j))
        if sec >= 2: accents.append(round(t, 3))
    if lh:  # soft left hand: C on beats
        for b in range(0, 12, 2): piano(mix, 48 if b < 8 else (43 if b < 10 else 48), t0 + b * E8, 2 * E8, 0.42)
wi, wm, _, _ = ROUNDS[3]; play(0.0, wi, wm, cut=PEEK, sec=-1, lh=True)
add(mix, whoosh(0.45), PEEK - 0.15, 0.008)
for r, (wi, wm, lab, ex) in enumerate(ROUNDS):
    t0 = T0 + r * RL; st.append(round(t0, 3)); play(t0, wi, wm, sec=r, lh=r >= 1)
    for j in range(3): add(mix, tap(), t0 + PLAY + j * 0.25, 0.02)
    tr = t0 + PLAY + GUESS; pn(mix, wm, tr, 0.32, 0.8); piano(mix, MEL[wi][0], tr + 0.36, 0.38, 0.8)
    add(mix, sparkle(), tr, 0.004 * (1 + r))
end = T0 + len(ROUNDS) * RL
for j, m in enumerate([36, 48, 55, 60, 64, 67, 72]): piano(mix, m, end + j * 0.012, 1.5, 0.75); notes.append(dict(m=m, t=round(end, 3), d=1.3, s=4, j=-1))
add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005)
mix = reverb(mix, wet=0.16, dec=0.35)
finish(mix, DUR, HERE, dict(st=st, rl=RL, e8=E8, play=PLAY, guess=GUESS, peek=PEEK, t0=T0, end=round(end, 3), notes=notes, accents=accents,
       mel=[[m, s, l] for m, s, l in MEL], rounds=[dict(i=i, w=w, lab=l, ex=e) for i, w, l, e in ROUNDS]))
print("ok", round(DUR, 2))
