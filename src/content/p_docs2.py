"""Documentation of the workspaces, part one."""
from kit import *
from o_docs import dp, fig

dp("map", "Map", "The Map Workspace", "How the SPILHENST map draws a construct as a circle or a line, what every overlay does, and how to move around a crowded drawing.",
   "A drawing that cannot disagree with the sequence.",
   "The map is not a document. It holds nothing of its own and it is drawn again after every change. You cannot move a feature to a nicer place on the circle, because there is nowhere to keep that decision.",
   "In the application: the MAP tab, with the map overlays in the sidebar.",
   """## What is on screen

The drawing fills most of the window. Below it runs a strip with the controls, and on the right is a small editor holding the sequence itself.

The drawing has four layers, from the middle outwards: the name of the construct and its length in the centre, the ring or line of the molecule, the arcs of the annotations, and the labels around the edge. A ruler with positions can be laid over it, and the recognition sites of enzymes are marked outside the ring.

## Circle or line

Two buttons choose the form. The circle shows how far apart the parts are and which way they face. The line gives long names room and is the honest form for a molecule that really has two ends.

Changing the form changes nothing else. The same feature stays active, the overlays stay as they were, and the position of base one does not move.

## Moving around

| What you do | What happens |
| Turn the wheel | Zoom towards the pointer, in steps of 18 per cent |
| Press the plus or minus button | Zoom by a quarter, around the middle |
| Hold Alt and drag, or drag with the middle button | Move the drawing |
| Press the arrow keys | Move by 20 pixels |
| Press 0 or F, or click Fit | Back to the whole construct |

The zoom runs from a fifth of the normal size to five times it. Moving and zooming change nothing in the file, so there is no way to leave the map in a state you cannot get out of. Click *Fit* and you are back.

## The overlays

Six settings in the sidebar decide what the drawing shows. They are view settings only, which is why none of them is saved with the file.

**Feature visibility.** All annotations, coding and markers, regulatory features, primers, or only the active one. On a construct with thirty features, *coding and markers* is usually the view somebody means when they ask to see the map.

**Restriction sites.** Hide, unique cutters, or all of them. The default is unique cutters, because those are the ones you can plan with.

**Coordinate ruler.** Ticks with positions around the molecule.

**Restriction site labels.** The names beside the marks. With *show all* on a long construct this becomes a crowd, and the crowd is real information: it means the molecule has no quiet place to cut.

**Feature ranges.** The first and last position written next to each name.

**Names inside arcs.** Names written in the arc itself rather than outside, which helps on a busy map.

## Selecting

Click an arc and that feature becomes the active one, here and in every other workspace. The sidebar tree, the inspector, the small ring, the sequence lanes and the transcription workspace all follow the same selection. Moving the pointer over an arc without clicking lifts it slightly, so you can see what you are about to choose.

The two triangle buttons step to the previous and the next annotation, in the order of the list, and they wrap around at the ends. Ctrl and the left or right arrow do the same from the keyboard.

## The sequence editor on the right

A plain box holding the letters of the whole construct. *From project* fills it, *Apply* writes what you have changed back into the construct, and *Clear* empties the box without touching the file.

This editor is for pasting a whole sequence. For work on single bases, use the [sequence workspace](/docs/sequence), where the letters stand under a ruler and above their partners.

The small DNA and RNA selector next to it cannot be changed. The molecule is set when the construct is created or loaded, and the selector is there to tell you which one you have.

## What the map cannot do

- **It cannot be saved as a picture.** Use the screenshot function of your computer. Export for figures and notebooks belongs to the construction stage of the [roadmap](/company/roadmap).
- **It cannot show two constructs at once.** Comparison belongs to the review stage.
- **A feature cannot cross position one.** In a circle that is a real arrangement, and this build cannot represent it. The annotation has to be split in two. This is on our [list of limits](/trust/known-limits).
- **Colours cannot be chosen.** Each feature takes the next colour from a fixed set of eight, in the order the features were added.

## A habit worth having

When a construct arrives from somebody else, draw it before you read about it. Set the visibility to *all annotations*, the sites to *unique cutters*, and look at the ring for ten seconds.

Three things show up in those ten seconds more often than in any email: a marker that is not where the name promised, two sites so close together that no digest can separate them, and a long stretch with nothing in it at all.""",
   nxt=(("Sequence", "/docs/sequence", "wave-lines"), ("Annotations", "/docs/annotations", "lightbox")), photo="helix-dust")

dp("sequence", "Sequence", "The Sequence Workspace", "Reading and editing both strands in SPILHENST: the annotated lanes, the linear view, editing in place and the rules that protect the molecule.",
   "The letters, with everything that is known about them standing above.",
   "This is where the construct is read base by base. The upper strand, its partner, the ruler, the annotations and the recognition sites are drawn in fixed columns, so position sixty always stands under position sixty.",
   "In the application: the SEQUENCE tab, with the sequence overlays in the sidebar.",
   """## Two views of the same letters

The workspace has two tabs of its own.

**Annotated** breaks the construct into cards of a chosen width, stacked down the page and set in two columns when there is room. It is the view for reading a region and seeing what sits above it.

**Linear** keeps the whole construct in one unbroken horizontal line. It is the view for following a long feature without losing it at the edge of a card.

Both views are drawn from the same data and both can be edited. Switching between them changes nothing.

## How a card is built

From top to bottom: the names of recognition sites that start here, the annotations on the forward strand, the ruler with positions, the upper strand, the partner strand, the annotations on the reverse strand, and the amino acids of the active feature when it is a coding one.

Lanes that have nothing in them are not drawn, so a quiet region takes two lines and a crowded one takes seven.

The width is set in the sidebar, between 30 and 120 bases in a row. Sixty is the usual choice, because it matches the way sequences are printed in the FASTA format and in most papers.

## Editing in place

Click a base and type. The letter you type replaces the one you clicked and the cursor moves on. Paste with Ctrl and V to insert several letters at that point. Backspace removes the base before the cursor, Delete removes the one under it. The arrow keys move one base, Home and End jump to the ends of the row.

Four rules decide what survives.

1. **Only bases are accepted.** A, T, C, G, U and N. Everything else is dropped without a message, including spaces and digits. This is what makes it safe to paste a sequence copied out of a web page.
2. **Small letters become capitals.**
3. **U becomes T inside the program.** An RNA construct is shown with U and stored with T, so nothing is lost when you change the mode.
4. **Annotations are pulled back into the sequence.** If an edit makes the molecule shorter than an annotation's end, that end is moved to the last base. No warning is given, and there is no undo. Before deleting a long stretch, look at what is annotated there.

## The buttons above the editor

**Find motif** asks for a short sequence and reports where it occurs, searching both strands.

**Reverse complement** does not change the construct. It copies the reverse complement of the active feature to the clipboard. The name is inherited from an older version of the program and we intend to change it.

**Transcribe** moves you to the [transcription workspace](/docs/transcription) with this construct loaded as RNA.

**Copy feature** copies the letters of the active feature to the clipboard.

**Reload project** throws away what is in the plain editing box and fills it again from the construct.

## The panel on the right

A summary of the construct: name, length, GC content, mode, topology, the active annotation and the count of each base. Below it a longer context report with the same information for the active feature, including its protein preview when it is translated.

Two numbers in that panel are worth understanding. The GC content is calculated over the whole molecule, and bases written as N count towards the length while counting as neither G nor C. A sequence with many unknown bases therefore reports a GC content that looks too low. The count of annotations says how many of them are marked as translated, which is the quickest way to notice that a coding feature was never marked as one.

## What the sequence workspace cannot do

- **There is no undo.** This is the most serious gap in the program for daily work, and it is first in the first stage of the [roadmap](/company/roadmap).
- **There is no search and replace.**
- **Two sequences cannot be compared.** Comparison belongs to the review stage.
- **A selection cannot be dragged over several bases** to copy a region. Copying works through the active feature.

## Why the partner strand cannot be edited

It is not stored. Only the upper strand exists in the file, and the lower one is calculated from it every time it is drawn.

That removes a whole class of error. In a program where both strands are kept, the two can disagree, and the disagreement can survive a save. Here the question cannot arise: if the drawn partner is wrong, the upper strand is wrong, and that is the only place to fix it.""",
   nxt=(("Map", "/docs/map", "own-plasmid"), ("Sequence model", "/technology/sequence-model", "rings")), photo="wave-lines")

dp("annotations", "Annotations", "Annotations and Features", "How to add, edit, find and check annotations in SPILHENST, what the warnings in the dialog mean, and what automatic detection looks for.",
   "A note on a molecule is only worth what the person who wrote it knew.",
   "An annotation is a name, a kind, a range and a direction. The program will check what it can, warn about what looks wrong, and then do what you tell it. The decision stays with you, because nothing in the sequence can prove that a region is a promoter.",
   "In the application: the Features menu, the sidebar tree and the + Feature button.",
   """## The fields

**Name.** Anything. It appears on the map, in the tree and in the inspector. Short names survive crowded drawings.

**Kind.** A choice of ten, and you can type your own: Feature, Promoter, CDS, Terminator, Ori, Marker, Tag, Primer, Operator and MCS. The kind decides which group the annotation falls into when the map is filtered, and whether it may be translated.

**Start and end.** Counted from one, both included. A feature from 100 to 120 is 21 bases long. The end may not come before the start, and neither may lie outside the sequence.

**Strand.** Forward or reverse. On the map this is an arrowhead; in the sequence lanes it decides whether the annotation is drawn above or below the letters.

**Translated coding feature.** Only available for kinds that can hold a protein, which the program recognises by the words CDS, ORF, marker and tag. When it is set, the amino acids appear under the letters and in the inspector.

**Notes.** A free text. The program writes a first line for you with the kind, the range and the strand.

## The warnings

When the annotation is marked as coding, the dialog checks three things before it lets you continue.

| Warning | What it usually means |
| The length is not divisible by three | The range is off by one or two bases, which is the commonest mistake in the whole program |
| It does not begin with ATG | The feature starts before or after the real beginning, or the protein genuinely starts elsewhere |
| It does not end with a stop codon | The range stops short of the end, or it runs past it |

Each warning can be overruled. You are asked to confirm, and the annotation is created as you described it. There are real features that trip all three, and the program is in no position to argue.

## Finding your way between annotations

The Features menu steps to the previous and the next one with Ctrl and the left or right arrow, wrapping around at the ends. The sidebar tree lists every annotation with its type and range, and clicking a row makes it active. The map, the lanes, the inspector and the transcription workspace all follow the same active annotation.

## Deleting

*Delete feature* in the Features menu removes the active annotation at once. There is no confirmation and there is no undo. If the file has been saved since, you can close it without saving and open it again. If it has not, the note is gone.

## Automatic detection

When you import a sequence with the detection box ticked, the program looks for two things.

**Four known motifs,** on both strands: the T7 promoter, the lac operator, the M13 forward primer and the M13 reverse primer. These are the sequences that turn up in a large part of the laboratory vectors in use, and finding one of them in an unfamiliar construct tells you a good deal about where it came from.

**Open reading frames** of at least 60 codons, which is 180 bases, in the three forward reading frames. Each is annotated as a predicted coding feature and marked as translated.

The search stops at twelve annotations, and the reverse frames are not read. So the absence of an open reading frame on this list means only that none was found in the first three frames before the limit was reached.

Everything detection produces is a suggestion with a note saying where it came from. Read them, keep the ones that are right and delete the rest. A wrong annotation is worse than none, because the next person will believe it.

## Colours

A new annotation takes the next colour from a fixed set of eight, in the order the annotations were added. You cannot choose it, and the colour has no meaning: it is there to tell two neighbouring arcs apart. If you want meaning, put it in the kind, which is written beside the name everywhere.

## How we think annotations should be written

Three rules that cost nothing.

1. **A name says what the thing is, not what it is for.** AmpR, not resistance.
2. **A range you have not checked is a guess, and the note should say so.** The notes field is there for exactly this.
3. **An annotation that was copied from another file carries the mistakes of that file.** When a construct matters, check at least the boundaries of the features you will depend on.""",
   nxt=(("Sequence", "/docs/sequence", "wave-lines"), ("Enzymes", "/docs/enzymes", "molecule")), photo="lightbox")

dp("transcription", "Transcription", "The Transcription Workspace", "Turning any piece of sequence into RNA and protein in SPILHENST: the inputs, the five outputs and what the translation does not decide for you.",
   "From letters to amino acids, in one step you can check.",
   "The transcription workspace is the one place in the program where you can work on a sequence that is not the construct. Paste anything, or load the construct or the active feature, and read what it becomes.",
   "In the application: the TRANSCRIPTION tab, or Transcribe in the sequence workspace.",
   """## The input

A box at the top left, and a choice of DNA or RNA for what you put in it. Three buttons fill the box for you.

**Load project** puts the whole construct in. **Load feature** puts the active annotation in. **Random ORF** generates a reading frame for trying things out: ATG, 97 random codons and the stop codon TAA, which is 297 bases. The message in the status line rounds this to 300.

You can also type or paste. Everything that is not a base is dropped, as everywhere else in the program.

## The five outputs

**DNA** is the input written as DNA, with U turned into T.

**Complement** is the partner strand, written in the same direction as the input rather than reversed. It is there to be read against the first line.

**mRNA** is the input written as RNA, with T turned into U.

**Codons** is a list of triplets with their amino acids in three-letter form, counted from the first base of the box. A stop codon is written as Stop.

**Amino acids** is the same translation as one line of single letters, with an asterisk for a stop.

A short summary underneath gives the lengths and the GC content.

## The one decision the program does not make

Translation always begins at the first base of the box. There is no frame selector and nothing is detected.

This is deliberate while the program is young, and it has a consequence you should keep in front of you: if the sequence you pasted does not begin exactly at the A of its ATG, every amino acid after it is wrong, and it will not look wrong. The protein will be a plausible string of letters.

Three ways to be sure.

1. Load the feature instead of pasting, and check that the dialog did not warn you about its length or its start.
2. Look at the first codon in the list. If it is not Met, you did not start where you thought.
3. Look at the last one. A coding feature that ends anywhere but on Stop is worth a second look.

## The genetic code used

The standard code, the one that applies to the great majority of work in bacteria, yeast and animal cells. The alternative codes used by mitochondria and by some other organisms are not available, and there is no setting for them. If you work with those, translate elsewhere until this reaches the roadmap.

## What this workspace is good for

- **Checking a junction.** Paste the letters either side of a joint and read whether the frame continues.
- **Reading somebody else's oligo.** Paste it, read the complement, see what it anneals to.
- **Finding out what a region encodes** without annotating it first.
- **Teaching the central idea.** A sequence, its partner, its RNA and its protein on one screen, all recalculated as you edit, is the clearest way we know to show how one follows from the other. The [page for teaching](/solutions/teaching) has a prepared lesson that uses it.

## What it cannot do

- It does not search for reading frames. Detection does that on import, and it is described under [annotations](/docs/annotations).
- It does not write its result back into the construct. The box is a workbench, not part of the file.
- It does not keep what you pasted. Leaving the tab and coming back leaves the box as you left it in this session, but nothing is saved to disk.""",
   nxt=(("Annotations", "/docs/annotations", "lightbox"), ("Analysis", "/docs/analysis", "bubbles")), photo="cells-glow")

dp("enzymes", "Enzymes", "The Enzymes Workspace", "The fourteen restriction enzymes in SPILHENST, how the table of sites is built, what the digest preview shows and where the search still fails.",
   "Fourteen enzymes, every site, and an honest account of one that gets away.",
   "The enzymes workspace answers one question: where can this molecule be cut, and how many times. Everything in it is calculated from the sequence when you open the tab.",
   "In the application: the ENZYMES tab, and the Tools menu.",
   """## The table

Three columns. The enzyme, the sequence it recognises, and the number of cuts followed by the positions. More than eight positions are shortened with three dots, because a long list in a narrow column helps nobody.

Enzymes that cut exactly once are drawn in a lighter colour. Those are the useful ones: a single cut opens a circle without losing anything, and the fragment you get back has a known length.

The rows are ordered by the number of cuts and then by name, so the single cutters stand together at the top.

**A position is where the recognition sequence begins, not where the molecule is cut.** For EcoRI, which recognises GAATTC and cuts between the G and the first A, the table shows the position of the G. Everything else in the program follows the same convention.

## The fourteen enzymes

They are built into the program and cannot be added to in this build.

| Enzyme | Recognition sequence |
| EcoRI | GAATTC |
| BamHI | GGATCC |
| HindIII | AAGCTT |
| NotI | GCGGCCGC |
| XhoI | CTCGAG |
| XbaI | TCTAGA |
| PstI | CTGCAG |
| SacI | GAGCTC |
| NheI | GCTAGC |
| SalI | GTCGAC |
| KpnI | GGTACC |
| BglII | AGATCT |
| ApaI | GGGCCC |
| SmaI | CCCGGG |

Thirteen of them recognise six bases and one recognises eight, which is why NotI cuts so rarely. The full table of what each one does in four well known molecules is on the [enzyme reference page](/reference/enzymes).

## The two buttons

*Show all cuts* lists every enzyme that cuts at least once. *Show unique cutters* keeps only those that cut exactly once. The same two commands are in the Tools menu, and the setting is remembered while the program is open.

## The digest preview

On the right, a chart of the fragments you would get. Select a row and the preview uses that enzyme. Select nothing and it combines up to six of the single cutters, which is a reasonable first look at a molecule you do not know.

Two chart settings: the share of the molecule each fragment makes up, or the sizes themselves. The share is easier to read when one fragment is far larger than the others, which on a plasmid it usually is. Click a bar to read its value.

## The fault you need to know about

**A recognition sequence that lies across position one of a circle is not found.** The search reads the sequence from beginning to end as if it were a straight line.

This is not a corner case. A circular molecule has no beginning, and where position one falls is a decision somebody made when the record was written. In the widely used plasmid pBR322 the single EcoRI site sits exactly there, and this build does not see it.

What follows from that:

- An enzyme missing from the table might cut.
- An enzyme shown as a single cutter might cut twice.
- The count of unique cutters in the status line inherits the same error.

Until it is fixed in the first stage of the [roadmap](/company/roadmap), there is a workaround that takes a minute. Note the first thirty bases of your construct, move them to the end, and look at the table again. Any enzyme that appears now has a site across the join. We wrote about the problem and the measurement in the [newsroom](/newsroom/sites-a-line-cannot-see).

## The other limits

- **The fragments are counted as if every molecule were a circle.** For a linear molecule the two end pieces are joined into one, so you see one fragment fewer than you would in the tube. This too is on the [list of limits](/trust/known-limits).
- **Methylation is not considered.** A site that is methylated in your strain will not be cut, and the table cannot know that.
- **Star activity, buffers and temperatures** are not modelled. The table says where the sequence matches, which is the first of several conditions for a cut.
- **The list cannot be extended.** A larger set, with the isoschizomers and the overhangs, belongs to the construction stage of the roadmap.""",
   nxt=(("Cloning", "/docs/cloning", "own-vessel"), ("Enzyme reference", "/reference/enzymes", "molecule")), photo="molecule")

dp("primers", "Primers", "The Primers Workspace", "Designing a pair of oligos in SPILHENST: the three fields, the melting temperature rule used, and the checks the program does not make.",
   "Two oligos and the length between them.",
   "Give the workspace a region and the length you want, and it returns a forward primer, a reverse primer, their melting temperatures and the size of the product. It is a starting point, not a verdict.",
   "In the application: the PRIMERS tab, and Design primers in the Tools menu.",
   """## The three fields

**Start** and **End** are positions in the construct, counted from one. **Length** is how many bases each primer should have, between 16 and 60.

*From feature* fills the start and the end from the active annotation, which is the usual way to amplify something you have already named.

If the end is not after the start, or the length is below 16, the program says so and does nothing.

## What you get back

The forward primer is the sequence read from the start position. The reverse primer is the reverse complement of the sequence ending at the end position. For each one the workspace reports its length, its GC content and its melting temperature, and below them the expected length of the product and its first 360 bases.

## The melting temperature

Calculated with the Wallace rule: two degrees for every A or T, four degrees for every G or C.

The rule is older than most of the people using it and it is still in every laboratory, because for a primer of about twenty bases in an ordinary reaction it lands close enough to be useful. It also has no idea about salt concentration, primer concentration, or the structure of the sequence, and it drifts badly for long oligos.

Use it to compare two candidates. Do not use it to decide an annealing temperature for a reaction that matters. The nearest-neighbour calculation that laboratories use for that belongs to the construction stage of the [roadmap](/company/roadmap), and we say so on the [list of limits](/trust/known-limits).

## What the workspace does not check

This is the important part of the page, because the output looks finished.

- **It does not look for hairpins** or for a primer folding on itself.
- **It does not look for primer dimers,** the pair sticking to each other instead of to the template.
- **It does not check whether the primer is unique** in your construct, let alone in a genome. A primer that matches in three places will amplify three things.
- **It does not consider the ends.** A G or a C at the three prime end is a standard preference and the program has no opinion about it.
- **It does not balance the pair.** Two primers whose melting temperatures are eight degrees apart will be reported without comment.

So the output is a candidate. Check it in a tool built for the purpose before you order anything, and keep the numbers from the ordering service rather than ours.

## Reading the result well

Three habits make the output more useful than it looks.

1. **Compare the two temperatures first.** Within three degrees of each other is comfortable. Further apart than five, change the length of one of them rather than the position.
2. **Look at the GC content of each primer, not of the region.** A region at 50 per cent can easily contain a twenty-base stretch at 75.
3. **Read the product length against what you will do with it.** If the plan is to see it on a [gel](/docs/gel) beside a digest, a product that lands on top of a vector band proves nothing.

## Why primers are in the same program as the map

Because the region you want to amplify is almost always something you have already annotated, and because the product length is only meaningful next to the [expected digest pattern](/docs/gel). A primer designed in a separate program against a sequence pasted from somewhere else is a primer designed against a copy, and copies go out of date. Here the oligo and the construct cannot drift apart, because there is only one sequence.""",
   nxt=(("Gel", "/docs/gel", "own-chrom"), ("Enzymes", "/docs/enzymes", "molecule")), photo="pipette-bottle")
