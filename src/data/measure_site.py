"""Weighs four pages of the built site as a browser receives them (files as stored, no compression). Needs the local server on port 8127."""
import json, os
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
P = {"Homepage": "index.html", "Company": "company/index.html", "Plasmid map": "platform/plasmid-map.html", "Privacy policy": "legal/privacy.html"}; out = {"pages": {}, "hosts": 0, "cookies": 0, "stored": 0}; hosts = set()
kind = lambda u: "Fonts" if u.endswith("woff2") else "Styles" if u.endswith("css") else "Script" if u.endswith(".js") else "Pictures" if u.rsplit(".", 1)[-1] in ("avif", "jpg", "webp", "png") else "Films" if u.endswith("mp4") else "Page text"
weigh = lambda x: int(x.headers.get("content-length") or 0) or len(x.body())
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge")
    for n, u in P.items():
        r = {}
        for label, w, h, d in (("desktop", 1600, 900, 1), ("phone", 390, 844, 2)):
            c = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=d); g = c.new_page(); R = {}
            g.on("response", lambda x: R.setdefault(x.url, x)); g.goto("http://127.0.0.1:8127/" + u); g.wait_for_timeout(700); size = lambda: sum(weigh(x) for x in list(R.values())); first = size()
            for y in range(0, g.evaluate("document.documentElement.scrollHeight"), 600): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(40)
            g.wait_for_timeout(500); by = {}
            for x in list(R.values()): k = kind(urlparse(x.url).path); by[k] = by.get(k, 0) + weigh(x)
            r[label] = dict(first=round(first / 1024), whole=round(size() / 1024), requests=len(R), by={k: round(v / 1024) for k, v in by.items()})
            hosts |= {urlparse(x).hostname for x in R}; out["cookies"] += len(c.cookies()); out["stored"] += g.evaluate("localStorage.length+sessionStorage.length"); c.close()
        out["pages"][n] = r
    missing = [(n, k) for n, r in out["pages"].items() for k, v in r.items() if not {"Page text", "Styles", "Script", "Fonts"} <= v["by"].keys()]
    if missing: print("incomplete, nothing saved:", missing, flush=True); os._exit(1)  # a busy computer can lose a response
    out["hosts"] = len(hosts); (Path(__file__).parent / "site-weight.json").write_text(json.dumps(out, indent=1), encoding="utf-8"); print(json.dumps(out), flush=True)
    os._exit(0)  # closing Edge can hang; the numbers are already saved
