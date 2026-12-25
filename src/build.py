"""Builds the SPILHENST website into ../site. Run: python build.py
Pages are defined in content/*.py with the blocks from kit.py. Links are written as /section/page and
turned into relative .html links here, so the site works from a server and straight from disk."""
import functools, hashlib, html, importlib, json, os, re, shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC = Path(__file__).parent; OUT = SRC.parent / "site"
sys.path.insert(0, str(SRC)); sys.path.insert(0, str(SRC / "content"))
import kit
from kit import PAGES, SITE, esc

NAV = [  # name, path, what the panel says, columns of links
    ("Platform", "/platform", "One sequence, seen as a map, as two strands and as the construct it will become. The platform keeps every view on the same data.", [("Workspaces", [("Overview", "/platform"), ("Plasmid map", "/platform/plasmid-map"), ("Sequence", "/platform/sequence"), ("Enzymes", "/platform/enzymes")]), ("Plan and check", [("Cloning", "/platform/cloning"), ("Primers", "/platform/primers"), ("Gel", "/platform/gel"), ("CRISPR", "/platform/crispr")]), ("Good to know", [("Documentation", "/docs"), ("Known limits", "/trust/known-limits"), ("Languages", "/company/languages"), ("Release policy", "/company/releases")])]),
    ("Solutions", "/solutions", "How research groups, core facilities and teachers put the workspace to use.", [("Solutions", [("Overview", "/solutions"), ("Molecular cloning", "/solutions/molecular-cloning"), ("Synthetic biology", "/solutions/synthetic-biology"), ("Teaching", "/solutions/teaching")]), ("Work together", [("Education", "/company/education"), ("Partnerships", "/company/partnerships")])]),
    ("Technology", "/technology", "A native application, a single sequence model and files that stay on your own machine.", [("Technology", [("Overview", "/technology"), ("Sequence model", "/technology/sequence-model"), ("Engineering", "/company/engineering"), ("Quality", "/company/quality"), ("Data handling", "/trust/data-handling"), ("Articles", "/newsroom/engineering")]), ("Documentation", [("Overview", "/docs"), ("The application window", "/docs/interface"), ("Files and formats", "/docs/files"), ("How this website is built", "/docs/website")])]),
    ("Research", "/research", "The questions behind circular DNA and RNA, and the standard we hold our own claims to.", [("Research", [("Overview", "/research"), ("Scientific standards", "/company/scientific-standards"), ("Sources", "/company/sources"), ("Articles", "/newsroom/research")]), ("Reference", [("Overview", "/reference"), ("Restriction enzymes", "/reference/enzymes")])]),
    ("Trust", "/trust", "Security, privacy, accessibility and responsible use, written down so that you can hold us to them.", [("Trust", [("Overview", "/trust"), ("Security", "/trust/security"), ("Privacy", "/trust/privacy"), ("Responsible use", "/trust/responsible-use"), ("Accessibility", "/trust/accessibility")])]),
]
ABOUT = "SPILHENST is a software company that builds tools for reading, editing and constructing circular DNA and RNA."
COMPANY = [
    ("Company", [("Mission", "/company"), ("Newsroom", "/newsroom"), ("Principles", "/company/principles"), ("Roadmap", "/company/roadmap"), ("Press", "/press")]),
    ("Work with us", [("Careers", "/careers"), ("Early careers", "/careers/early-careers"), ("How we hire", "/careers/how-we-hire"), ("Open roles", "/careers/open-roles")]),
    ("Together", [("Partnerships", "/company/partnerships"), ("Education", "/company/education"), ("Contact", "/contact")]),
]
FOOT = [
    ("Product", [("Platform", "/platform"), ("Plasmid map", "/platform/plasmid-map"), ("Sequence", "/platform/sequence"), ("Enzymes", "/platform/enzymes"),
                 ("Primers", "/platform/primers"), ("Cloning", "/platform/cloning"), ("Gel", "/platform/gel"), ("CRISPR", "/platform/crispr"),
                 ("Solutions", "/solutions"), ("Molecular cloning", "/solutions/molecular-cloning"), ("Synthetic biology", "/solutions/synthetic-biology"),
                 ("Teaching", "/solutions/teaching")]),
    ("Documentation", [("Overview", "/docs"), ("First steps", "/docs/first-steps"), ("The window", "/docs/interface"), ("Files and formats", "/docs/files"),
                       ("Keyboard", "/docs/keyboard"), ("App languages", "/docs/languages"), ("Troubleshooting", "/docs/troubleshooting"),
                       ("Our standard", "/docs/standard"), ("This website", "/docs/website"), ("Technology", "/technology"),
                       ("Sequence model", "/technology/sequence-model"), ("Enzyme reference", "/reference/enzymes"), ("Reference", "/reference")]),
    ("Research", [("Research", "/research"), ("Newsroom", "/newsroom"), ("One letter, two plasmids", "/newsroom/one-letter-two-plasmids"),
                  ("Sites a line cannot see", "/newsroom/sites-a-line-cannot-see"), ("A name for a circle", "/newsroom/a-name-for-a-circle"),
                  ("Ten thousand maps", "/newsroom/ten-thousand-crowded-maps"), ("The lambda in the tube", "/newsroom/the-lambda-in-the-tube"),
                  ("What this website weighs", "/newsroom/what-this-website-weighs"), ("Development in January", "/newsroom/development-starts-in-january"),
                  ("Scientific standards", "/company/scientific-standards"), ("Sources", "/company/sources")]),
    ("Company", [("Mission", "/company"), ("At a glance", "/company/at-a-glance"), ("Principles", "/company/principles"), ("Roadmap", "/company/roadmap"),
                 ("Releases", "/company/releases"), ("Engineering", "/company/engineering"), ("Quality", "/company/quality"), ("Design", "/company/design"),
                 ("Languages", "/company/languages"), ("Education", "/company/education"), ("Open source", "/company/open-source"),
                 ("Partnerships", "/company/partnerships"), ("Governance", "/company/governance"), ("Commitments", "/company/commitments"),
                 ("Environment", "/company/environment"), ("Suppliers", "/company/suppliers"), ("Questions", "/company/questions"),
                 ("Press", "/press"), ("Brand", "/press/brand"), ("Contact", "/contact"), ("Support", "/contact/support")]),
    ("Careers", [("Working here", "/careers"), ("Open roles", "/careers/open-roles"), ("How we hire", "/careers/how-we-hire"), ("How we work", "/careers/how-we-work"),
                 ("Early careers", "/careers/early-careers"), ("Engineering", "/careers/engineering"), ("Scientific software", "/careers/scientific-software"),
                 ("Design", "/careers/design"), ("Documentation", "/careers/documentation"), ("Localisation", "/careers/localisation"),
                 ("Quality", "/careers/quality"), ("Recruitment", "/careers/recruitment-fraud")]),
    ("Trust and documents", [("Trust", "/trust"), ("Security", "/trust/security"), ("Privacy", "/trust/privacy"), ("Data handling", "/trust/data-handling"),
               ("Accessibility", "/trust/accessibility"), ("Responsible use", "/trust/responsible-use"), ("Artificial intelligence", "/trust/artificial-intelligence"),
               ("Known limits", "/trust/known-limits"), ("Vulnerability reports", "/trust/vulnerability-disclosure"), ("Incident response", "/trust/incident-response"),
               ("Supply chain", "/trust/supply-chain"), ("All legal documents", "/legal"), ("Privacy policy", "/legal/privacy"), ("Terms of use", "/legal/terms"),
               ("Cookies", "/legal/cookies"), ("Software licence", "/legal/software-licence"), ("Open source notices", "/legal/open-source"),
               ("Trademarks", "/legal/trademarks"), ("Copyright", "/legal/copyright"), ("Your rights", "/legal/your-rights"),
               ("Export control", "/legal/export-control"), ("Complaints", "/legal/complaints"), ("Legal notice", "/legal/notice")]),
]
SMALL = [("Photo credits", "/legal/photo-credits"), ("Candidate privacy", "/legal/candidate-privacy"), ("Supplier code", "/legal/supplier-code"),
         ("Media policy", "/press/media-policy"), ("Search", "/search"), ("Sitemap", "/sitemap")]
live = lambda items: [(n, p) for n, p in items if p in PAGES]
BLACK_BAR = ("/", "/platform", "/solutions", "/technology", "/research", "/reference")


def file_of(path):
    """/platform -> platform/index.html when it has children, otherwise platform.html"""
    p = path.strip("/")
    if not p: return "index.html"
    return f"{p}/index.html" if any(k.startswith(f"/{p}/") for k in PAGES) else f"{p}.html"


def url_of(path):
    return SITE["url"] + "/" + re.sub(r"index\.html$", "", file_of(path))


def crumbs(pg):
    parts, out = pg["path"].strip("/").split("/"), [("Home", "/")]
    for i in range(1, len(parts)):
        k = "/" + "/".join(parts[:i])
        if k in PAGES: out.append((PAGES[k]["name"], k))
    return out + [(pg["name"], pg["path"])]


def jsonld(pg):
    org = {"@type": "Organization", "@id": SITE["url"] + "/#org", "name": SITE["name"], "url": SITE["url"] + "/", "logo": SITE["url"] + "/assets/img/icon-256.png"}
    g = [org]
    if pg["path"] == "/":
        g.append({"@type": "WebSite", "@id": SITE["url"] + "/#site", "name": SITE["name"], "url": SITE["url"] + "/", "publisher": {"@id": org["@id"]}, "inLanguage": "en"})
    else:
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url_of(p)} for i, (n, p) in enumerate(crumbs(pg))]})
    base = {"name": pg["title"], "description": pg["desc"], "url": url_of(pg["path"]), "inLanguage": "en"}
    if pg["kind"] == "article":
        g.append({"@type": "Article", "headline": pg["name"], "description": pg["desc"], "datePublished": pg["date"], "articleSection": pg["topic"], "image": f"{SITE['url']}/assets/img/{pg['photo']}-1280.jpg", "inLanguage": "en", "mainEntityOfPage": base["url"], "author": {"@id": org["@id"]}, "publisher": {"@id": org["@id"]}})
    elif pg["kind"] == "docs": g.append({"@type": "TechArticle", "headline": pg["name"], **base})
    elif pg["kind"] == "software": g.append({"@type": "SoftwareApplication", **base, "name": SITE["name"], "applicationCategory": "ScientificApplication", "operatingSystem": "Windows"})
    else: g.append({"@type": {"about": "AboutPage", "contact": "ContactPage", "collection": "CollectionPage"}.get(pg["kind"], "WebPage"), **base})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def ul(items, plus=False): return "<ul class=plain>" + "".join(f'<li><a href="{p}">{"<span class=plus aria-hidden=true></span>" if plus else ""}{esc(n)}</a></li>' for n, p in live(items)) + "</ul>"


def bar(pg):
    here = lambda p: " aria-current=page" if pg["path"] == p or pg["path"].startswith(p + "/") else ""
    main = [n for n in NAV if n[1] in PAGES]
    nav = "".join(f'<a href="{p}" data-pane="{kit.slug(n)}" data-on="hover"{here(p)}>{n}</a>' for n, p, *_ in main)
    col = lambda c: "".join(f"<div><h2>{t}</h2>{ul(i, True)}</div>" for t, i in c)
    panes = "".join(f'<div class="pane" id="pane-{kit.slug(n)}"><div class="about"><h2>{n}</h2><p>{esc(t)}</p></div><div class="lists">{col(c)}</div></div>' for n, p, t, c in main)
    mail = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
    panes += f'<div class="pane" id="pane-company"><div class="about"><h2>{SITE["name"]}</h2><p>{ABOUT}</p><h2>Contact</h2><p>{mail}</p></div><div class="lists">{col(COMPANY)}</div></div>'
    panes += f'<div class="pane all" id="pane-menu"><div class="big">{"".join(f"<a href={chr(34)}{p}{chr(34)}>{n}</a>" for n, p, *_ in main)}</div><div class="lists">{col(COMPANY)}</div></div>'
    panes += '<div class="pane search" id="pane-search" role="search"><label class="sr" for="find">Search SPILHENST</label><input id="find" type="search" autocomplete="off" placeholder="Search SPILHENST"><p id="found-n" role="status"></p><ol id="found"></ol></div>'
    return f'''<header class="bar" data-index="/assets/search-index.js" data-root="/"><div class="bar-in"><div class="glass"></div><div class="top"><a class="logo" href="/"><img src="/assets/img/logo.svg" alt="SPILHENST, home" width="1552" height="100"></a><nav aria-label="Main">{nav}</nav><div class="side"><a href="/search" data-pane="search">Search</a><a href="/company" data-pane="company"{here("/company")}>Company<span class="plus" aria-hidden="true"></span></a><button class="menu-btn" type="button" data-pane="menu">Menu<span class="plus" aria-hidden="true"></span></button></div></div><div class="drop">{panes}</div></div></header><div class="veil"></div>'''


def foot():
    cols = "".join(f'<div class="col"><h2>{t}</h2>{ul(i)}</div>' for t, i in FOOT)
    return f'''<footer class="foot on-black"><a class="logo" href="/"><img src="/assets/img/logo.svg" alt="SPILHENST, home" width="1552" height="100" loading="lazy"></a>{cols}<div class="small"><p>Copyright &copy; {SITE["year"]} {SITE["name"]}</p>{ul(SMALL)}</div><div class="write"><h2>Contact</h2><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></div></footer>'''


def shell(pg):
    first = next((b for b in pg["blocks"] if b.strip()), "")
    tone = re.search(r"on-(black|panel|stone|paper|sage)", first[:300])
    top = "light" if tone and tone.group(1) in ("stone", "paper") else "dark"
    solid = "clear" if pg["path"] == "/" else "black" if pg["path"] in BLACK_BAR or pg["path"].split("/")[1] in ("platform", "solutions", "technology", "research", "reference") else "glass"
    trail = "" if pg["path"] == "/" or pg["bare"] else '<nav class="trail" aria-label="Breadcrumb"><ol>' + "".join(f'<li>{f"<a href={chr(34)}{p}{chr(34)}>{esc(n)}</a>" if p != pg["path"] else f"<span aria-current=page>{esc(n)}</span>"}</li>' for n, p in crumbs(pg)) + "</ol></nav>"
    body = "".join(pg["blocks"]).replace("<!--crumbs-->", "")
    og = f'<meta property="og:image" content="{SITE["url"]}/assets/img/{pg["photo"]}-1280.jpg">' if pg["photo"] else ""
    title = pg["title"] if pg["path"] == "/" else f'{pg["title"]} | {SITE["name"]}'
    return f'''<!doctype html>
<html lang="en" class="no-js" data-bar="{solid}" data-top="{top}">
<head>
<meta charset="utf-8">{chr(10) + "<base href=" + chr(34) + "/" + chr(34) + ">" if pg["path"] == "/404" else ""}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(pg["desc"])}">
<link rel="canonical" href="{url_of(pg["path"])}">{'<meta name="robots" content="noindex">' if pg["noindex"] else ""}
<meta property="og:type" content="{"article" if pg["kind"] == "article" else "website"}"><meta property="og:site_name" content="{SITE["name"]}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(pg["desc"])}"><meta property="og:url" content="{url_of(pg["path"])}">{og}
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#040505"><meta name="color-scheme" content="dark">
<link rel="icon" href="/assets/img/icon-256.png" type="image/png"><link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/InterTight-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
<script type="application/ld+json">{jsonld(pg)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{bar(pg)}
<main id="main">{body}</main>
{trail}
{foot()}
</body>
</html>
'''


BAD = []


@functools.cache
def stamp(path):
    """The version of a file under /assets, taken from its content: a browser that keeps an old copy asks for the new one at once."""
    f = OUT / path; m = re.fullmatch(r"(.+)-\d+\.(avif|jpg)", f.name); origin = SRC / "photos" / f"{m[1]}.jpg" if m else f
    f = origin if origin.exists() else f
    return "?v=" + hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() and f.suffix != ".woff2" else ""


def relink(page, text):
    here = Path(file_of(page)).parent
    def fix(m):
        attr, target = m.group(1), m.group(2)
        path, _, frag = target.partition("#")
        tail = ""
        if path.startswith("/assets/"): to = path[1:]; tail = stamp(to)
        else:
            key = path.rstrip("/") or "/"
            if path == "/": to = "index.html"
            else:
                if key not in PAGES:  # section not written yet: send the reader to the nearest page above it
                    BAD.append((page, target)); frag = ""
                    while key not in PAGES: key = key.rsplit("/", 1)[0] or "/"
                to = file_of(key)
        return f'{attr}="{os.path.relpath(to, here).replace(os.sep, "/")}{tail}{"#" + frag if frag else ""}"'
    text = text.replace('data-root="/"', f'data-root="{(os.path.relpath(".", here).replace(os.sep, "/") + "/") if str(here) != "." else ""}"')
    text = re.sub(r'(href|src|data-src|data-index|poster|data-poster)="(/[^"]*)"', fix, text)
    return re.sub(r'(data-srcset|srcset)="([^"]+)"', lambda m: m.group(1) + '="' + re.sub(r"/assets/\S+", lambda a: os.path.relpath(a.group(0)[1:], here).replace(os.sep, "/") + stamp(a.group(0)[1:]), m.group(2)) + '"', text)


def photos():
    from PIL import Image, ImageEnhance
    dst = OUT / "assets/img"; todo = []
    for n in sorted(kit.USED):
        src = SRC / "photos" / f"{n}.jpg"
        for w in kit.WIDTHS:
            f = dst / f"{n}-{w}.avif"
            if not f.exists(): todo.append((src, f, w, dict(quality=52, speed=7)))
        f = dst / f"{n}-1280.jpg"
        if not f.exists(): todo.append((src, f, 1280, dict(quality=74, optimize=True, progressive=True)))
    def one(t):
        src, f, w, kw = t; im = Image.open(src).convert("RGB"); w = min(w, im.width)
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im = im if src.stem.startswith('own-') else ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.12 if src.stem.startswith('racks') else .62)).enhance(1.08)).enhance(.86); im.save(f, **kw)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one, todo))
    return len(todo)


def main():
    t = time.time(); OUT.mkdir(exist_ok=True)
    for f in sorted((SRC / "content").glob("*.py")): importlib.import_module(f.stem)
    shutil.copytree(SRC / "assets", OUT / "assets", dirs_exist_ok=True)
    kit.finish(PAGES)
    idx = [[file_of(p), g["name"], g["desc"], re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", "".join(g["blocks"]))))[:900]] for p, g in PAGES.items() if (not g["noindex"] or g.get("fiction")) and p != "/search"]
    (OUT / "assets/search-index.js").write_text("window.SEARCH=" + json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    written = set()
    for path, pg in PAGES.items():
        f = OUT / file_of(path); f.parent.mkdir(parents=True, exist_ok=True); written.add(f.resolve())
        f.write_text(relink(path, shell(pg)), encoding="utf-8", newline="\n")
    for f in OUT.rglob("*.html"):
        if f.resolve() not in written: f.unlink()
    urls = "".join(f"<url><loc>{url_of(p)}</loc>{'<lastmod>' + g['date'] + '</lastmod>' if g['date'] else ''}</url>\n" for p, g in PAGES.items() if not g["noindex"])
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['url']}/sitemap.xml\n", encoding="utf-8")
    n = photos()
    miss = sorted({b[1] for b in BAD})
    print(f"{len(PAGES)} pages, {len(kit.USED)} photographs ({n} new files), {time.time() - t:.1f}s")
    inv = [g["name"] for g in PAGES.values() if g.get("fiction")]
    if inv: print(f"{len(inv)} invented stories, hidden from search engines. Replace them before launch or build with --public:", *inv, sep="\n  ")
    if miss: print(f"{len(miss)} links wait for pages that are not written yet:", " ".join(miss))


if __name__ == "__main__": main()
