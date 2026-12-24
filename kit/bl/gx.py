# Generic bl-style section builder with THINK BEATS (ANSWER TIME rule, 23 Dec) and optional round-by-round reveal.
# sections = [dict(ev=[(midi, beat, beats, vel, hand)], bpm, length, label, letter, grade)]
# think = seconds of ticking "pick now" wait after each section (0 = none); rr=True: reveal each grade right after its think beat.
import os
from aud import *
from arr import end_chord
def build(HERE, sections, tonic, ui, peek_idx=None, peek_cut=1.0, think=0.0, rr=False, gap=0.3, think_last=None, tail=1.4, end_text=None, down_every=2):
    mix = np.zeros(int(40 * SR), np.float32); notes = []; secs = []; accents = []; downs = []; ticks = []
    def put(ev, t0, bpm, cut=None, sec=-1):
        b = 60 / bpm
        for m, beat, d, v, h in ev:
            t = t0 + beat * b
            if cut is not None and t >= t0 + cut: continue
            dd = d * b if cut is None else min(d * b, t0 + cut - t + 0.05)
            piano(mix, m, t, dd, min(1, v)); notes.append(dict(m=int(m), t=round(t, 3), d=round(dd, 3), s=sec))
    if peek_idx is not None:
        s = sections[peek_idx]; put(s["ev"], 0.0, s["bpm"], cut=peek_cut, sec=-1)
        add(mix, whoosh(0.45), peek_cut - 0.15, 0.008); t = peek_cut + 0.15
    else: t = 0.0
    n = len(sections)
    for i, s in enumerate(sections):
        b = 60 / s["bpm"]; put(s["ev"], t, s["bpm"], sec=i)
        accents += [round(t + beat * b, 3) for m, beat, d, v, h in s["ev"] if h == "R" and beat % 1 < 1e-6]
        downs += [round(t + k * b, 3) for k in range(0, int(s["length"]), down_every)]
        en = t + s["length"] * b
        th = think if (i < n - 1 or think_last is None) else think_last
        rec = dict(letter=s.get("letter", "ABCD"[i]), grade=s.get("grade", 0), label=s.get("label", ""), st=round(t, 3), en=round(en, 3), th=round(en + th, 3))
        if th > 0:  # quiet clock ticks during the think beat (no dead silence), soft ding on the reveal
            k = 0; tt = en + 0.12
            while tt < en + th - 0.05: add(mix, click(k % 4 == 0), tt, 0.006); ticks.append(round(tt, 3)); tt += 0.25; k += 1
            if rr and i < n - 1: add(mix, ding(1318.5, 0.8), en + th, 0.01)
        secs.append(rec)
        t = en + th + (gap if i < n - 1 else 0)
    # even out loudness between sections (no 'quiet = easy' giveaway)
    rms = [float(np.sqrt(np.mean(mix[int(s["st"] * SR): int(s["en"] * SR)] ** 2))) for s in secs]; ref = max(rms); gain = np.ones(len(mix), np.float32)
    for s, r in zip(secs, rms): gain[int((s["st"] - 0.1) * SR): int((s["en"] + 0.12) * SR)] = (ref / r) ** 0.7
    k = int(0.05 * SR); gain = np.convolve(gain, np.ones(k) / k, "same").astype(np.float32); mix = mix * gain
    end = t
    for j, m in enumerate(end_chord(tonic, 31)): piano(mix, m, end + j * 0.012, 1.6, 0.8); notes.append(dict(m=int(m), t=round(end, 3), d=1.4, s=n - 1))
    add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005)
    downs.append(round(end, 3)); accents.append(round(end, 3))
    DUR = round(end + tail, 3)
    mix = reverb(mix, wet=0.18, dec=0.4)
    finish(mix, DUR, HERE, dict(notes=notes, secs=secs, accents=accents, downs=downs, ticks=ticks, end=round(end, 3), ui=ui, rr=rr, think=think))
    print("ok total", DUR, "s | rounds", [round(s["en"] - s["st"], 2) for s in secs], "| think", think)
    return secs, DUR
