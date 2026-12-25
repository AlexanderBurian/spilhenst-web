"""Documentation of the application. Every statement here was checked against the source of the current build."""
from kit import *

DOCS = [("First steps", "/docs/first-steps", "Create or open a construct and find your way around"),
        ("The window", "/docs/interface", "Menu, sidebar, workspaces and the status line"),
        ("Files", "/docs/files", "What a project file holds, and what it does not"),
        ("Map", "/docs/map", "The circular and linear drawing of a construct"),
        ("Sequence", "/docs/sequence", "Reading and editing both strands"),
        ("Annotations", "/docs/annotations", "Adding, finding and checking features"),
        ("Transcription", "/docs/transcription", "From DNA to RNA to amino acids"),
        ("Enzymes", "/docs/enzymes", "Recognition sites, cut counts and the digest preview"),
        ("Primers", "/docs/primers", "A pair of oligos for a region"),
        ("Gel", "/docs/gel", "The expected band pattern beside a ladder"),
        ("Cloning", "/docs/cloning", "Restriction digests, Gibson overlaps and Golden Gate"),
        ("CRISPR", "/docs/crispr", "Finding and ranking guide candidates"),
        ("Analysis", "/docs/analysis", "GC profile, composition and the written report"),
        ("Signals", "/docs/signals", "Reading a series of measured points"),
        ("Keyboard and mouse", "/docs/keyboard", "Every shortcut in one table"),
        ("Languages", "/docs/languages", "Five languages and what each one covers"),
        ("When something goes wrong", "/docs/troubleshooting", "Messages, surprises and what to do about them"),
        ("How this documentation is written", "/docs/standard", "The rule that keeps these pages honest"),
        ("How this website is built", "/docs/website", "The record of our own work on these pages")]


def dp(slug, name, title, desc, h, intro, where, body, *blocks, nxt=(("Known limits", "/trust/known-limits", "surface-black"), ("Roadmap", "/company/roadmap", "tunnel")), photo=None):
    """One documentation page: opening, a lead, the reading column with its contents list, then the other pages."""
    path = f"/docs/{slug}"
    b = md(body); toc = "".join(f'<a href="#{i}">{t}</a>' for t, i in contents(b))
    aside = f'<p class="t-small t-soft gap-b">{inline(where)}<br>Checked against the current build on {UPDATED}.</p>'
    reading = f'<section class="on-paper band-s"><div class="grid"><div class="c-3">{aside}<nav class="toc" aria-label="Contents">{toc}</nav></div><div class="c-8 at-5 prose long">{b}</div></div></section>'
    a, z = nxt
    page(path, name, title, desc, opening(h, "black"), lead(intro, "black"), reading, *blocks,
         index([d for d in DOCS if d[1] != path], "The rest of the documentation"),
         pair((a[0], a[1], a[2], "sage"), (z[0], z[1], z[2], "stone")), kind="docs", photo=photo)


def fig(inner, cap, cls="draw"):
    return f'<figure>{f"<div class={cls} tabindex=0>{inner}</div>" if cls else inner}<figcaption>{inline(cap)}</figcaption></figure>'


page("/docs", "Documentation", "Documentation", "Documentation for the SPILHENST application: every workspace, every file format and every shortcut, written from the program itself.",
     opening("Everything the program does, written down by somebody who read the code.", "black"),
     lead("Nineteen pages that describe the application as it is today, including the parts that are incomplete. Where a function is missing, the page says so and names the stage of the roadmap it belongs to.", "black"),
     index(DOCS[:3], "Start here"), index(DOCS[3:14], "The workspaces"), index(DOCS[14:], "Reference"),
     text("What this documentation is, and is not", """It is a description of the build that exists on our own machines on 24 December 2026. That build is **not offered for download**, because it has faults we have published under [known limits](/trust/known-limits). Development of the version meant for other people begins on 1 January 2027.

     So why write the documentation first? Three reasons.

     1. **It finds faults.** Describing a function forces somebody to use it in order and to read what it really does. Four of the faults on our limits page were found while these pages were being written.
     2. **It fixes the vocabulary.** A construct, an annotation, a workspace, a project file. If the words are decided now, the program, the website and the help text can agree from the first release.
     3. **It is a promise you can hold us to.** A page that describes a button which then behaves differently is a bug report with a date on it.

     ## How to read a page

     Every page begins with where the thing is in the application, states what it does, and ends with what it does not do. The last part is not an apology. It is the part you need before you depend on a result.

     Numbers, limits and rules in these pages were taken from the program itself, not from memory. The method is on the page about [how this documentation is written](/docs/standard).

     ## If a page is wrong

     Tell us through the [contact page](/contact). A documentation error is a real error: somebody acted on it. We correct the page, and if the program was the thing in the wrong, the correction says which of the two we changed.""", "stone"),
     pair(("Platform", "/platform", "microscope-dark", "sage"), ("Known limits", "/trust/known-limits", "surface-black", "stone")),
     kind="collection", photo="hall-light")

dp("first-steps", "First steps", "First Steps", "How to create, open and import a construct in SPILHENST, what the setup dialog asks for, and the first five minutes in the application.",
   "Four ways in. One of them is the right one for you.",
   "The application always has exactly one construct open. Everything else, the map, the strands, the digest and the gel, is calculated from it. So the first question is where that construct comes from.",
   "In the application: the File menu, or the four buttons at the top of the sidebar.",
   """## The four ways to begin

| Way | Use it when | What you get |
| New sequence | You have letters, or nothing yet | An empty construct, a sequence you paste, or a run of N bases to fill in later |
| New demo construct | You want to see the program work | A generated plasmid of about 7,235 bases with nine annotations |
| Import FASTA | A colleague or a database sent you a file | The letters, and optionally a first set of annotations |
| Open workspace | You worked on this before | The construct with its annotations, exactly as you saved it |

All four lead to the same place: a saved file and a construct on screen. The demo is the quickest way to find out whether the program suits you, and it is the only construct that is not a real molecule.

## The setup dialog

Three of the four ways open the same dialog before anything is created. It asks six things, and they are not decoration. Each one changes how later views behave.

**Sequence name.** It becomes the name in the title bar, in the header line and in the exported FASTA. Choose the name of the construct and not the name of the experiment.

**Sequence mode.** DNA or RNA. This decides whether the letters are shown with T or with U, and whether a partner strand is drawn. Internally the molecule is always stored with T, so switching does not damage anything.

**Sequence seed.** Only when you create a new sequence or import. You can paste the letters, ask for a chosen number of N bases as a placeholder, or create an empty file. Two checkboxes belong to the pasted text: one reverses and complements it before it is used, the other looks for [common features and open reading frames](/docs/annotations).

**Strandedness.** Double or single. A single-stranded molecule is shown without the partner lane, and the lane says so instead of showing letters.

**Topology.** Circular or linear. This is the most consequential choice in the dialog. It decides whether the map opens as a ring or as a line, and it is part of what the file remembers. Be aware of one fault while you choose: in this build the search for restriction sites does not look across the join of a circle. The page on [enzymes](/docs/enzymes) explains what that costs you.

**Save location.** A file name and a folder. The file is written straight away, before you have done anything, and the folder becomes the workspace folder shown in the sidebar. There is no unsaved, untitled state to lose.

## Importing a FASTA file

The importer reads every line of the file, keeps the characters A, T, C, G, U and N, and throws the rest away silently. Then the setup dialog appears with the sequence already in it, the name taken from the description line, and the topology set to linear, because that is what a plain FASTA usually holds.

Two things to know before you trust it.

- **A file with several records becomes one sequence.** The importer joins everything it finds, and the construct keeps the name from the last description line. If you were sent a multi-record file, split it before importing.
- **A FASTA file carries no annotations.** If the checkbox for detection is on, the program looks for four known motifs and for long open reading frames. Everything it finds is a suggestion that you can delete.

## The first five minutes

1. Create the demo construct. It is the fastest way to see every view with real content in it.
2. Open the **MAP** tab. Click a feature. Watch the sidebar on the left: the tree, the inspector and the small ring all follow your click.
3. Open the **SEQUENCE** tab and find the same feature above the letters. The selection travelled with you.
4. Open **ENZYMES** and press *Show unique cutters*. These are the enzymes that cut this construct exactly once.
5. Open **GEL** and press *Run unique-cutter digest*. The pattern beside the ladder is what the first four steps add up to.

If all five worked, you have seen the shape of the whole application. The rest of this documentation is detail.

## Where your file is

In the folder you chose in the dialog, or in your Documents folder if you accepted the suggestion. The file has the ending `.dna` and it is readable text, as the page on [files](/docs/files) describes. Nothing is sent anywhere, as [data handling](/trust/data-handling) explains.""",
   nxt=(("The window", "/docs/interface", "concrete-level"), ("Files", "/docs/files", "racks")), photo="corridor")

dp("interface", "The window", "The Application Window", "A tour of the SPILHENST window: the header line, the sidebar with the workspace browser and overlays, the eleven tabs and the status line.",
   "One window. No floating palettes to lose.",
   "The application is one window divided into four parts that never move: a header line, a sidebar, a strip of tabs and a status line. Everything happens in the large area in the middle.",
   "In the application: the whole window.",
   """## The header line

A single line above the tabs, rebuilt after every change. It reads: the name of the construct, its length, its GC content, the number of annotations, DNA or RNA, and whether it is double or single stranded.

It is the fastest check in the program. If you paste a sequence and the length does not change, the paste did not arrive.

## The sidebar

The sidebar is 368 pixels wide and holds five groups, from top to bottom.

**Workspace browser.** A search box and a tree with three branches: the current file, other files you have opened in this session, and every sequence file in the workspace folder. The program remembers the last twelve files you opened. Double-click a file to open it. The folder shown is the folder of the current file, or your Documents folder if nothing is open yet. Files with the endings `.dna`, `.json`, `.fa`, `.fasta`, `.fna` and `.txt` are listed; the first two open as workspaces, the FASTA endings go through the import dialog.

**Map overlays.** What the drawing shows. Feature visibility has five settings: all annotations, coding and markers, regulatory features, primers, or only the active one. Restriction sites have three: hide, unique cutters, show all. Four checkboxes control the coordinate ruler, the site labels, the feature ranges and whether names are written inside the arcs.

**Sequence overlays.** Three checkboxes for the complement strand, the translation of the active feature and the enzyme site labels, plus the number of bases in a row, between 30 and 120.

**Project annotations.** A table of every feature with its type and its range. Clicking a row makes that feature active everywhere.

**Annotation inspector.** The active feature in detail: its kind, its range, its length, its GC content, its strand, a small ring showing where it sits, its first codons, its notes, the first 120 bases and the first 40 amino acids.

## The tabs

Eleven tabs sit above the working area, and the View menu lists the same ones. Ten of them are documented here.

| Tab | What it is for | Page |
| MAP | The construct as a circle or a line | [Map](/docs/map) |
| TRANSCRIPTION | DNA to RNA to protein, on any piece of sequence | [Transcription](/docs/transcription) |
| SEQUENCE | Reading and editing the letters | [Sequence](/docs/sequence) |
| ENZYMES | Recognition sites and the digest preview | [Enzymes](/docs/enzymes) |
| PRIMERS | A pair of oligos for a region | [Primers](/docs/primers) |
| ANALYSIS | GC profile, composition and a written report | [Analysis](/docs/analysis) |
| SIGNALS | A series of measured points | [Signals](/docs/signals) |
| GEL | The expected band pattern | [Gel](/docs/gel) |
| CLONING | Digests, Gibson overlaps, Golden Gate | [Cloning](/docs/cloning) |
| CRISPR | Guide candidates and their ranking | [CRISPR](/docs/crispr) |

The eleventh tab in this build is a workspace about genetic traits. It is not documented here and it will not be part of the product we release. SPILHENST is a tool for constructs, and what a person's genes may say about them is a different product with different duties, as the [roadmap](/company/roadmap) states.

## The status line

The bottom edge. The left half shows the last thing that happened and clears itself after six seconds. The right half shows the topology, the molecule, the strandedness and the number of enzymes that cut this construct exactly once.

Two habits are worth forming. Read the left half after every action that has no visible result, because that is where a refusal appears. Read the right half before you choose an enzyme, because the count changes with every edit.

## What the window does not do

- It cannot be split, and two constructs cannot be opened side by side. Comparison belongs to the review stage of the [roadmap](/company/roadmap).
- The layout cannot be rearranged or saved. Every session starts the same way, which is deliberate while the views are still moving.
- There is no dark and light choice. The application is dark, because most of its drawings are lines on black.
- A screen reader cannot work with it at present. This is the most serious gap in the program and it is listed under [accessibility](/trust/accessibility) and [known limits](/trust/known-limits).""",
   nxt=(("Map", "/docs/map", "own-plasmid"), ("Keyboard and mouse", "/docs/keyboard", "wafer-grid")), photo="concrete-level")

dp("files", "Files", "Project Files and Formats", "What a SPILHENST project file contains field by field, how FASTA import and export behave, and which parts of your work are not saved.",
   "A file you can read without us.",
   "A project file is plain text in the JSON format, with the ending `.dna`. You can open it in any text editor, read every field and repair it by hand. That is deliberate: a format nobody can inspect is a format nobody can rescue.",
   "In the application: the File menu, and the workspace browser in the sidebar.",
   """## What a project file holds

The file has eight fields about the molecule and a list of annotations.

| Field | Meaning |
| `name` | The name of the construct, shown in the header and used for the FASTA export |
| `sequence` | The letters, always stored as DNA with T, in upper case |
| `topology` | Circular or Linear |
| `molecule` | DNA or RNA |
| `strandedness` | Double-stranded or Single-stranded |
| `organism` | A free line of text, filled in by the program when it creates a file |
| `notes` | A free note about the whole construct |
| `created` | When the construct was made, to the second |

Each annotation adds eight more fields: `name`, `kind`, `start`, `end`, `color`, `strand`, `notes` and `translate`. Positions are counted from one and both ends are included, so a feature from 100 to 120 is 21 bases long.

## What is not in the file

Three things that exist on screen are not written to disk, and you should know which.

- **The measured points behind the signal view.** The demo construct carries a series of points that the [signals](/docs/signals) workspace draws. Saving the file and opening it again leaves that view empty. This is a fault, not a decision, and it is on our [list of limits](/trust/known-limits).
- **Your view settings.** Overlays, bases per row, zoom and the active feature start again at their defaults.
- **Any history.** There is no undo in this build, and nothing about previous states is kept. A file is a photograph of one moment.

## Saving

*Save workspace* writes to the file you already have, with no dialog and no backup copy of the previous state. *Save workspace as* asks for a name and suggests the folder of the current file. If the name you type has no ending, `.dna` is added.

The program does not save by itself. If it closes, whatever you changed since the last save is gone. Until automatic saving arrives in the first stage of the [roadmap](/company/roadmap), save after every change you would not want to make twice.

## FASTA export

*Export FASTA* writes one description line and then the sequence in lines of 60 characters. The description line holds the name, the topology and the length, separated by vertical bars.

```
>SPILHENST_VECTOR | Circular | 7 235 bp
GATCTCGAGCTCGGTACCCGGGGATCCTCTAGAGTCGACCTGCAGGCATGCAAGCTTGGC
...
```

Everything else is lost in the export: the annotations, the notes and the strandedness. FASTA has no place for them. Export it when another program needs only the letters, and keep the project file as the original.

## FASTA import

Described step by step under [first steps](/docs/first-steps). Two rules decide what you get.

- Characters that are not A, T, C, G, U or N are dropped without a message. This is usually what you want, because it removes line numbers and spaces. It also means that a file in the wrong format can import as a short nonsense sequence instead of failing.
- A file with several records is joined into one molecule.

Annotated formats, such as GenBank or the files written by other design programs, cannot be read in this build. Import that keeps annotations is the whole point of the exchange stage of the [roadmap](/company/roadmap).

## Repairing a file by hand

Because the format is plain text, a damaged file can often be saved. Open it in a text editor and check three things: that it begins with `{` and ends with `}`, that every annotation has a `start` and an `end` within the length of the sequence, and that the sequence contains nothing but letters.

The program is forgiving when it reads. A missing field takes a sensible default, and an annotation that reaches past the end of the sequence is pulled back to the last base. A file that it cannot parse at all produces the message *Invalid sequence workspace file* and nothing is opened, so the file on disk is untouched.

## Where your files live

Wherever you put them. The program has no library, no database and no hidden folder of its own. It never transmits a sequence, as [data handling](/trust/data-handling) sets out, and there is no copy of your work anywhere but on your machine. Backing it up is therefore your job, and we recommend treating a construct file like a laboratory notebook page.""",
   nxt=(("First steps", "/docs/first-steps", "corridor"), ("Data handling", "/trust/data-handling", "racks-panel")), photo="racks")
