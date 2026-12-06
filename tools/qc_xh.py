#!/usr/bin/env python3
"""QC for 《星火燎银河》 clips: transcribe each clip and compare with the scripted lines.
usage: qc_xh.py EP [--only s01,..] [--take a]  -> episodes/xhNN/qc.json and a printed list of clips to look at"""
import base64, difflib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import requests
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(f"{ROOT}/tools/config.json"))["gravitex"]
FF = f"{ROOT}/tools/ffmpeg"
ASK = ("Listen to this audio clip from a film shot. Reply with JSON only: {\"speech\": \"exact transcript of all spoken words in the original language, empty if none\", "
       "\"speakers\": \"short description of each voice in order\", \"music\": \"none, or describe precisely which instruments/melody you hear (machine hum, wind, room tone are NOT music)\", "
       "\"ambience\": \"short description of non-speech sounds\", \"lines\": [{\"text\": \"one spoken sentence\", \"start\": seconds as a number, \"end\": seconds as a number}]}. "
       "Give the start and end time of every spoken sentence as precisely as you can.")


def qc(mp4):
    mp3 = subprocess.run([FF, "-loglevel", "error", "-i", mp4, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", "-f", "mp3", "-"], capture_output=True).stdout
    body = {"messages": [{"role": "user", "content": [{"type": "text", "text": ASK}, {"type": "input_audio", "input_audio": {"data": base64.b64encode(mp3).decode(), "format": "mp3"}}]}]}
    for model in ("gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash") * 2:
        try:
            r = requests.post(CFG["url"] + "/v1/chat/completions", headers={"Authorization": "Bearer " + CFG["key"]}, json={**body, "model": model}, timeout=90)
            return json.loads(re.search(r"\{.*\}", r.json()["choices"][0]["message"]["content"], re.S).group(0))
        except Exception:
            pass
    return {"speech": "?", "music": "?", "speakers": "?", "ambience": "?"}


norm = lambda s: re.sub(r"[^一-鿿0-9A-Za-z]", "", s)
if __name__ == "__main__":
    n = int(sys.argv[1]); name = f"xh{n:02d}"
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    only = set(opt("--only", "").split(",")) - {""}; take = opt("--take", "a")
    shots = [s for s in json.load(open(f"{ROOT}/series/xinghuo/ep{n:02d}.json"))["shots"] if not only or s["id"] in only]
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(lambda s: qc(f"{ROOT}/episodes/{name}/video/{s['id']}_{take}.mp4"), shots))
    qf = f"{ROOT}/episodes/{name}/qc.json"; allq = json.load(open(qf)) if os.path.exists(qf) else {}
    for s, r in zip(shots, res):
        want = "".join(l for b in s.get("beats", s.get("segs")) for _, l in b.get("say", []))
        ratio = difflib.SequenceMatcher(None, norm(want), norm(r.get("speech", ""))).ratio() if want or r.get("speech") else 1.0
        r["expected"] = want; r["match"] = round(ratio, 2); allq[f"{s['id']}_{take}"] = r
        flag = "OK " if ratio >= 0.8 else "BAD"
        print(flag, s["id"], ratio and f"{ratio:.2f}", "| want:", want, "| got:", r.get("speech"), "| music:", str(r.get("music"))[:60], flush=True)
    json.dump(allq, open(qf, "w"), ensure_ascii=False, indent=1)
