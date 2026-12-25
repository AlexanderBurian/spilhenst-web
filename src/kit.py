"""Page blocks. Every page is assembled from these, so spacing, type and behaviour stay identical."""
import html, json, math, re
from pathlib import Path
SRC = Path(__file__).parent
SITE = {"name": "SPILHENST", "url": "https://spilhenst.example", "email": "contact@spilhenst.example", "year": 2026,
        "operator": "[operator name]", "address": "[registered address]", "id": "[company ID]", "register": "[trade register entry]"}
PAGES, USED, WIDTHS = {}, set(), (640, 1280, 2200)
REF = json.loads((SRC / "data/reference.json").read_text(encoding="utf-8"))
CREDITS = {c["name"]: c for c in json.loads((SRC / "photos/credits.json").read_text(encoding="utf-8"))}
WEB = json.loads((SRC / "data/site-weight.json").read_text(encoding="utf-8"))
esc = lambda s: html.escape(str(s), quote=True)


def page(path, name, title, desc, *blocks, kind="page", date=None, photo=None, noindex=False, bare=False, **extra):
    assert path not in PAGES, path
    PAGES[path] = dict(path=path, name=name, title=title, desc=desc, blocks=list(blocks), kind=kind, date=date, photo=photo, noindex=noindex, bare=bare, **extra)


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s); s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s); s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\{\{([^}]+)\}\}", r'<span class="todo">to be completed: \1</span>', s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)


slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def md(t):
    """Small Markdown: ## and ### headings, lists, numbered lists, > quotes, ``` blocks, | tables, paragraphs."""
    out = []
    for b in re.split(r"\n\s*\n", re.sub(r"^[ \t]+", "", t.strip(), flags=re.M) if "```" not in t else t.strip()):
        L = b.strip("\n").split("\n")
        if L[0].startswith("```"): out.append(f"<pre tabindex=0>{esc(chr(10).join(L[1:-1]))}</pre>")
        elif L[0].startswith("### "): out.append(f"<h3>{inline(L[0][4:])}</h3>")
        elif L[0].startswith("## "): out.append(f'<h2 id="{slug(L[0][3:])}">{inline(L[0][3:])}</h2>')
        elif L[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in re.split(r"\n- ", b.strip()[2:])) + "</ul>")
        elif re.match(r"\d+\. ", L[0]): out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in re.split(r"\n\d+\. ", re.sub(r"^\d+\. ", "", b.strip()))) + "</ol>")
        elif L[0].startswith("> "): out.append("<blockquote>" + "".join(f"<p>{inline(q)}</p>" for q in re.split(r"\n\s*\n", re.sub(r"^> ?", "", b, flags=re.M))) + "</blockquote>")
        elif L[0].startswith("|"):
            R = [[c.strip() for c in x.strip("|").split("|")] for x in L]; out.append(table(R[0], R[1:]))
        else: out.append(f"<p>{inline(b)}</p>")
    return "".join(out)


KEEP = {  # what must stay in the frame when a picture is cropped: the name on the machine or the building
    "own-lobby": "20% 40%", "own-facade": "80% 75%", "own-quantum": "50% 0", "own-chrom": "45% 10%", "own-node": "60% 55%", "own-rotor": "45% 80%", "own-sequencer": "45% 15%", "own-vessel": "42% 65%"}


def pic(name, alt="", sizes="100vw", eager=False):
    USED.add(name); c = CREDITS[name]; w = min(c["w"], 1280); h = round(c["h"] * w / c["w"])
    av = ", ".join(f"/assets/img/{name}-{x}.avif {min(x, c['w'])}w" for x in WIDTHS)
    keep = f' style="object-position:{KEEP[name]}"' if name in KEEP else ""
    return f'<picture><source type="image/avif" srcset="{av}" sizes="{sizes}"><img src="/assets/img/{name}-1280.jpg" alt="{esc(alt)}" width="{w}" height="{h}"{keep} {"fetchpriority=high" if eager else "loading=lazy decoding=async"}></picture>'


def shot(name, alt, ratio="r-16", cls="", sizes="100vw", cap=None):
    f = f'<div class="shot {ratio} {cls}">{pic(name, alt, sizes)}</div>'
    return f'<figure class="{cls}">{f.replace(cls, "", 1) if cls else f}<figcaption>{inline(cap)}</figcaption></figure>' if cap else f


def btns(*items): return '<div class="btns">' + "".join(f'<a class="btn{" solid" if i == 0 else ""}" href="{h}">{esc(t)}</a>' for i, (t, h) in enumerate(items)) + "</div>"
def link(t, h): return f'<a class="link" href="{h}">{esc(t)}</a>'
def facts(d): return '<dl class="facts">' + "".join(f"<div><dt>{esc(k)}</dt><dd>{inline(str(v))}</dd></div>" for k, v in d.items()) + "</dl>"


def hero(h, sub, photo, alt="", *buttons):
    return f'<section class="hero"><div class="hero-media">{pic(photo, alt, "100vw", True)}<div class="copy"><h1 class="t-display">{h}</h1><p class="t-lead">{inline(sub)}</p>{btns(*buttons) if buttons else ""}</div></div></section>'


def head(h, lead="", giant=False, info=None, actions=None):
    """Page opening. giant: one-word product names at full scale."""
    return f'''<section class="page-head"><div class="grid"><div class="c-12"><!--crumbs--><h1 class="{"t-giant" if giant else "t-display"}">{inline(h)}</h1></div>
{f'<div class="c-7"><p class="t-lead">{inline(lead)}</p>{btns(*actions) if actions else ""}</div>' if lead else ""}{f'<div class="c-12">{facts(info)}</div>' if info else ""}</div></section>'''




def text(h, body, tone="black", more=None):
    """Heading on the left, reading column on the right."""
    return f'<section class="on-{tone} band"><div class="grid rise"><h2 class="t-1 c-5">{inline(h)}</h2><div class="c-6 at-7 prose">{md(body)}{f"<p>{link(*more)}</p>" if more else ""}</div></div></section>'


def side(h, body, photo, alt, tone="black", flip=False, more=None):
    img = f'<div class="shot r-4 c-5{" at-7x" if flip else ""}">{pic(photo, alt, "(max-width:60em) 100vw, 42vw")}</div>'
    tx = f'<div class="c-6{"" if flip else " at-7"} side-copy"><h2 class="t-1">{inline(h)}</h2><div class="prose">{md(body)}{f"<p>{link(*more)}</p>" if more else ""}</div></div>'
    return f'<section class="on-{tone} band"><div class="grid rise">{tx + img if flip else img + tx}</div></section>'


def tile(name, path, line, photo, shape=""):
    s = {"wide": "(max-width:48em) 100vw, 66vw", "full": "100vw"}.get(shape, "(max-width:48em) 100vw, 33vw")
    return f'<a class="tile {shape}" href="{path}">{pic(photo, "", s)}<div class="cap"><h2>{esc(name)}</h2><p>{esc(line)}</p></div><span class="go" aria-hidden="true"></span></a>'


def gel_tile(name, path, line, pick, *lanes):
    """The same shape as tile(), filled with calculated band positions and nothing else. pick is the lane in violet.
    Fragments too close to tell apart share one brighter band, as they do in a gel; anything under 400 bases has run off."""
    lo, hi = math.log10(400), math.log10(50000); w = 400 / (len(lanes) + 1); o = []
    for i, fr in enumerate(lanes):
        bands = []
        for f in sorted(fr, reverse=True):
            y = 24 + 255 * (hi - math.log10(f)) / (hi - lo)
            if f < 400: continue
            if bands and y - bands[-1][0] < 12: bands[-1][1] += f
            else: bands.append([y, f])
        o += [f'<rect{" class=pick" if i == pick else ""} x="{w * (i + .62):.1f}" y="{y:.1f}" width="{w * .76:.1f}" height="5" opacity="{min(1, (.5 if i == pick else .3) + 1.6 * f / sum(fr)):.2f}"/>' for y, f in bands]
    return f'<a class="tile" href="{path}"><svg class="plot" viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{"".join(o)}</svg><div class="cap"><h2>{esc(name)}</h2><p>{esc(line)}</p></div><span class="go" aria-hidden="true"></span></a>'


def tiles(*t, title=None): return f'<section class="band-s">{f"<div class=grid><h2 class={chr(34)}t-2 c-12{chr(34)}>{esc(title)}</h2></div>" if title else ""}<div class="grid tiles">{"".join(tile(*x) for x in t)}</div></section>'
def rows(*r, title=None): return f'<section class="band">{f"<div class=grid><h2 class={chr(34)}t-2 c-12 gap-b{chr(34)}>{esc(title)}</h2></div>" if title else ""}<div class="rows">{"".join(f"<a href={chr(34)}{h}{chr(34)}><span class=what>{esc(w)}</span><span class=name>{esc(n)}</span></a>" for n, h, w in r)}</div></section>'
def photo_rows(*r, tone="stone"):
    sizes = "(max-width:48em) 100vw, 58vw"
    one = lambda n, h, w, p: f'<a href="{h}"><span class="name">{esc(n)}</span><span class="what">{esc(w)}</span><span class="shot">{pic(p, "", sizes)}</span></a>'
    return f'<section class="on-{tone} band"><div class="rows with-photo">{"".join(one(*x) for x in r)}</div></section>'
def listing(items): return '<ul class="list">' + "".join(f'<li><a href="{h}"><b>{esc(n)}</b><span class="t-soft">{esc(t)}</span><span></span></a></li>' for n, h, t in items) + "</ul>"
def index(items, title=None, tone="black"): return f'<section class="on-{tone} band-s"><div class="grid">{f"<h2 class={chr(34)}t-2 c-12{chr(34)}>{esc(title)}</h2>" if title else ""}<div class="c-12">{listing(items)}</div></div></section>'
def faq(items, title="Questions"): return f'<section class="band"><div class="grid"><h2 class="t-1 c-4">{esc(title)}</h2><div class="c-7 at-6">{"".join(f"<details><summary>{esc(q)}</summary><div>{md(a)}</div></details>" for q, a in items)}</div></div></section>'
def block(h, inner, tone="black", intro=""): return f'<section class="on-{tone} band"><div class="grid"><div class="c-7"><h2 class="t-1">{inline(h)}</h2>{f"<p class={chr(34)}t-lead t-soft pad-t{chr(34)}>{inline(intro)}</p>" if intro else ""}</div><div class="c-12">{inner}</div></div></section>'


def table(cols, body, cap=None, seq=()):
    cell = lambda i, c: f"<th scope=row>{inline(str(c))}</th>" if i == 0 else f'<td{" class=seq" if i in seq else ""}>{inline(str(c))}</td>'
    return f'<div class="table-wrap" tabindex="0"><table{" class=wide" if len(cols) > 3 else ""}>{f"<caption>{esc(cap)}</caption>" if cap else ""}<thead><tr>{"".join(f"<th scope=col>{esc(c)}</th>" for c in cols)}</tr></thead><tbody>{"".join("<tr>" + "".join(cell(i, c) for i, c in enumerate(r)) + "</tr>" for r in body)}</tbody></table></div>'


def tabs(h, *items):
    k = slug(h)
    return f'''<section class="band"><div class="grid"><h2 class="t-1 c-12">{inline(h)}</h2><div class="c-12 tabs"><div role="tablist" aria-label="{esc(h)}">{"".join(f'<button role="tab" type="button" id="{k}-t{i}" aria-controls="{k}-p{i}">{esc(x[0])}</button>' for i, x in enumerate(items))}</div>
{"".join(f'<div class="sheet" role="tabpanel" id="{k}-p{i}" aria-labelledby="{k}-t{i}"><div><p class="t-2">{inline(x[1])}</p><p class="t-soft">{inline(x[2])}</p></div><div class="shot">{pic(x[3], x[4], "(max-width:60em) 100vw, 40vw")}</div></div>' for i, x in enumerate(items))}</div></div></section>'''


def contents(body): return [(re.sub(r"<[^>]+>", "", t), i) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)]


def article_body(body, aside="", tone="black"):
    b = md(body); c = contents(b); toc = "".join(f'<a href="#{i}">{t}</a>' for t, i in c)
    return f'<section class="on-{tone} band-s"><div class="grid"><div class="c-3">{aside}{f"<nav class=toc aria-label=Contents>{toc}</nav>" if len(c) > 2 else ""}</div><div class="c-8 at-5 prose">{b}</div></div></section>'


# Figures drawn from real sequence data
COMP = str.maketrans("ATGC", "TACG")


def duplex(ref, start, end, per=60):
    """Paired strands of a real region. Recognition sites are marked."""
    r = REF[ref]; s = r["seq"]; site = {}
    for e, v in r["sites"].items():
        from_ = MOTIF[e]
        for p in v["starts"]:
            for k in range(len(from_)): site.setdefault(p + k, []).append(e)
    out = []
    for a in range(start, end + 1, per):
        b = min(a + per - 1, end); f = lambda t: "".join(f"<mark>{c}</mark>" if a + i in site else c for i, c in enumerate(t))
        names = sorted({(p, e) for e, v in r["sites"].items() for p in v["starts"] if a <= p <= b}); lab = [" "] * (per + 12)
        for p, e in names:
            for i, ch in enumerate(e):
                if p - a + i < len(lab) and lab[p - a + i] == " ": lab[p - a + i] = ch
        seg = s[a - 1:b]; out.append(f'<div><i></i><span class="nm">{"".join(lab).rstrip() or " "}</span><i>{a}</i><span>{f(seg)}</span><i></i><span class="low">{f(seg.translate(COMP))}</span></div>')
    return f'<div class="duplex" tabindex="0" role="img" aria-label="Paired strands of {esc(r["name"])}, bases {start} to {end}">{"".join(out)}</div>'


MOTIF = {"EcoRI": "GAATTC", "BamHI": "GGATCC", "HindIII": "AAGCTT", "NotI": "GCGGCCGC", "XhoI": "CTCGAG", "XbaI": "TCTAGA", "PstI": "CTGCAG", "SacI": "GAGCTC", "NheI": "GCTAGC", "SalI": "GTCGAC", "KpnI": "GGTACC", "BglII": "AGATCT", "ApaI": "GGGCCC", "SmaI": "CCCGGG"}


def gel(lanes, cap="Calculated band positions"):
    """lanes: (name, [fragment sizes]). Distance falls with the logarithm of length."""
    w = 1000; k = len(lanes); lw = min(110, 820 / k); lo, hi = math.log10(100), math.log10(25000); y = lambda bp: 60 + 420 * (hi - math.log10(max(100, min(25000, bp)))) / (hi - lo); o = []
    for t in (20000, 10000, 5000, 3000, 2000, 1000, 500, 250, 100): o.append(f'<text x="70" y="{y(t) + 5:.0f}" text-anchor="end" opacity=".6">{t:,}</text><path d="M82 {y(t):.1f}H{w}" stroke="currentColor" opacity=".09"/>')
    for i, (n, fr) in enumerate(lanes):
        x = 100 + i * (880 / k) + (880 / k - lw) / 2; tot = sum(fr); o.append(f'<text x="{x + lw / 2:.0f}" y="30" text-anchor="middle">{esc(n)}</text>')
        for f in fr: o.append(f'<rect x="{x:.0f}" y="{y(f) - 2.5:.1f}" width="{lw:.0f}" height="5" fill="currentColor" opacity="{min(1, .28 + 1.5 * f / tot):.2f}"/>')
    return f'<svg class="figure" viewBox="0 0 1000 510" role="img" aria-label="{esc(cap)}: {esc("; ".join(n + " " + ", ".join(map(str, f)) for n, f in lanes))}"><g font-size="15">{"".join(o)}</g></svg>'


def plasmid(ref="puc19", marks=("EcoRI", "SalI", "HindIII")):
    r = REF[ref]; m = json.dumps([[e, r["sites"][e]["starts"][0]] for e in marks])
    return f'<canvas class="ring" data-seq="{r["seq"]}" data-marks="{esc(m)}" role="img" aria-label="{esc(r["name"])} drawn as a double helix, one point for each of its {r["length"]:,} base pairs on each strand"></canvas><img class="ring-still" src="/assets/img/ring-puc19.avif" alt="" width="2400" height="1055" loading="lazy">'


def related(*paths, title="Continue"):
    return ("REL", paths, title)


def finish(pages):
    for p in pages.values():
        p["blocks"] = [index([(pages[x]["name"], x, pages[x]["desc"]) for x in b[1] if x in pages], b[2]) if isinstance(b, tuple) else (b() if callable(b) else b) for b in p["blocks"]]


# Company pages
def opening(h, tone="paper"):
    return f'<section class="opening on-{tone}"><h1>{inline(h)}</h1><span class="down" aria-hidden="true"></span></section>'


def bleed(name, alt): return f'<section class="bleed">{pic(name, alt, "100vw", True)}</section>'
def lead(t, tone="paper"): return f'<section class="on-{tone} lead-block"><div class="grid rise"><p>{inline(t)}</p></div></section>'
def big(t, tone="paper"): return f'<section class="on-{tone} big-line"><h2 class="rise">{inline(t)}</h2></section>'
def h_row(h, p=""): return f'<div class="h-row"><h2>{inline(h)}</h2>{f"<p>{inline(p)}</p>" if p else ""}</div>'


def triple(*rows, h="", intro="", tone="paper"):
    """Name, one-line summary, full explanation. Rows are separated by hairlines."""
    r = "".join(f'<div><h{3 if h else 2}>{inline(a)}</h{3 if h else 2}><p class="sum">{inline(b)}</p><div class="full">{md(c)}</div></div>' for a, b, c in rows)
    return f'<section class="on-{tone} band-s">{h_row(h, intro) if h else ""}<div class="triple">{r}</div></section>'


def opens(h, *items, intro="", tone="paper"):
    r = "".join(f'<details><summary><span class="plus" aria-hidden="true"></span><b>{inline(q)}</b></summary><div>{md(a)}</div></details>' for q, a in items)
    return f'<section class="on-{tone} band">{h_row(h, intro)}<div class="plus-list">{r}</div></section>'


def numbered(h, *items, intro="", tone="paper"):
    """Tabs with one numbered sheet each: (tab, statement, explanation, photo, alt)"""
    k, n = slug(h), len(items)
    t = "".join(f'<button role="tab" type="button" id="{k}-t{i}" aria-controls="{k}-p{i}">{esc(x[0])}</button>' for i, x in enumerate(items))
    s = "".join(f'<div class="sheet" role="tabpanel" id="{k}-p{i}" aria-labelledby="{k}-t{i}"><div class="n"><span class="of">{i + 1:02} / {n:02}</span><span class="num" aria-hidden="true">{i + 1}</span></div><div class="t"><h3 class="t-2">{inline(x[1])}</h3><div class="prose-s">{md(x[2])}</div></div><div class="shot">{pic(x[3], x[4], "(max-width:60em) 100vw, 32vw")}</div></div>' for i, x in enumerate(items))
    return f'<section class="on-{tone} band">{h_row(h, intro)}<div class="grid"><div class="c-12 tabs numbered"><div role="tablist" aria-label="{esc(h)}">{t}</div>{s}</div></div></section>'


def cards_panel(h, *items, intro="", tone="stone"):
    """Portrait cards that open a side panel: (name, line, photo, alt, first sentence, text)"""
    k = slug(h); out = []; dlg = []
    for i, (n, l, p, alt, first, rest) in enumerate(items):
        out.append(f'<button type="button" data-dialog="{k}-{i}" aria-haspopup="dialog"><span class="shot">{pic(p, "", "(max-width:48em) 100vw, 32vw")}</span><span class="under"><span role="heading" aria-level="3" class="h3">{esc(n)}</span><span class="line">{esc(l)}</span><span class="disc" aria-hidden="true"><span class="plus"></span></span></span></button>')
        dlg.append(f'<dialog class="panel" id="{k}-{i}" aria-labelledby="{k}-{i}-h"><button type="button" class="disc close" aria-label="Close"><span class="plus"></span></button><div class="in"><div class="shot">{pic(p, alt, "24vw")}</div><h2 id="{k}-{i}-h">{esc(n)}</h2><p class="first">{inline(first)}</p><div class="rest">{md(rest)}</div></div></dialog>')
    return f'<section class="on-{tone} band">{h_row(h, intro)}<div class="people">{"".join(out)}</div>{"".join(dlg)}</section>'


def pair(a, b):
    """Two doors to the next pages: (name, path, photo, tone)"""
    f = lambda i, n, h, p, t: f'<a class="on-{t}" href="{h}"><span class="row"><span role="heading" aria-level="2" class="h2">{esc(n)}</span><span class="link">Read more</span></span><span class="shot">{pic(p, "", "(max-width:48em) 100vw, 50vw")}</span><span class="count" aria-hidden="true">0{i} / 02</span></a>'
    return f'<section class="pair">{f(1, *a)}{f(2, *b)}</section>'


def scene(*names, tone="paper"):
    """One photograph inside the page margins, or two side by side."""
    return f'<section class="on-{tone} scene{" two" if len(names) > 1 else ""}">{"".join(f"""<div class="shot rise">{pic(n, None, "(max-width:48em) 100vw, " + ("50vw" if len(names) > 1 else "96vw"))}</div>""" for n in names)}</section>'


def numbers(h, *rows, intro="", tone="black"):
    """Large figures, one to a line: (figure, unit, what it counts, explanation)"""
    r = "".join(f'<div class="rise"><p class="fig">{esc(str(n))}{f"<small>{esc(u)}</small>" if u else ""}</p><p class="lab">{inline(w)}</p><div class="say">{md(t)}</div></div>' for n, u, w, t in rows)
    return f'<section class="on-{tone} band">{h_row(h, intro)}<div class="numbers">{r}</div></section>'


def steps(h, *cards, intro="", tone="paper", after=""):
    """Numbered cards in one row, for things that happen in this order: (name, text)"""
    r = "".join(f'<li class="rise" style="--i:{i}"><span class="no" aria-hidden="true">{i + 1:02}</span><h3>{inline(n)}</h3><p>{inline(t)}</p></li>' for i, (n, t) in enumerate(cards))
    return f'<section class="on-{tone} band">{h_row(h, intro)}<ol class="steps">{r}</ol>{f"""<div class="grid"><div class="c-6 at-7 prose-s pad-t">{md(after)}</div></div>""" if after else ""}</section>'


def programmes(*rows):
    """Coloured bands, one for each way in: (tone, name, line, statement, text, (button, path))"""
    return "".join(f'<section class="on-{c} programme"><div class="grid rise"><div class="c-6"><h2>{inline(n)}</h2><p>{inline(l)}</p></div><div class="c-6 at-7"><p class="t-2">{inline(st)}</p><div class="prose-s">{md(t)}</div><a class="btn" href="{b[1]}">{esc(b[0])}</a></div></div></section>' for c, n, l, st, t, b in rows)


def today(h, photo, *items):
    """What exists now, written across a photograph: (name, line, state)"""
    r = "".join(f'<li><h3>{inline(n)}</h3><p>{inline(l)}</p><p class="state">{inline(x)}</p></li>' for n, l, x in items)
    return f'<section class="on-black today">{pic(photo, None)}<div class="grid"><h2 class="t-3 c-4">{inline(h)}</h2><ul class="c-8 at-5">{r}</ul></div></section>'


def ahead(h, *rows, tone="black"):
    """A list whose length is the headline. The number stays in view while the rows pass: (state, name, text, photo or None)"""
    r = "".join(f'<li class="rise{"" if ph else " bare"}"><p class="state">{i + 1:02}<span>{inline(st)}</span></p><div class="tx"><h3>{inline(n)}</h3><div class="prose-s">{md(t)}</div></div>{f"""<div class="shot">{pic(ph, None, "(max-width:60em) 100vw, 24vw")}</div>""" if ph else ""}</li>' for i, (st, n, t, ph) in enumerate(rows))
    return f'<section class="on-{tone} band ahead"><div class="grid"><div class="c-4"><div class="hold-on"><h2 class="t-3">{inline(h)}</h2><p class="huge" aria-hidden="true">{len(rows):02}</p></div></div><ol class="c-8 at-5">{r}</ol></div></section>'


def call(h, line, button, items=(), sub="", tone="sand"):
    """A band that asks for one thing. Items are names, or (name, path) pairs."""
    it = "".join(f'<li>{f"""<a href="{x[1]}">""" if isinstance(x, tuple) else "<div>"}<span>{i + 1:02}</span><b>{inline(x[0] if isinstance(x, tuple) else x)}</b>{"</a>" if isinstance(x, tuple) else "</div>"}</li>' for i, x in enumerate(items))
    low = f'<div class="grid low"><p class="t-3 c-6">{inline(sub)}</p><ol class="c-6 at-7">{it}</ol></div>' if it else ""
    return f'<section class="on-{tone} call"><div class="grid rise"><h2 class="c-6">{inline(h)}</h2><p class="line">{inline(line)}</p><a class="btn" href="{button[1]}">{esc(button[0])}</a></div>{low}</section>'


def counted(h, n, what, tone="black"):
    """Opening whose answer is a number."""
    return f'<section class="opening counted on-{tone}"><h1>{inline(h)}</h1><p class="huge"><span class="sr">{esc(what)}: </span>{n}</p><span class="down" aria-hidden="true"></span></section>'


def doc(body, updated=None, tone="paper", note=""):
    """Long reading page with a contents list that follows the reader."""
    return article_body(body, f'<p class="t-small t-soft gap-b">Last updated {updated}</p>' if updated else "", tone) + note


def clip(name, first=False):
    """A silent shot. Small screens get the smaller file; without a script the poster stays. "bench@23" keeps the part 23% from the left on a narrow screen."""
    name, _, at = name.partition("@"); at = f' style="--at:{at}%"' if at else ""
    v = f"/assets/film/{name}"; a = "" if first else "data-"
    return f'<video{" class=on" if first else ""}{at} muted playsinline preload="{"auto" if first else "none"}" {a}poster="{v}.jpg" width="1600" height="900" aria-hidden="true" tabindex="-1"><source media="(max-width:48em)" src="{v}-s.mp4" type="video/mp4"><source src="{v}.mp4" type="video/mp4"></video>'


def reel(lines, *names):
    """Opening film: moving shots (names that end in .mp4) and photographs, cut like footage."""
    out = []
    for i, n in enumerate(names):
        if n.endswith(".mp4"): out.append(clip(n[:-4], i == 0)); continue
        x = pic(n, "", "100vw", True)
        if i: x = x.replace("srcset=", "data-srcset=").replace("<img src=", '<img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" data-src=').replace("fetchpriority=high", "")
        out.append(x.replace("<picture>", '<picture class="on">' if i == 0 else "<picture>", 1))
    h = "".join(f'<span data-settle>{esc(l)}</span>' for l in lines)
    return f'<section class="hero on-black"><div class="hero-media">{"".join(out)}<div class="copy"><h1 aria-label="{esc(" ".join(lines).replace("© ", ""))}">{h}</h1></div><button type="button" class="hold" aria-pressed="false" hidden>Pause</button></div></section>'


UPDATED = "24 December 2026"
todo = lambda what: f'<span class="todo">to be completed: {what}</span>'

ALT = {
 "own-campus": "Drawing of a ring-shaped building beside dark water at dusk", "own-cell": "Drawing of a cell surface with red bacteria, in the manner of an electron micrograph", "own-inject": "Drawing of a needle entering a single cell",

 "own-crossing": "Drawing of two DNA molecules crossing and exchanging strands", "own-uptake": "Drawing of a bacterium pulling a DNA molecule in through an opening in its surface",
 "own-primers": "Drawing of a short primer paired with a longer strand of DNA, a polymerase at its end",
 "own-plasmid": "Drawing of a complete plasmid, a closed ring of DNA with proteins on it", "own-enzymes": "Drawing of a restriction enzyme whose two halves close around DNA",
 "needles": "Four metal needles filling a rack of sample tubes", "own-platform": "Drawing of a long strand of DNA with ten different proteins on it", "own-strands": "Drawing of a DNA molecule whose two strands have parted, with their bases exposed",
 "stage": "Man in a dark suit behind a pale desk with the SPILHENST name, a large strand of DNA on the screen behind him",
 "own-lobby": "Drawing of an entrance hall with a glowing glass wall and the SPILHENST name on it",
 "own-facade": "Drawing of a building clad in metal panels with the SPILHENST name on its front",
 "own-quantum": "Drawing of an open quantum computer, golden plates hanging from a steel flange engraved SPILHENST",
 "own-chrom": "Drawing of a chromatography machine with two glass columns and six valves, engraved SPILHENST",
 "own-node": "Drawing of three stacked computing units in dark metal, engraved SPILHENST",
 "own-rotor": "Drawing of an ultracentrifuge rotor in black metal, engraved SPILHENST",
 "own-sequencer": "Drawing of a DNA sequencer in dark metal, engraved SPILHENST",
 "own-vessel": "Drawing of a steel bioreactor with a round window, engraved SPILHENST",

 "corridor": "Dark concrete passage under a strip of light", "surface-black": "Droplets on a black surface in raking light",
 "racks": "Rows of server racks in a dark room", "racks-panel": "Cabling on the back of a server rack", "wafer": "Close view of the circuits on a silicon wafer", "wafer-grid": "Grid of dies on a silicon wafer", "wafer-disc": "Silicon wafer seen edge to edge",
 "robot-arm": "Robotic arm above a work surface", "microscope-dark": "Microscope stage and objective in low light", "objective": "Microscope objectives seen from below",
 "pipette-bottle": "Pipette above a glass bottle", "drop": "Drop of liquid leaving a pipette", "bottles-dark": "Laboratory bottles on a dark shelf",
 "glass-rods": "Small glass vessels catching the light", "glass-sphere": "Glass sphere on a dark background", "bubbles": "Bubbles rising through dark liquid", "molecule": "Molecular model on a dark background",
 "droplets-amber": "Amber droplets on a dark surface", "droplets-dark": "Dark droplets under a lens", "helix": "Rendering of a DNA double helix", "helix-gold": "Golden rendering of a DNA double helix", "helix-dust": "DNA double helix made of fine particles",
 "wave-lines": "Interwoven white lines forming a wave", "lightbox": "Person at an illuminated work table", "window-silhouette": "Silhouette of a person at a window",
 "colonies": "Colonies growing on a petri dish", "colonies-dense": "Dense colonies on an agar plate", "colonies-amber": "Amber agar plate with colonies", "rings": "Two dark spheres in front of a bright light", "cell-texture": "Cells in dark field microscopy",
 "cells-glow": "Fluorescent cells on black", "cells-cyan": "Cells stained in cyan", "cells-red": "Cells stained in red", "cytoskeleton": "Fluorescent cytoskeleton of a cell", "nuclei": "Stained cell nuclei", "chromosomes": "Stained chromosomes",
 "bacteria-sem": "Bacteria under a scanning electron microscope", "virions": "Particles under an electron microscope"}
_pic = pic
def pic(name, alt="", sizes="100vw", eager=False): return _pic(name, ALT[name] if alt is None else alt, sizes, eager)
def bleed(name, alt=None): return f'<section class="bleed">{pic(name, alt, "100vw", True)}</section>'


def co(path, name, title, desc, photo, *blocks, **k): page(path, name, title, desc, *blocks, photo=photo, **k)


def more(path, *blocks):
    """Adds sections to a page, just before its closing links."""
    b = PAGES[path]["blocks"]; i = len(b) - 1
    while i > 0 and isinstance(b[i], str) and ('class="pair"' in b[i][:60] or ('class="list"' in b[i] and path.startswith("/legal/"))): i -= 1
    b[i + 1:i + 1] = blocks


def tab(h, cols, body, intro="", tone="paper", cap=None): return block(h, table(cols, body, cap), tone, intro)


from pmap import pmap as _pmap

# Features of pUC19 found in the sequence itself: open reading frames of at least sixty
# codons on either strand, three of the motifs the application looks for, and the span
# of the polylinker. The names come from the published map; the positions were calculated.
PUC19_FEATURES = [
    ("lacZ alpha", 146, 469, -1, "cds", "An open reading frame of 108 codons on the reverse strand. The name comes from the published map of pUC19."),
    ("AmpR", 1626, 2486, -1, "cds", "An open reading frame of 287 codons on the reverse strand. This is the beta-lactamase that makes the plasmid resistant to ampicillin."),
    ("MCS", 396, 452, 1, "mcs", "From the first base of the EcoRI site to the last base of the HindIII site. All nine sites in this molecule lie inside these 57 bases."),
    ("lac operator", 487, 507, -1, "motif", "One of the four motifs the application looks for when it reads a sequence it has not seen before."),
    ("M13 forward", 379, 395, 1, "primer", "A standard sequencing primer site, and one of the four motifs the application looks for."),
    ("M13 reverse", 465, 481, -1, "primer", "A standard sequencing primer site, and one of the four motifs the application looks for."),
]


def pmap(ref="puc19", feats=None, cap="", split=False):
    """A circular map drawn from a real record, with every label placed by calculation."""
    return _pmap(REF[ref], feats if feats is not None else PUC19_FEATURES, MOTIF, inline(cap), split=split)

