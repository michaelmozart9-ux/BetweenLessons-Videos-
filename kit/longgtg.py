# Long landscape "Guess the grade: 10 famous pieces" (1920x1080) from 10 rendered guess-the-grade Shorts.
# usage: python3 longgtg.py <clips_dir> <out.mp4>   (clips_dir holds <folder>.mp4 for each folder below)
import os, sys, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import piano, SR

ROUNDS = [("tg", "Turkish March", "Mozart"), ("b5t", "Symphony No. 5", "Beethoven"), ("slg", "Swan Lake", "Tchaikovsky"),
          ("fg", "Für Elise", "Beethoven"), ("cr", "Canon in D", "Pachelbel"), ("mkg", "In the Hall of the Mountain King", "Grieg"),
          ("ten", "The Entertainer", "Joplin"), ("mt", "Moonlight Sonata", "Beethoven"), ("jbg", "Jingle Bells", "Pierpont"),
          ("ojt", "Ode to Joy", "Beethoven")]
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

def right_panel(d, n):
    x0, x1 = CX + CW + 50, W - 50; cx = (x0 + x1) // 2
    d.text((cx, 170), "Guess the grade", font=F("xb", 46), fill=INK, anchor="mm")
    d.text((cx, 235), "A, B, C or D?", font=F("black", 64), fill=GOLD, anchor="mm")
    d.text((cx, 300), "The answer shows at the end of each round", font=F("r", 26), fill=GREY, anchor="mm")
    d.rounded_rectangle([x0 + 40, 360, x1 - 40, 560], 28, fill=CARD, outline=(90, 70, 40), width=3)
    d.text((cx, 410), "Your score", font=F("b", 34), fill=GREY, anchor="mm")
    d.text((cx, 490), f"__ / {n}", font=F("black", 84), fill=INK, anchor="mm")
    d.rounded_rectangle([x0 + 10, 700, x1 - 10, 900], 28, fill=GOLD)
    d.text((cx, 760), "Free Day 1 plan for your grade", font=F("xb", 34), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 830), "link in the description", font=F("b", 34), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 960), "betweenlessons.org", font=F("b", 30), fill=GREY, anchor="mm")

def left_round(d, n, title, comp):
    x0, x1 = 50, CX - 50; cx = (x0 + x1) // 2
    d.text((cx, 200), f"ROUND {n} / 10", font=F("black", 58), fill=GOLD, anchor="mm")
    y = 330
    for ln in wrap(d, title, F("black", 60), x1 - x0):
        d.text((cx, y), ln, font=F("black", 60), fill=INK, anchor="mm"); y += 72
    d.text((cx, y + 10), comp, font=F("b", 38), fill=GREY, anchor="mm")
    for k in range(10):
        px = cx - 9 * 26 + k * 52
        d.ellipse([px - 12, 880 - 12, px + 12, 880 + 12], fill=GOLD if k < n else (70, 58, 44))

def left_title(d):
    x0, x1 = 50, CX - 50; cx = (x0 + x1) // 2
    d.text((cx, 330), "GUESS THE", font=F("black", 76), fill=INK, anchor="mm")
    d.text((cx, 420), "GRADE", font=F("black", 110), fill=GOLD, anchor="mm")
    d.text((cx, 530), "10 famous piano pieces", font=F("xb", 40), fill=INK, anchor="mm")
    d.text((cx, 590), "Grade 1 to 8", font=F("b", 36), fill=GREY, anchor="mm")
    d.text((cx, 760), "Round 1: Turkish March", font=F("b", 34), fill=GOLD, anchor="mm")

def end_card(path):
    im, d = base(False)
    cx = W // 2
    d.text((cx, 250), "How many did you get?", font=F("black", 96), fill=INK, anchor="mm")
    d.text((cx, 370), "Comment your score out of 10", font=F("xb", 56), fill=GOLD, anchor="mm")
    d.rounded_rectangle([cx - 620, 520, cx + 620, 760], 36, fill=GOLD)
    d.text((cx, 600), "Free Day 1 practice plan for your grade", font=F("xb", 50), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 685), "link in the description", font=F("b", 44), fill=(20, 17, 14), anchor="mm")
    d.text((cx, 850), "betweenlessons.org  ·  Day 1 free, no card", font=F("b", 40), fill=GREY, anchor="mm")
    im.save(path)

def run(cmd): subprocess.run(cmd, check=True)

def main(clips, out):
    tmp = os.path.join(os.path.dirname(out) or ".", "longgtg_tmp"); os.makedirs(tmp, exist_ok=True); segs = []
    for i, (fold, title, comp) in enumerate(ROUNDS, 1):
        im, d = base(); left_round(d, i, title, comp); right_panel(d, i); bg = f"{tmp}/bg{i}.png"; im.save(bg)
        clip = f"{clips}/{fold}.mp4"; seg = f"{tmp}/seg{i:02d}.mp4"
        if i == 1:
            im2, d2 = base(); left_title(d2); right_panel(d2, 1); im2.save(f"{tmp}/bg0.png")
            fc = f"[2:v]scale={CW}:1080[c];[0:v][1:v]overlay=enable='lt(t,2.8)'[b];[b][c]overlay={CX}:0:shortest=1,format=yuv420p[v]"
            ins = ["-loop", "1", "-i", bg, "-loop", "1", "-i", f"{tmp}/bg0.png", "-i", clip]; amap = "2:a"
        else:
            fc = f"[1:v]scale={CW}:1080[c];[0:v][c]overlay={CX}:0:shortest=1,format=yuv420p[v]"
            ins = ["-loop", "1", "-i", bg, "-i", clip]; amap = "1:a"
        run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", fc, "-map", "[v]", "-map", amap, "-r", "30",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", seg])
        segs.append(seg)
    end_card(f"{tmp}/end.png"); mix = np.zeros(int(8 * SR), np.float32)
    for j, m in enumerate(["C3", "G3", "C4", "E4", "G4", "C5"]): piano(mix, m, j * 0.12, 6.5, 0.55)
    mix *= np.clip((8 - np.arange(len(mix)) / SR) / 2.0, 0, 1); mix = mix / (np.abs(mix).max() or 1) * 0.6
    sf.write(f"{tmp}/end.wav", mix, SR)
    seg = f"{tmp}/seg99.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", f"{tmp}/end.png", "-i", f"{tmp}/end.wav", "-t", "8", "-r", "30", "-vf", "format=yuv420p",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", seg]); segs.append(seg)
    with open(f"{tmp}/list.txt", "w") as f: f.writelines(f"file '{os.path.abspath(s)}'\n" for s in segs)
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print("wrote", out, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())

if __name__ == "__main__":
    if sys.argv[1] == "bgs":  # preview backgrounds only
        im, d = base(); left_round(d, 6, "In the Hall of the Mountain King", "Grieg"); right_panel(d, 6); im.save(sys.argv[2] + "/p_round.png")
        im, d = base(); left_title(d); right_panel(d, 1); im.save(sys.argv[2] + "/p_title.png"); end_card(sys.argv[2] + "/p_end.png")
    else: main(sys.argv[1], sys.argv[2])
