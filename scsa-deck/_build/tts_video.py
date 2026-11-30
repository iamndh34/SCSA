"""Synthesize the video narration (scsa-video/LOI_DOC.md) with edge-tts vi-VN-NamMinhNeural.
One mp3 per step in scsa-video/assets/vo/, cached by text hash. Run: .venv/bin/python scsa-deck/_build/tts_video.py"""
import asyncio, hashlib, json, pathlib, re, subprocess
import edge_tts
VID = pathlib.Path(__file__).resolve().parents[2] / "scsa-video"
VOICE, RATE = "vi-VN-NamMinhNeural", "+0%"

def parse():
    txt = (VID / "LOI_DOC.md").read_text(encoding="utf-8")
    secs = re.findall(r"^## (\d+) (\S+)\n((?:- .*\n?)+)", txt, re.M)
    return [(sid, [l[2:].strip() for l in body.strip().split("\n")]) for _, sid, body in secs]

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))

async def main():
    out, man = VID / "assets/vo", {}
    jobs = []
    for sid, steps in parse():
        for k, t in enumerate(steps):
            if t == "(lặng)": man[f"{sid}_{k}"] = None; continue
            h = hashlib.sha1(f"{VOICE}|{RATE}|{t}".encode()).hexdigest()[:10]
            f = out / f"{sid}_{k}_{h}.mp3"
            man[f"{sid}_{k}"] = f.name
            if not f.exists(): jobs.append((t, f))
    sem = asyncio.Semaphore(4)
    async def one(t, f):
        async with sem:
            for a in range(4):
                try:
                    await edge_tts.Communicate(t, VOICE, rate=RATE).save(str(f)); return
                except Exception as e:
                    print("retry", f.name, e); await asyncio.sleep(2 + 2 * a)
            raise RuntimeError(f"TTS failed {f.name}")
    await asyncio.gather(*(one(t, f) for t, f in jobs))
    keep = {v for v in man.values() if v}
    for p in out.glob("*.mp3"):
        if p.name not in keep: p.unlink()
    meta = {k: (None if v is None else {"file": v, "dur": round(dur(out / v), 3)}) for k, v in man.items()}
    (out / "manifest.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print("synth", len(jobs), "steps", len(man), "voice s", round(sum(m["dur"] for m in meta.values() if m), 1))

asyncio.run(main())
