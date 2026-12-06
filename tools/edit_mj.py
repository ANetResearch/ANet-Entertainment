#!/usr/bin/env python3
"""Cut one format-3 episode of 《星火燎银河》 (one generated clip per storyboard shot, 1080p).

usage: edit_mj.py EP      -> release/xinghuo/xhNN.mp4 (+ .srt, .edl.json) and web_media/xinghuo/xhNN-web.mp4

- shots in script order; take a unless episodes/xhNN/picks.json says {"s13": "b"} or {"s13": {"take": "b", "ss": 0.4, "end": 3.9}}; {"s13": {"drop": true}} leaves a shot out, {"s13": {"mute": true}} silences its sound
- every shot is trimmed: speech times come from episodes/xhNN/qc.json (qc_xh.py); dead air before the first line and after the last line is cut,
  silent shots lose their last frames (the generator tends to settle there)
- cold open (episode "cold_open": a slice of a later shot), then a black title card; without a cold open the title fades over the first shot
- subtitles from the measured speech times; score from the episode's "cues", ducked under speech; end card with the next title
"""
import json, os, re, shutil, subprocess, sys, tempfile, difflib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FF = os.path.join(ROOT, "tools", "ffmpeg")
W, H = 1920, 1080
FONT_B = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Bold.otf")
FONT_R = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Regular.otf")
VENC = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "24", "-video_track_timescale", "12288"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
U = W / 1344
norm = lambda s: re.sub(r"[^一-鿿0-9A-Za-z]", "", s)


def run(args):
    return subprocess.run([FF, "-hide_banner"] + args, capture_output=True, text=True).stderr


def dur_of(p):
    h, m, s = run(["-i", p]).split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def mean_db(p, ss, t):
    m = re.search(r"mean_volume: (-?[\d.]+)", run(["-ss", f"{ss}", "-t", f"{t}", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"]))
    return float(m.group(1)) if m else -60.0


def font(path, px):
    return ImageFont.truetype(path, int(px * U))


def title_png(out, n, title, card=False):
    im = Image.new("RGBA", (W, H), (8, 8, 8, 255) if card else (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if card:
        f1, f2 = font(FONT_B, 72), font(FONT_R, 28)
        w1 = d.textlength("星火燎银河", font=f1); t2 = f"第 {n} 集  {title}"; w2 = d.textlength(t2, font=f2)
        y = int(H / 2 - 80 * U)
        d.rectangle([(W - w1) / 2 - int(26 * U), y + int(12 * U), (W - w1) / 2 - int(18 * U), y + int(92 * U)], fill=(233, 48, 36, 255))
        d.text(((W - w1) / 2, y), "星火燎银河", font=f1, fill=(240, 239, 235, 255))
        d.text(((W - w2) / 2, y + int(118 * U)), t2, font=f2, fill=(170, 170, 166, 255))
    else:
        x, y = int(64 * U), int(H - 150 * U)
        d.rectangle([x, y, x + int(5 * U), y + int(86 * U)], fill=(233, 48, 36, 255))
        for dx, dy, col in ((2, 2, (0, 0, 0, 170)), (0, 0, (240, 239, 235, 255))):
            d.text((x + int(20 * U) + dx, y - int(6 * U) + dy), "星火燎银河", font=font(FONT_B, 44), fill=col)
            d.text((x + int(20 * U) + dx, y + int(54 * U) + dy), f"第 {n} 集  {title}", font=font(FONT_R, 24), fill=col)
    im.save(out)


def end_png(out, nxt, tagline):
    im = Image.new("RGB", (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    logo = os.path.join(ROOT, "assets", "logos", "anet-smiley.png")
    if os.path.exists(logo):
        lg = Image.open(logo).convert("RGBA"); lg.thumbnail((int(84 * U), int(84 * U))); im.paste(lg, ((W - lg.width) // 2, int(200 * U)), lg)
    def centre(txt, y, f, col):
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col)
    if nxt:
        centre("下 集", int(322 * U), font(FONT_R, 22), (150, 150, 146))
        centre(nxt, int(362 * U), font(FONT_B, 44), (240, 239, 235))
    centre(tagline, int(470 * U), font(FONT_R, 24), (233, 48, 36))
    centre("同人作品 · 人物与情节原创 · 与《流浪地球》《战锤 40K》《星际争霸》权利方无关 · AI 生成内容", int(H - 90 * U), font(FONT_R, 16), (120, 120, 116))
    im.save(out)


def ts(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def speech_of(shot, q, d):
    """Scripted lines of a shot with measured times: [(text, start, end)]. Falls back to the scripted time blocks."""
    want = [(l, g["t"]) for g in shot["segs"] for _, l in g["say"]]
    if not want:
        return []
    got = [x for x in (q or {}).get("lines") or [] if isinstance(x.get("start"), (int, float)) and isinstance(x.get("end"), (int, float)) and x["end"] > x["start"]]
    if got:      # each scripted line to the transcribed line it resembles most; stray lines the generator added stay unmatched
        hit, used = [], set()
        for l, _ in want:
            c = [(difflib.SequenceMatcher(None, norm(l), norm(x.get("text", ""))).ratio(), i) for i, x in enumerate(got) if i not in used]
            r, i = max(c) if c else (0, -1)
            if r < 0.5:
                break
            used.add(i); hit.append((l, max(0.0, got[i]["start"]), min(d, got[i]["end"])))
        if len(hit) == len(want) and all(hit[k][1] <= hit[k + 1][1] for k in range(len(hit) - 1)):
            return hit
    if got and (q or {}).get("match", 0) >= 0.6:
        a, b = max(0.0, min(x["start"] for x in got)), min(d, max(x["end"] for x in got))
        tot = sum(len(norm(l)) for l, _ in want) or 1
        out, t = [], a
        if len(got) == len(want):
            return [(l, max(0.0, x["start"]), min(d, x["end"])) for (l, _), x in zip(want, got)]
        for l, _ in want:      # spread the scripted lines over the measured speech span
            e = t + (b - a) * len(norm(l)) / tot; out.append((l, t, e)); t = e
        return out
    return [(l, t0 + 0.3, min(d, t1) - 0.1) for l, (t0, t1) in want]


def main():
    n = int(sys.argv[1]); name = f"xh{n:02d}"
    ep = json.load(open(f"{ROOT}/series/xinghuo/ep{n:02d}.json"))
    outline = json.load(open(f"{ROOT}/series/xinghuo/outline.json"))
    nxt_f = f"{ROOT}/series/xinghuo/ep{n+1:02d}.json"
    nxt = json.load(open(nxt_f))["title"] if os.path.exists(nxt_f) and json.load(open(nxt_f)).get("format") == 3 else next((e["title"] for e in outline["episodes"] if e["no"] == n + 1), None)
    pf = f"{ROOT}/episodes/{name}/picks.json"; picks = json.load(open(pf)) if os.path.exists(pf) else {}
    qf = f"{ROOT}/episodes/{name}/qc.json"; qc = json.load(open(qf)) if os.path.exists(qf) else {}
    os.makedirs(f"{ROOT}/release/xinghuo", exist_ok=True); os.makedirs(f"{ROOT}/web_media/xinghuo", exist_ok=True)
    out = f"{ROOT}/release/xinghuo/{name}.mp4"
    tmp = tempfile.mkdtemp(prefix="xh_", dir=f"{ROOT}/release/xinghuo")
    cold = ep.get("cold_open")
    title_png(f"{tmp}/title.png", n, ep["title"], card=bool(cold))
    shots = [s for s in ep["shots"] if not (isinstance(picks.get(s["id"]), dict) and picks[s["id"]].get("drop"))]

    def plan(s):
        o = picks.get(s["id"], "a"); o = {"take": o} if isinstance(o, str) else o
        take = o.get("take", "a")
        src = f"{ROOT}/episodes/{name}/video/{s['id']}_{take}.mp4"
        d = dur_of(src)
        sp = speech_of(s, qc.get(f"{s['id']}_{take}"), d)
        if o.get("sub"):      # {"sub": [[start, end], ...]}: measured line times given by hand
            sp = [(l, x[0], x[1]) for (l, _, _), x in zip(sp, o["sub"])]
        ss, end = 0.04, d - 0.08
        if sp:
            first, last = sp[0][1], sp[-1][2]
            if s["segs"][0]["say"] and first > 1.1:
                ss = first - 0.6
            if s["segs"][-1]["say"] and end - last > 1.0:
                end = last + 0.7
        else:
            end = d - 0.35
        ss, end = o.get("ss", ss), o.get("end", end)
        return {"id": s["id"], "src": src, "take": take, "ss": round(ss, 2), "t": round(end - ss, 2), "speech": sp, "talk": bool(sp), "mute": bool(o.get("mute"))}

    plans = [plan(s) for s in shots]

    def render(i_p):
        i, p = i_p
        gain = max(-10.0, min(12.0, (-20.0 if p["talk"] else -25.0) - mean_db(p["src"], p["ss"], p["t"])))
        t = p["t"]
        vf = f"scale={W}:{H}:flags=lanczos,setsar=1,fps=24"
        if p["mute"]:
            gain = -90.0   # {"mute": true}: a silent shot where the generator added a voice; the score carries it
        af = f"volume={gain:.1f}dB,alimiter=limit=0.85,afade=t=in:d=0.04,afade=t=out:st={t - 0.08:.2f}:d=0.08"
        ins = ["-ss", f"{p['ss']}", "-t", f"{t}", "-i", p["src"]]
        if i == 0 and not cold:
            ins += ["-loop", "1", "-t", f"{t}", "-i", f"{tmp}/title.png"]
            fc = f"[0:v]{vf}[v0];[1:v]format=rgba,fade=t=in:st=0.8:d=0.5:alpha=1,fade=t=out:st={min(4.2, t - 0.6):.2f}:d=0.5:alpha=1[tt];[v0][tt]overlay=0:0:shortest=1[v]"
        else:
            fc = f"[0:v]{vf}[v]"
        if i == len(plans) - 1:
            fc = fc[:-3] + f"[vx];[vx]fade=t=out:st={t - 0.4:.2f}:d=0.4[v]"
        dst = f"{tmp}/{p['id']}.mp4"
        subprocess.run([FF, "-y", "-loglevel", "error"] + ins + ["-filter_complex", fc + f";[0:a]{af}[a]", "-map", "[v]", "-map", "[a]"] + VENC + AENC + [dst], check=True)
        p["len"] = dur_of(dst); p["gain_db"] = round(gain, 1)
        return p

    with ThreadPoolExecutor(4) as ex:
        plans = list(ex.map(render, enumerate(plans)))
    files, pos, start = [], 0.0, {}
    if cold:
        c = next(p for p in plans if p["id"] == cold["shot"]); a, b = cold["t"]
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", c["src"], "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps=24",
                        "-af", f"volume={c['gain_db'] + 2:.1f}dB,alimiter=limit=0.9,afade=t=in:d=0.05"] + VENC + AENC + [f"{tmp}/cold.mp4"], check=True)
        subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-t", "2.4", "-i", f"{tmp}/title.png", "-f", "lavfi", "-t", "2.4", "-i", "anullsrc=r=48000:cl=stereo",
                        "-vf", f"fps=24,fade=t=in:st=0.25:d=0.35,fade=t=out:st=2.0:d=0.4", "-shortest"] + VENC + AENC + [f"{tmp}/card.mp4"], check=True)
        for f in ("cold", "card"):
            files.append(f"{tmp}/{f}.mp4"); start[f] = pos; pos += dur_of(files[-1])
    for p in plans:
        files.append(f"{tmp}/{p['id']}.mp4"); start[p["id"]] = pos; pos += p["len"]
    start["end"] = pos
    end_len = 6.0
    end_png(f"{tmp}/end.png", nxt, outline["tagline"])
    subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-t", f"{end_len}", "-i", f"{tmp}/end.png", "-f", "lavfi", "-t", f"{end_len}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", f"scale={W}:{H},setsar=1,fps=24,fade=t=in:d=0.8,fade=t=out:st={end_len - 0.8}:d=0.8", "-shortest"] + VENC + AENC + [f"{tmp}/end.mp4"], check=True)
    files.append(f"{tmp}/end.mp4")
    open(f"{tmp}/list.txt", "w").write("".join(f"file '{f}'\n" for f in files))
    raw = f"{tmp}/raw.mp4"
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", raw], check=True)
    total = dur_of(raw)
    subs = []
    for p in plans:
        for line, a, b in p["speech"]:
            a, b = max(0.0, a - p["ss"] - 0.05), min(p["len"], b - p["ss"] + 0.25)
            if b - a < 0.5:
                b = min(p["len"], a + 0.9)
            if b > a:
                subs.append((start[p["id"]] + a, start[p["id"]] + b, line))
    subs.sort()
    for i in range(len(subs) - 1):
        if subs[i][1] > subs[i + 1][0] - 0.04:
            subs[i] = (subs[i][0], subs[i + 1][0] - 0.04, subs[i][2])
    srt = out[:-4] + ".srt"
    open(srt, "w").write("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(subs, 1)))
    ins, fc, mus, k = ["-i", raw], [], [], 1
    ids = [p["id"] for p in plans]
    def at(sid, end=False):
        if sid == "end":
            return start["end"] + (end_len if end else 0)
        if sid not in ids:      # dropped shot: use the next one that is left
            sid = next((x for x in ids if x > sid), ids[-1])
        return start[sid] + (next(p["len"] for p in plans if p["id"] == sid) if end else 0)
    for c in ep.get("cues", []):
        a = at(c["from"]) + c.get("offset", 0); b = min(total, at(c["to"], True) + c.get("tail", 0))
        L = b - a; ms = int(a * 1000); fi, fo = c.get("fade_in", 1.2), c.get("fade_out", 1.8)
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
    json.dump({"episode": n, "shots": [{"id": p["id"], "take": p["take"], "ss": p["ss"], "t": p["t"], "len": round(p["len"], 2), "gain_db": p["gain_db"]} for p in plans],
               "start": {a: round(b, 2) for a, b in start.items()}, "end_card": end_len, "cues": ep.get("cues", [])}, open(out[:-4] + ".edl.json", "w"), ensure_ascii=False, indent=1)
    web = f"{ROOT}/web_media/xinghuo/{name}-web.mp4"
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", out, "-map", "0:v", "-map", "0:a", "-vf", "scale=1280:-2:flags=lanczos", "-c:v", "libx264", "-crf", "24", "-maxrate", "2600k", "-bufsize", "5200k",
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", web], check=True)
    shutil.rmtree(tmp)
    raw_len = sum(dur_of(p["src"]) for p in plans)
    print(name, len(plans), "shots", f"{dur_of(out):.1f}s (raw {raw_len:.0f}s)", f"{os.path.getsize(out) / 1e6:.0f}MB", "web", f"{os.path.getsize(web) / 1e6:.0f}MB", "subs:", len(subs), flush=True)


if __name__ == "__main__":
    main()
