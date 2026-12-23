# Festive guess the grade: What Child Is This? (tune: Greensleeves, traditional English, public domain), A minor 3/4,
# "What child is this, who laid to rest" phrase, resolving on A minor. 4 random grades, random order.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from gg import build
MEL = [("A4", 0, 1), ("C5", 1, 2), ("D5", 3, 1), ("E5", 4, 1.5), ("F5", 5.5, .5), ("E5", 6, 1), ("D5", 7, 1.5), ("B4", 8.5, .5)]
CH = [(0, "Am"), (4, "C"), (7, "G")]
build(HERE, "What Child Is This (Greensleeves)", MEL, CH, 9, "Am", extra_ui=dict(size=62), seed=int(sys.argv[1]) if len(sys.argv) > 1 else 1224)
