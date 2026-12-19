# Festive guess the grade: Hark! The Herald Angels Sing (Mendelssohn/Wesley, public domain), G major. 4 random grades, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("D4", 0, 1), ("G4", 1, 1), ("G4", 2, 1.5), ("F#4", 3.5, 0.5), ("G4", 4, 1), ("B4", 5, 1), ("B4", 6, 1), ("A4", 7, 1)]
CH = [(0, "G"), (3.5, "D"), (4, "G"), (7, "D")]
build(HERE, "Hark! The Herald Angels 🎺", MEL, CH, 8, "G", grades=[5, 7, 1, 6])
