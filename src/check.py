"""Checks the built site: links, anchors, headings, titles, descriptions, images, dashes, structured data, length."""
import json, re, sys, html, statistics as st
from pathlib import Path
R = Path(__file__).parent.parent / "site"; bad = []; T = {}; D = {}; W = {}; ids = {}
pages = {f.relative_to(R).as_posix(): f.read_text(encoding="utf-8") for f in R.rglob("*.html")}
for k, t in pages.items(): ids[k] = set(re.findall(r'\bid="([^"]+)"', t))
for k, t in pages.items():
    say = lambda m: bad.append(f"{k}: {m}")
    if len(re.findall(r"<h1", t)) != 1: say("h1 count " + str(len(re.findall(r"<h1", t))))
    title = html.unescape(re.search(r"<title>(.*?)</title>", t).group(1)); desc = html.unescape(re.search(r'name="description" content="([^"]*)"', t).group(1))
    if title in T: say("title same as " + T[title])
    if desc in D: say("description same as " + D[desc])
    T[title] = D[desc] = k
    if len(title) > 65: say(f"title {len(title)}")
    if not 60 <= len(desc) <= 165: say(f"description {len(desc)}")
    if "—" in t or "–" in t: say("long dash")
    main = re.search(r"<main.*?</main>", t, re.S).group(0); body = re.sub(r"<dialog.*?</dialog>", "", main, flags=re.S)
    lv = [int(x) for x in re.findall(r"<h([1-6])", body)]
    for a, b in zip(lv, lv[1:]):
        if b > a + 1: say(f"heading h{a} to h{b}"); break
    for i in re.findall(r"<img[^>]*>", t):
        if "alt=" not in i: say("img without alt")
    dup = [x for x in re.findall(r'\bid="([^"]+)"', t)]
    if len(dup) != len(set(dup)): say("duplicate id " + str({x for x in dup if dup.count(x) > 1}))
    for u in re.findall(r'(?:href|src|data-src|data-index)="([^"]+)"', t) + [x.split()[0] for s in re.findall(r'srcset="([^"]+)"', t) for x in s.split(", ")]:
        if re.match(r"(https?:|mailto:|data:)", u): continue
        p, _, fr = u.partition("#"); base = R if k == "404.html" else (R / k).parent
        f = (base / p.split("?")[0]).resolve() if p not in ("", "/") else (R / k if p == "" else R)
        if p and p != "/" and not f.is_file(): say("missing " + u)
        elif fr:
            key = Path(f).relative_to(R.resolve()).as_posix() if p else k
            if fr not in ids.get(key, ()): say("anchor " + u)
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S): json.loads(j)
    W[k] = len(re.findall(r"\w[\w'’-]*", html.unescape(re.sub(r"<[^>]+>", " ", main))))
firm = {k: v for k, v in W.items() if k.split("/")[0].replace(".html", "") in ("company", "careers", "press", "contact", "trust", "legal")}
v = sorted(firm.values())
print(len(pages), "pages,", sum(W.values()), "words | company pages", len(v), "median", st.median(v), "min", v[0], "max", v[-1], "total", sum(v))
print("shortest", sorted(firm.items(), key=lambda x: x[1])[:9]); print("longest", sorted(firm.items(), key=lambda x: -x[1])[:5])
inl = {k: 0 for k in pages}
for k, t in pages.items():
    for u in set(re.findall(r'href="([^"#]+)', re.search(r"<main.*?</main>", t, re.S).group(0))):
        if not re.match(r"(https?:|mailto:|/)", u):
            z = ((R / k).parent / u).resolve()
            if z.is_file() and z.suffix == ".html": inl[z.relative_to(R.resolve()).as_posix()] += 1
print("pages with no link from other content:", [k for k, n in inl.items() if n == 0])
print(len(bad), "problems"); print("\n".join(bad[:40]))
