# PRACTICE NEW concept (hands-on, never made on either channel): "Can you CONDUCT this?" draw the beat pattern in the air with one finger.
# 1 = 2 beats (Can-Can, Offenbach 1858) -> 2 = 3 beats (Für Elise, Beethoven 1810) -> 3 = 4 beats (Ode to Joy, Beethoven 1824) -> 4 = 5 beats (Mars, Holst 1914-16, public domain).
# Sneak peek: 1 s of level 4. Ends on an open G chord (= the peek's G, loops). Then spoken pitch (am_puck).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(32 * SR), np.float32)
CAN = [("C5",0,4), ("D5",4,1),("F5",5,1),("E5",6,1),("D5",7,1), ("G5",8,2),("G5",10,2), ("G5",12,1),("A5",13,1),("E5",14,1),("F5",15,1)]
CANB = [("C3",0),("E3",1),("G2",2),("F3",3),("C3",4),("E3",5),("C3",6),("E3",7)]  # per beat (quarter)
FE = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,2),("C4",11,1),("E4",12,1),("A4",13,1),("B4",14,2),("E4",17,1),("G#4",18,1),("B4",19,1)]
FEL = [("A2",8),("E3",9),("A3",10),("E2",14),("E3",15),("G#3",16)]
ODE = [("E4",0,1),("E4",1,1),("F4",2,1),("G4",3,1),("G4",4,1),("F4",5,1),("E4",6,1),("D4",7,1)]
ODEB = [(["C3","G3"],0,2),(["E3","G3"],2,2),(["G2","D3"],4,2),(["B2","G3"],6,2)]
def lvl_can(t0, B):
    ns = []
    for n, u, d in CAN: st = t0 + u * B / 2; piano(mix, n, st, d * B / 2 * .85, .7); ns.append([round(st, 3), P(n), round(d * B / 2, 3)])
    for n, b in CANB: st = t0 + b * B; piano(mix, n, st, B * .5, .45); ns.append([round(st, 3), P(n), round(B * .5, 3)])
    return ns, 8, 2, 0.0
def lvl_fe(t0, E):  # E = eighth (one conducted beat); 16th = E/2; bar 1 starts at 16th #2
    ns = []; t0 = t0 + E
    for n, u, d in FE: st = t0 + (u - 2) * E / 2; piano(mix, n, st, d * E / 2 * 1.1, .72); ns.append([round(st, 3), P(n), round(d * E / 2, 3)])
    for n, u in FEL: st = t0 + (u - 2) * E / 2; piano(mix, n, st, E * .9, .5); ns.append([round(st, 3), P(n), round(E / 2, 3)])
    return ns, 9, 3, E
def lvl_ode(t0, B):
    ns = []
    for n, b, d in ODE: st = t0 + b * B; piano(mix, n, st, B * .9, .74); ns.append([round(st, 3), P(n), round(B * .9, 3)])
    for c, b, d in ODEB:
        for n in c: st = t0 + b * B; piano(mix, n, st, d * B * .9, .42); ns.append([round(st, 3), P(n), round(d * B * .9, 3)])
    return ns, 8, 4, 0.0
MARS = [0, 1/3, 2/3, 1, 2, 3, 3.5, 4]  # beats in one 5/4 bar: triplet, quarter, quarter, 2 eighths, quarter
def lvl_mars(t0, B, bars=2):
    ns = []
    for k in range(bars):
        for i, b in enumerate(MARS):
            st = t0 + (k * 5 + b) * B; acc = b in (0, 1, 2, 4); v = .78 if acc else .62
            for n in ("G2", "G3"): piano(mix, n, st, B * .28, v); ns.append([round(st, 3), P(n), round(B * .3, 3)])
            add(mix, click(True), st, .035)
        piano(mix, "D4" if k == 0 else "D#4", t0 + k * 5 * B, 5 * B * .95, .34); ns.append([round(t0 + k * 5 * B, 3), P("D4" if k == 0 else "D#4"), round(5 * B, 3)])
        add(mix, boom(.6), t0 + k * 5 * B, .01)
    return ns, 5 * bars, 5, 0.0
LV = [dict(lab="2 beats", piece="Can-Can", f=lvl_can, beat=60 / 132),
      dict(lab="3 beats", piece="Für Elise", f=lvl_fe, beat=60 / 180),
      dict(lab="4 beats", piece="Ode to Joy", f=lvl_ode, beat=60 / 132),
      dict(lab="5 beats 😵", piece="Mars", f=lvl_mars, beat=60 / 168)]
def clicks(t0, B, n, per):
    for k in range(n): add(mix, click(k % per == 0), t0 + k * B, .05)
# sneak peek: 1.0 s of level 4
lvl_mars(0, LV[3]["beat"], 1); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .04)
t = PEEK + .08; S = []
for i, L in enumerate(LV):
    B = L["beat"]; st = t
    ns, nb, per, off = L["f"](st, B); b0 = st + off
    if i < 3: clicks(b0, B, nb, per)
    end = b0 + nb * B if i != 1 else b0 + nb * B
    S.append(dict(lab=L["lab"], piece=L["piece"], per=per, nb=nb, st=round(st, 3), b0=round(b0, 3), end=round(end, 3), beat=round(B, 4), notes=ns))
    t = end + (.15 if i < 3 else 0)
END = t; fin = []
for k, n in enumerate(["G1", "G2", "D3", "G3", "D4", "G4"]): piano(mix, n, END + k * .015, 1.8, .85); fin.append([round(END + k * .015, 3), P(n), 1.4])
add(mix, boom(1.2), END, .02)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); lvl_ode(0, .55); lvl_ode(4.4, .55); lvl_ode(8.8, .55); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .5, 3), [
    ("Lost count at five?", "Lost count|at 5? 😵", "plan"),
    ("Every Between Lessons session has a tempo target, and a metronome that counts with you.", "a metronome|counts with you", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Ode to Joy · Week 1 · Day 1", rows=[["Warm-up", "count 1-2-3-4 with the click"], ["Main work", "bars 1–4 · metronome on"], ["Run-through", "once, no stopping"]], tempo="40%")
a = int(PI['at'] * SR); g = np.ones(len(mix), np.float32); g[:a] = .6; g[a:a + 2400] = np.linspace(.6, 1, 2400); mix = mix * g  # voice clearly over the music
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [(x["st"], x["end"]) for x in S], END)
