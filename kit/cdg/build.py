# Guess the grade: Canon in D (Pachelbel, c. 1680-1706; public domain), D major. First violin entry over the ground bass D A Bm F#m G D G A.
# ANSWER TIME: 1.5 s ticking think beat after every version; answers revealed together on the final D chord (reveal-at-end, to compare with gkw round-by-round).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from arr import arrange, pick_grades
from gg import history_orders
from gx import build
MEL = [("F#5", 0, 1), ("E5", 1, 1), ("D5", 2, 1), ("C#5", 3, 1), ("B4", 4, 1), ("A4", 5, 1), ("B4", 6, 1), ("C#5", 7, 1)]
CH = [(0, "D"), (1, "A"), (2, "Bm"), (3, "F#m"), (4, "G"), (5, "D"), (6, "G"), (7, "A")]
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1228
gs = pick_grades(history_orders(os.path.join(HERE, "..", "..", "history.md")), seed)
print("ORDER", " ".join(f"{l}=Grade {g}" for l, g in zip("ABCD", gs)))
secs = [dict(ev=arrange(g, MEL, CH, 8), bpm=124 + 3 * g, length=8, grade=g, letter="ABCD"[i]) for i, g in enumerate(gs)]
build(HERE, secs, "D", dict(piece="Canon in D", size=74), peek_idx=gs.index(max(gs)), think=1.5, rr=False, gap=0.15)
