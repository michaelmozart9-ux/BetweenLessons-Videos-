# "Do you know these piano symbols? easy -> impossible": 4 levels x 3 symbols; you hear what each one does on the reveal
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "impossible"]
# id, answer, meaning, staff step of note (None = no note), note midi, demo [(midis, start 0-1, length 0-1)] over the time after the reveal
Q = [("clef", "treble clef", "curls around the G line", None, 67, [([67], 0, 1)]),
     ("sharp", "sharp", "one semitone higher", 5, 72, [([73], 0, 1)]),
     ("rest", "quarter rest", "one beat of silence", None, 72, [([72], 0.55, .45)]),
     ("stacc", "staccato", "play it short", 5, 72, [([72], 0, .1), ([72], .33, .1), ([72], .66, .1)]),
     ("ferm", "fermata", "hold it longer", 5, 72, [([48, 64, 67, 72], 0, 1.6)]),
     ("ped", "pedal", "hold the right pedal down", 3, 69, [([53], 0, 2), ([60], .2, 2), ([65], .4, 2), ([69], .6, 1.6)]),
     ("trill", "trill", "shake with the note above", 5, 72, [([72 if j % 2 == 0 else 74], j / 8, .14) for j in range(8)]),
     ("turn", "turn", "above · note · below · note", 5, 72, [([m], j / 4.5, .25) for j, m in enumerate([74, 72, 71, 72])]),
     ("segno", "segno", "jump back to this sign", 5, 72, [([m], j / 4, .25) for j, m in enumerate([72, 76, 72, 76])]),
     ("dflat", "double flat", "two semitones lower", 4, 71, [([69], 0, 1)]),
     ("mord", "mordent", "note · below · note", 5, 72, [([72], 0, .18), ([71], .18, .18), ([72], .36, .7)]),
     ("15ma", "15ma", "two octaves higher", 0, 64, [([88], 0, 3)])]
LVD = [1.7, 1.4, 1.25, 1.1]; FR = 0.55
ST = [sum(LVD[j // 3] for j in range(k)) for k in range(13)]; DUR = ST[12] + 1.4
mix = np.zeros(int((DUR + 1) * SR), np.float32); rev = []
for k, (i, ans, mean, s, m0, demo) in enumerate(Q):
    t0 = ST[k]; d = LVD[k // 3]; r = FR * d; left = d - r; rev.append(round(t0 + r, 3))
    add(mix, tap(), t0, 0.5); piano(mix, m0, t0 + 0.01, r * 0.8, 0.62)
    for j in range(1, 3): add(mix, tap(), t0 + j * r / 3, 0.3)
    for ms, a, l in demo:
        for m in ms: piano(mix, m, t0 + r + a * left, l * left, 0.8)
for m in [48, 55, 60, 64]: piano(mix, m, ST[12] + 0.05, 1.3, 0.6)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, rev=rev, q=[dict(id=i, ans=a, mean=mn, s=s) for i, a, mn, s, m, d in Q]))
print("ok", round(DUR, 2))
