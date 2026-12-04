#!/usr/bin/env python3
"""Cut one episode of 《星火燎银河》.

usage: edit_xh.py EP [--hd]      -> release/xinghuo/xhNN.mp4 (+ .srt, .edl.json) and web_media/xinghuo/xhNN-web.mp4

- clips run whole, in script order (the cuts inside a clip are the script's own time blocks); take a unless episodes/xhNN/picks.json
  names another take ({"s13": "b"}) or a trim ({"s13": {"take": "b", "ss": 0.4, "t": 9.5}})
- series and episode title fade in over the first clip (the first five seconds stay action, no title card in front)
- end card: next episode's title; its length fills the episode to 3:30
- score from the episode's "cues" (music/loops/<cue>.wav, looped, ducked under speech); gaps are deliberate silences
- subtitles: every line placed inside its own time block; written as .srt and muxed as a soft track
"""
import json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FF = os.path.join(ROOT, "tools", "ffmpeg")
HD = "--hd" in sys.argv
W, H = (1920, 1080) if HD else (1344, 768)
TARGET = 210.0
FONT_B = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Bold.otf")
FONT_R = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Regular.otf")
VENC = ["-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "24", "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


def run(args):
    return subprocess.run([FF, "-hide_banner"] + args, capture_output=True, text=True).stderr


def dur_of(p):
    h, m, s = run(["-i", p]).split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def mean_db(p):
    m = re.search(r"mean_volume: (-?[\d.]+)", run(["-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"]))
    return float(m.group(1)) if m else -60.0


def font(path, px):
    return ImageFont.truetype(path, int(px * W / 1344))


def title_png(out, n, title):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = W / 1344
    x, y = int(64 * u), int(H - 150 * u)
    d.rectangle([x, y, x + int(5 * u), y + int(86 * u)], fill=(233, 48, 36, 255))
    for dx, dy, col in ((2, 2, (0, 0, 0, 170)), (0, 0, (240, 239, 235, 255))):
        d.text((x + int(20 * u) + dx, y - int(6 * u) + dy), "星火燎银河", font=font(FONT_B, 44), fill=col)
        d.text((x + int(20 * u) + dx, y + int(54 * u) + dy), f"第 {n} 集  {title}", font=font(FONT_R, 24), fill=col)
    im.save(out)


def end_png(out, nxt, tagline):
    im = Image.new("RGB", (W, H), (10, 10, 10)); d = ImageDraw.Draw(im); u = W / 1344
    logo = os.path.join(ROOT, "assets", "logos", "anet-smiley.png")
    if os.path.exists(logo):
        lg = Image.open(logo).convert("RGBA"); lg.thumbnail((int(84 * u), int(84 * u))); im.paste(lg, ((W - lg.width) // 2, int(200 * u)), lg)
    def centre(txt, y, f, col):
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=col)
    if nxt:
        centre("下 集", int(322 * u), font(FONT_R, 22), (150, 150, 146))
        centre(nxt, int(362 * u), font(FONT_B, 44), (240, 239, 235))
    centre(tagline, int(470 * u), font(FONT_R, 24), (233, 48, 36))
    centre("同人作品 · 人物与情节原创 · 与《流浪地球》《战锤 40K》《星际争霸》权利方无关", int(H - 90 * u), font(FONT_R, 16), (120, 120, 116))
    im.save(out)


def ts(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    n = int(sys.argv[1]); name = f"xh{n:02d}"
    ep = json.load(open(f"{ROOT}/series/xinghuo/ep{n:02d}.json"))
    nf = f"{ROOT}/series/xinghuo/outline.json"; outline = json.load(open(nf))
    nxt = next((e["title"] for e in outline["episodes"] if e["no"] == n + 1), None)
    pf = f"{ROOT}/episodes/{name}/picks.json"; picks = json.load(open(pf)) if os.path.exists(pf) else {}
    sub = "video_hd" if HD else "video"
    os.makedirs(f"{ROOT}/release/xinghuo", exist_ok=True); os.makedirs(f"{ROOT}/web_media/xinghuo", exist_ok=True)
    out = f"{ROOT}/release/xinghuo/{name}{'-1080p' if HD else ''}.mp4"
    tmp = tempfile.mkdtemp(prefix="xh_", dir=f"{ROOT}/release/xinghuo")
    title_png(f"{tmp}/title.png", n, ep["title"])

    def seg(i_s):
        i, s = i_s
        o = picks.get(s["id"], "a"); o = {"take": o} if isinstance(o, str) else o
        src = f"{ROOT}/episodes/{name}/{sub}/{s['id']}_{o.get('take', 'a')}.mp4"
        d = dur_of(src); ss = o.get("ss", 0.04); t = o.get("t", d - ss - 0.06)
        talk = any(b.get("say") for b in s["beats"])
        gain = max(-10.0, min(12.0, (-20.0 if talk else -26.0) - mean_db(src)))
        vf = f"scale={W}:{H}:flags=lanczos,setsar=1,fps=24"
        af = f"volume={gain:.1f}dB,alimiter=limit=0.85,afade=t=in:d=0.06,afade=t=out:st={t - 0.1:.2f}:d=0.1"
        ins = ["-ss", f"{ss}", "-t", f"{t}", "-i", src]
        if i == 0:      # title over the first clip, 1.2s to 5.2s
            ins += ["-loop", "1", "-t", f"{t}", "-i", f"{tmp}/title.png"]
            fc = f"[0:v]{vf}[v0];[1:v]format=rgba,fade=t=in:st=1.2:d=0.6:alpha=1,fade=t=out:st=4.6:d=0.6:alpha=1[tt];[v0][tt]overlay=0:0:shortest=1[v]"
        else:
            fc = f"[0:v]{vf}[v]"
        if i == len(ep["shots"]) - 1:
            fc = fc[:-3] + f"[vx];[vx]fade=t=out:st={t - 0.5:.2f}:d=0.5[v]"
        dst = f"{tmp}/{s['id']}.mp4"
        subprocess.run([FF, "-y", "-loglevel", "error"] + ins + ["-filter_complex", fc + f";[0:a]{af}[a]", "-map", "[v]", "-map", "[a]"] + VENC + AENC + [dst], check=True)
        return {"id": s["id"], "src": os.path.relpath(src, ROOT), "ss": ss, "t": round(t, 2), "len": dur_of(dst), "gain_db": round(gain, 1)}

    with ThreadPoolExecutor(4) as ex:
        plans = list(ex.map(seg, enumerate(ep["shots"])))
    body = sum(p["len"] for p in plans)
    end_len = round(max(4.0, min(14.0, TARGET - body)), 2)
    end_png(f"{tmp}/end.png", nxt, outline["tagline"])
    subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-t", f"{end_len}", "-i", f"{tmp}/end.png", "-f", "lavfi", "-t", f"{end_len}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", f"scale={W}:{H},setsar=1,fps=24,fade=t=in:d=0.8,fade=t=out:st={end_len - 0.8}:d=0.8", "-shortest"] + VENC + AENC + [f"{tmp}/end.mp4"], check=True)
    open(f"{tmp}/list.txt", "w").write("".join(f"file '{tmp}/{p['id']}.mp4'\n" for p in plans) + f"file '{tmp}/end.mp4'\n")
    raw = f"{tmp}/raw.mp4"
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", raw], check=True)
    total = dur_of(raw)
    start, pos = {}, 0.0
    for p in plans:
        start[p["id"]] = pos; pos += p["len"]
    start["end"] = pos
    # subtitles: each line inside its own time block
    subs = []
    for s, p in zip(ep["shots"], plans):
        bs = s["beats"]
        for i, b in enumerate(bs):
            says = b.get("say") or []
            if not says: continue
            a0 = float(b["t"]) - p["ss"]; a1 = (float(bs[i + 1]["t"]) if i + 1 < len(bs) else s["dur"]) - p["ss"]
            a0 = max(0.0, a0) + 0.25; a1 = min(p["len"], a1) - 0.1
            k = sum(len(l) for _, l in says); a = a0
            for _, line in says:
                b1 = a + (a1 - a0) * len(line) / k
                subs.append((start[s["id"]] + a, start[s["id"]] + b1 - 0.06, line)); a = b1
    srt = out[:-4] + ".srt"
    open(srt, "w").write("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(subs, 1)))
    # score
    ins, fc, mus, k = ["-i", raw], [], [], 1
    for c in ep.get("cues", []):
        a = start[c["from"]] + c.get("offset", 0)
        b = min(total, (start[c["to"]] + (end_len if c["to"] == "end" else next(p["len"] for p in plans if p["id"] == c["to"]))) + c.get("tail", 0))
        L = b - a; ms = int(a * 1000); fi, fo = c.get("fade_in", 1.5), c.get("fade_out", 2.0)
        ins += ["-stream_loop", "-1", "-i", f"{ROOT}/music/loops/{c['cue']}.wav"]
        fc.append(f"[{k}:a]atrim=0:{L:.2f},asetpts=PTS-STARTPTS,volume={c.get('gain', -15)}dB,afade=t=in:d={fi},afade=t=out:st={max(0, L - fo):.2f}:d={fo},"
                  f"aformat=channel_layouts=stereo,aresample=48000,adelay={ms}|{ms}[m{k}]")
        mus.append(f"[m{k}]"); k += 1
    if mus:
        fc.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0:duration=longest,apad=whole_dur={total:.2f}[mraw]")
        fc.append("[0:a]asplit=2[sp1][sp2]")
        fc.append("[mraw][sp2]sidechaincompress=threshold=0.03:ratio=6:attack=80:release=700[mduck]")
        fc.append("[sp1][mduck]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[a]")
    else:
        fc.append("[0:a]alimiter=limit=0.89[a]")
    subprocess.run([FF, "-y", "-loglevel", "error"] + ins + ["-i", srt, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-map", f"{k}:0",
                    "-c:v", "copy"] + AENC + ["-c:s", "mov_text", "-metadata:s:s:0", "language=chi", "-t", f"{total:.2f}", "-movflags", "+faststart", out], check=True)
    json.dump({"episode": n, "shots": plans, "start": {a: round(b, 2) for a, b in start.items()}, "end_card": end_len, "cues": ep.get("cues", [])},
              open(out[:-4] + ".edl.json", "w"), ensure_ascii=False, indent=1)
    if not HD:
        web = f"{ROOT}/web_media/xinghuo/{name}-web.mp4"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", out, "-map", "0:v", "-map", "0:a", "-vf", "scale=1280:-2:flags=lanczos", "-c:v", "libx264", "-crf", "24", "-maxrate", "2600k", "-bufsize", "5200k",
                        "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", web], check=True)
        print("web", f"{os.path.getsize(web) / 1e6:.0f}MB")
    shutil.rmtree(tmp)
    print(name, len(plans), "clips", f"{dur_of(out):.1f}s", f"{os.path.getsize(out) / 1e6:.0f}MB", "subs:", len(subs), "end card:", end_len, flush=True)


if __name__ == "__main__":
    main()
