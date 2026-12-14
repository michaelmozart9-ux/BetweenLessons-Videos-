# "Major or minor? easy -> impossible" (slow -> fast), treble staff, root position
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "harder", "impossible"]
Q = [  # notes, accidentals, answer (MAJOR/MINOR · name), midi
 (["C4", "E4", "G4"], ["", "", ""], "MAJOR|C major", [60, 64, 67]), (["C4", "E4", "G4"], ["", "b", ""], "MINOR|C minor", [60, 63, 67]), (["G4", "B4", "D5"], ["", "", ""], "MAJOR|G major", [67, 71, 74]),
 (["A4", "C5", "E5"], ["", "", ""], "MINOR|A minor", [69, 72, 76]), (["F4", "A4", "C5"], ["", "", ""], "MAJOR|F major", [65, 69, 72]), (["D4", "F4", "A4"], ["", "", ""], "MINOR|D minor", [62, 65, 69]),
 (["G4", "B4", "E5"], ["#", "", ""], "MAJOR|E major, upside down", [68, 71, 76]), (["G4", "C5", "E5"], ["", "", "b"], "MINOR|C minor, upside down", [67, 72, 75]), (["D4", "G4", "B4"], ["", "", "b"], "MINOR|G minor, upside down", [62, 67, 70]),
 (["E4", "G4", "C5"], ["", "", ""], "MAJOR|C major, upside down", [64, 67, 72]), (["F4", "A4", "D5"], ["", "b", "b"], "MAJOR|D♭ major, upside down", [65, 68, 73]), (["E4", "A4", "C5"], ["", "", ""], "MINOR|A minor, upside down", [64, 69, 72]),
 (["F4", "A4", "C5"], ["#", "", "#"], "MINOR|F♯ minor", [66, 69, 73]), (["E4", "G4", "B4"], ["b", "", "b"], "MAJOR|E♭ major", [63, 67, 70]), (["B4", "D5", "F5"], ["b", "b", ""], "MINOR|B♭ minor", [70, 73, 77])]
LVD = [1.4, 1.15, 0.95, 0.8, 0.65]
ST = [sum(LVD[j // 3] for j in range(k)) for k in range(16)]; DUR = ST[15] + 1.6
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for k, (ns, ac, ans, ms) in enumerate(Q):
    t0 = ST[k]; d = LVD[k // 3]; rv = 0.7 * d; add(mix, tap(), t0, 0.5); add(mix, click(k % 3 == 0), t0, 0.12)
    for j in range(1, 3): add(mix, tap(), t0 + j * rv / 3, 0.25)
    for m in ms: piano(mix, m, t0 + 0.02, rv, 0.7)
    for m in ms: piano(mix, m, t0 + rv, (DUR - t0 - rv) if k == len(Q) - 1 else d, 0.55)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, q=[dict(n=ns, acc=ac, ans=ans) for ns, ac, ans, ms in Q]))
print("ok")
