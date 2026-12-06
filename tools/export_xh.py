#!/usr/bin/env python3
"""Export 《星火燎银河》 material into the GitHub working tree (repo/).
usage: export_xh.py EP [EP ...]
Copies series/xinghuo/, the series' reference images and tools; per episode: storyboard/ (JPEG), prompts/ (exact prompt sent),
clips/ (take a of each shot unless episodes/xhNN/picks.json says otherwise), alt/ (other takes), script.json."""
import glob, json, os, shutil, subprocess, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.join(ROOT, "repo")


def cp(src, dst):
    if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)


def cpv(src, dst, small=False):
    """Clips go into the repo re-encoded (the generator's originals stay local). Format-3 shots (1080p, ~80 Mbps) go in at 720p; the 1080p cut is on Releases."""
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run([f"{ROOT}/tools/ffmpeg", "-v", "error", "-y", "-i", src] + (["-vf", "scale=1280:720:flags=lanczos"] if small else []) + ["-c:v", "libx264", "-preset", "fast", "-crf", "24" if small else "22", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst], check=True)


def common():
    for f in glob.glob(f"{ROOT}/series/xinghuo/*.json") + glob.glob(f"{ROOT}/series/xinghuo/*.md") + glob.glob(f"{ROOT}/series/xinghuo/room/*") + glob.glob(f"{ROOT}/series/xinghuo/src/*.py") + glob.glob(f"{ROOT}/series/xinghuo/manju/*.md") + glob.glob(f"{ROOT}/series/xinghuo/manju/*/*.md"):
        cp(f, f"{REPO}/{os.path.relpath(f, ROOT)}")
    for f in glob.glob(f"{ROOT}/refs/*/xh_*.png") + glob.glob(f"{ROOT}/refs/voices/*.mp3") + [f"{ROOT}/refs/refs.json", f"{ROOT}/refs/jobs_xh.json", f"{ROOT}/refs/jobs_xh2.json"]:
        cp(f, f"{REPO}/{os.path.relpath(f, ROOT)}")
    cp(f"{ROOT}/refs/locations/xh_gate.png", f"{REPO}/refs/locations/xh_gate.png")
    for t in ("xh.py", "llm.py", "export_xh.py", "edit_xh.py", "edit_mj.py", "handbook_xh.py", "qc_xh.py", "gen_image.py"):
        if os.path.exists(f"{ROOT}/tools/{t}"): cp(f"{ROOT}/tools/{t}", f"{REPO}/tools/{t}")


def episode(n):
    name = f"xh{n:02d}"; d = json.load(open(f"{ROOT}/series/xinghuo/ep{n:02d}.json")); out = f"{REPO}/episodes/{name}"
    pf = f"{ROOT}/episodes/{name}/picks.json"; picks = json.load(open(pf)) if os.path.exists(pf) else {}
    k = 0; v3 = d.get("format") == 3
    for s in d["shots"]:
        best = picks.get(s["id"], "a"); best = best.get("take", "a") if isinstance(best, dict) else best
        for take in sorted(glob.glob(f"{ROOT}/episodes/{name}/video/{s['id']}_*.mp4")):
            key = os.path.basename(take)[:-4]
            assert os.path.getsize(take) < 95 * 2**20, take
            if key == f"{s['id']}_{best}":
                cpv(take, f"{out}/clips/{name}_{s['id']}.mp4", v3); k += 1
            else:
                cpv(take, f"{out}/alt/{name}_{key}.mp4", v3)
            st = f"{ROOT}/episodes/{name}/tasks/{key}.json"
            if os.path.exists(st):
                t = json.load(open(st)); os.makedirs(f"{out}/prompts", exist_ok=True)
                open(f"{out}/prompts/{name}_{key}.txt", "w").write(
                    f"# {name} {key}  workflow={t.get('workflow')}  duration={t.get('duration')}s  seed={t.get('seed')}\n# input images: {t.get('images')}\n# voice references: {t.get('audios', [])}\n\n{t.get('prompt','')}\n")
        fr = f"{ROOT}/episodes/{name}/storyboard/{s['id']}.png"; jpg = f"{out}/storyboard/{name}_{s['id']}.jpg"
        if os.path.exists(fr) and (not os.path.exists(jpg) or os.path.getmtime(jpg) < os.path.getmtime(fr)):
            os.makedirs(os.path.dirname(jpg), exist_ok=True); im = Image.open(fr).convert("RGB"); im.thumbnail((1600, 1600)); im.save(jpg, quality=86)
        sc = fr + ".json"
        if v3 and os.path.exists(sc):
            os.makedirs(f"{out}/prompts", exist_ok=True); j = json.load(open(sc))
            open(f"{out}/prompts/{name}_{s['id']}_frame.txt", "w").write(f"# {name} {s['id']} storyboard frame  inputs: {j.get('inputs')}\n\n{j.get('prompt', '')}\n")
    json.dump(d, open(f"{out}/script.json", "w"), ensure_ascii=False, indent=1)
    if os.path.exists(pf): cp(pf, f"{out}/picks.json")
    print(name, k, "/", len(d["shots"]), "clips", flush=True)


if __name__ == "__main__":
    common()
    for a in sys.argv[1:]: episode(int(a))
