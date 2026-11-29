#!/usr/bin/env python3
"""build_page.py: builds the keyed comparison page of the kLLM samples.

    python3 kllm/tools/build_page.py --manifest kllm/samples/manifest.json \
        --comparisons kllm/samples/comparisons.json [--keyframes KF/index.json] --key-file KEY_FILE --out OUT/index.html

The manifest and the comparison records are joined into one JSON payload, which is encrypted with a key derived from
the access key (PBKDF2-SHA256, 600,000 iterations, random 16-byte salt) using AES-256-GCM (random 12-byte nonce).
The page (page.html beside this script) carries only the ciphertext; the browser decrypts it with WebCrypto after the
access key is entered. Without the key the page shows the key prompt and nothing else.

The key-frame index (optional) lists, per video, the strip kf/<file stem>.webp beside the page: n frames side by side,
each w x h pixels, taken at the times t (seconds). Its entries for the manifest's videos go into the payload with a
version v derived from the video's SHA-256 and the strip's size, which the page appends to the strip URL.

The page's service worker (sw.js beside this script) is written next to the page as sw.js; it serves the sample videos
that the page has cached in the browser. Both files are covered by the template SHA-256.

Requires Python 3.8+ and the "cryptography" package. The access key is read from KEY_FILE and is never written out.
"""
import argparse
import base64
import hashlib
import json
import os
import sys

ITERATIONS = 600_000


def keyframes_of(manifest, index):
    out = {}
    for e in manifest.get("entries", []):
        k = index.get(e["file"])
        if not k or k.get("sha256") != e.get("sha256"):
            continue
        v = hashlib.sha256(f"{k['sha256']}:{k['bytes']}".encode()).hexdigest()[:12]
        out[e["file"]] = {"n": k["n"], "w": k["w"], "h": k["h"], "t": k["t"], "v": v}
    return out


def payload_bytes(manifest, comparisons, kf_index=None):
    data = {
        "generated": manifest.get("generated"),
        "sets": manifest.get("sets", {}),
        "set_order": manifest.get("set_order", []),
        "series": manifest.get("series", {}),
        "series_order": manifest.get("series_order", []),
        "series_note": manifest.get("series_note", ""),
        "schemes": {k: {"series": v.get("series"), "description": v.get("description", "")}
                    for k, v in manifest.get("schemes", {}).items()},
        "releases": manifest.get("releases", {}),
        "entries": manifest.get("entries", []),
        "themes": comparisons.get("themes", []),
        "comparisons": comparisons.get("comparisons", []),
    }
    if kf_index is not None:
        data["keyframes"] = keyframes_of(manifest, kf_index)
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def encrypt(plain, passphrase):
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        sys.exit("build_page.py needs the 'cryptography' package")
    salt, iv = os.urandom(16), os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", passphrase.encode("utf-8"), salt, ITERATIONS, 32)
    ct = AESGCM(key).encrypt(iv, plain, None)
    b64 = lambda b: base64.b64encode(b).decode("ascii")
    return {"v": 1, "kdf": "PBKDF2-SHA256", "iter": ITERATIONS, "salt": b64(salt), "iv": b64(iv), "ct": b64(ct)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--comparisons", required=True)
    ap.add_argument("--keyframes", help="key-frame index (index.json of the strips)")
    ap.add_argument("--key-file", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--template", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "page.html"))
    ap.add_argument("--sw", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "sw.js"),
                    help="service worker written next to the page as sw.js")
    ap.add_argument("--print-payload-sha256", action="store_true",
                    help="print the SHA-256 of the plaintext payload and the template, then exit without writing")
    a = ap.parse_args()
    manifest = json.load(open(a.manifest, encoding="utf-8"))
    comparisons = json.load(open(a.comparisons, encoding="utf-8"))
    kf_index = json.load(open(a.keyframes, encoding="utf-8")) if a.keyframes else None
    plain = payload_bytes(manifest, comparisons, kf_index)
    template = open(a.template, encoding="utf-8").read()
    sw = open(a.sw, encoding="utf-8").read()
    if a.print_payload_sha256:
        print(hashlib.sha256(plain).hexdigest(), hashlib.sha256((template + "\0" + sw).encode("utf-8")).hexdigest())
        return
    passphrase = open(os.path.expanduser(a.key_file), encoding="utf-8").read().strip()
    if len(passphrase) < 8:
        sys.exit("the access key must have at least 8 characters")
    box = json.dumps(encrypt(plain, passphrase), separators=(",", ":"))
    marker = "<!--PAYLOAD-->"
    if template.count(marker) != 1:
        sys.exit("template must contain the payload marker exactly once")
    page = template.replace(marker, '<script id="payload" type="application/json">' + box + "</script>")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    tmp = a.out + ".tmp"
    open(tmp, "w", encoding="utf-8").write(page)
    os.replace(tmp, a.out)
    sw_out = os.path.join(os.path.dirname(os.path.abspath(a.out)), "sw.js")
    open(sw_out + ".tmp", "w", encoding="utf-8").write(sw)
    os.replace(sw_out + ".tmp", sw_out)
    print(f"wrote {a.out}: {len(plain)} bytes of payload, {len(page)} bytes of page; wrote {sw_out}")


if __name__ == "__main__":
    main()
