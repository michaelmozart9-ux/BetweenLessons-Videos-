# "Name the chord: easy -> impossible" (slow -> fast), treble staff, root position
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "harder", "impossible"]
Q = [  # notes (letter+octave, accidental), answer, midi
 (["C4", "E4", "G4"], ["", "", ""], "C major", [60, 64, 67]), (["G4", "B4", "D5"], ["", "", ""], "G major", [67, 71, 74]), (["F4", "A4", "C5"], ["", "", ""], "F major", [65, 69, 72]),
 (["A4", "C5", "E5"], ["", "", ""], "A minor", [69, 72, 76]), (["D4", "F4", "A4"], ["", "", ""], "D minor", [62, 65, 69]), (["E4", "G4", "B4"], ["", "", ""], "E minor", [64, 67, 71]),
 (["D4", "F4", "A4"], ["", "#", ""], "D major", [62, 66, 69]), (["G4", "B4", "D5", "F5"], ["", "", "", ""], "G7", [67, 71, 74, 77]), (["E4", "G4", "B4"], ["", "#", ""], "E major", [64, 68, 71]),
 (["C4", "E4", "G4", "B4"], ["", "", "", ""], "C major 7", [60, 64, 67, 71]), (["A4", "C5", "E5", "G5"], ["", "", "", ""], "A minor 7", [69, 72, 76, 79]), (["B4", "D5", "F5"], ["", "", ""], "B diminished", [71, 74, 77]),
 (["C4", "E4", "G4"], ["", "", "#"], "C augmented", [60, 64, 68]), (["F4", "A4", "C5"], ["", "b", ""], "F minor", [65, 68, 72]), (["E4", "G4", "B4"], ["b", "", "b"], "E♭ major", [63, 67, 70])]
LVD = [1.4, 1.15, 0.95, 0.8, 0.65]
ST = [sum(LVD[j // 3] for j in range(k)) for k in range(16)]; DUR = ST[15] + 1.6
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for k, (ns, ac, ans, ms) in enumerate(Q):
    t0 = ST[k]; d = LVD[k // 3]; rv = 0.7 * d; add(mix, tap(), t0, 0.5); add(mix, click(k % 3 == 0), t0, 0.12)
    for j in range(1, 3): add(mix, tap(), t0 + j * rv / 3, 0.25)
    for m in ms: piano(mix, m, t0 + rv, (DUR - t0 - rv) if k == len(Q) - 1 else d, 0.7)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, q=[dict(n=ns, acc=ac, ans=ans) for ns, ac, ans, ms in Q]))
print("ok")
