# LONG landscape (1920x1080) "Piano hand test: 5 tests, easy to impossible" built from 5 rendered bl-style Shorts (rch rft bee xh cbc).
# usage: python3 longht.py <clips_dir> <out.mp4>   (clips_dir holds <folder>.mp4 for each folder below)
# Layout like longgtg.py: vertical clip in the centre (608x1080), side panels left (test name, progress) and right (your level, link cue).
import os, sys, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import piano, SR

TESTS = [("rch", "Hand reach", "How far can your hand stretch?", 6), ("rft", "Finger independence", "Which finger gives up first?", 6),
         ("bee", "Finger speed", "How fast can one finger tap?", 6), ("xh", "Crossed hands", "Carol of the Bells, hands crossed", 4),
         ("cbc", "Clap along", "Carol of the Bells, faster each line", 4)]
W, H, CW, CX = 1920, 1080, 608, 656
GOLD, INK, GREY, CARD = (224, 168, 75), (245, 238, 220), (185, 167, 142), (36, 28, 20)
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + {"black": "Inter-Black.otf", "xb": "Inter-ExtraBold.otf", "b": "Inter-Bold.otf", "r": "Inter-Regular.otf"}[w], s)

def base(strip=True):
    g = np.linspace(0, 1, H)[:, None, None]
    a = np.array((0x1c, 0x17, 0x12)) * (1 - g) + np.array((0x0f, 0x0c, 0x09)) * g
    im = Image.fromarray(np.repeat(a, W, 1).astype(np.uint8)); d = ImageDraw.Draw(im)
    if strip: d.rectangle([CX - 6, 0, CX + CW + 5, H], fill=(10, 8, 6))
    return im, d

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def right_panel(d, lv):
    x0, x1 = CX + CW + 50, W - 50; cx = (x0 + x1) // 2
    d.text((cx, 170), "Which level", font=F("xb", 46), fill=INK, anchor="mm")
    d.text((cx, 240), "do you reach?", font=F("black", 64), fill=GOLD, anchor="mm")
    d.text((cx, 305), "Comment your level for every test", font=F("r", 26), fill=GREY, anchor="mm")
    d.rounded_rectangle([x0 + 40, 360, x1 - 40, 560], 28, fill=CARD, outline=(90, 70, 40), width=3)
    d.text((cx, 410), "Your level", font=F("b", 34), fill=GREY, anchor="mm")
    d.text((cx, 490), f"__ / {lv}", font=F("black", 84), fill=INK, anchor="mm")
    d.rounded_rectangle([x0 + 10, 700, x1 - 10, 900], 28, fill=GOLD)
    d.text((cx, 760), "Free Day 1 practice plan", font=F("xb", 34), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 830), "link in the description", font=F("b", 34), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 960), "betweenlessons.org", font=F("b", 30), fill=GREY, anchor="mm")

def left_test(d, n, name, sub):
    x0, x1 = 50, CX - 50; cx = (x0 + x1) // 2
    d.text((cx, 200), f"TEST {n} / {len(TESTS)}", font=F("black", 58), fill=GOLD, anchor="mm")
    y = 330
    for ln in wrap(d, name, F("black", 60), x1 - x0):
        d.text((cx, y), ln, font=F("black", 60), fill=INK, anchor="mm"); y += 72
    y += 10
    for ln in wrap(d, sub, F("b", 34), x1 - x0):
        d.text((cx, y), ln, font=F("b", 34), fill=GREY, anchor="mm"); y += 44
    for k in range(len(TESTS)):
        px = cx - 2 * 52 + k * 52
        d.ellipse([px - 12, 880 - 12, px + 12, 880 + 12], fill=GOLD if k < n else (70, 58, 44))

def title_card(path):
    im, d = base(False); cx = W // 2
    d.text((cx, 300), "PIANO HAND TEST", font=F("black", 150), fill=INK, anchor="mm")
    d.text((cx, 440), "5 tests, easy to impossible", font=F("xb", 70), fill=GOLD, anchor="mm")
    d.text((cx, 570), "Hand reach  ·  Finger independence  ·  Finger speed", font=F("b", 40), fill=GREY, anchor="mm")
    d.text((cx, 635), "Crossed hands  ·  Clap along", font=F("b", 40), fill=GREY, anchor="mm")
    d.text((cx, 800), "Play along on your own hands.", font=F("xb", 48), fill=INK, anchor="mm")
    d.text((cx, 870), "Comment the level you reach in each test.", font=F("xb", 48), fill=INK, anchor="mm")
    im.save(path)

def gap_card(path, n, last):
    im, d = base(False); cx = W // 2
    d.text((cx, 330), f"Test {n} done", font=F("black", 110), fill=INK, anchor="mm")
    d.text((cx, 470), "Which level did you reach?", font=F("xb", 70), fill=GOLD, anchor="mm")
    d.text((cx, 600), "Comment it below", font=F("b", 46), fill=GREY, anchor="mm")
    nxt = "Last test next" if n == len(TESTS) - 1 else f"Test {n + 1} next"
    if not last: d.text((cx, 800), nxt, font=F("b", 50), fill=INK, anchor="mm")
    im.save(path)

def end_card(path):
    im, d = base(False); cx = W // 2
    d.text((cx, 220), "Which test broke you?", font=F("black", 100), fill=INK, anchor="mm")
    d.text((cx, 340), "Comment your level in each test", font=F("xb", 56), fill=GOLD, anchor="mm")
    d.rounded_rectangle([cx - 640, 480, cx + 640, 800], 36, fill=GOLD)
    d.text((cx, 570), "Your free Day 1 practice plan", font=F("xb", 54), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 650), "Pick your piece, get a plan for your level", font=F("b", 38), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 730), "link in the description", font=F("b", 44), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 900), "betweenlessons.org  ·  Day 1 free, no card", font=F("b", 40), fill=GREY, anchor="mm")
    im.save(path)

def run(cmd): subprocess.run(cmd, check=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k"]

def still_seg(png, wav, dur, out):
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-t", str(dur), "-r", "30", "-vf", "format=yuv420p", *ENC, out])

def chord(path, notes, dur, fade=True):
    mix = np.zeros(int(dur * SR), np.float32)
    for j, m in enumerate(notes): piano(mix, m, j * 0.12, dur - 0.5, 0.5)
    if fade: mix *= np.clip((dur - np.arange(len(mix)) / SR) / 1.2, 0, 1)
    mix = mix / (np.abs(mix).max() or 1) * 0.55; sf.write(path, mix, SR)

def main(clips, out):
    tmp = os.path.join(os.path.dirname(out) or ".", "longht_tmp"); os.makedirs(tmp, exist_ok=True); segs = []
    title_card(f"{tmp}/title.png"); chord(f"{tmp}/title.wav", ["C3", "G3", "C4", "E4", "G4", "C5"], 4.0)
    still_seg(f"{tmp}/title.png", f"{tmp}/title.wav", 4.0, f"{tmp}/s00.mp4"); segs.append(f"{tmp}/s00.mp4")
    for i, (fold, name, sub, lv) in enumerate(TESTS, 1):
        im, d = base(); left_test(d, i, name, sub); right_panel(d, lv); bg = f"{tmp}/bg{i}.png"; im.save(bg)
        seg = f"{tmp}/s{i:02d}.mp4"
        fc = f"[1:v]scale={CW}:1080[c];[0:v][c]overlay={CX}:0:shortest=1,format=yuv420p[v]"
        run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", bg, "-i", f"{clips}/{fold}.mp4", "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-r", "30", *ENC, seg])
        segs.append(seg)
        if i < len(TESTS):
            gp = f"{tmp}/gap{i}.png"; gap_card(gp, i, False); chord(f"{tmp}/gap{i}.wav", ["C3", "G3", "E4"], 3.5)
            gs = f"{tmp}/g{i:02d}.mp4"; still_seg(gp, f"{tmp}/gap{i}.wav", 3.5, gs); segs.append(gs)
    end_card(f"{tmp}/end.png"); chord(f"{tmp}/end.wav", ["C3", "G3", "C4", "E4", "G4", "C5"], 8.0)
    still_seg(f"{tmp}/end.png", f"{tmp}/end.wav", 8.0, f"{tmp}/s99.mp4"); segs.append(f"{tmp}/s99.mp4")
    with open(f"{tmp}/list.txt", "w") as f: f.writelines(f"file '{os.path.abspath(s)}'\n" for s in segs)
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print("wrote", out, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())

if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
