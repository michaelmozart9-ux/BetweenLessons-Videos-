# 3D falling notes (f3/): Toccata in D minor (BWV 565, attributed to J.S. Bach, public domain) on 1 -> 10 -> 100 -> 1,000 pianos.
# 1 -> 1,000 pianos mechanism (Beethoven's 5th 1,000 pianos 2.3k, 22 Dec; Michael liked the idea, not the 2D look). ONE stake question:
# "Is 1,000 pianos 1,000x as loud?" answered only in the last ~3 s. Simulated: N copies of a real piano sample, each with its own tiny delay + detune.
# True payoff: N equal, unsynchronised sources = +10*log10(N) dB; rule of thumb +10 dB = about twice as loud -> 1,000 pianos = +30 dB = only ~8x as loud.
# 1.1 s glimpse (1,000 pianos, mordent) -> 4 levels (phrase high / middle / low, then the rolled chord) -> 1.6 s think beat (3-2-1 ticks) -> reveal on D minor (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
rng = np.random.default_rng(7)
def one(m, dur, v):
    s = smp(m); L = min(len(s), int((dur + .4) * SR)); y = s[:L].copy(); r0 = int(dur * SR)
    if r0 < L: y[r0:] *= np.exp(-np.arange(L - r0) / SR / .14)
    y[-400:] *= np.linspace(1, 0, 400); return y * v ** 1.5 * .9
def many(mix, m, t, dur, v, N, g):
    if N == 1: return add(mix, one(m, dur, v), t, g)
    K = min(N, 24); cnt = np.full(K, N // K); cnt[: N % K] += 1; base = one(m, dur, v); sp = .006 + .008 * np.log10(N)
    for k in range(K):
        r = 2 ** (rng.normal(0, 5 + 2 * np.log10(N)) / 1200); y = np.interp(np.arange(int(len(base) / r)) * r, np.arange(len(base)), base).astype(np.float32)
        for dl in np.clip(rng.normal(0, sp, cnt[k]), -2.5 * sp, 2.5 * sp): add(mix, y, max(0, t + dl), g)
S = 1.1
PH = [("A", 0, .07), ("G", .07, .07), ("A", .14, .75), ("G", 1.05, .16), ("F", 1.21, .16), ("E", 1.37, .16), ("D", 1.53, .16), ("C#", 1.69, .55), ("D", 2.30, 1.0)]
PH = [(n, a * S, d * S) for n, a, d in PH]; PLEN = 3.3 * S
mix = np.zeros(int(30 * SR), np.float32); notes = []
def nt(m, t, d, h, sec, v=.8): notes.append(dict(m=m, t=round(t, 4), d=round(d, 4), rel=round(t + d + .05, 4), h=h, v=v, sec=sec))
def phrase(t0, oc, N, lvl, sec, upto=99):
    g = lvl / np.sqrt(N)
    for n, a, d in PH:
        if a >= upto: break
        for o, h in ((oc, "1"), (oc - 1, "L")):
            m = P(f"{n}{o}"); many(mix, m, t0 + a, d * .97, .82, N, g); nt(m, t0 + a, d, h, sec)
ROLL = ["C#3", "E3", "G3", "Bb3", "C#4", "E4", "G4", "Bb4", "C#5", "E5", "G5"]
DM = ["D3", "F3", "A3", "D4", "F4", "A4", "D5"]
def chordbit(t0, N, lvl, sec):
    g = lvl / np.sqrt(N)
    many(mix, P("D2"), t0, PLEN - .1, .85, N, g); nt(P("D2"), t0, PLEN - .1, "L", sec)
    for i, n in enumerate(ROLL):
        a = i * .075; many(mix, P(n), t0 + a, 1.7 - a, .78, N, g); nt(P(n), t0 + a, 1.7 - a, "1" if i > 3 else "L", sec)
    for i, n in enumerate(DM):
        a = 1.85 + i * .02; many(mix, P(n), t0 + a, 1.4, .82, N, g); nt(P(n), t0 + a, 1.4, "1" if i > 2 else "L", sec)
PK = 1.1
phrase(0, 5, 1000, 1.25, "pk", upto=1.0); add(mix, whoosh(.4), PK - .3, .05)
LV = [(1, 5, 1.0), (10, 4, 1.15), (100, 3, 1.4), (1000, None, 1.75)]
st = []; t = PK
for i, (N, oc, lvl) in enumerate(LV):
    st.append(t)
    if oc: phrase(t, oc, N, lvl, f"s{i + 1}")
    else: chordbit(t, N, lvl, f"s{i + 1}")
    add(mix, kick(), t, .004 * (i + 1)); t += PLEN + .15
    if i < 3: add(mix, whoosh(.3), t - .22, .01 + .003 * i)
st.append(t); THINK = 1.6
for k in range(3): add(mix, click(True), t + .1 + k * .5, .06)
t += THINK; REV = t; st.append(t)
for n in ["D2", "A2", "D3", "F3", "A3", "D4", "F4", "A4", "D5"]:
    many(mix, P(n), REV, 1.8, .8, 1000, 1.75 / np.sqrt(1000)); nt(P(n), REV, 1.8, "L" if P(n) < 60 else "1", "s6")
add(mix, boom(1.4), REV, .03); add(mix, ding(), REV + .05, .02)
DUR = round(REV + 1.8, 3)
master(reverb(mix, wet=.22, dec=.6), DUR, f"{HERE}/audio.wav", fade=.5)
ids = ["pk", "s1", "s2", "s3", "s4", "s5", "s6"]; sts = [0] + st
sky = dict(pk=("#3A0640", "#E8264E"), s1=("#0B3A5A", "#1FA3C8"), s2=("#123A1A", "#3FBF5A"), s3=("#3A2A06", "#E8A20E"), s4=("#3A0640", "#E8264E"), s5=("#160A3A", "#4A2AA8"), s6=("#3A0640", "#FF5A5A"))
cams = dict(pk=[[.9, 2.9, 6.6, 1.5], [.8, 3.1, 7.2, 1.6]], s1=[[1.6, 3.6, 8.6, 2.0], [1.5, 3.8, 9.0, 2.1]], s2=[[.4, 3.5, 8.4, 1.9], [.5, 3.4, 8.0, 1.8]],
            s3=[[-.8, 3.2, 7.6, 1.7], [-.6, 3.0, 7.0, 1.6]], s4=[[.2, 3.0, 7.0, 1.6], [.1, 4.0, 9.8, 2.2]], s5=[[0, 4.2, 10.4, 2.4], [0, 4.4, 11.0, 2.5]], s6=[[.2, 3.0, 7.0, 1.6], [.2, 4.4, 11.0, 2.5]])
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 6 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
r = lambda x: round(x, 3)
ui = dict(plan=dict(at=r(st[3] + .5), top=330, scale=.45, day='Week 1 · Day 1 · 30 min', piece='Toccata in D minor', sub='Bach', chips=['Bars 1–3', 'Hands separate'], mins=[5, 20, 5], tempo=40, bpm=24, milestone='One milestone a week'),
  chord=r(REV), colors={"1": "#FFD23F", "L": "#FF5A8A"},
  head=[dict(t=0, html="Is 1,000 pianos<br><b>1,000× louder?</b>"), dict(t=r(st[0]), html="Toccata in D minor<br>on <b>1 piano</b>")]
     + [dict(t=r(st[i]), html=f"Toccata in D minor<br>on <b>{['1 piano', '10 pianos', '100 pianos', '1,000 pianos'][i]}</b>") for i in range(1, 4)]
     + [dict(t=r(st[4]), html="1,000 pianos =<br><b>1,000× louder?</b>"), dict(t=r(REV), html="<b>NO</b> ❌ only about<br><b>8× as loud</b> 🤯")],
  num=[dict(t=0, html="1,000 👀", color="#FF5A5A")] + [dict(t=r(st[i]), html=["1", "10", "100", "1,000"][i], color=["#7DD8FF", "#7DFF9B", "#FFD23F", "#FF5A5A"][i]) for i in range(4)]
      + [dict(t=r(st[4] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(REV), html="")],
  line=[dict(t=0, html="")] + [dict(t=r(st[i] + .3), html=x) for i, x in enumerate(["one real piano sample", "10 copies, each a tiny bit late", "100 copies (simulated)", "1,000 copies (simulated)"])]
      + [dict(t=r(st[4]), html="YES or NO? comment 👇"), dict(t=r(REV + .3), html="+30 dB · rule of thumb:<br>+10 dB ≈ 2× as loud")],
  flash=[[r(PK), .12], [r(st[3]), .15], [r(st[3] + 1.85 * 1), .12], [r(REV), .15]],
  punch=[[0, .06], [r(PK), .06]] + [[r(x), .04 + .03 * i] for i, x in enumerate(st[1:4])] + [[r(st[3] + 1.85), .14], [r(REV), .22]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "REV", r(REV), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
