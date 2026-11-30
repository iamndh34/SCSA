"""Build the narrated video project scsa-video/ from the deck slides (same scenes, stretched holds).
Each step k of a slide = its animation segment [f(k-1), f(k)] followed by a hold until the narration of
step k has finished (+ a short pause). Tween start times after f(k) are shifted by the hold.
Run after tts_video.py:  python3 scsa-deck/_build/build_video.py"""
import json, math, re, shutil, subprocess, sys, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lib import scene, FONTFACE, GROUND
import s_open, s_ctx, s_base, s_prob, s_meth, s_res, s_prop
from settle import settle

VID = HERE.parents[1] / "scsa-video"
LEAD, PAUSE, END_PAD, SR = 0.35, 0.65, 0.4, 48000

by = {s["id"]: s for mod in (s_open, s_ctx, s_base, s_prob, s_meth, s_res, s_prop) for s in mod.S}
for k in range(5):
    c = s_open.chapter(k); by[c["id"]] = c
ORDER = [s["id"] for s in json.loads((HERE / "slides.json").read_text(encoding="utf-8"))]
man = json.loads((VID / "assets/vo/manifest.json").read_text(encoding="utf-8"))

FT = re.compile(r'tl\.fromTo\("([^"]+)",\{(.*?)\},\{(.*)\},([\d.]+)\);$')
def fix_immediate(js):  # same rule as build.py
    seen, out = {}, []
    for ln in js.split("\n"):
        m = FT.match(ln.strip())
        if m:
            sel, frm, to, t = m.groups()
            ks = {k.strip() for k in re.findall(r'(?:^|,)\s*([A-Za-z]+)\s*:', frm)}
            prev = seen.setdefault(sel, set())
            if prev & ks and "immediateRender" not in to:
                ln = f'tl.fromTo("{sel}",{{{frm}}},{{{to},immediateRender:false}},{t});'
            prev |= ks
        out.append(ln)
    return "\n".join(out)

TT = re.compile(r',\s*([\d.]+)\s*\);\s*$')
def stretch(js, cuts):
    """cuts = [(time, hold)]: every tween starting at or after `time` moves later by `hold`."""
    out = []
    for ln in js.split("\n"):
        m = TT.search(ln)
        if m and ln.strip().startswith("tl."):
            t = float(m.group(1))
            t2 = t + sum(h for c, h in cuts if t >= c - 1e-9)
            ln = ln[:m.start(1)] + f"{t2:.3f}" + ln[m.end(1):]
        out.append(ln)
    return "\n".join(out)

comp = VID / "compositions"
for f in comp.glob("*.html"): f.unlink()
start, hosts, voice, chapters = 0.0, [], [], []
for sid in ORDER:
    s = by[sid]
    frags, _ = settle(s)
    D = math.ceil(s["dur"] * 2) / 2
    cuts, t_new, prev = [], 0.0, 0.0
    for k, f in enumerate(frags):
        anim = f - prev
        m = man[f"{sid}_{k}"]
        need = (LEAD + m["dur"] + PAUSE) if m else anim
        if k == len(frags) - 1: need += END_PAD
        hold = max(0.0, need - anim)
        if m: voice.append((start + t_new + LEAD, m["file"]))
        t_new += anim + hold
        cuts.append((f, hold))
        prev = f
    dur = round(t_new + (D - frags[-1]), 3)
    js = fix_immediate(stretch(s["js"], cuts))
    (comp / f"{sid}.html").write_text(scene(sid, s["html"], js), encoding="utf-8")
    hosts.append(f'<div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{start:.3f}" data-duration="{dur:.3f}" data-label="{s["label"]}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>')
    chapters.append((start, s["title"]))
    start = round(start + dur, 3)
TOTAL = start

# one narration track: every step's mp3 placed at its absolute time
buf = np.zeros(int(math.ceil(TOTAL * SR)) + SR, dtype=np.float32)
for t, fn in voice:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VID / "assets/vo" / fn), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
    i = int(round(t * SR)); buf[i:i + len(a)] += a
buf = buf[:int(math.ceil(TOTAL * SR))]
peak = float(np.abs(buf).max()); buf *= min(1.0, 0.89 / peak) if peak else 1
import wave
with wave.open(str(VID / "assets/narration.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes())

shutil.copy(HERE / "gsap.min.js", VID / "assets/gsap.min.js")
index = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>SCSA — video thuyết trình</title>
<script src="assets/gsap.min.js"></script>
<link rel="stylesheet" href="assets/deck.css" />
<style>
{FONTFACE}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1920px; height:1080px; overflow:hidden; background:{GROUND}; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
<audio id="narration" src="assets/narration.wav" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="2" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
'''
(VID / "index.html").write_text(index, encoding="utf-8")
# YouTube-style chapter list for the description
mm = lambda x: f"{int(x // 60):02d}:{int(x % 60):02d}"
(VID / "MUC_LUC.txt").write_text("\n".join(f"{mm(t)} {ti}" for t, ti in chapters) + "\n", encoding="utf-8")
print("slides", len(ORDER), "total", round(TOTAL, 1), "s =", mm(TOTAL))
