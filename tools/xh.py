#!/usr/bin/env python3
"""Pipeline for the serial 《星火燎银河》 (series/xinghuo/epNN.json -> episodes/xhNN/).

  xh.py frames EP [--only s01,..] [--workers N] [--force]     storyboard frames (gravitex image model)
  xh.py videos EP [--takes a] [--only s01,..] [--workers N] [--dry] [--hd]   clips on AutoDL MiniMax H3
  xh.py stills EP                                              one still per clip from the picked take (format 2)
  xh.py status

A clip may hold several shots: each entry of shot["beats"] is one time block with its own camera,
action and lines.  --hd uses the 1080p workflow (config autodl_xh.workflow_hd) and writes to video_hd/.
"""
import argparse, json, os, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P     # data_uri, ledger and the REFS table are shared with the older titles

ROOT = P.ROOT
AD = P.CFG["autodl_xh"]          # {base, workflow, workflow_hd, token, price_per_sec, price_per_sec_hd, budget_cny}
REFS = P.REFS
lock = threading.Lock()

ST = (" A frame from a big-budget live-action science-fiction war epic, photographed for real (not concept art, not a game render, not an illustration): "
      "large-format digital cinema camera, crisp sharp focus on the subject with fine micro-detail, subtle film grain, deep blacks, cold blue-white ice-world "
      "light set against warm ember-orange and candle-gold practical light, volumetric haze, strong graphic composition with clear foreground, midground and "
      "background, monumental scale where described, tactile wear, soot and scratches on every surface. Show ONLY the people and objects described, never add an "
      "extra person. Keep every person, robot, machine, ship and place consistent with the supplied reference images (identity, costume, design). "
      "16:9 frame. No captions, no subtitles, no watermark, no legible text anywhere.")
LOOK = ("a shot from a big-budget live-action science-fiction war epic photographed for real: large-format cinema camera, crisp sharp focus on the subject from the "
        "first frame to the last with fine detail in faces, armour and machinery, no smeary motion blur, no focus hunting, subtle film grain, deep blacks, cold "
        "blue-white light against warm ember-orange and candle-gold, volumetric haze, deliberate composed framing, physically real weight and impact, restrained "
        "truthful acting with small readable facial changes (eyes, eyelids, jaw, breath), never cartoonish; faces, costumes and designs stay identical for the whole clip; "
        "no hard subtitles, no burned-in captions, no overlay logo/watermark/platform bugs, no on-screen text, no extra people.")
SPEAKER = {
    "amu": "Amu (calm, restrained male voice, early thirties, short dry sentences)",
    "xiaoman": "Xiaoman (young male voice, quick and excitable)",
    "xiaoman_radio": "Xiaoman (young male voice, quick and excitable, heard thin and distorted through a small radio speaker; he is not in the picture)",
    "xing": "Governor Xing (middle-aged female voice, steady and composed)",
    "moss": "MOSS (calm, emotionless synthetic male voice coming from a loudspeaker)",
    "moss_radio": "MOSS (calm, emotionless synthetic male voice, heard through a small radio speaker; it is not in the picture)",
    "cassius": "Captain Cassius (very deep, gravelly, solemn male voice, slow and formal)",
    "cassius_vox": "Captain Cassius (very deep, gravelly male voice, heard crackling through a brass speaking horn; he is not in the picture)",
    "vela": "Inquisitor Vela (cold, low, precise female voice, quiet and unhurried)",
    "hex": "Magos Hex (flat metallic male voice through a brass respirator, with a faint electronic buzz)",
    "armor": "the armour's machine spirit (very deep, slow, resonant synthetic voice from the small speaker grille on the armour's collar; no human mouth moves)",
    "zero": "Zero the Iron Man (immense, calm, deep resonant synthetic voice that seems to come from the giant's chest; no mouth moves)",
    "apoth": "the Apothecary (deep male voice filtered through a sealed helmet speaker)",
    "trooper": "a helmeted warrior (deep male voice filtered through a sealed helmet speaker)",
    "ship": "the warship's machine spirit (a vast, slow whisper of many layered synthetic voices from the console speaker)",
    "emperor": "a dry, ancient, barely audible male whisper that seems to come from everywhere at once; no mouth moves",
    "custodian": "the golden guardian (deep, measured male voice from inside a sealed helmet)",
}
HOW = {"character": "face, build, outfit and design retained; only pose and expression change.",
       "location": "environment, lighting and layout retained as the location.",
       "prop": "shape and surface details retained as the prop.",
       "logo": "shape and colours retained exactly as an in-world mark."}


def load_ep(ep):
    n = int(ep)
    return f"xh{n:02d}", json.load(open(os.path.join(ROOT, "series", "xinghuo", f"ep{n:02d}.json"))), os.path.join(ROOT, "episodes", f"xh{n:02d}")


def cmd_frames(a):
    name, ep, out = load_ep(a.ep)
    jobs = []
    for s in ep["shots"]:
        rs = [r for r in s.get("frame_refs", s["refs"]) if r in REFS][:4]
        legend = "; ".join(f"reference image {i+1} = {REFS[r]['en_name']}" for i, r in enumerate(rs))
        prompt = (s.get("frame_safe") or s["frame"]).strip() + " Layout: " + s["blocking"].strip() + (f" ({legend})" if legend else "") + ST
        jobs.append({"id": s["id"], "out": f"episodes/{name}/storyboard/{s['id']}.png", "prompt": prompt, "inputs": [REFS[r]["file"] for r in rs]})
    os.makedirs(out, exist_ok=True)
    jf = os.path.join(out, "storyboard_jobs.json")
    json.dump(jobs, open(jf, "w"), ensure_ascii=False, indent=1)
    cmd = [sys.executable, os.path.join(ROOT, "tools", "gen_image.py"), jf, "--workers", str(a.workers)]
    if a.only:
        cmd += ["--only", a.only]
    if a.force:
        cmd += ["--force"]
    os.execv(sys.executable, cmd)


def build_prompt(shot):
    dur = int(shot["dur"])
    refs = [r for r in shot["refs"] if r in REFS][:5]
    subj = [f"<Subject 1> is the storyboard keyframe of this clip from <Picture 1>, serving as the first frame: it locks the opening composition, the "
            f"positions of people and objects, the left/right sides and the direction of light; the still pose is not copied through the clip. {shot['frame'].strip()}"]
    ret = ["<Subject 1> (first frame of the clip): fully_preserved — composition, environment, lighting and layout retained as the opening frame."]
    for i, r in enumerate(refs):
        ref = REFS[r]
        subj.append(f"<Subject {i+2}> is {ref['en_name']} from <Picture {i+2}>, serving as {ref['role']}. {ref['en']}")
        ret.append(f"<Subject {i+2}> (appears in this clip): fully_preserved — {HOW[ref['kind']]}")
    beats = shot["beats"]
    lines, said_any, last_line = [], False, None
    for i, b in enumerate(beats):
        t1 = beats[i + 1]["t"] if i + 1 < len(beats) else dur
        txt = f"[Shot {i+1}] {float(b['t']):.1f}s to {float(t1):.1f}s. Camera: {b['cam'].strip()}. Action: {b['act'].strip()}"
        for who, line in b.get("say", []):
            txt += f" {SPEAKER[who]} says, <d>[Chinese] {line}</d>;"
            said_any, last_line = True, line
        if not b.get("say"):
            txt += " Nobody speaks in this shot."
        lines.append(txt)
    n = len(beats)
    cut = (f"The clip contains {n} shots joined by hard cuts at the times given; each shot does one thing only. " if n > 1
           else "A single continuous take with no cut. ")
    tail = (f"Every line is spoken once, in Mandarin Chinese, at a natural unhurried pace with the lips in sync, and completed in full; the last words heard are “{last_line[-8:]}”; "
            "after that nobody speaks. " if said_any else
            "No character speaks any line in this clip; any crowd sound is indistinct, unintelligible Mandarin walla only. ")
    return "\n".join([
        "subject_definitions:", *subj, "",
        "summary:", shot.get("summary") or (beats[0]["act"].strip() + (" ... " + beats[-1]["act"].strip() if n > 1 else "")), "",
        "retention_analysis:", *ret, "",
        "detailed_description:",
        f"16:9 horizontal, single clip {dur}.0s, 24fps, {LOOK}",
        f"Blocking lock: {shot['blocking'].strip()} These left/right sides never swap. " + cut,
        *lines,
        tail + f"Mood: {shot['mood']}. End state: {shot['end'].strip()} Hold the last frame.", "",
        "overall_soundscape:", shot["sound"].strip().rstrip(".") + "; production sound and synchronised effects only, dry and unscored: strictly no background music, "
        "no score, no choir singing, no synth pad, no strings, no piano, no drums. Sound effects never cover the dialogue.", "",
        "non_diegetic_music:", "N/A (none: unscored production sound only)"])


# ---------- format 2: reference pictures only (location, people, props), timed shots with camera moves, voice references ----------
SUBJ = json.load(open(os.path.join(ROOT, "series", "xinghuo", "subjects.json")))
VOICE = {  # who -> (name used in the prompt, voice reference file key or None, how it is heard)
    "amu": ("Amu", "amu", ""),
    "xiaoman": ("Xiaoman", "xiaoman", ""),
    "xiaoman_radio": ("Xiaoman (off screen)", "xiaoman", "heard thin and distorted from the small radio on Amu's shoulder; Xiaoman is not in the picture and nobody on screen moves their lips"),
    "xing": ("Governor Xing", None, "a steady, composed middle-aged female voice"),
    "moss": ("MOSS", "moss", "from the terminal's loudspeaker, no mouth moves"),
    "moss_radio": ("MOSS (off screen)", "moss", "a calm emotionless synthetic voice from the small radio on Amu's shoulder; nobody on screen moves their lips"),
    "cassius": ("Captain Cassius", "cassius", ""),
    "vela": ("Inquisitor Vela", "vela", ""),
    "cassius_vox": ("Captain Cassius (off screen)", "cassius", "crackling through a brass speaking horn; he is not in the picture and nobody on screen moves their lips"),
    "hex": ("Magos Hex", "hex", "flat and metallic through the brass respirator, no mouth moves"),
    "armor": ("The armour's machine spirit", None, "a very deep, slow, resonant synthetic voice from the small speaker grille on the armour's collar; no human mouth moves"),
    "zero": ("Zero", "zero", "immense and calm, from the giant's chest; no mouth moves"),
    "ship": ("The warship's machine spirit", None, "a vast slow whisper of many layered synthetic voices from the console speaker"),
    "emperor": ("A voice", None, "a dry, ancient, barely audible male whisper that seems to come from everywhere; no mouth moves"),
    "apoth": ("The Apothecary", None, "a deep male voice filtered through a sealed helmet speaker"),
    "trooper": ("A helmeted warrior", None, "a deep male voice filtered through a sealed helmet speaker"),
    "custodian": ("The golden guardian", None, "a deep, measured male voice from inside a sealed helmet"),
}
RET = {"location": "environment, lighting and layout retained as the location.",
       "character": "face, build, outfit, armour and design retained; only pose and expression change.",
       "prop": "shape, proportions and surface details retained as the prop."}
HEAD = ("8K hyper-realistic live-action science-fiction war epic texture, large-format cinema camera, cinematic camera movement in every shot, shallow depth of field, "
        "cold blue-white ice light against warm ember-orange and candle-gold practicals, volumetric haze, real skin texture, real metal with soot and scratches, "
        "physically real weight and impact, restrained truthful acting; no hard subtitles, no burned-in captions, no logo/watermark/platform bugs, no on-screen text, "
        "no color noise or excessive flares, no extra people beyond those described.")


def pacing(b, t1):
    if b.get("pace"):
        return b["pace"]
    slot = t1 - b["t"]
    n = sum(len(re.sub(r"[，。！？…—、“”：； ]", "", l)) for _, l in b.get("say", []))
    if not n:
        return f"original speed — {slot:.1f}s of action at real speed with physical weight, nothing rushed, no slow motion"
    need = n / 4.3 + 0.4 * len(b["say"])
    if need > slot * 0.9:
        return f"slightly compressed — {need:.2f}s of lines in {slot:.2f}s: action slightly lifted, lines brisk but every syllable clear, about 5 characters per second"
    if need < slot * 0.6:
        return f"slightly stretched — {need:.2f}s of lines in {slot:.2f}s: add breath before and between lines, play the action fully, do not slow the speech"
    return f"original speed — {need:.2f}s of lines in {slot:.2f}s: action at real speed, lines at a normal 4.3 characters per second"


def build_prompt2(shot):
    """Returns (prompt, image files, audio files). Picture 1 is the location, then people, then props."""
    import re as _re
    dur = int(shot["dur"])
    ids = [shot["loc"]] + [k for k, _ in shot["subj"]]
    notes = [shot["lock"]] + [n for _, n in shot["subj"]]
    assert len(ids) <= 6, shot["id"]
    beats = shot["beats"]
    auds = []
    for b in beats:
        for who, _ in b.get("say", []):
            k = VOICE[who][1]
            if k and k not in auds and len(auds) < 3:
                auds.append(k)
    subj, ret = [], []
    for i, (k, note) in enumerate(zip(ids, notes)):
        sd, kind = SUBJ[k], REFS[k]["kind"]
        subj.append(f"<Subject {i+1}> is {sd['name']} from <Picture {i+1}>, serving as {sd['role']}. {sd['def']} {note}".strip())
        where = "appears in all shots of this clip" if i == 0 else "appears in this clip"
        ret.append(f"<Subject {i+1}> ({where}): fully_preserved — {RET[kind]}")
    lines, first, last = [], None, None
    for i, b in enumerate(beats):
        t1 = beats[i + 1]["t"] if i + 1 < len(beats) else dur
        txt = (f"[Shot {i+1}] At {float(b['t']):.1f}s, cut to {b['size']}, {b['move']}; pacing: {pacing(b, t1)}. {b['block']} "
               f"Start: {b['start']} Middle: {b['mid']} End: {b['end']} Mood: {b['mood']}. Blur: {b['blur']}")
        for who, line in b.get("say", []):
            name, key, how = VOICE[who]
            v = f"voice follows <Audio {auds.index(key)+1}>" if key in auds else "voice"
            v += (", " if key in auds else ": ") + how if how else ""
            txt += f" {name} says, <d>[Chinese] {line}</d>; {v}"
            first = first or (name, line)
            last = (name, line)
        if not b.get("say"):
            txt += " Nobody speaks in this shot."
        if i == len(beats) - 1:
            if last:
                txt += f" Final line of this clip: end on \"{last[1]}\", complete the whole sentence, no cut-off; after it nobody speaks."
            txt += f" Final frame: {shot['final']} Hold the last frame."
        lines.append(txt)
    summ = shot["summary"].strip()
    if first:
        summ += f" {first[0]} opens with \"{first[1]}\" The clip ends on \"{last[1]}\" with the whole sentence completed, no cut-off;"
    else:
        summ += " Nobody speaks in this clip;"
    summ += f" final frame: {shot['final']}"
    sound = shot["sound"].strip().rstrip(".") + ("; every line is spoken once in Mandarin Chinese with the lips in sync" if first else "; no speech, no voices") + "; no background music."
    prompt = "\n".join(["subject_definitions:", *subj, "", "summary:", summ, "", "retention_analysis:", *ret, "",
                        "detailed_description:", f"16:9 horizontal, single clip {dur}.0s, 24fps, {HEAD}", *lines, "",
                        "overall_soundscape:", sound, "", "non_diegetic_music:", "N/A"])
    return prompt, [REFS[k]["file"] for k in ids], [f"refs/voices/{k}.mp3" for k in auds]


def audio_uri(rel):
    import base64
    return "data:audio/mpeg;base64," + base64.b64encode(open(os.path.join(ROOT, rel), "rb").read()).decode()


def data_uri(rel, width, q):
    """JPEG data URI of a project image, downscaled to `width` (cached). The storyboard frame goes up at full clip width,
    identity references smaller: they only carry faces, costumes and designs."""
    import base64, hashlib
    from PIL import Image
    src = os.path.join(ROOT, rel)
    key = hashlib.md5(f"{rel}{os.path.getmtime(src)}{width}{q}".encode()).hexdigest()
    cache = os.path.join(ROOT, ".cache", key + ".jpg")
    if not os.path.exists(cache):
        im = Image.open(src).convert("RGB")
        im.thumbnail((width, width))
        im.save(cache, quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(open(cache, "rb").read()).decode()


def spent():
    done, open_t = 0.0, {}
    if os.path.exists(P.LEDGER):
        for line in open(P.LEDGER):
            r = json.loads(line)
            if not str(r.get("shot", "")).startswith("xh"):
                continue
            if r.get("event") == "submit":
                open_t[r["task_id"]] = r["cny"]
            else:
                open_t.pop(r.get("task_id"), None)
                done += float(r.get("cost") or 0)
    return done, sum(open_t.values())


def api(method, url, **kw):
    err = None
    for attempt in range(6):
        try:
            return requests.request(method, url, headers={"Authorization": AD["token"], "Content-Type": "application/json"}, timeout=180, **kw).json()
        except Exception as e:
            err = e
            time.sleep(5 + 5 * attempt)
    raise RuntimeError(f"api failed: {err!r}")


def run_take(name, out, shot, take, dry=False, hd=False):
    sub = "video_hd" if hd else "video"
    tag = f"{name}/{shot['id']}_{take}" + ("_hd" if hd else "")
    mp4 = os.path.join(out, sub, f"{shot['id']}_{take}.mp4")
    state_f = os.path.join(out, "tasks_hd" if hd else "tasks", f"{shot['id']}_{take}.json")
    if os.path.exists(mp4):
        return tag, "skip"
    v2 = "loc" in shot
    frame = f"episodes/{name}/storyboard/{shot['id']}.png"
    if not v2 and not os.path.exists(os.path.join(ROOT, frame)):
        return tag, "NO_FRAME"
    os.makedirs(os.path.dirname(mp4), exist_ok=True)
    os.makedirs(os.path.dirname(state_f), exist_ok=True)
    state = json.load(open(state_f)) if os.path.exists(state_f) else {}
    wf = AD["workflow_hd"] if hd else AD["workflow"]
    price = AD["price_per_sec_hd"] if hd else AD["price_per_sec"]
    if not state.get("task_id") or state.get("status") == "FAILED":
        import random
        seed = random.Random(f"{tag}/{state.get('retries', 0)}").randint(1, 2**31 - 1)
        audios = []
        if v2:
            prompt, images, audios = build_prompt2(shot)
            refs = [shot["loc"]] + [k for k, _ in shot["subj"]]
        else:
            prompt = build_prompt(shot)
            refs = [r for r in shot["refs"] if r in REFS][:5]
            images = [frame] + [REFS[r]["file"] for r in refs]
        dur = int(shot["dur"])
        if dry:
            return tag, f"DRY {dur}s imgs={len(images)} auds={audios} {refs} chars={len(prompt)}\n{prompt}\n"
        cny = round(dur * price, 3)
        hold = "hold-" + tag
        with lock:
            done, pending = spent()
            if done + pending + cny > AD["budget_cny"]:
                return tag, f"BUDGET_STOP spent={done:.2f} pending={pending:.2f}"
            P.ledger_add({"event": "submit", "task_id": hold, "shot": tag, "seconds": dur, "cny": cny, "ts": time.strftime("%F %T")})
        body = {"prompt": prompt, "duration": dur, "resolution": "1080p横" if hd else "768p横", "seed": seed}
        for i, p in enumerate(images):
            body[f"ref_image_{i}"] = data_uri(p, 1344, 86) if i == 0 else data_uri(p, 1024, 82)
        for i, p in enumerate(audios):
            body[f"ref_audio_{i}"] = audio_uri(p)
        try:
            # one attempt only: a POST that timed out may still have created (and billed) a task
            d = requests.post(f"{AD['base']}/{wf}", headers={"Authorization": AD["token"], "Content-Type": "application/json"},
                              data=json.dumps(body), timeout=900).json()
        except Exception as e:
            d = {"code": "Exception", "msg": repr(e)[:200]}
        ok = d.get("code") == "Success"
        P.ledger_add({"task_id": hold, "shot": tag, "cost": 0, "status": "HOLD_RELEASED"})
        if not ok:
            return tag, f"SUBMIT_FAIL {json.dumps(d, ensure_ascii=False)[:300]}"
        tid = d["data"]["task_id"]
        P.ledger_add({"event": "submit", "task_id": tid, "shot": tag, "seconds": dur, "cny": cny, "ts": time.strftime("%F %T")})
        state = {"task_id": tid, "shot": tag, "take": take, "workflow": wf, "duration": dur, "seed": seed, "images": images, "audios": audios, "ref_ids": refs,
                 "prompt": prompt, "status": "QUEUED", "submitted": time.strftime("%F %T"),
                 "retries": state.get("retries", 0) + (1 if state.get("status") == "FAILED" else 0)}
        json.dump(state, open(state_f, "w"), ensure_ascii=False, indent=1)
    tid = state["task_id"]
    t0 = time.time()
    while True:
        time.sleep(12)
        d = api("GET", f"{AD['base']}/result/{tid}")
        data = d.get("data") or {}
        st = str(data.get("status", "")).upper()
        if st in ("SUCCESS", "COMPLETED"):
            url = next((r["url"] for r in data.get("results", []) if r.get("type") == "video"), None)
            raw = requests.get(url, timeout=600).content
            with open(mp4 + ".part", "wb") as f:
                f.write(raw)
            os.replace(mp4 + ".part", mp4)
            cost = data.get("cost")
            cost = float(cost) if cost not in (None, "") else state["duration"] * price
            state.update(status="SUCCESS", cost=cost, gen_seconds=data.get("duration"), finished=data.get("finished_at"), video=os.path.relpath(mp4, ROOT))
            json.dump(state, open(state_f, "w"), ensure_ascii=False, indent=1)
            P.ledger_add({"task_id": tid, "shot": tag, "seconds": state["duration"], "cost": cost, "status": "SUCCESS", "ts": time.strftime("%F %T")})
            return tag, f"ok cost={cost} gen={data.get('duration')}s"
        if st in ("FAILED", "FAIL", "ERROR", "CANCELLED"):
            state.update(status="FAILED", error=json.dumps(d, ensure_ascii=False)[:600], cost=data.get("cost"))
            json.dump(state, open(state_f, "w"), ensure_ascii=False, indent=1)
            P.ledger_add({"task_id": tid, "shot": tag, "seconds": state["duration"], "cost": float(data.get("cost") or 0), "status": "FAILED", "ts": time.strftime("%F %T")})
            return tag, f"FAILED {d.get('msg')} {json.dumps(data, ensure_ascii=False)[:200]}"
        if time.time() - t0 > 3600:
            return tag, "TIMEOUT (still open, rerun to resume polling)"


def cmd_videos(a):
    name, ep, out = load_ep(a.ep)
    only = set(a.only.split(",")) if a.only else None
    work = [(s, t) for s in ep["shots"] if not only or s["id"] in only for t in a.takes.split(",")]
    with ThreadPoolExecutor(a.workers) as ex:
        for f in [ex.submit(run_take, name, out, s, t, a.dry, a.hd) for s, t in work]:
            tag, st = f.result()
            print(time.strftime("%T"), tag, st, flush=True)
    done, pending = spent()
    print(f"xinghuo spent ¥{done:.2f}, pending ¥{pending:.2f}, budget ¥{AD['budget_cny']}", flush=True)


def cmd_stills(a):
    """Format 2 has no storyboard frames: grab one still per clip from the picked take (used by the site and the export)."""
    import subprocess
    name, ep, out = load_ep(a.ep)
    pf = os.path.join(out, "picks.json"); picks = json.load(open(pf)) if os.path.exists(pf) else {}
    os.makedirs(os.path.join(out, "storyboard"), exist_ok=True)
    for s in ep["shots"]:
        mp4 = os.path.join(out, "video", f"{s['id']}_{picks.get(s['id'], 'a')}.mp4")
        if not os.path.exists(mp4):
            print("missing", mp4); continue
        t = ep.get("poster_t", 1.5) if s["id"] == ep.get("poster") else s.get("still_t", min(1.5, s["dur"] / 2))
        subprocess.run([os.path.join(ROOT, "tools", "ffmpeg"), "-v", "error", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1",
                        os.path.join(out, "storyboard", f"{s['id']}.png")], check=True)
    print(name, "stills done")


def cmd_status(a):
    done, pending = spent()
    print(f"xinghuo spent ¥{done:.2f}, pending ¥{pending:.2f}, budget ¥{AD['budget_cny']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("frames"); p.add_argument("ep"); p.add_argument("--workers", type=int, default=8)
    p.add_argument("--only", default=""); p.add_argument("--force", action="store_true"); p.set_defaults(fn=cmd_frames)
    p = sub.add_parser("videos"); p.add_argument("ep"); p.add_argument("--takes", default="a"); p.add_argument("--workers", type=int, default=6)
    p.add_argument("--only", default=""); p.add_argument("--dry", action="store_true"); p.add_argument("--hd", action="store_true"); p.set_defaults(fn=cmd_videos)
    p = sub.add_parser("stills"); p.add_argument("ep"); p.set_defaults(fn=cmd_stills)
    p = sub.add_parser("status"); p.set_defaults(fn=cmd_status)
    a = ap.parse_args()
    a.fn(a)
