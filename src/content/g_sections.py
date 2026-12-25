from kit import *


def sec(path, name, title, desc, photo, h, ld, *blocks, kind="page"):
    page(path, name, title, desc, opening(h, "black"), bleed(photo), lead(ld, "black"), *blocks, photo=photo, kind=kind)


sec("/platform", "Platform", "The SPILHENST Platform", "The SPILHENST desktop application: ten connected workspaces for maps, sequences, primers, enzymes, cloning plans, gels and analysis.", "microscope-dark",
    "Ten workspaces. One molecule underneath.", "The platform is a desktop application in which every view describes the same construct. Select a feature on the map and it is selected in the sequence. Change a base and the map is drawn again.",
    triple(("Plasmid map", "The whole construct in one view", "A circular or linear drawing with features, positions and restriction sites. You can zoom from the complete molecule to a single region and switch the form of the drawing without losing your selection."),
           ("Sequence", "Both strands, letter by letter", "Paired strands with annotations above them. Editing takes place in the sequence itself, and the map follows. Common motifs and open reading frames can be detected automatically."),
           ("Transcription", "From DNA to RNA to protein", "Shows the complement, the transcript and the translation of the whole construct, of an active feature or of text that you enter."),
           ("Enzymes", "Where the molecule can be cut", "A set of fourteen common restriction enzymes with cut positions, filters for unique cutters and a preview of fragment sizes."),
           ("Primers", "From a region to a pair of oligos", "Choose the start, the end and the length and see the pair with composition and an estimated melting temperature."),
           ("Cloning", "A plan before the bench", "Assembly by restriction and by overlap, with the expected product shown as a construct. One further method is described for reference and is not simulated."),
           ("CRISPR", "Candidate guides on both strands", "Lists candidate sites for one common nuclease with a simple score for first sorting."),
           ("Gel", "The expected pattern", "Draws the lanes that a digest or an amplification should give, next to a reference ladder."),
           ("Analysis", "Composition along the molecule", "Charts of base composition as a profile or in columns, with a short report to copy."),
           ("Signals", "Measured curves beside the construct", "Displays a signal over cycles with smoothing, normalisation and marking of peaks."), tone="black"),
    text("Read this before you rely on it", """Several of these views use simplified models. That is deliberate, it is marked on the screen, and the complete list is public under [known limits](/trust/known-limits).

     The description above refers to the current build of May 2026. It is not offered for download. The order in which the platform will be completed is on the [roadmap](/company/roadmap).""", "stone"),
    opens("Common to every workspace",
          ("Files", "FASTA can be read and written. Projects are stored in readable files on your own disk. See [data handling](/trust/data-handling)."),
          ("Languages", "English, Czech, German, Japanese and Chinese. See [languages](/company/languages)."),
          ("Connection", "None is needed. The application contains no network functions."),
          ("System", "The current build runs on Windows."), tone="black"),
    pair(("Technology", "/technology", "wafer-grid", "sage"), ("Solutions", "/solutions", "own-chrom", "stone")), kind="software")

sec("/solutions", "Solutions", "Solutions", "How research groups, core facilities, synthetic biology teams and teachers can use SPILHENST to plan and explain genetic constructs.", "own-chrom",
    "The same instrument in four different rooms.", "People who work with constructs have different problems on different floors of the same building. The software does not change. What each group asks of it does.",
    triple(("Molecular cloning", "Know the outcome before you begin", "The plan, the expected product and the expected pattern on a gel are visible together. When the bench disagrees with the screen, you have something precise to compare."),
           ("Synthetic biology", "Parts that remain recognisable", "A design assembled from many parts stays readable when each one keeps its name, its direction and its place. The map shows the arrangement and the sequence shows the detail."),
           ("Core facilities", "Fewer questions, better handovers", "A facility receives constructs described in every possible way. A shared, readable format means that less time goes into finding out what was meant."),
           ("Teaching", "Show the reasoning", "Students can change a construct and watch what follows. No accounts are needed and nothing is recorded. See [education](/company/education)."), tone="black"),
    numbered("What stays the same everywhere",
             ("One source", "A single definition of the construct.", "The drawing, the letters and the plan come from the same model, so they do not have to be reconciled at the end of the week.", "rings", None),
             ("Local work", "The project stays in the room.", "Unpublished work remains on the computers that your institution controls.", "own-node", None),
             ("Readable files", "The next person can open it.", "Projects are text. They can be archived, compared and understood without us.", "racks-panel", None),
             ("Stated limits", "You know when to ask elsewhere.", "Where a result is an estimate, the screen says so, and the [list of limits](/trust/known-limits) says why.", "surface-black", None), tone="stone"),
    text("Tell us about yours", """We are looking for groups whose constructs give existing tools trouble. A description of one difficult case helps us more than a list of wishes. Read how [partnerships](/company/partnerships) work and write to the [contact address](/contact).

     You will not find customer stories on this page, because there is no public release and therefore no customers yet. When we publish some, they will be real.""", "panel"),
    pair(("Partnerships", "/company/partnerships", "robot-arm", "sage"), ("Platform", "/platform", "microscope-dark", "stone")))

sec("/technology", "Technology", "Technology", "The technology behind SPILHENST: one sequence model, a native C++ and Qt interface, local files and calculations that can be explained.", "wafer",
    "A small number of ideas, applied without exception.", "There is no secret ingredient. The technology consists of a few decisions made early and defended ever since. Together they explain most of what the application feels like to use.",
    triple(("The sequence model", "One object, many views", "The molecule is held once, with its bases, form, strands and annotations. Each view asks it for what it needs. This is why a change made in one place is visible in all the others."),
           ("Circles first", "The origin is only a label", "On a circle, position one is a convention. The next version treats a feature that crosses it as an ordinary feature, which the current build [cannot do yet](/trust/known-limits). See the [sequence model](/technology/sequence-model)."),
           ("Native drawing", "No browser in between", "Maps and strands are drawn directly by the application through Qt. That keeps them sharp at any size and quick to respond."),
           ("Explainable results", "Rules and formulas", "The results come from methods that can be written on a page. There is no built-in trained model. See [artificial intelligence](/trust/artificial-intelligence)."),
           ("Local by design", "Nothing to connect to", "The application contains no network code. It is a limitation that we chose and one that we intend to keep. See [security](/trust/security)."), tone="black"),
    text("How it is engineered", """The way we write, test and release software is described under [engineering](/company/engineering) and [quality](/company/quality). The components we use are listed in the [software supply chain](/trust/supply-chain).

     ## What comes next

     The next version separates the scientific core from the interface completely, so that calculations can be tested on their own. That work opens the [roadmap](/company/roadmap) and begins on 1 January 2027.""", "stone"),
    pair(("Engineering", "/company/engineering", "wafer-grid", "sage"), ("Platform", "/platform", "microscope-dark", "stone")))

sec("/research", "Research", "Research", "The questions SPILHENST studies: representing circular molecules, drawing dense maps, communicating uncertainty and keeping files readable.", "own-vessel",
    "Questions that a better drawing could answer.", "Our research is about representation. How should a circular molecule be stored, drawn, compared and explained so that a person makes fewer mistakes with it? These are problems of computing and design with consequences at the bench.",
    triple(("Representing circles", "What is the right description of a closed molecule?", "Most formats describe a line and add a note that its ends meet. We study representations in which closure is part of the definition, and what they make simpler or harder."),
           ("Drawing dense maps", "Where does the label go?", "When forty features compete for the same quarter of a circle, every program makes choices that hide something. We look for arrangements that hide it honestly."),
           ("Communicating uncertainty", "How does a reader learn to doubt the right number?", "An estimate printed like a measurement will be read as one. We are interested in wording and form that make people check at the right moment."),
           ("Durable files", "Will it open in twenty years?", "We compare how annotations survive a journey through different programs, and what is lost on the way."),
           ("Access without sight", "What does a map sound like?", "Circular maps exclude people who cannot see them. There is little published work on alternatives and we would like to contribute."), tone="black"),
    text("How we publish", """Our findings will be published with the data and the steps needed to repeat them, according to our [scientific standards](/company/scientific-standards). Public records used for tests and figures are listed under [sources](/company/sources).

     Shorter results appear in the [newsroom](/newsroom/research). No peer-reviewed study of ours has been published yet. This page describes what we work on and not what we have proved.

     ## Work with us

     Students can propose a thesis under [early careers](/careers/early-careers). Research groups will find the conditions under [partnerships](/company/partnerships).""", "stone"),
    pair(("Scientific standards", "/company/scientific-standards", "glass-sphere", "sage"), ("Early careers", "/careers/early-careers", "own-sequencer", "stone")))


def sites():
    k = [x for x in ("puc19", "pbr322", "phix174", "lambda") if x in REF]
    e = sorted(REF[k[0]]["sites"])
    return block("Number of recognition sites", table(["Enzyme"] + [REF[x]["name"] for x in k], [[n] + [len(REF[x]["sites"][n]["starts"]) for x in k] for n in e], "Counted by our own script in four public records. Zero means that the enzyme does not cut the molecule."), "black", "Fourteen enzymes included in the application, counted in four standard molecules.")


sec("/reference", "Reference", "Reference", "Reference data calculated by SPILHENST from public sequence records: recognition site counts for fourteen restriction enzymes.", "colonies",
    "Numbers you can recalculate yourself.", "This section contains reference data that we computed from public records. The records are named, the method is simple, and anyone with an afternoon can check us.",
    sites,
    text("How the table was made", """Each record was downloaded from the National Center for Biotechnology Information. A script searched it for the recognition sequence of each enzyme. In circular molecules the search continues across the origin, because a site can lie there too.

     The accession numbers, lengths and composition are listed under [sources](/company/sources).

     ## What the table does not tell you

     It counts sequences and not successful cuts. Methylation, temperature, buffer and the purity of the sample decide what happens in a tube. Follow the instructions of the manufacturer.

     ## Found a difference?

     Send us the enzyme, the record and your count through the [contact page](/contact). If you are right, the table will be corrected and the correction will be noted here.""", "stone"),
    pair(("Sources", "/company/sources", "racks-panel", "sage"), ("Platform", "/platform", "microscope-dark", "stone")))

page("/search", "Search", "Search", "Search all pages of the SPILHENST website. The search runs in your browser and sends nothing to us.",
     '<section class="plain-open on-black"><h1>Search</h1></section><section class="on-black band-s"><div class="grid"><div class="c-12 find-big"><label class="sr" for="q">Search the website</label><input id="q" type="search" autocomplete="off" placeholder="A word, a policy or a role"><p id="count" class="t-soft pad-t" role="status"></p></div><div class="c-12"><ul class="list" id="results"></ul></div><noscript><p class="c-12">Search needs JavaScript. The <a href="/sitemap">sitemap</a> lists every page.</p></noscript></div></section>', noindex=True)


def everything():
    g = {}
    for p, x in PAGES.items():
        if (x["noindex"] and not x.get("fiction")) or p == "/": continue
        g.setdefault("/" + p.split("/")[1], []).append(x)
    names = {"/contact": "Contact", "/sitemap": None}
    body = "".join(f'<section><h2>{esc(PAGES[k]["name"] if k in PAGES else k.strip("/").title())}</h2><ul class="plain">' + "".join(f'<li><a href="{x["path"]}">{esc(x["name"])}</a></li>' for x in sorted(v, key=lambda x: (x["path"].count("/"), x["name"]))) + "</ul></section>" for k, v in g.items() if names.get(k, 1))
    return f'<section class="on-paper band-s"><div class="grid"><div class="c-12 site-list">{body}</div></div></section>'


page("/sitemap", "Sitemap", "Sitemap", "Every page of the SPILHENST website on one screen, grouped by section: platform, company, careers, press, trust and legal.",
     '<section class="plain-open on-paper"><h1>Sitemap</h1><p>Every page of this website, grouped by section.</p></section>', everything)

page("/404", "Page not found", "Page Not Found", "The page you asked for does not exist on the SPILHENST website.",
     opening("This page does not exist.", "black"), lead("The address may contain a typing error, or the page may have moved. The links below lead to the places that people look for most often.", "black"),
     index([("Home", "/", "The beginning"), ("Platform", "/platform", "What the software does"), ("Company", "/company", "Who we are and how we work"), ("Contact", "/contact", "Write to us"), ("Sitemap", "/sitemap", "Every page on one screen")]), noindex=True, bare=True)
