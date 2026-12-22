# Festive guess the grade: The First Noel (traditional English carol, public domain), D major 3/4, "The first Noel, the angels did..." resolving on D. 4 random grades, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("F#4", 0, .5), ("E4", .5, .5), ("D4", 1, 1.5), ("E4", 2.5, .5), ("F#4", 3, .5), ("G4", 3.5, .5), ("A4", 4, 2), ("B4", 6, .5), ("C#5", 6.5, .5), ("D5", 7, 1)]
CH = [(0, "D"), (3.5, "G"), (4, "D"), (6, "A"), (7, "D")]
build(HERE, "The First Noel", MEL, CH, 8, "D", extra_ui=dict(size=80), seed=int(sys.argv[1]) if len(sys.argv) > 1 else 1223)
