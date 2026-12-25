"""How the documentation and the website itself are made. The record of our own work."""
from kit import *
from o_docs import dp

dp("standard", "How this documentation is written", "The Documentation Standard", "The rule behind every page of SPILHENST documentation: nothing is described from memory, limits are named, and a wrong page is treated as a defect.",
   "Not a word of this was written from memory.",
   "Documentation is the part of a product where optimism is cheapest and most expensive. A page costs nothing to write and it is believed completely. So we work to a rule that is easy to state and uncomfortable to follow.",
   "About the pages in this section.",
   """## The rule

**Nothing is described unless somebody opened the source of the program and read what that part actually does.**

Not the design note. Not the commit message. Not the memory of the person who wrote it. The code that runs.

Every number in this documentation came out of the program: the zoom range, the window of 180 bases in the GC profile, the fourteen enzymes, the ceiling of 75 on a guide score, the nineteen bands in the ladder, the 297 bases of the random reading frame. Where a page says *in practice*, somebody worked out what the practice is.

## What the rule produced

Writing these pages found four faults that were not on our list before. The one about guide scores was not a fault at all, only a surprise: the scale runs to 100 and nothing can ever score above 75, which we did not know until the rules were added up on paper.

The other three were real, and they are now on the [list of limits](/trust/known-limits) with the rest: the measured points of the signal view are not saved with the file; a FASTA file with several records is merged into one molecule without a word; an edit that shortens a construct trims an annotation silently.

That is the practical argument for documenting a program before releasing it. Describing a function in order, as a user would meet it, is a slow and unusually thorough review.

## Four habits that go with the rule

**Name the limit in the same breath as the feature.** The page on [primers](/docs/primers) says what the workspace calculates and then lists five checks it does not make. A reader who stops halfway should still be safe.

**Say which version.** Every page in this section says that it was checked against the current build on 24 December 2026. When the program changes, the page is wrong until somebody checks it again, and the date is how you know.

**Use the words the program uses.** If the button says *Run unique-cutter digest*, the page says that too, even when a better phrase exists. The place to fix a clumsy name is the program.

**Do not describe intentions.** The roadmap is for what we plan. Documentation is for what exists. A page that mixes the two leaves the reader unable to tell which is which, and the mixture always flatters the product.

## What is deliberately left out

The eleventh tab of the current build is a workspace about genetic traits. It is not documented, and it will not be part of what we release. The reason is on the [company page](/company): interpreting what a person's genes may say about them is a different product with different duties, and it is not this one.

We mention it rather than quietly omitting it, because somebody who opens the program will see the tab and should not have to wonder whether their copy is broken.

## When a page is wrong

Tell us through the [contact page](/contact). A documentation error is a real defect: somebody read it and acted on it.

Our side of that is to say what we changed. If the page was wrong, we correct the page. If the program behaved differently from its own documentation, the correction says that the program was the thing in the wrong, and what we did about it. A correction that hides which of the two moved is not a correction.

## Why it is written in plain language

Because the people who most need documentation are the ones with the least context: the student in the second week, the colleague covering for somebody on leave, the person who inherited a construct and a file they did not make.

Jargon is efficient between equals and a wall for everybody else. Where a technical term is the only honest word, we use it and explain it once. Where a simpler word will do, the simpler word is better writing anyway.""",
   nxt=(("Known limits", "/trust/known-limits", "surface-black"), ("How this website is built", "/docs/website", "wafer")), photo="own-sequencer")

dp("website", "How this website is built", "How This Website Is Built", "The record of our own work on these pages: one stylesheet, a small generator, photographs with their credits, and the checks that run before anything is published.",
   "A hundred pages, one stylesheet, no tracking.",
   "This page documents the website you are reading, in the same way the other pages document the application. It exists because we ask other people to show their work, and the request is worth very little if we do not.",
   "About these pages, not about the application.",
   """## What it is made of

Static files. Every page is HTML written to disk before anybody asks for it, so there is nothing to execute when you arrive, nothing to query, and nothing that can be slow because somebody else is also reading.

| Part | Size |
| The stylesheet | One file, about 53 kB |
| The script | One file, about 18 kB |
| Typefaces | Three files, about 157 kB in total, served from this site |
| Pictures | 31 photographs and 17 drawings of our own, rendered into every size and format the page needs |
| Films | Ten, without sound, each in two sizes |

There is no framework, no component library and no build step that downloads a thousand packages. The whole generator is about 540 lines of Python in three files, and the pages themselves are another four and a half thousand lines of text and structure.

## How a page is made

The text of every page lives in a Python file as a series of blocks: an opening, a lead, a table, a numbered sequence, a set of questions, a closing pair of links. There are about fifty kinds of block, and each one knows how to write itself as HTML.

That is the whole trick, and it is the reason the site looks like one thing. A block cannot be styled differently on one page, because there is only one of it. If a table looks wrong, it looks wrong everywhere, somebody notices, and the fix lands everywhere at once.

The style was written before the first page. A rule we set ourselves at the start: no page may introduce a colour, a spacing or a kind of element that does not already exist. Where a page needed something new, the block went into the shared set and the other pages inherited it.

## The script, and what happens without it

The script does four things: it opens the menu, it draws the sequence ring on the home page, it filters the article list, and it settles the opening line on the first screen.

Every one of them has a plain version behind it. With scripting switched off the menu is a list of links, the ring is a still picture, the article filter disappears and all the articles are listed, and the opening line is simply there. Nothing on this site is unreachable without scripting, and we test that.

## Pictures

Of the 31 photographs, 30 are from Unsplash and one is from Pexels, all used under licences that allow commercial use. Every one of them is credited by name on the [picture credits page](/legal/photo-credits). One film is from Pexels too. The other films and 17 of the pictures are computer renderings we made ourselves, and the same page says what they are and what they are not.

Each picture is rendered to several widths and served in a modern format, so a phone fetches a small file and a large screen fetches a large one. The pages that do not need a photograph do not have one.

Everything that looks like a diagram on this site is drawn from data, not illustrated. The ring on the home page, the sequence strands, the gel and the enzyme tables come from four public records, as the [enzyme reference](/reference/enzymes) sets out. Nothing was drawn by hand to look convincing.

## What runs before anything is published

A check over every page that refuses to pass on thirteen kinds of problem, among them: a link pointing at a page that does not exist, a heading level skipped, a page with no heading or with two, a title or description that duplicates another page's, a description outside the length that search engines will show, a picture without a description for screen readers, and a page that nothing else links to.

A second check opens every page in a real browser at two widths and looks for text overflowing its container, a script error, a picture that failed to load, and text whose contrast against its background is too low to read.

Both have to come back empty. They are not a quality standard; they are the floor.

## What this website does not do

- **No tracking of any kind.** No analytics, no pixels, no fingerprinting, nothing that counts you.
- **No cookies.** The site sets none, and there is no banner because there is nothing to ask about.
- **No third-party requests.** Everything you load comes from one host. The typefaces are served from here rather than from a font service, which is a privacy decision before it is a speed one.
- **No forms that collect anything** beyond what the [contact page](/contact) needs to reply to you.

The [privacy policy](/legal/privacy) says the same in the language a lawyer would use. We measured what a visit actually costs and published the numbers in the [newsroom](/newsroom/what-this-website-weighs).

## Why write this down

Two reasons.

A claim about privacy that cannot be checked is a slogan. Ours can be checked: open the network panel of your browser and count the hosts.

And a site that holds a company's promises should be made the way the company says it works. If we ask you to believe that our application calculates everything from the sequence rather than keeping a convenient copy, it would be strange to build the website that says so out of borrowed scripts and other people's trackers.""",
   nxt=(("Documentation", "/docs", "own-facade"), ("Picture credits", "/legal/photo-credits", "lightbox")), photo="wafer")


# ── The documentation is linked from the pages it describes ──────────────────
for _p, _d, _n in [("/platform/plasmid-map", "/docs/map", "Map"), ("/platform/sequence", "/docs/sequence", "Sequence"),
                   ("/platform/enzymes", "/docs/enzymes", "Enzymes"), ("/platform/cloning", "/docs/cloning", "Cloning"),
                   ("/platform/primers", "/docs/primers", "Primers"), ("/platform/gel", "/docs/gel", "Gel"),
                   ("/platform/crispr", "/docs/crispr", "CRISPR")]:
    more(_p, index([(f"{_n} workspace", _d, "Every control on this screen, written from the program itself"),
                    ("Keyboard and mouse", "/docs/keyboard", "Every shortcut in one table"),
                    ("When something goes wrong", "/docs/troubleshooting", "Messages, surprises and what to do about them")], "Documentation"))

more("/platform", index([("Documentation", "/docs", "Nineteen pages covering every workspace, file format and shortcut"),
                         ("First steps", "/docs/first-steps", "The four ways to open a construct, and the first five minutes"),
                         ("Known limits", "/trust/known-limits", "What the current build gets wrong, in our own words")], "Before you start"))
more("/trust/known-limits", index([("When something goes wrong", "/docs/troubleshooting", "The same faults from the side of somebody using the program"),
                                   ("How this documentation is written", "/docs/standard", "The rule that found four of the faults on this page")], "In the documentation"))
more("/company/languages", index([("Languages in the application", "/docs/languages", "What each of the five languages covers, and what stays in English")], "In the documentation"))
more("/company/engineering", index([("How this website is built", "/docs/website", "One stylesheet, a small generator and the checks that run before publishing"),
                                    ("How this documentation is written", "/docs/standard", "Nothing described from memory")], "The record of our own work"))
