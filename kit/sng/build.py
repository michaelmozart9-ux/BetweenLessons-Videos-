# Grade 1 vs Grade 8: Silent Night (Gruber 1818, public domain), C major, first two phrases. Sneak peek of Grade 8 first.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
import arr; arr.BPM[1] = 100; arr.BPM[8] = 116
from gg import build
MEL = [("G4", 0, 1.5), ("A4", 1.5, 0.5), ("G4", 2, 1), ("E4", 3, 3), ("G4", 6, 1.5), ("A4", 7.5, 0.5), ("G4", 8, 1), ("E4", 9, 3)]
CH = [(0, "C")]
build(HERE, "Silent Night 🌟", MEL, CH, 12, "C", grades=[1, 8], labels=["Grade 1", "Grade 8"], extra_ui=dict(mode="vs", q="Grade 1 vs Grade 8 🎹", peek="Grade 8 👀 wait for it"))
