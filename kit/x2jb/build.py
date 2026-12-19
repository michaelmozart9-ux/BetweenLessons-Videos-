# Festive guess the grade: Jingle Bells chorus (traditional, public domain), G major. 4 random grades from 1-8, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("B4", 0, 1), ("B4", 1, 1), ("B4", 2, 2), ("B4", 4, 1), ("B4", 5, 1), ("B4", 6, 2)]
CH = [(0, "G"), (2, "G"), (4, "C"), (6, "G")]
build(HERE, "Jingle Bells 🔔", MEL, CH, 8, "G", seed=int(sys.argv[1]) if len(sys.argv) > 1 else None)
