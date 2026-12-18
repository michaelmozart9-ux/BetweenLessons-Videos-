# "Guess the carol played BACKWARDS: easy -> impossible". All traditional / 19th-c., public domain:
# Jingle Bells (Pierpont 1857), Silent Night (Gruber 1818), Deck the Halls (Welsh trad.), O Come All Ye Faithful (Adeste Fideles, 18th c.).
# Each round: melody note order reversed (~2.2 s) -> guess -> answer + the real tune forwards. Sneak peek: 1 s of round 4 backwards (no answer).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
SONGS = [
 ("Jingle Bells", [("E4",1),("E4",1),("E4",2),("E4",1),("E4",1),("E4",2),("E4",1),("G4",1),("C4",1.5),("D4",.5),("E4",3)], ["C3","G3","C4"]),
 ("Silent Night", [("G4",1.5),("A4",.5),("G4",1),("E4",3),("G4",1.5),("A4",.5),("G4",1),("E4",3),("D5",2),("D5",1),("B4",3),("C5",2),("C5",1),("G4",3)], ["C3","G3","E4"]),
 ("Deck the Halls", [("G4",1.5),("F4",.5),("E4",1),("D4",1),("C4",1),("D4",1),("E4",1),("C4",1),("D4",.5),("E4",.5),("F4",.5),("D4",.5),("E4",1.5),("D4",.5),("C4",1),("B3",1),("C4",2)], ["C3","G3","C4"]),
 ("O Come All\nYe Faithful", [("G4",1),("G4",2),("D4",1),("G4",1),("A4",2),("D4",2),("B4",1),("A4",1),("B4",1),("C5",1),("B4",2),("A4",2)], ["G2","D3","B3"]),
]
BACK = 2.0; GUESS = 0.6; FWD = 0.95
mix = np.zeros(int(30 * SR), np.float32)
def back_seq(notes, t0, total, v=.82):
    rev = notes[::-1]; caps = [min(d, 1.5) for _, d in rev]; u = total / sum(caps); ons = []; t = t0
    for (n, _), d in zip(rev, caps): piano(mix, n, t, d * u * 0.95, v); ons.append(round(t, 3)); t += d * u
    return [n for n, _ in rev], ons
def fwd_seq(notes, chord, t0, total, v=.85, beat=.2):
    ons = []; t = t0; names = []
    [piano(mix, m, t0, total, .45) for m in chord]
    for n, d in notes:
        if t - t0 >= total - 1e-6: break
        piano(mix, n, t, min(d * beat, t0 + total - t) * 1.05, v); ons.append(round(t, 3)); names.append(n); t += d * beat
    return names, ons
# peek: first 1 s of round 4 backwards
pn, pon = back_seq(SONGS[3][1], 0, BACK, .8); PEEK = 1.0
mix[int(PEEK * SR):] = 0  # cut the glimpse at 1 s
add(mix, whoosh(0.35), PEEK - 0.22, 0.05)
R = []; t = PEEK + 0.1
for i, (name, notes, chord) in enumerate(SONGS):
    st = t; bn, bon = back_seq(notes, t, BACK); t += BACK
    for j in range(3): add(mix, tap(), t + j * GUESS / 3, 0.3)
    t += GUESS; rv = round(t, 3)
    last = i == len(SONGS) - 1
    fl = 1.7 if last else FWD
    add(mix, sparkle(), t, 0.035)
    fn, fon = fwd_seq(notes, chord, t, fl, beat=.22 if last else .2); t += fl
    R.append(dict(st=round(st, 3), back=bn, bon=bon, rev=rv, fwd=fn, fon=fon, name=name))
END = round(t, 3)
for j, m in enumerate(["G1", "G2", "D3", "G3", "B3", "D4", "G4"]): piano(mix, m, END + j * .015, 1.5, 0.75)
add(mix, boom(1.2), END, 0.06)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.18, dec=0.35)
finish(mix, DUR, HERE, dict(rounds=R, end=END, peek=PEEK, peekBack=pn, peekOn=pon))
print("ok", DUR, [r["st"] for r in R], END)
