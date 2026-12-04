#!/usr/bin/env python3
"""Call a chat model on gravitex and save the reply.

usage: llm.py MODEL PROMPT_FILE OUT_FILE [--system FILE] [--max-tokens N] [--timeout S]
Writes OUT_FILE (reply text) and OUT_FILE.meta.json (model, usage, seconds)."""
import json, os, sys, time
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "tools", "config.json")))["gravitex"]


def chat(model, prompt, system=None, max_tokens=32000, timeout=1500):
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    last = None
    for attempt in range(3):
        try:
            r = requests.post(CFG["url"].rstrip("/") + "/v1/chat/completions", headers={"Authorization": "Bearer " + CFG["key"]},
                              json={"model": model, "messages": msgs, "max_tokens": max_tokens}, timeout=timeout)
            j = r.json()
            txt = j["choices"][0]["message"]["content"]
            if txt:
                return txt, j.get("usage")
            last = "empty reply: " + json.dumps(j, ensure_ascii=False)[:400]
        except Exception as e:
            last = repr(e)[:400] + " " + (r.text[:300] if "r" in dir() else "")
        time.sleep(5 + 10 * attempt)
    raise RuntimeError(last)


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    model, pf, out = a[0], a[1], a[2]
    system = open(opt("--system", "")).read() if "--system" in a else None
    t0 = time.time()
    try:
        txt, usage = chat(model, open(pf).read(), system, int(opt("--max-tokens", 32000)), int(opt("--timeout", 1500)))
    except Exception as e:
        print(model, "FAIL", e, flush=True)
        sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w").write(txt)
    json.dump({"model": model, "usage": usage, "seconds": round(time.time() - t0, 1), "ts": time.strftime("%F %T")},
              open(out + ".meta.json", "w"), ensure_ascii=False)
    print(model, "ok", len(txt), "chars", round(time.time() - t0), "s", flush=True)
