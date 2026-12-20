# Festive guess the grade: O Come, All Ye Faithful (Adeste Fideles, traditional, public domain), G major. 4 random grades, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("G4", 0, 1), ("G4", 1, 2), ("D4", 3, 1), ("G4", 4, 1), ("A4", 5, 2), ("D4", 7, 1)]
CH = [(0, "G"), (3, "D"), (4, "G"), (5, "D")]
build(HERE, "O Come, All Ye Faithful 🎄", MEL, CH, 8, "G")
