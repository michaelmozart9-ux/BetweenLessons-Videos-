# Joy to the World: one finger -> Grade 8 (Watts/Handel arr., public domain), D major. Levels rise; ends on D (loops to D5).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("D5", 0, 1), ("C#5", 1, 0.75), ("B4", 1.75, 0.25), ("A4", 2, 1.5), ("G4", 3.5, 0.5), ("F#4", 4, 1), ("E4", 5, 1), ("D4", 6, 2)]
CH = [(0, "D"), (1, "A"), (2, "D"), (3.5, "G"), (4, "D"), (5, "A"), (6, "D")]
build(HERE, "Joy to the World 🎄", MEL, CH, 8, "D", grades=[1, 3, 6, 8], labels=["one finger", "two hands", "chords", "grade 8"],
      extra_ui=dict(mode="levels", q="one finger → grade 8", peek="grade 8 👀", revealText="which level? 👇", ask="which level can you play? 👇"))
