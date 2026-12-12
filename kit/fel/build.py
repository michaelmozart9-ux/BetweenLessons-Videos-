# LONG landscape video (YouTube, 16:9): How to learn Fur Elise in 6 weeks (beginner). VO: Michael's ElevenLabs file (Adam), split into 15 lines on the 1.5 s breaks and mixed in locally.
# Only section A is played (note-exact); sections B and C are explained on screen without played demos. Product tag in the middle (real facts only).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [4.4, 9.66, 12.2, 5.82, 7.88, 15.04, 8.34, 7.66, 10.64, 9.24, 9.0, 11.56, 10.74, 8.68, 8.206]
TXT = ["Here's how to learn Für Elise in 6 weeks, even as a beginner.",
 "Honest warning: the whole piece is about Grade 5. If you've never read music, it's a stretch. But it's doable with 20 to 30 minutes a day, 5 days a week.",
 "The piece has 3 sections. A is the famous part. B is the happy part. And C is the dramatic part. A comes back 3 times, so you learn it first.",
 "Week 1. Right hand only, section A. Play it at 40% speed.",
 "The tricky bit is the E and D sharp going back and forth. Keep your hand still and just rock between your 4th and 5th fingers.",
 "Week 2. Left hand, section A. It's mostly broken chords: A, E, A. Then E, E, G sharp. When that feels easy, put the hands together, still slow.",
 "Week 3. Hands together at 60%, and add the pedal. Press it with each new bass note, and lift it as the next one starts.",
 "That's the first half. Now, if you want all 6 weeks planned out day by day, that's exactly what Between Lessons does.",
 "Type in Für Elise, pick your days and how long you practise, and you get every session laid out: warm-up, main work, run-through, with a tempo target each time.",
 "Too hard? Tap it, and the next session goes 5% slower. Day 1 is free. The link is in the description.",
 "Week 4. Section B, the happy part. Hands separate first. It moves into F major, so watch out for the B flat.",
 "Week 5. Section C, the dramatic part. The left hand repeats one low A, over and over. Keep it light, or your arm will get tired.",
 "Week 6. Join everything together: A, B, A, C, A. Then push the tempo from 80% all the way up to full speed.",
 "Two rules for all 6 weeks. Never miss two days in a row. And if a bar falls apart, slow it down instead of playing it faster.",
 "Which week are you on right now? Tell me in the comments. And if you want the full plan, Day 1 is free at betweenlessons.org."]
# Fur Elise section A, bars 1-8 (pickup + 8 bars), unit = 16th note, t=0 at the pickup E5
RH = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,2),("C4",11,1),("E4",12,1),("A4",13,1),
      ("B4",14,2),("E4",17,1),("G#4",18,1),("B4",19,1),("C5",20,2),("E4",23,1),("E5",24,1),("D#5",25,1),
      ("E5",26,1),("D#5",27,1),("E5",28,1),("B4",29,1),("D5",30,1),("C5",31,1),("A4",32,2),("C4",35,1),("E4",36,1),("A4",37,1),
      ("B4",38,2),("E4",41,1),("C5",42,1),("B4",43,1),("A4",44,4)]
LH = [("A2",8,1),("E3",9,1),("A3",10,1),("E2",14,1),("E3",15,1),("G#3",16,1),("A2",20,1),("E3",21,1),("A3",22,1),
      ("A2",32,1),("E3",33,1),("A3",34,1),("E2",38,1),("E3",39,1),("G#3",40,1),("A2",44,1),("E3",45,1),("A3",46,1)]
notes, falls, segs = [], [], []
def play(t0, rate, u0, u1, rh=True, lh=True, v=0.6, pedal=False, tag=""):
    q = 60 / rate
    for lst, hand, on in ((RH, "R", rh), (LH, "L", lh)):
        if not on: continue
        for n, u, d in lst:
            if u0 <= u < u1:
                t = t0 + (u - u0) * q; rel = t + (d * q * (2.2 if pedal and hand == "L" else 0.95))
                notes.append({"m": P(n), "t": t, "rel": rel, "v": v + (0.05 if hand == "R" else -0.05), "sec": "s"}); falls.append({"m": P(n), "t": round(t, 3), "d": round(d * q, 3), "h": hand, "tag": tag})
    return t0 + (u1 - u0) * q
T = 0.0; voT = []
def vo(i, gap=0.35):
    global T; voT.append(round(T, 3)); segs.append({"k": "vo", "i": i, "t": round(T, 3), "d": VO[i]}); T += VO[i] + gap
def demo(name, f, pre=0.25, post=0.6):
    global T; T += pre; a = T; T = f(T); segs.append({"k": "demo", "name": name, "t": round(a, 3), "d": round(T - a, 3)}); T += post
demo("intro", lambda t: play(t, 400, 0, 26, v=0.62, tag="intro"), pre=0.0, post=0.1)
vo(0); vo(1); vo(2, 0.5)
vo(3, 0.2); demo("w1", lambda t: play(play(t, 160, 0, 26, lh=False, v=0.55, tag="w1") + 0.5, 160, 26, 48, lh=False, v=0.55, tag="w1"))
vo(4, 0.2); demo("ed", lambda t: play(t + 0, 200, 0, 5, lh=False, tag="ed") and play(t + 1.6, 200, 0, 5, lh=False, tag="ed") and play(t + 3.2, 200, 0, 6, lh=False, tag="ed"))
vo(5, 0.2); demo("w2", lambda t: play(play(t, 200, 8, 26, rh=False, v=0.55, tag="w2l") + 0.6, 200, 0, 26, v=0.55, tag="w2"))
vo(6, 0.2); demo("w3", lambda t: play(t, 240, 0, 48, v=0.58, pedal=True, tag="w3"), post=0.8)
vo(7); vo(8); vo(9, 0.8)
vo(10, 1.0); vo(11, 1.0)
vo(12, 0.2); demo("w6", lambda t: play(play(t, 320, 0, 48, v=0.6, pedal=True, tag="w6a") + 0.6, 400, 0, 48, v=0.68, pedal=True, tag="w6"), post=0.8)
vo(13, 0.8); vo(14, 0.5)
END = T; T += 5.0; DUR = round(T, 2)
# quiet chord bed under the talking parts (no bed under demos)
dem = [(s["t"] - 0.3, s["t"] + s["d"] + 0.5) for s in segs if s["k"] == "demo"]
CH = [["A2", "E3", "A3", "C4"], ["E2", "E3", "G#3", "B3"], ["A2", "E3", "A3", "C4"], ["F2", "C3", "F3", "A3"]]
t = 4.3; i = 0
while t < DUR - 1:
    if not any(a <= t <= b + 1.2 for a, b in dem):
        for j, n in enumerate(CH[i % 4]): notes.append({"m": P(n), "t": t + j * 0.08, "rel": t + 3.6, "v": 0.22, "sec": "s"})
        i += 1
    t += 4.0
play(END + 0.3, 360, 0, 26, v=0.5)
finish(type("Tr", (), {"notes": notes})(), DUR, f"{HERE}/audio.wav", gain=0.55)
caps = [{"t": voT[i], "d": VO[i], "text": TXT[i]} for i in range(15)]
json.dump({"duration": DUR, "fps": 25, "segs": segs, "caps": caps, "falls": falls, "vo": voT, "end": round(END, 2)}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, "vo starts", voT)
