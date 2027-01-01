# PRACTICE NEW concept (hands-on perception test): "Turkish March is speeding up. Which bar did you notice?"
# Tap the beat on a table. Mozart, Rondo alla Turca (1783, public domain), opening 4 bars (same notes as kit/y27), A minor, 2/4.
# Every bar is exactly 5% faster than the one before (hidden bpm meter). 9 bars: 76 -> 118 bpm. Reveal in the last ~2.5 s.
# Sneak peek 1 s of the last (fastest) bar. Ends on A minor (loops to the peek). Pitch: too easy = next session 5% faster.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(34 * SR), np.float32)
TM = [[("B4",.5),("A4",.5),("G#4",.5),("A4",.5),("C5",1),(None,1)], [("D5",.5),("C5",.5),("B4",.5),("C5",.5),("E5",1),(None,1)],
      [("F5",.5),("E5",.5),("D#5",.5),("E5",.5),("B5",.5),("A5",.5),("G#5",.5),("A5",.5)], [("B5",.5),("A5",.5),("G#5",.5),("A5",.5),("C6",2)]]
LH = [("A2", ["C4", "E4"]), ("A2", ["C4", "E4"]), ("E2", ["B3", "E4"]), ("A2", ["C4", "E4"])]  # oom-pah on quarters (unit = eighth)
BPM0, NB = 76, 9
def bar(t0, i, q):  # q = quarter length (s); unit = eighth = q/2
    u = q / 2; t = t0; ns = []
    for n, d in TM[i % 4]:
        if n: piano(mix, n, t, d * u * 1.05, .85); ns.append([round(t, 3), P(n), round(d * u, 3)])
        t += d * u
    b, ch = LH[i % 4]
    piano(mix, b, t0, q * .9, .55); ns.append([round(t0, 3), P(b), round(q * .9, 3)])
    for n in ch: piano(mix, n, t0 + q, q * .5, .3); ns.append([round(t0 + q, 3), P(n), round(q * .5, 3)])
    add(mix, click(True), t0, .05); add(mix, click(False), t0 + q, .035)
    return ns
# peek: last bar
qL = 60 / (BPM0 * 1.05 ** (NB - 1)); bar(0, NB - 1, qL); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .04)
t = PEEK + .08; S = []
for i in range(NB):
    bpm = BPM0 * 1.05 ** i; q = 60 / bpm; ns = bar(t, i, q)
    S.append(dict(bar=i + 1, bpm=round(bpm, 1), st=round(t, 3), end=round(t + 2 * q, 3), beat=round(q, 4), notes=ns)); t += 2 * q
END = t; fin = []
for k, n in enumerate(["A1", "A2", "E3", "A3", "C4", "E4", "A4"]): piano(mix, n, END + k * .02, 2.2, .85); fin.append([round(END + k * .02, 3), P(n), 1.8])
add(mix, boom(1.0), END, .015); add(mix, ding(), END + .05, .03)
REV = END; END2 = END + 2.3
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); tt = 0
for i in range(8): bar(tt, i, .5); tt += 1.0
bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END2, 3), [
    ("Five percent a bar. Hard to notice, right?", "+5% a bar|hard to notice", "plan"),
    ("Too easy? Between Lessons makes your next session five percent faster.", "Too easy?|next session +5%", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Turkish March · Week 1 · Day 1", rows=[["Warm-up", "A minor scale, slow"], ["Main work", "bars 1–4 · right hand"], ["Run-through", "both hands, once"]], tempo="40%")
a = int(PI['at'] * SR); g = np.ones(len(mix), np.float32); g[:a] = .6; g[a:a + 2400] = np.linspace(.6, 1, 2400); mix = mix * g
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk
finish(mix, DUR, HERE, dict(bars=S, peek=PEEK, end=round(END, 3), rev=round(REV, 3), fin=fin, bpm0=BPM0, pitch=PI))
print("ok", DUR, "part1", round(END2, 2), "bpm", S[0]["bpm"], "->", S[-1]["bpm"])
