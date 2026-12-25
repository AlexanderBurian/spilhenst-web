from kit import *

page("/", "Home", "SPILHENST: Software for Circular DNA and RNA",
     "SPILHENST builds software for reading, editing and constructing circular DNA and RNA: plasmid maps, sequence editing, cloning, primers, CRISPR guides and gels.",
     '<div class="cover">',
     reel(["© SPILHENST", "AI POWERED SOFTWARE", "FOR GENE EDITING, FROM", "THE FIRST BASE TO", "THE FINISHED PLASMID"],
          "dust.mp4", "bacteria.mp4", "bench@23.mp4", "fork.mp4", "uptake.mp4", "console@76.mp4", "dawn.mp4", "scope.mp4", "recombine.mp4", "display.mp4"),
     '<section class="grid tiles">',
     tile("The SPILHENST platform", "/platform", "Ten instruments over one sequence", "own-ringtop", "full"),
     tile("Sequence", "/platform/sequence", "Edit both strands in place", "own-deep"),
     tile("CRISPR", "/platform/crispr", "Guides on either strand", "own-inject"),
     tile("Primers", "/platform/primers", "From target region to oligo", "own-primers"),
     tile("Cloning", "/platform/cloning", "Plan the cut before the bench", "own-cloning", "tall"),
     tile("Plasmid map", "/platform/plasmid-map", "The whole construct in view", "own-plasmid", "wide"),
     tile("Enzymes", "/platform/enzymes", "Every site, counted", "own-enzymes"),
     gel_tile("Gel", "/platform/gel", "See the digest first", 3, 2838, *[REF["lambda"]["sites"][e]["fragments"] for e in ("HindIII", "EcoRI", "BamHI", "PstI", "SmaI")]),
     "</section>",
     "</div>",
     f'''<section class="band-l ring-band"><div class="grid pmap-head"><h2 class="t-display c-8">2,686 base pairs.<br>Each one addressable.</h2><p class="t-lead t-soft c-3 at-10x">This is pUC19, drawn from its public record. Keep scrolling to draw it, then ask any part of it a question.</p></div>
     {pmap(split=True)}
     <div class="grid pmap-foot"><p class="c-7 t-small t-soft">{inline("Every arc, tick and position was calculated from the 2,686 letters of record L09137.2 of the National Center for Biotechnology Information. The two genes are open reading frames of at least sixty codons found in the sequence itself, and the three short features are motifs the application looks for; their names come from the published map. The faint line inside the ring is the GC content in windows of 180 bases, the window the application uses.")}</p><p class="c-3 at-10x">{link("How the sequence model works", "/technology/sequence-model")}</p></div></section>''',
     photo_rows(("Molecular cloning", "/solutions/molecular-cloning", "Digest, assemble and verify a construct before any enzyme is opened", "own-crossing"),
                ("Synthetic biology", "/solutions/synthetic-biology", "Compose parts into circuits that stay readable", "own-cell"),
                ("Teaching", "/solutions/teaching", "Show students the molecule and the reasoning together", "own-uptake")),
     lambda: news_band(),
     pair(("Our mission", "/company", "own-campus", "sage"), ("Careers", "/careers", "gantry", "stone")),
     kind="page", photo="cell-texture")


def newest(n=6, kind=None):
    a = [p for p in PAGES.values() if p["kind"] == "article" and (not kind or p.get("topic") == kind)]
    return sorted(a, key=lambda p: p["date"], reverse=True)[:n]


def nice(d):
    y, m, dd = d.split("-"); return f"{int(dd)} {'January February March April May June July August September October November December'.split()[int(m) - 1]} {y}"


def story(p):
    return f'<article class="story"><div><h3 class="t-1">{esc(p["name"])}</h3><p class="when"><time datetime="{p["date"]}">{nice(p["date"])}</time><span>{p["topic"]}</span></p><p class="t-soft">{esc(p["desc"])}</p><p>{link("Read the article", p["path"])}</p></div><a class="shot r-16" href="{p["path"]}" tabindex="-1" aria-hidden="true">{pic(p["photo"], "", "(max-width:48em) 100vw, 56vw")}</a></article>'


def news_band():
    a = newest(1)
    if not a: return ""
    return f'<section class="on-paper band"><div class="grid"><h2 class="t-1 c-6">News and research</h2><p class="c-6 right">{link("All articles", "/newsroom")}</p><div class="c-12">{story(a[0])}</div></div></section>'
