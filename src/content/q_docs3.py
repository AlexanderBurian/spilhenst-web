"""Documentation of the workspaces, part two, and the reference pages."""
from kit import *
from o_docs import dp, fig

dp("gel", "Gel", "The Gel Workspace", "The virtual gel in SPILHENST: the reference ladder, the two ways to fill a lane, how to read the migration scale and what a simulated gel cannot tell you.",
   "The picture you are hoping to see, drawn before the experiment.",
   "A gel is a prediction. Drawing it before you run one turns a vague expectation into a pattern you can compare against, and the comparison is where mistakes are caught.",
   "In the application: the GEL tab.",
   """## The ladder

Lane one is always a reference ladder and it cannot be removed. It holds nineteen bands, from 10,000 down to 100 bases: 10,000, 8,000, 6,000, 5,000, 4,000, 3,000, 2,000, 1,500, 1,200, 1,000, 900, 800, 700, 600, 500, 400, 300, 200 and 100.

It is there for the same reason as in the laboratory. A band on its own means nothing. A band next to a ladder means a length.

## Filling a lane

**Run unique-cutter digest** takes up to six enzymes that cut this construct exactly once, cuts with all of them together, and draws the fragments. The lane is labelled with the enzyme names joined by plus signs.

**Run active feature PCR** draws a single band the length of the active annotation, which is the product you would expect if you amplified exactly that feature.

**Clear sample lanes** empties everything except the ladder.

One sample lane is shown at a time. Running a new one replaces the last.

## Reading the picture

The wells are at the top and the front is at the bottom. Large fragments stay near the wells and small ones travel far, on a logarithmic scale, which is why the distance between 10,000 and 5,000 is so much smaller than between 1,000 and 500.

Two consequences worth holding on to, both of them true of real gels as well.

- **Large fragments crowd together.** A 9,000 and a 10,000 base fragment sit almost on top of each other. If your plan depends on telling them apart, the plan needs another enzyme.
- **Small fragments can run off.** Anything under about a hundred bases is at the edge of what the picture shows, and in a real gel it may be gone.

## What the drawing is not

It is a drawing of lengths, not a photograph of a gel. It contains no gel percentage, no voltage, no running time, no buffer and no stain. Band thickness carries no information about how much material there is, partial digestion is not modelled, and nothing circular or supercoiled is treated differently from a linear fragment of the same length, although in the laboratory they run differently.

In other words: use it to know **which bands you expect and where**. Do not use it to judge how a photograph from the imager should look.

## Using it properly

The value of the view is not in drawing the right answer. It is in drawing the wrong ones.

Before a digest, draw the pattern for the construct you believe you have. Then draw the pattern for the two most likely failures: the vector that closed again without an insert, and the insert that went in the other way round. Three pictures, two minutes.

When the photograph comes out of the imager, you are no longer asking whether the bands look about right. You are asking which of three pictures you are looking at. That question has an answer, and it is often not the one you were hoping for, which is exactly what makes it worth asking.

## Where the fragments come from

From the same calculation as the [enzymes workspace](/docs/enzymes), and it carries the same two faults: a recognition site lying across position one of a circle is not found, and every molecule is cut as though it were circular, so a linear molecule shows one fragment too few. Both are on the [list of limits](/trust/known-limits).""",
   nxt=(("Cloning", "/docs/cloning", "own-vessel"), ("Enzymes", "/docs/enzymes", "molecule")), photo="own-chrom")

dp("cloning", "Cloning", "The Cloning Workspace", "The three cloning tools in SPILHENST: a restriction digest report, a Gibson overlap designer and the Golden Gate page that only explains itself.",
   "Three methods. Two of them calculate something.",
   "The cloning workspace has three tabs of its own, and they are not at the same stage of development. This page says plainly what each one does today.",
   "In the application: the CLONING tab.",
   """## Restriction cloning

Choose a first enzyme and optionally a second, then press *Simulate digest*. The report lists where each enzyme cuts, how many fragments result and how long they are, largest first.

Underneath there is a line about the ends. It comes from a simplified rule with three cases: the same enzyme on both sides, so the piece can close on itself again; BamHI together with BglII, a well known pair whose overhangs match; and two enzymes that both leave blunt ends. Anything else returns the advice to check a compatibility table.

Treat that line as a reminder, not as an answer. The real question of which overhangs fit together has more cases than three, and the program does not yet hold the overhangs themselves.

## Gibson assembly

Paste your fragments, one sequence to a line, at least two of them. Press *Design Gibson overlaps* and the workspace writes out each junction: the end of one fragment, the start of the next, and the overlap sequence with its length, its GC content and its melting temperature from the Wallace rule.

Two things to know.

**The overlap is fixed at 20 bases.** The explanatory text mentions the usual range of 15 to 30, but nothing in this build changes the number.

**The fragments are assembled into a circle.** The last fragment is joined back to the first. For the usual case, a vector and one or more inserts, that is what you want. For a linear assembly it is one junction too many, and you should ignore the last one.

The melting temperatures come from the same rule as in the [primers workspace](/docs/primers), with the same reservations.

## Golden Gate

This tab explains the method and calculates nothing. It is a page of text about type IIS enzymes and the overhangs they leave, and it is in the program so that the three approaches sit side by side.

We have left it in and labelled it honestly rather than hiding it, because an empty tab you were warned about is better than a tab that looks like it worked. A real Golden Gate designer, with the enzyme set and the overhang rules, belongs to the construction stage of the [roadmap](/company/roadmap).

## What the whole workspace does not do

- It does not produce a finished construct. There is no button that takes a vector and an insert and writes out the sequence of the product. That is the single largest missing piece in the program and it is first in the construction stage of the roadmap.
- It does not check reading frames across a junction. Paste the junction into the [transcription workspace](/docs/transcription) and read it.
- It does not know about phosphorylation, dephosphorylation or ligation conditions.
- It does not know your enzyme buffers. Two enzymes that cannot work in the same buffer will be reported together without a word.

## The honest summary

For restriction work the program will tell you where the cuts fall and how long the pieces are, which is most of what a plan needs. For Gibson it will write the junctions for you, which saves real time and real mistakes. For Golden Gate it will keep you company.

Everything that happens after the plan still happens in a tube, and the [solutions page on molecular cloning](/solutions/molecular-cloning) sets out where we think the software should stop.""",
   nxt=(("Gel", "/docs/gel", "own-chrom"), ("Molecular cloning", "/solutions/molecular-cloning", "own-vessel")), photo="own-vessel")

dp("crispr", "CRISPR", "The CRISPR Workspace", "How SPILHENST finds guide candidates, exactly how the score is calculated, what the ranking means and the two things the workspace does not do.",
   "Candidates, ranked by a rule you can read in full.",
   "The workspace scans the construct for places a guide could bind, scores each one and sorts the list. The score is simple enough to print on this page, which is deliberate: a number you cannot reconstruct is a number you cannot argue with.",
   "In the application: the CRISPR tab.",
   """## What is scanned

Both strands of the whole construct, looking for the pattern NGG. Where one is found, the 20 bases before it are the candidate.

Two things to be aware of before you read the table.

**Only NGG is searched.** The workspace offers a choice of four enzyme variants, but the scan does not change. The other recognition patterns are not implemented, so a candidate list for anything but SpCas9 would be wrong.

**The target region field is not used.** Whatever you type in it, the whole construct is scanned.

Both are honest gaps rather than faults in the result, and both are on the [list of limits](/trust/known-limits).

## The table

| Column | What it holds |
| Position | Where the candidate begins |
| Strand | Plus or minus |
| Protospacer | The 20 bases |
| PAM | The three bases that follow |
| GC% | The GC content of the 20 |
| Score | The number explained below |

Candidates scoring below 30 are left out, and the list stops at 200 rows.

## The score, in full

Every candidate starts at 60. Then:

| Rule | Change |
| GC content under 30 or over 80 | minus 20 |
| GC content under 40 or over 70 | minus 8 |
| GC content between 40 and 70 | plus 10 |
| Four T in a row anywhere | minus 15 |
| Four G in a row anywhere | minus 10 |
| The last base is G or C | plus 5 |

The result is held between 0 and 100. In practice the rules can add at most 15 points to the starting 60, so no candidate ever scores above 75, and nothing below 30 is shown. The whole scale you will ever see runs from 30 to 75.

That is worth knowing, because a score of 75 looks modest when you assume the scale runs to 100. It is the best mark this program gives.

## What the score is and is not

It is a sum of four rules of thumb that have been in the literature for years: avoid extreme GC content, avoid a run of four T because it can end transcription of the guide, avoid a run of four G, prefer a G or a C at the end.

It is **not** a prediction of efficiency. The published models for that are trained on thousands of measured guides and use far more of the sequence. It is also **not** a check for off-target effects, which is the other half of choosing a guide and the half that matters for safety.

So: use the score to throw away the obviously poor candidates. Then take the survivors to a specificity tool that searches your genome, which this program cannot do because it never looks beyond the file in front of it.

## The order of the list

The rows are sorted by score, highest first. Candidates with the same score keep the order they were found in, which runs along the forward strand and then back along the other one. There is no second criterion, so do not read anything into the order inside a group.

## What we would add first

In the order we would build them: the other PAM patterns, so the enzyme choice means something; the target region, so a long construct can be narrowed down; and then a search for similar sequences elsewhere in the same file, which is the smallest honest step towards specificity. None of this exists today, and all of it belongs to the construction stage of the [roadmap](/company/roadmap).""",
   nxt=(("Annotations", "/docs/annotations", "lightbox"), ("Known limits", "/trust/known-limits", "surface-black")), photo="cells-cyan")

dp("analysis", "Analysis", "The Analysis Workspace", "The GC profile, the composition chart and the written report in SPILHENST, with the window sizes used and how to read an unusual region.",
   "Where the molecule is unlike itself.",
   "The analysis workspace looks at the construct as a whole: how the GC content changes along it, what it is made of, and a written summary you can paste into a notebook.",
   "In the application: the ANALYSIS tab.",
   """## The GC profile

The chart reads the sequence in windows of 180 bases, moving 36 bases at a time, and plots the GC content of each window. A sequence shorter than one window gives a single point.

Two shapes are available: a filled profile for following the trend, and columns for comparing one window with its neighbours. Click anywhere to read the nearest window.

What the profile is for is finding the places where a molecule is unlike the rest of itself. A long stretch far above the average is often a piece that came from somewhere else, and the boundary between two levels is often the joint. On a construct you have built, a profile with two plateaux is exactly what you should expect, and seeing it is a quiet confirmation that the insert went in.

## The composition chart

A ring showing the share of A, T, C, G and any N. Click a segment to read its count.

The useful thing here is N. A sequence full of unknown bases has a GC content that looks too low, because the unknowns count towards the length while counting as neither G nor C. If the ring shows a slice of N, every percentage on the page is affected.

## The written report

A block of text with the name, the topology, the molecule, the strandedness, the length, the GC content, the number of annotations, the number of unique cutters, the list of features with their ranges, and the first 360 bases in blocks of sixty.

*Copy report* puts all of it on the clipboard. It is the fastest way to get a description of a construct into a laboratory notebook, an email or a protocol, and it is one of the few places in the program that produce text meant to leave it.

*Recalculate* redraws everything. The workspace recalculates by itself when you open the tab, so the button is there for the case where you have been editing in another view and want to be certain.

## Reading a profile honestly

Three cautions.

1. **A window is 180 bases.** A feature of 50 bases cannot have its own level on this chart. It is averaged into its surroundings.
2. **The windows overlap.** With a step of 36, each base is counted in five windows, which smooths the curve. A sharp boundary will look like a short slope.
3. **A circle is read as a line here too.** The profile starts at position one and stops at the end, so the region spanning the join is not drawn as continuous. On a plasmid, the left and right ends of the chart are neighbours in reality.

## What the workspace does not do

- No codon usage, no restriction map summary, no melting profile.
- No comparison between two constructs.
- No export of the chart as an image, and no export of the numbers behind it. The report is text only.

Everything on this page is calculated from the sequence in front of you, and nothing leaves your machine, as [data handling](/trust/data-handling) explains.""",
   nxt=(("Signals", "/docs/signals", "glass-rods"), ("Transcription", "/docs/transcription", "cells-glow")), photo="bubbles")

dp("signals", "Signals", "The Signals Workspace", "The measurement view in SPILHENST: what it draws, the smoothing and normalisation it offers, and the fact that it has no way to load your own data yet.",
   "A view waiting for a way to get data into it.",
   "The signals workspace draws a series of measured points, smooths it, normalises it and finds its peaks. It works. What it lacks is any way for you to put your own measurements into it, and that makes it the least finished part of the program.",
   "In the application: the SIGNALS tab.",
   """## Where the data comes from

Only from the demo construct, which carries a generated series of points. A construct you create or import has none, and the view is empty with the count of points at zero.

There is no import, no paste and no file dialog. And the points are not saved: they are not part of the project file, so if you save the demo construct and open it again, the view is empty there too. That last part is a fault rather than a decision, and it is on the [list of limits](/trust/known-limits).

We have documented the workspace anyway, for two reasons. It is in the program, so somebody will open it. And what it does is what we intend to keep when the import arrives.

## What it draws

Three shapes: a filled profile, columns, and a peaks view that marks the local maxima. A table beside the chart lists every point with its value, and selecting a row moves the chart to it. Click the chart to read the nearest point.

## Smoothing

A moving average over five points: each value is replaced by the mean of itself and the two on either side. The ends are handled by using whatever neighbours exist.

Smoothing is for the eye, not for the result. It makes a trend visible in a noisy series and it will also make a real single-point event disappear. The checkbox is there so you can look both ways in a second, and the habit worth forming is to look both ways before deciding anything.

## Normalisation

Rescales the series so the lowest value is zero and the highest is one. Use it to compare the shape of two series whose absolute values have nothing to do with each other. Never read an absolute number off a normalised chart.

## Peaks

*Summarize top peaks* finds every point higher than both of its neighbours, sorts them by height and reports the five largest, with the eight largest marked in the chart.

The definition is the simplest one there is. A peak is a local maximum. Noise therefore produces peaks, which is why the button is more useful after smoothing is on. There is no threshold, no minimum distance between peaks and no estimate of the background.

## What we would build first

The import, obviously: a column of numbers from a plate reader or a thermal cycler, pasted or read from a file, and saved with the project. After that, a second series on the same chart so two conditions can be compared, and a scale that says what the numbers are.

Until then, treat this workspace as a preview of a view rather than as a tool. The [roadmap](/company/roadmap) places it in the measurement stage, after the parts of the program that people are waiting for.""",
   nxt=(("Analysis", "/docs/analysis", "bubbles"), ("Roadmap", "/company/roadmap", "own-quantum")), photo="glass-rods")

dp("keyboard", "Keyboard and mouse", "Keyboard and Mouse Reference", "Every shortcut, menu command and mouse action in SPILHENST, collected in one table you can keep open beside the application.",
   "Everything in one place, because hunting for a shortcut is not work.",
   "This page lists every command the application has, where it is and what it does. It is the page to print if you print one.",
   "In the application: everywhere.",
   """## File

| Command | Shortcut | What it does |
| New demo construct | | Creates the generated plasmid and opens it |
| New sequence | | Opens the setup dialog for a new construct |
| Open workspace | Ctrl and O | Opens a project file |
| Import FASTA | | Reads a FASTA file and opens the setup dialog |
| Save workspace | Ctrl and S | Writes to the current file, with no dialog |
| Save workspace as | | Asks for a name and writes there |
| Export FASTA | | Writes the letters only, in lines of 60 |
| Quit | Ctrl and Q | Closes the application without asking |

**Quit does not ask whether to save.** Until that changes in the first stage of the [roadmap](/company/roadmap), press Ctrl and S out of habit.

## Edit

| Command | What it does |
| Reverse complement | Copies the reverse complement of the active feature to the clipboard |
| Transcribe to RNA | Opens the transcription workspace with the construct in it |
| Copy DNA feature | Copies the letters of the active feature |
| Copy amino acids | Copies the translation of the active feature |
| Find motif | Asks for a short sequence and reports where it occurs |

## View

Eleven entries, one for each tab. The tabs themselves do the same thing, and so does clicking a tab label.

## Features

| Command | Shortcut | What it does |
| Previous annotation | Ctrl and left arrow | Makes the previous annotation active, wrapping at the start |
| Next annotation | Ctrl and right arrow | Makes the next one active, wrapping at the end |
| Add feature | | Opens the dialog described under [annotations](/docs/annotations) |
| Delete feature | | Deletes the active annotation at once, with no confirmation and no undo |

## Tools

| Command | What it does |
| Translate active feature | Shows the translation of the active annotation |
| Design primers | Opens the primers workspace for the active region |
| Show all enzyme cuts | Lists every enzyme that cuts at least once |
| Show unique cuts | Lists only the enzymes that cut exactly once |
| About | The version and a list of what is in it |

## In the map

| Action | What it does |
| Click a feature | Makes it active everywhere |
| Move the pointer over a feature | Lifts it, without selecting |
| Turn the wheel | Zooms towards the pointer, in steps of 18 per cent |
| Hold Alt and drag | Moves the drawing |
| Drag with the middle button | The same |
| Plus or equals | Zooms in |
| Minus or underscore | Zooms out |
| Zero, or F | Back to the whole construct |
| Arrow keys | Move the drawing by 20 pixels |

## In the sequence lanes

| Action | What it does |
| Click a base | Puts the cursor there |
| Type a letter | Replaces the base under the cursor |
| Ctrl and V | Inserts what is on the clipboard at the cursor |
| Backspace | Removes the base before the cursor |
| Delete | Removes the base under the cursor |
| Left and right arrows | Move one base |
| Home and End | Jump to the ends of the row |

Only A, T, C, G, U and N are accepted, in either case. Everything else is ignored without a message.

## What is missing from this list

There is no shortcut for undo, because there is no undo. There is no shortcut for search and replace, for zoom in the sequence lanes, or for moving between tabs. The application cannot be operated from the keyboard alone, and it cannot be used with a screen reader; both are set out under [accessibility](/trust/accessibility).""",
   nxt=(("The window", "/docs/interface", "own-node"), ("Accessibility", "/trust/accessibility", "window-silhouette")), photo="wafer-grid")

dp("languages", "Languages", "Languages in the Application", "SPILHENST runs in five languages. What each one covers, what stays in English on purpose, and how we intend to handle translation when the program grows.",
   "Five languages, and an honest account of what is translated.",
   "The application can be used in English, Czech, German, Japanese and Chinese. The language is chosen from the Language menu and changes at once, without restarting and without touching your file.",
   "In the application: the Language menu.",
   """## The five

English, Čeština, Deutsch, 日本語 and 中文（普通话）.

When the program starts it looks at the language of your system and chooses the matching one, falling back to English. Your choice is not yet remembered between sessions, so a system set to English will start in English every time.

## What is translated

The interface: the menus and their commands, the names of the tabs, the headings and labels in the sidebar, the buttons, the dialogs and most of the explanatory text in the panels.

## What stays in English, on purpose

**The names of enzymes and of amino acids.** EcoRI is EcoRI everywhere, and so is Met. Translating them would make the program harder to use, not easier, and it would break the connection to every catalogue and paper.

**The letters of the sequence.** Obviously, but worth stating.

**The written reports.** The analysis report, the primer output, the digest report and the transcription summary are generated text, and they are in English in every language. These are the parts people paste into notebooks and emails, and a notebook in two languages is worse than one in a language you share with a colleague.

**The messages in the status line.** The same reason, plus a practical one: when somebody sends us a screenshot of a problem, we can read it.

## What is still rough

Three things we know about.

1. **Lengths are grouped with spaces in every language,** so 7 235 bp rather than 7,235 bp, even in English. One convention was chosen and applied everywhere.
2. **Dates follow the system, not the chosen language.**
3. **The interface is built for languages that read from left to right.** Arabic and Hebrew would need layout work, not just translation.

## How we intend to work

Translation is not a feature that is finished once. Every new dialog arrives in English and has to be carried into four other languages, and a half-translated window is a sign of a program that grew faster than its care for the people using it.

So the rule we have set ourselves is: a string that reaches a user is translated in the same release that introduces it, or the feature waits. We would rather hold a feature for a week than ship a Japanese window with four English buttons in it.

If a translation in your language is wrong or awkward, that is worth telling us about through the [contact page](/contact). Nobody on this project is a native speaker of all five.

## The website

These pages are written in English only at present. A Czech version is planned, and when it exists it will be the same content and not a shorter version of it. A translated website that quietly leaves out the limits page would be a lie told in two languages.""",
   nxt=(("The window", "/docs/interface", "own-node"), ("Contact", "/contact", "own-facade")), photo="own-lobby")

dp("troubleshooting", "When something goes wrong", "Troubleshooting", "Messages SPILHENST shows, behaviour that surprises people, and what to do about each one, with the faults named as faults.",
   "Most surprises in this program have one of nine causes.",
   "This page collects the things that make people stop and look at the screen. Some of them are the program working as designed, some are faults we have published, and the page says which is which.",
   "In the application: usually the status line at the bottom.",
   """## Letters disappear while I type

Working as designed. Only A, T, C, G, U and N are accepted anywhere a sequence can be entered. Everything else is dropped without a message, which is what makes it safe to paste a sequence copied from a web page with line numbers in it.

If a whole paste seems to vanish, it was probably in a format the program does not read, for example a GenBank record or a word processor file. Check the length in the header line: that is the quickest test of whether anything arrived.

## An enzyme is missing from the table

Three possible reasons, in order of likelihood.

1. The construct genuinely has no site for it.
2. The list is filtered to unique cutters, and this enzyme cuts more than once. Press *Show all cuts*.
3. **The site lies across position one of the circle,** and this build does not find it. That is a fault, described under [enzymes](/docs/enzymes) and in the [newsroom](/newsroom/sites-a-line-cannot-see). Move the first thirty bases to the end and look again.

## A digest shows one fragment too few

A fault, if the molecule is linear. The program cuts every molecule as though it were a circle, which joins the two end pieces into one. For a circular molecule the count is right.

## An annotation moved by itself

Not by itself. An edit made the sequence shorter than the annotation's end, and the end was pulled back to the last base without a message. There is no undo, so if the file has been saved since, the old range is gone.

Before deleting a long stretch, look at what is annotated there.

## The signal view is empty

Expected, unless you are in the demo construct in the same session in which it was created. There is no way to import measurements, and the points are not saved with the file. See [signals](/docs/signals).

## A FASTA file became one long sequence

Working as designed, badly. A file with several records is joined into one molecule and the name is taken from the last description line. Split the file before importing.

## Messages in the status line

| Message | What it means |
| No project sequence loaded | A workspace needs a construct and there is none. Create or open one. |
| No unique cutters found | No enzyme in the set cuts this construct exactly once. Try *Show all cuts*. |
| No active feature | The action needs an annotation to be selected. Click one on the map or in the tree. |
| Check start, end, and length values | In the primers workspace: the end is not after the start, or the length is under 16. |
| Invalid sequence workspace file | The file is not a project file, or it is damaged. Nothing was opened and the file on disk is untouched. |
| Language switched to … | The interface changed language. Your file was not touched. |

## The title bar shows a file name in brackets

That is where the construct is saved. The name before it is the name of the construct, which is not the same thing and need not match. If the brackets are empty, nothing has been saved yet, which can only happen in unusual circumstances, because the program normally writes the file when the construct is created.

## The program closed and my work is gone

There is no automatic saving and no recovery file, and Quit does not ask. This is the fault we are least comfortable with and it is first in the first stage of the [roadmap](/company/roadmap).

Until then: Ctrl and S after every change you would not want to make twice.

## Something else

Tell us through the [contact page](/contact). The useful report is short and concrete: what you did, what you expected, what happened. A screenshot of the status line is worth a paragraph. If it involves a construct you cannot share, the shape of the problem is almost always enough, and we would rather have the report without the sequence than not have the report.""",
   nxt=(("Known limits", "/trust/known-limits", "surface-black"), ("Contact", "/contact", "own-facade")), photo="surface-black")
