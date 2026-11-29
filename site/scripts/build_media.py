#!/usr/bin/env python3
"""Prepare the site's posters, subtitle tracks, comparison clips and catalogue facts.
Run from the production workspace (the directory that holds release/, episodes/, series/, compare/ and the repo checkout):
    python repo/site/scripts/build_media.py
Writes repo/site/public/media/** and repo/site/src/data/generated.json. Needs Pillow and imageio-ffmpeg."""
import io, json, os, re, shutil, subprocess, sys
from PIL import Image
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
W = os.getcwd(); SITE = f"{W}/repo/site"; PUB = f"{SITE}/public/media"
REL = "https://github.com/ANetResearch/ANet-Entertainment/releases/download"
RAW = "https://raw.githubusercontent.com/ANetResearch/ANet-Entertainment/main"


def img(src, dst, w, q=80, crop=None):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = (Image.open(io.BytesIO(src)) if isinstance(src, bytes) else Image.open(src)).convert("RGB")
    if crop:  # target aspect ratio, centre crop
        iw, ih = im.size; tw = min(iw, int(ih * crop)); th = min(ih, int(iw / crop))
        im = im.crop(((iw - tw) // 2, (ih - th) // 2, (iw + tw) // 2, (ih + th) // 2))
    im.thumbnail((w, w * 2)); im.save(dst, quality=q, optimize=True, progressive=True)


def frame(video, t):
    return subprocess.run([FF, "-v", "0", "-ss", str(t), "-i", video, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout


def dur(video):
    e = subprocess.run([FF, "-hide_banner", "-i", video], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e); return round(int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]))


def vtt(srt, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    s = open(srt, encoding="utf-8").read().replace("\r", "")
    s = re.sub(r"(\d\d:\d\d:\d\d),(\d\d\d)", r"\1.\2", s)
    open(dst, "w", encoding="utf-8").write("WEBVTT\n\n" + s.strip() + "\n")


def git(path):
    return subprocess.run(["git", "-C", f"{W}/repo", "show", f"origin/main:{path}"], capture_output=True).stdout


out = {}
# ── 未熄 short film ──
sb = f"{W}/episodes/ep14/storyboard"
img(f"{sb}/s19.png", f"{PUB}/weixi/hero.jpg", 1920, 78, crop=16 / 9)
img(f"{sb}/s12.png", f"{PUB}/weixi/poster.jpg", 960, 80, crop=16 / 9)
for i, s in enumerate(["s03", "s34", "s43", "s72", "s77", "s82"]): img(f"{sb}/{s}.png", f"{PUB}/weixi/still{i + 1}.jpg", 960, 78, crop=16 / 9)
vtt(f"{W}/release/weixi-short-film-v3.srt", f"{PUB}/weixi/weixi-v3.zh.vtt")
if os.path.exists(f"{W}/web_media/weixi-v3-web.mp4"): shutil.copy(f"{W}/web_media/weixi-v3-web.mp4", f"{PUB}/weixi/weixi-v3-web.mp4")
ep14 = json.load(open(f"{W}/series/ep14.json"))
acts = []
for s in ep14["shots"]:
    if not acts or acts[-1]["name"] != s["act"]: acts.append({"name": s["act"], "shots": 0, "seconds": 0})
    acts[-1]["shots"] += 1; acts[-1]["seconds"] += s["dur"]
out["weixi"] = {"seconds": dur(f"{W}/release/weixi-short-film-v3.mp4"), "shots": len(ep14["shots"]), "acts": acts,
                "size_mb": round(os.path.getsize(f"{W}/release/weixi-short-film-v3.mp4") / 1e6)}
# ── series ──
eps = []
for n in range(1, 13):
    d = json.load(open(f"{W}/series/ep{n:02d}.json")); v = f"{W}/release/ep{n:02d}.mp4"
    img(frame(v, 21), f"{PUB}/series/ep{n:02d}.jpg", 640, 76, crop=16 / 9)
    has = os.path.exists(f"{W}/release/ep{n:02d}.srt")
    if has: vtt(f"{W}/release/ep{n:02d}.srt", f"{PUB}/series/ep{n:02d}.zh.vtt")
    eps.append({"n": n, "title": d["title"], "concept": d["concept"].split("：")[0], "logline": d["logline"], "seconds": dur(v), "shots": len(d["shots"]),
                "size_mb": round(os.path.getsize(v) / 1e6), "src": f"{REL}/series-v1/ep{n:02d}.mp4", "poster": f"media/series/ep{n:02d}.jpg",
                "subtitles": f"media/series/ep{n:02d}.zh.vtt" if has else None})
img(frame(f"{W}/release/ep09.mp4", 40), f"{PUB}/series/poster.jpg", 960, 80, crop=16 / 9)
out["series"] = {"episodes": eps, "seconds": sum(e["seconds"] for e in eps), "shots": sum(e["shots"] for e in eps)}
# ── special 第一页 (made in another workspace: read from the repo) ──
sp = json.loads(git("series/sp01.json"))
img(git("episodes/sp01/storyboard/sp01_s05.jpg"), f"{PUB}/sp01/poster.jpg", 960, 80, crop=16 / 9)
out["sp01"] = {"shots": len(sp["shots"]), "seconds": round(sum(s["dur"] for s in sp["shots"])), "src": f"{RAW}/episodes/sp01/sp01-roughcut.mp4"}
# ── lab: zm_u24 vs adl_int8 ──
m = json.load(open(f"{W}/lab/zm_u24/metrics.json")); lab = []
for sid, r in m.items():
    st = json.load(open(f"{W}/lab/zm_u24/ep14_{sid}.json")); base = json.load(open(f"{W}/episodes/ep14/tasks/{sid}_a.json"))
    shot = next(s for s in ep14["shots"] if s["id"] == sid)
    os.makedirs(f"{PUB}/lab/zm_u24", exist_ok=True)
    shutil.copy(f"{W}/{st['baseline_video']}", f"{PUB}/lab/zm_u24/{sid}_int8.mp4"); shutil.copy(f"{W}/lab/zm_u24/ep14_{sid}.mp4", f"{PUB}/lab/zm_u24/{sid}_u24.mp4")
    img(frame(f"{W}/lab/zm_u24/ep14_{sid}.mp4", 4), f"{PUB}/lab/zm_u24/{sid}_u24.jpg", 1344, 86); img(frame(f"{W}/{st['baseline_video']}", 4), f"{PUB}/lab/zm_u24/{sid}_int8.jpg", 1344, 86)
    lab.append({"id": sid, "what": shot["video"].split("。")[1] if "。" in shot["video"] else shot["video"], "design": shot.get("design", ""), "seconds": st["duration"], "seed": st["seed"],
                "images": len(st["images"]), "prompt_chars": len(st["prompt"]), "request_sha256": st["request_sha256"],
                "int8": {**r["adl_int8"], "gen_seconds": base["gen_seconds"], "cost": base["cost"], "task_id": base["task_id"]},
                "u24": {**r["zm_u24"], "gen_seconds": st["gen_seconds"], "cost": st["cost"], "task_id": st["task_id"]}})
img(frame(f"{W}/lab/zm_u24/ep14_s05.mp4", 5), f"{PUB}/lab/zm_u24/poster.jpg", 960, 82, crop=16 / 9)
out["lab_zm_u24"] = lab
os.makedirs(f"{SITE}/src/data", exist_ok=True)
json.dump(out, open(f"{SITE}/src/data/generated.json", "w"), ensure_ascii=False, indent=1)
print("media", round(sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(PUB) for f in fs) / 1e6), "MB;", "series", out["series"]["seconds"], "s; film", out["weixi"])
