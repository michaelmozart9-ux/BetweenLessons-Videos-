# PRACTICE product-led: "Prelude in C: keep missing the same note?" Real features: tempo target % every session, "too easy" = next session 5% faster.
# Bach, Prelude in C BWV 846 (1722, public domain), bars 1-4. EXAMPLE numbers: start 60%, +5% per "too easy" session (60 -> 69 -> 80 -> 100%).
# 0.9 s peek of session 11 (100% clean) -> session 0 at 100%: wrong note + stop -> 1.5 s think beat -> plan card -> 60/69/80/100%. Ends C (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BARS = [["C4","E4","G4","C5","E5"], ["C4","D4","A4","D5","F5"], ["B3","D4","G4","D5","F5"], ["C4","E4","G4","C5","E5"]]
def pat(b): n = BARS[b]; return [n[0], n[1], n[2], n[3], n[4], n[2], n[3], n[4]]
U100 = 0.2  # 16th at 100%
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, notes, u, v=.62, hold=True):
    ns = []; t = t0
    for k, n in enumerate(notes):
        d = u * (8 - k % 8 if k % 8 < 2 and hold else 1)
        piano(mix, n, t, max(d, u) * 1.05 if k % 8 >= 2 else u * (8 - k % 8), v * (1.05 if k % 8 == 0 else 1)); ns.append([round(t, 3), P(n), round(u * .9, 3)]); t += u
    return t, ns
# peek: session 11, 100%, clean
_, PK = play(0, pat(0), U100, .66); PEEK = 0.9
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .05)
# session 0: 100% with a wrong note in bar 2 (F#5 for F5), then a stop
S0 = PEEK + .05; t, n0 = play(S0, pat(0), U100, .64)
wrong = ["C4","D4","A4","D5","F#5"]; WT = t + 4 * U100
t2, n1 = play(t, wrong, U100, .64); add(mix, buzz(), WT + .05, .05); n0 += n1
STOP = round(t2 + .15, 3)
TH = STOP + .35; RV = TH + 1.5; k = 0; tt = TH + .05
while tt < RV - .05: add(mix, click(k % 4 == 0), tt, .006); tt += .25; k += 1
add(mix, ding(1318.5, .8), RV, .012)
SES = [(1, 60, 0, 8), (4, 69, 1, 8), (7, 80, 2, 8), (11, 100, 3, 16)]
S = []; t = RV + .55
for i, (s, pct, b, n) in enumerate(SES):
    u = U100 * 100 / pct; notes = pat(b) * (n // 8)
    if i < 3: add(mix, pop(1200, .1), t - .25, .02)
    e, ns = play(t, notes, u, .6 + .02 * i)
    S.append(dict(s=s, pct=pct, st=round(t, 3), notes=ns)); t = e + (.15 if i < 3 else 0)
END = round(t, 3); fin = []
for k, x in enumerate(["C2","C3","G3","C4","E4","G4","C5","E5"]): piano(mix, x, END + k * .03, 1.5, .74); fin.append([round(END + k * .03, 3), P(x), 1.2])
add(mix, sparkle(), END, .004)
mix = reverb(mix, wet=.3, dec=.6)
# spoken pitch (Practice rule, 28 Dec)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); q = 0
for b in (0, 1, 2, 3): q, _ = play(q, pat(b) * 2, U100 * .9, .5)
bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .45, 3), [
    ("Between Lessons gives you a tempo target every session.", "A tempo target|every session", "plan"),
    ("Too easy? The next session speeds up.", "Too easy?|+5% next time", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Prelude in C · Week 1 · Day 1", rows=[["Warm-up", "slow broken chords"], ["Main work", "bars 1–4 · hit the tempo target"], ["Run-through", "play it once, no stopping"]], tempo="60%", speed=1.1)
finish(mix, DUR, HERE, dict(peek=PEEK, peekNotes=PK, s0=S0, n0=n0, wt=round(WT, 3), wrong=P("F#5"), right=P("F5"), stop=STOP, th=round(TH, 3), rv=round(RV, 3), ses=S, end=END, fin=fin, pitch=PI))
print("ok", DUR, STOP, RV, [x["st"] for x in S], END)
