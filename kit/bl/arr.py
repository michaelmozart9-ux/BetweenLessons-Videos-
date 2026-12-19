# Grade-arranger for festive guess-the-grade / one-finger→Grade 8 Shorts (bl style).
# mel = [(note, beat, beats)], chords = [(beat, "G"/"Cm"/"D7"...)]; arrange(g) -> [(midi, beat, beats, vel, hand)]
import random
from aud import P
ROOT = {"C": 0, "C#": 1, "Db": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}
def chord_pcs(name):
    r = name[:2] if len(name) > 1 and name[1] in "#b" else name[:1]; q = name[len(r):]
    root = ROOT[r]; third = 3 if q.startswith("m") else 4
    pcs = [root, (root + third) % 12, (root + 7) % 12]
    if "7" in q: pcs.append((root + 10) % 12)
    return root, pcs
def chord_at(chords, b):
    c = chords[0][1]
    for cb, name in chords:
        if cb <= b + 1e-6: c = name
    return chord_pcs(c)
def near(pc, lo):  # lowest midi >= lo with pitch class pc
    m = lo
    while m % 12 != pc: m += 1
    return m
def below(m, pcs):  # nearest chord tone strictly below m
    k = m - 1
    while k % 12 not in pcs: k -= 1
    return k
BPM = {1: 112, 2: 118, 3: 124, 4: 132, 5: 140, 6: 148, 7: 156, 8: 166}
def arrange(g, mel, chords, length, seed=1):
    rnd = random.Random(seed * 31 + g); out = []
    def R(m, b, d, v, h="R"): out.append((int(m), round(b, 4), d, v, h))
    v0 = 0.5 + g * 0.04
    for n, b, d in mel:
        m = P(n) if isinstance(n, str) else n
        R(m, b, d * (0.95 if g < 6 else 0.8), v0 + 0.08)
        if g >= 5: R(below(m, chord_at(chords, b)[1]), b, d * 0.9, v0 - 0.12)
        if g >= 6 and (b % 1 < 1e-6): R(below(below(m, chord_at(chords, b)[1]), chord_at(chords, b)[1]), b, min(d, 1) * 0.6, v0 - 0.15)
        if g >= 7: R(m - 12, b, d * 0.8, v0 - 0.05)
        if g >= 8 and d >= 1:  # 16th arpeggio fill in the gap of long notes, middle register
            root, pcs = chord_at(chords, b); k = 0; t = b + 0.5
            seq = sorted(near(pc, 60) for pc in pcs); seq = seq + [s + 12 for s in seq]
            while t < b + d - 0.24: R(seq[k % len(seq)], t, 0.22, 0.42); k += 1; t += 0.25
    # left hand
    beat = 0.0
    while beat < length - 1e-6:
        root, pcs = chord_at(chords, beat); r2 = near(root, 43); third = near(pcs[1], r2); fifth = near(pcs[2], r2)
        if g == 2 and beat % 2 < 1e-6: R(r2, beat, 1.9, v0 - 0.12, "L")
        if g == 3: R(r2, beat, 0.9, v0 - 0.12, "L")
        if g in (4, 5):  # broken chord eighths: bass (root/fifth alternating), then the third above
            R(r2 if beat % 2 < 1e-6 else fifth, beat, 0.45, v0 - 0.15, "L")
            R(third if third > r2 else third + 12, beat + 0.5, 0.45, v0 - 0.18, "L")
        if g == 6:
            R(r2 - 12 if beat % 2 < 1e-6 else fifth - 12, beat, 0.9, v0 - 0.08, "L"); R(r2, beat, 0.9, v0 - 0.14, "L")
        if g >= 7:
            if beat % 2 < 1e-6: R(r2 - 12, beat, 0.45, v0 - 0.02, "L"); R(r2, beat, 0.45, v0 - 0.08, "L")
            else:
                for m in sorted([near(pc, 52) for pc in pcs])[:3]: R(m, beat, 0.4, v0 - 0.14, "L")
            if g >= 8: R(fifth, beat + 0.5, 0.3, v0 - 0.2, "L")
        beat += 1.0
    return out
def end_chord(key_chord, lo=36, big=True):
    root, pcs = chord_pcs(key_chord); ms = [near(root, lo), near(root, lo) + 12]
    m = ms[-1]
    for _ in range(7 if big else 3):
        m += 1
        while m % 12 not in pcs: m += 1
        ms.append(m)
    return ms
def pick_grades(history_orders, seed=None):
    rnd = random.Random(seed)
    while True:
        gs = rnd.sample(range(1, 9), 4)
        if gs == sorted(gs) or gs == sorted(gs, reverse=True): continue
        if gs in history_orders: continue
        return gs
