# Festive guess the grade: Angels We Have Heard on High, the "Gloria" (traditional French carol, public domain), F major. 4 random grades, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("C5", 0, 2), ("D5", 2, .5), ("C5", 2.5, .5), ("Bb4", 3, .5), ("A4", 3.5, .5), ("Bb4", 4, 2), ("C5", 6, .5), ("Bb4", 6.5, .5), ("A4", 7, .5), ("G4", 7.5, .5)]
CH = [(0, "F"), (2, "Dm"), (4, "Gm"), (6, "C")]
build(HERE, "Angels We Have Heard on High", MEL, CH, 8, "F", extra_ui=dict(size=66), grades=[3, 6, 7, 1] if len(sys.argv) < 2 else None, seed=int(sys.argv[1]) if len(sys.argv) > 1 else None)
