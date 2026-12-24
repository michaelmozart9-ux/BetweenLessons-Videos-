# Guess the grade: Good King Wenceslas (tune "Tempus adest floridum", Piae Cantiones 1582; words J. M. Neale 1853; public domain), G major.
# ROUND-BY-ROUND TEST (CLAUDE.md ANSWER TIME): each version -> 1.5 s ticking think beat -> its grade revealed, then the next.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from arr import arrange, pick_grades
from gg import history_orders
from gx import build
MEL = [("G4", 0, 1), ("G4", 1, 1), ("G4", 2, 1), ("A4", 3, 1), ("G4", 4, 1), ("G4", 5, 1), ("D4", 6, 2)]  # "Good King Wenceslas looked out"
CH = [(0, "G"), (6, "D")]
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1225
gs = pick_grades(history_orders(os.path.join(HERE, "..", "..", "history.md")), seed)
print("ORDER", " ".join(f"{l}=Grade {g}" for l, g in zip("ABCD", gs)))
secs = [dict(ev=arrange(g, MEL, CH, 8), bpm=128 + 4 * g, length=8, grade=g, letter="ABCD"[i]) for i, g in enumerate(gs)]
build(HERE, secs, "G", dict(piece="Good King Wenceslas", size=68), peek_idx=gs.index(max(gs)), think=1.5, rr=True)
