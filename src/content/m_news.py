"""Newsroom: the template for articles, the overview and one page per topic. The articles are in n_measured.py."""
import sys
from kit import *
from a_home import newest, nice

EXP = json.loads((SRC / "data/experiments.json").read_text(encoding="utf-8"))
PUBLIC = "--public" in sys.argv  # a build for the public leaves invented stories out
TOPICS = {"Research": ("/newsroom/research", "Research", "What we measured, how we measured it and what it means for somebody who works with circular molecules."),
          "Engineering": ("/newsroom/engineering", "Engineering", "How the software and this website are built, with the numbers behind the decisions."),
          "Company": ("/newsroom/company", "Company", "Decisions, plans and changes at SPILHENST, explained by the people who made them.")}


def article(slug_, name, title, desc, date, topic, photo, lead, body, figs=None, basis="", also=(), fiction=False, alt=None):
    """body is Markdown. A line with %%key%% is replaced by figs[key]. fiction=True marks an invented story: it is kept
    away from search engines and disappears from the public build."""
    if fiction and PUBLIC: return
    b = md(body)
    for k, v in (figs or {}).items():
        assert f"<p>%%{k}%%</p>" in b, (slug_, k); b = b.replace(f"<p>%%{k}%%</p>", v)
    assert "%%" not in b, slug_
    words = len(re.sub(r"<[^>]+>", " ", b).split()); path = f"/newsroom/{slug_}"; toc = "".join(f'<a href="#{i}">{t}</a>' for t, i in contents(b))
    info = {"Published": nice(date), "Topic": f"[{topic}]({TOPICS[topic][0]})", "Reading time": f"{max(2, round(words / 220))} minutes"}
    if basis: info["Based on"] = basis
    page(path, name, title, desc,
         f'<section class="on-paper art-head"><div class="grid"><h1 class="c-10">{inline(name)}</h1><p class="t-lead c-7">{inline(lead)}</p><div class="c-12">{facts(info)}</div></div></section>',
         f'<section class="on-paper"><div class="grid"><div class="c-12 shot r-21">{pic(photo, alt, "100vw", True)}</div></div></section>',
         f'<section class="on-paper band"><div class="grid"><div class="c-3"><nav class="toc" aria-label="Contents">{toc}</nav></div><div class="c-8 at-5 prose long">{b}</div></div></section>',
         lambda: others(path, topic), related(*also, title="Pages mentioned here"),
         kind="article", date=date, photo=photo, topic=topic, noindex=fiction, fiction=fiction)


def card(p): return f'<a class="card" href="{p["path"]}"><span class="shot">{pic(p["photo"], "", "(max-width:48em) 100vw, 32vw")}</span><h3>{esc(p["name"])}</h3><p>{nice(p["date"])}</p></a>'


def others(path, topic):
    a = [p for p in newest(99) if p["path"] != path]; a = ([p for p in a if p["topic"] == topic] + [p for p in a if p["topic"] != topic])[:3]
    return f'<section class="on-stone band"><div class="grid"><h2 class="t-1 c-6">More from the newsroom</h2><p class="c-6 right">{link("All articles", "/newsroom")}</p><div class="c-12 cards">{"".join(map(card, a))}</div></div></section>'


def row(p):
    return f'<li><a href="{p["path"]}"><span class="tx"><b>{esc(p["name"])}</b><span class="ds">{esc(p["desc"])}</span><span class="link">Read more</span></span><span class="wh"><time datetime="{p["date"]}">{nice(p["date"])}</time><span>{p["topic"]}</span></span><span class="shot">{pic(p["photo"], "", "(max-width:48em) 40vw, 16vw")}</span></a></li>'


def room(topic=None):
    a = [p for p in newest(99) if topic in (None, p["topic"])]; here = "/newsroom" if not topic else TOPICS[topic][0]
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == here else ""}>{n}</a>' for n, h in [("All", "/newsroom")] + [(t, v[0]) for t, v in TOPICS.items()])
    f = a[0]; h, line = ("Newsroom", "Research, engineering and company news from SPILHENST.") if not topic else TOPICS[topic][1:]
    top = f'<div class="c-12 lead-story"><div><h2 class="t-1"><a href="{f["path"]}">{esc(f["name"])}</a></h2><p class="when"><time datetime="{f["date"]}">{nice(f["date"])}</time><span>{f["topic"]}</span></p><p>{esc(f["desc"])}</p><p>{link("Read the article", f["path"])}</p></div><a class="shot r-16" href="{f["path"]}" tabindex="-1" aria-hidden="true">{pic(f["photo"], "", "(max-width:48em) 100vw, 50vw", True)}</a></div>'
    return f'''<section class="on-paper news-head"><div class="grid"><h1 class="c-7">{h}</h1><p class="t-lead c-5">{line}</p>{top}</div></section>
<section class="on-black sift"><div class="grid"><div class="c-6 field-line"><label class="sr" for="sift">Filter articles</label><input id="sift" type="search" autocomplete="off" placeholder="Search articles"></div><nav class="c-6" aria-label="Topics">{nav}</nav></div></section>
<section class="on-paper band-s"><div class="grid"><h2 class="t-1 c-9">{"All articles" if not topic else f"All articles in {topic.lower()}"}</h2><p class="c-3 right" id="sift-n" role="status">{len(a)} articles</p><ol class="c-12 news-list" id="sift-list">{"".join(map(row, a))}</ol></div></section>'''


page("/newsroom", "Newsroom", "Newsroom", "News from SPILHENST: research on circular DNA and RNA, engineering notes with the numbers behind them, and announcements from the company.",
     lambda: room(), pair(("Press", "/press", "window-silhouette", "sage"), ("Research", "/research", "petri-hand", "stone")), kind="collection", photo="wave-lines")
page("/newsroom/research", "Research articles", "Research Articles", "Articles about circular molecules: measurements on public sequence records, the method behind each result and the limits of what it shows.",
     lambda: room("Research"), pair(("Scientific standards", "/company/scientific-standards", "glass-sphere", "sage"), ("Research", "/research", "petri-hand", "stone")), kind="collection", photo="helix-dust")
page("/newsroom/engineering", "Engineering articles", "Engineering Articles", "Articles about how SPILHENST is built: drawing dense maps, sequence models, file formats, speed and the weight of our own website.",
     lambda: room("Engineering"), pair(("Engineering", "/company/engineering", "gantry", "sage"), ("Technology", "/technology", "wafer-disc", "stone")), kind="collection", photo="gantry")
page("/newsroom/company", "Company articles", "Company Articles", "Announcements and decisions from SPILHENST: when development starts, what we publish and how the company intends to work.",
     lambda: room("Company"), pair(("Principles", "/company/principles", "concrete-level", "sage"), ("Roadmap", "/company/roadmap", "tunnel", "stone")), kind="collection", photo="concrete-level")
