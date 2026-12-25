from kit import *

VIEWS = [("Plasmid map", "/platform/plasmid-map", "The whole construct in one drawing"), ("Sequence", "/platform/sequence", "Both strands, letter by letter"), ("Enzymes", "/platform/enzymes", "Where a molecule can be cut"),
         ("Cloning", "/platform/cloning", "A plan with an expected result"), ("Primers", "/platform/primers", "From a region to a pair of oligos"), ("Gel", "/platform/gel", "The pattern to compare with"), ("CRISPR", "/platform/crispr", "Candidate sites, sorted for a first look")]


def view(path, name, title, desc, photo, h, ld, *blocks, nxt=()):
    a, b = nxt
    page(path, name, title, desc, opening(h, "black"), bleed(photo), lead(ld, "black"), *blocks,
         index([v for v in VIEWS if v[1] != path], "The other workspaces"), pair((a[0], a[1], a[2], "sage"), (b[0], b[1], b[2], "stone")), photo=photo, kind="software")


def fig(h, inner, intro="", tone="black", cap=""): return block(h, inner + (f'<p class="t-soft pad-t">{inline(cap)}</p>' if cap else ""), tone, intro)


L, P3, PX, PU = REF["lambda"], REF["pbr322"], REF["phix174"], REF["puc19"]

view("/platform/plasmid-map", "Plasmid map", "Plasmid Map", "The SPILHENST plasmid map draws a construct as a circle or a line with features, positions and restriction sites, directly from the sequence.", "own-plasmid",
     "The whole construct, in one look.", "A good map answers three questions before you have finished reading it. What is in this molecule, where is it, and which way does it point? Ours is drawn from the sequence itself, so the answer cannot be older than the data.",
     fig("pUC19, drawn from its public record", pmap(), "Every tick, name and position below was calculated from 2,686 letters. Nobody placed a label by hand.", "black", "Record L09137.2 from the National Center for Biotechnology Information. The crowded region was built that way on purpose, so that many enzymes would have one site each. See [sources](/company/sources)."),
     triple(("Two forms", "Circle or line", "The same molecule can be shown closed or opened. The circle shows how the parts relate to each other. The line gives long names more room. Changing the form does not change the selection or the data."),
            ("Features", "Name, position, direction", "A feature is drawn at its true position with its direction. Its kind is written beside it, for example promoter, marker or tag, so that nobody has to guess from a colour."),
            ("Sites", "Marked where they are", "Restriction sites come from the [enzymes workspace](/platform/enzymes). A site appears on the map because it is present in the sequence, and it vanishes when an edit removes it."),
            ("Zoom", "From the molecule to a detail", "You can move from the complete construct to a single region. What you selected stays selected on the way."),
            ("Selection", "One selection for every view", "Choose a feature on the map and it becomes the active one in the [sequence](/platform/sequence) as well. That is the shortest way we know from a picture to the letters behind it."), h="What the map shows", tone="stone"),
     text("Why the map is not a picture", """A drawing made in a presentation program is a memory of a construct. It was right on the day it was made. Then a part was exchanged, the file was updated, and the drawing went on being shown in meetings.

     The map in SPILHENST has no life of its own. There is no separate document that could be saved, forgotten or edited by mistake. When the sequence changes, the map is drawn again. When you close the program, nothing is kept except the sequence and its annotations.

     This has a consequence that some people find uncomfortable at first. You cannot move a feature to a nicer place on the circle. It stands where it stands. If the map looks strange, the construct is strange, or an annotation is wrong. Either way it is good to know.

     ## Reading a map from left to right, or not

     A circle has no left end. By habit we put position one at the top and count clockwise. The habit is useful, because two people who follow it can compare their drawings. But it is only a habit. A feature that crosses the top should be a perfectly ordinary feature, drawn in one piece. The current build cannot do this yet, and it is on the list of [known limits](/trust/known-limits). How the next version solves it is described under [sequence model](/technology/sequence-model).""", "black"),
     tab("How to read the drawing", ["You see", "It means", "It does not mean"],
         [["A long arc", "The feature covers many bases", "The feature is important"], ["Two labels close together", "Two sites with a small distance between them", "An error in the drawing. The crowd is real"], ["An arrow against the clock", "The feature lies on the other strand", "The feature is inactive"], ["A gap without labels", "Nobody has annotated this part", "There is nothing there"], ["A site without a partner", "The enzyme cuts once and opens the circle", "The enzyme will cut under your conditions"]], "Maps are persuasive. These are the five misunderstandings that we meet most often.", "paper"),
     numbered("Four moments when a map earns its place",
              ("Arrival", "A construct comes from somebody else.", "Open the letters and look at the picture they produce. Compare it with the one you were sent. The differences are the first questions to ask.", "own-crossing", None),
              ("Design", "A part has to go in.", "The map shows what surrounds the place you have in mind, and whether it is as empty as you remember.", "wave-lines", None),
              ("Review", "Somebody else has to agree.", "A supervisor can judge the arrangement of six features in ten seconds. Nobody can do that with five thousand letters.", "lightbox", None),
              ("Archive", "A year has passed.", "The map is drawn from the archived file. If the file opens, the picture is there.", "corridor", None), tone="stone"),
     opens("Questions about maps",
           ("Can I save the map as a picture?", "Not in the current build, except with the screenshot function of your computer. Export of maps for figures and notebooks belongs to the construction stage of the [roadmap](/company/roadmap)."),
           ("How many features can it show?", "There is no fixed number. The practical limit is the space for labels. On a crowded map we recommend opening one region instead of making the text smaller."),
           ("Can it show two constructs side by side?", "Not yet. Comparison belongs to the review stage of the [roadmap](/company/roadmap)."),
           ("Does it work for linear molecules?", "Yes. A linear molecule has two real ends, and the program treats it accordingly."),
           ("Are the annotations from my other program shown?", "Only if they are in a SPILHENST project. Plain FASTA has no place for them, and annotated formats are not read yet. See [known limits](/trust/known-limits)."), tone="black"),
     nxt=(("Sequence", "/platform/sequence", "wave-lines"), ("Sequence model", "/technology/sequence-model", "rings")))

view("/platform/sequence", "Sequence", "Sequence Editor", "The SPILHENST sequence editor shows both strands with annotations above the letters. Edits appear at once in the map and in every other view.", "wave-lines",
     "Both strands. Every letter in its place.", "The sequence is the only part of a construct that cannot be summarised. Our editor is built for people who have to read it anyway, for hours, without losing their place.",
     fig("Bases 361 to 480 of pUC19", duplex("puc19", 361, 480), "The upper strand, its partner and the names of the sites that lie here.", "black", "Drawn from the public record. The gold letters belong to recognition sites, which stand shoulder to shoulder in this region."),
     triple(("Paired strands", "The partner is always visible", "The second strand is calculated from the first and shown beneath it. It cannot be edited into disagreement, because it is not stored separately."),
            ("Annotations", "Above the letters they describe", "A feature begins above its first base and ends above its last. You see at once whether the boundary is where you thought it was."),
            ("Editing in place", "Type where you read", "Changes are made in the sequence itself. The [map](/platform/plasmid-map) and the other views follow without being asked."),
            ("Position", "Numbers you can point at", "Each line begins with the position of its first base. The columns are fixed, so base sixty stands under base sixty."),
            ("Detection", "Open reading frames and common motifs", "The program can look for open reading frames and a set of familiar motifs. What it finds is a suggestion, and you decide whether it becomes an annotation."),
            ("DNA and RNA", "Two alphabets, one editor", "A molecule is set as DNA or as RNA, circular or linear. The letters and the pairing follow from that."), h="What you can do here", tone="stone"),
     text("The craft of showing letters", """Four letters, repeated thousands of times, are among the least readable texts in the world. No word has a shape. No line has a rhythm. The eye slips, and it does not notice.

     We did three things about it. The typeface gives every letter the same width, so that columns are real columns. The lines are short enough to find the next one without a finger on the screen. And the second strand is quieter than the first, because most of the time you are reading only one of them.

     Colour is used sparingly. If every base had its own bright colour, the screen would look scientific and nobody could see an annotation. Colour is reserved for what you marked.

     ## Editing should be harder than reading

     In a text document, a letter typed by accident is a typing error. In a sequence it may be a different protein. So the editor separates looking from changing. Selecting, scrolling and copying are always safe. An edit is a deliberate act.

     The current build has no undo. It is the first thing on our [list of limits](/trust/known-limits) and the first thing on the [roadmap](/company/roadmap). Until it is there, save a copy before a larger change.""", "black"),
     tab("What happens to a feature when you edit", ["You change", "The feature", "Why"],
         [["Bases before it", "Keeps its length and moves", "Its content has not changed, only its address"], ["Bases after it", "Stays as it is", "Nothing in front of it has changed"], ["Bases inside it", "Becomes longer or shorter", "It still describes the same stretch of the molecule"], ["The complete region around it", "Disappears together with its bases", "A label without letters would be a lie"], ["One of its edges", "Is shortened to what remains", "The rest is still there. You should check whether it still makes sense"]], "These are the rules for the next version, written down before the code. The cases around the start of a circle are explained under [engineering](/company/engineering).", "paper"),
     numbered("From a file to a finished construct",
              ("Open", "FASTA in, without surprises.", "The header becomes the name and the letters become the molecule. You decide whether it is a circle, because the format does not say so.", "racks-panel", None),
              ("Mark", "Say what you know.", "Add the features you are sure about. Two honest annotations are worth more than twenty copied ones.", "wafer-grid", None),
              ("Change", "One edit at a time.", "Make the change and look at the map. If something moved that should not have moved, you will see it immediately.", "drop", None),
              ("Hand over", "Save the project, export the letters.", "The project keeps the annotations. The FASTA export is for programs that need nothing but the sequence.", "own-strands", None), tone="stone"),
     opens("Questions about the editor",
           ("Which letters are accepted?", "The bases of DNA and RNA. How other characters in a file are treated will be described precisely when the next version is released."),
           ("How long may a sequence be?", "The program is designed for plasmids and constructs of up to tens of thousands of bases. It is not a genome browser."),
           ("Can I search for a short sequence?", "Restriction sites can be found in the [enzymes workspace](/platform/enzymes). A general search with mismatches is not part of the current build."),
           ("Does it translate into protein?", "Yes, in the transcription workspace, which shows the transcript and the translation of a construct or a feature."),
           ("Can several people edit together?", "No. One person works on one file. We explain why under [data handling](/trust/data-handling)."), tone="black"),
     nxt=(("Plasmid map", "/platform/plasmid-map", "own-plasmid"), ("Engineering", "/company/engineering", "wafer-grid")))


def ring2(): return pmap("pbr322", feats=[])


view("/platform/enzymes", "Enzymes", "Restriction Enzymes", "The SPILHENST enzymes workspace finds the sites of fourteen common restriction enzymes, filters single cutters and previews fragment sizes.", "own-enzymes",
     "Fourteen enzymes. Every site, counted.", "A restriction enzyme recognises a short word and cuts there. Finding that word in a sequence looks like the simplest task in molecular biology. On a circle it has a trap, and this page explains it.",
     fig("pBR322 and its sites", ring2(), "One of the classic plasmids, with every site of the fourteen enzymes marked at its true position.", "black", f"Calculated from record {P3['accession']}. Look at the top of the circle. EcoRI starts at position 4,359 of 4,361, so its six letters continue across the origin."),
     triple(("Positions", "The number, not only the mark", "Each enzyme is listed with its recognition word, the number of its sites and all their positions."),
            ("Single cutters", "The most useful filter", "An enzyme that cuts exactly once opens a circle without taking it apart. One filter shows only these."),
            ("Fragments", "Sizes before the experiment", "For a chosen enzyme the workspace previews the sizes of the pieces. The same sizes feed the [gel](/platform/gel)."),
            ("Non-cutters", "Absence is information", "Knowing that an enzyme does not cut can matter as much as knowing where it does. An enzyme without a site is missing from the list in the workspace. The [reference](/reference/enzymes) lists the zeros as well."),
            ("The set", "Small and familiar", "The current build includes fourteen enzymes that most molecular biology laboratories know by name. The complete list with sites and counts is in the [reference](/reference/enzymes)."), h="What the workspace does", tone="stone"),
     text("The site that hides at the beginning", """Take the plasmid in the drawing above. Its sequence begins, by convention, in the middle of the recognition site for EcoRI. The first letters of the site stand at the very end of the file and the last ones at the very beginning.

     A program that searches the file as a line of text will report that EcoRI does not cut pBR322. This would surprise generations of researchers who opened exactly this plasmid with exactly this enzyme.

     The current build of our own application makes exactly this mistake. We found it while preparing the figure on this page, which was calculated by a separate script. It is now on the list of [known limits](/trust/known-limits), and it is the first test that the next version has to pass.

     Until then, look at the first and last few bases of a circular molecule yourself, or check it against the [reference](/reference/enzymes).

     ## What a site tells you, and what it does not

     A site in the list means that the letters are there. It does not mean that the enzyme will cut in your tube. Methylation can block it. Some enzymes work poorly close to an end. Temperature, buffer and time all have a say, and the supplier's instructions know more about them than we do.""", "black"),
     tab("The same enzymes in four molecules", ["Molecule", "Length", "Enzymes that cut once", "Enzymes that do not cut"],
         [[r["name"], f"{r['length']:,}", str(sum(len(v["starts"]) == 1 for v in r["sites"].values())), str(sum(len(v["starts"]) == 0 for v in r["sites"].values()))] for r in (PU, P3, PX, L)], "Counted by our own script in public records, out of fourteen enzymes. Small vectors are designed to have many single sites. A natural genome of 48,502 base pairs is not.", "paper"),
     opens("Questions about enzymes",
           ("Why only fourteen?", "Because each one has to be checked, and because these cover most everyday work with common vectors. A larger, documented set is planned together with the exchange of files on the [roadmap](/company/roadmap)."),
           ("Can I add my own enzyme?", "Not in the current build."),
           ("Does it take methylation into account?", "No. It looks at letters only."),
           ("Which position is reported?", "The first base of the recognition site, counted from one. The position of the cut depends on the enzyme and is listed in the [reference](/reference/enzymes)."),
           ("Does it search both strands?", "The sites of all fourteen enzymes read the same on both strands, so one search finds them all."), tone="black"),
     nxt=(("Enzyme reference", "/reference/enzymes", "wafer-disc"), ("Gel", "/platform/gel", "surface-black")))

view("/platform/gel", "Gel", "Gel Preview", "The SPILHENST gel preview draws the band pattern that a digest or an amplification should give, next to a reference ladder, before the experiment.", "surface-black",
     "Know what you hope to see.", "A gel answers a question, but only if you wrote the question down first. The preview draws the pattern that your plan predicts, so that a surprise can be recognised as one.",
     fig("Lambda DNA, cut by five enzymes", gel([(e, L["sites"][e]["fragments"]) for e in ("HindIII", "EcoRI", "BamHI", "PstI", "SmaI")], "Calculated bands of lambda DNA"), "Band positions follow from the public sequence of 48,502 base pairs.", "black", "Distance falls with the logarithm of length. Brighter bands contain more of the molecule. Numbers on the left are base pairs. The lambda DNA sold as a size marker usually comes from a strain with one more HindIII site, so its lane contains one more piece than ours."),
     triple(("Digest lanes", "From the enzymes workspace", "Choose an enzyme and the lane shows its fragments. The sizes are the ones listed under [enzymes](/platform/enzymes), and there is no second calculation that could disagree."),
            ("Product lanes", "From the primers workspace", "The expected length of an amplified region appears as a single band."),
            ("Ladder", "Something to measure against", "A reference lane with known sizes stands beside your own, as it does in reality."),
            ("Side by side", "Compare before and after", "Two lanes with and without the new part show what difference to look for. Sometimes the answer is that there is no visible difference, and that is worth knowing in advance."), h="What it draws", tone="stone"),
     text("Why a preview is worth the time", """A person who sees three bands and expected two will start to think. A person who sees three bands and expected nothing in particular will find a reason why three is fine. We have all been the second person.

     Writing down the expectation costs a minute. It changes how you look at the result, because the comparison is no longer made in your memory, late in the day, by somebody who would like to go home.

     ## Three questions to ask before you start

     **Can the pattern distinguish success from failure?** If the construct with the part and the one without it give bands that differ by a hair, choose a different enzyme.

     **Do the sizes add up?** The fragments of a circle add up to its full length. If your list does not, a site is missing.

     **Which band would disappear unnoticed?** Very small pieces run out of the gel or are too faint to see. The preview draws them faintly for the same reason.""", "black"),
     tab("What the drawing leaves out", ["In reality", "In the preview"],
         [["Uncut circles run differently from linear pieces of the same size", "Every molecule is treated as linear"], ["Distance depends on the gel, the voltage and the time", "One simple relation between length and distance"], ["Too much material makes a band broad and slow", "Bands have the same thickness"], ["Two pieces of similar size may look like one", "They are drawn at their calculated positions, however close"], ["Incomplete cutting adds further bands", "Cutting is always complete"], ["One cut in a linear molecule gives two pieces", "The current build counts every molecule as a circle and shows one"]], "It is a calculation and not a simulation. We say so on the screen as well.", "paper"),
     numbered("A worked example that you can check",
              ("The molecule", "pBR322, a circle of 4,361 base pairs.", "We choose two enzymes that cut it once each: HindIII at position 29 and BamHI at position 375.", "rings", None),
              ("The arithmetic", "375 minus 29 is 346.", "Both enzymes cut after the first letter of their site, so the distance between the sites is also the length of the smaller piece.", "wave-lines", None),
              ("The rest", "4,361 minus 346 is 4,015.", "On a circle, two cuts give two pieces. The second one contains the origin, and that changes nothing.", "wafer-disc", None),
              ("The pattern", "Two bands, far apart.", "One near the top and one near the bottom. If you see a single band at 4,361, only one of the enzymes did its work.", "surface-black", None), tone="stone"),
     opens("Questions about the preview",
           ("Can I measure sizes with it?", "No. It is meant for comparing patterns. For measuring, use a real ladder on a real gel."),
           ("Can it read a photograph of my gel?", "No. It draws an expectation and does not analyse images."),
           ("Can I print it?", "Not in the current build. A printable summary of a complete plan belongs to the construction stage of the [roadmap](/company/roadmap).")
           , tone="black"),
     nxt=(("Enzymes", "/platform/enzymes", "own-enzymes"), ("Cloning", "/platform/cloning", "needles")))

view("/platform/cloning", "Cloning", "Cloning Planner", "The SPILHENST cloning workspace shows which construct an assembly should produce and draws the expected product before work at the bench begins.", "needles",
     "See the product before you make it.", "Joining two pieces of DNA is routine. Joining the right two, in the right direction, with nothing lost in between, still goes wrong every day. Most of these mistakes can be found on paper, if the paper can count.",
     triple(("Restriction", "Pieces that share an end", "You choose the vector, the insert and the enzymes. The workspace shows the pieces and judges whether their ends fit together."),
            ("Overlap", "Pieces that share a sequence", "For assembly by overlap the workspace looks at the shared stretches and shows the order in which the parts would join."),
            ("The product", "A real construct, not a drawing", "The expected product should be a complete sequence that can be opened, read and digested like any other molecule. The current build shows the expected product. Carrying it into every other view belongs to the construction stage of the [roadmap](/company/roadmap)."),
            ("Reference", "One method without a simulation", "One further assembly method is described for orientation. The current build does not simulate it, and the screen says so."), h="What it plans", tone="stone"),
     text("The product is the point", """Many planning tools end with a message that the assembly is possible. We think that this is where the interesting part begins.

     If the plan yields a molecule, you can ask it questions. Is the reading frame intact across the joint? Did the assembly create a new site for the enzyme you wanted to use next week? Is the total length what you wrote in the order? These questions have answers only if the product exists as a sequence and not as a green tick.

     So the product, and not the message, is what this workspace is being built around. The current build shows it. In the next version it will be a construct in its own right, with the annotations of its parts.

     ## A plan can be wrong in two ways

     It can contain a mistake, such as an insert facing the wrong way. Software is good at finding those.

     Or it can be flawless and still fail, because an enzyme was old, a concentration was wrong or a piece was lost during cleaning. No program knows about these things. A clear plan helps here as well, because it tells you what is no longer worth suspecting.""", "black"),
     numbered("How a plan is built",
              ("Parts", "Begin with what you really have.", "Open the sequences of the actual samples and not of the ideal ones. If a colleague changed something three years ago, this is the moment to find out.", "own-chrom", None),
              ("Joints", "Decide where they meet.", "Every joint is a place where a base can be lost or a frame can shift. The workspace shows the letters on both sides.", "glass-rods", None),
              ("Product", "Look at the result.", "Direction, length and frame. Read the joints aloud to somebody if you can. It feels silly and it works.", "rings", None),
              ("Evidence", "Plan how you will know.", "Choose the check before you start. The [gel preview](/platform/gel) shows whether it can tell success from failure.", "surface-black", None), tone="stone"),
     tab("Mistakes that a plan can catch", ["Mistake", "How it shows itself", "Where to look"],
         [["The insert faces the wrong way", "Its arrow on the map points against the others", "Plasmid map"], ["An enzyme also cuts inside the insert", "One fragment too many", "Enzymes, Gel"], ["The reading frame shifts at a joint", "The translation ends early or turns into nonsense", "Transcription"], ["Two ends fit that should not", "The product closes without the insert", "Cloning"], ["The vector is an older version", "The length differs by a few bases from the one in your notes", "Sequence"]], "None of them is rare, and each can be seen on the screen in less than a minute.", "paper"),
     text("Where you should not rely on us", """The compatibility of ends is judged by a simplified rule. It covers the common cases and may be too generous in unusual ones. Verify a plan independently before you order anything that costs money or time. The details are under [known limits](/trust/known-limits).

     The workspace plans on the level of sequences. It contains no recipes, quantities or conditions. For these, follow the instructions of your supplier and the rules of your laboratory.

     It does not judge whether a construct should be made. That question belongs to you, your institution and its biosafety committee. Our own position is set out under [responsible use](/trust/responsible-use).""", "panel"),
     opens("Questions about cloning plans",
           ("Can I plan several steps in a row?", "Not in the current build. A continuous plan of several steps is what the construction stage of the [roadmap](/company/roadmap) is about."),
           ("Are annotations kept?", "That is the plan for the next version. Whatever a program does, check the features that touch a joint, because only you know whether they still make sense."),
           ("Can I export the product?", "The construct that is open can be exported as FASTA or saved as a project. A direct export from the plan comes with the next version."),
           ("Does it order materials?", "No. The application does not communicate with anyone, and that includes suppliers."), tone="black"),
     nxt=(("Molecular cloning", "/solutions/molecular-cloning", "own-vessel"), ("Known limits", "/trust/known-limits", "own-node")))


def wallace():
    s = PU["seq"][:20]; at, gc = sum(c in "AT" for c in s), sum(c in "GC" for c in s)
    return s, at, gc, 2 * at + 4 * gc


W = wallace()
view("/platform/primers", "Primers", "Primer Design", "The SPILHENST primers workspace turns a selected region into a pair of primers with length, composition and an estimated melting temperature.", "own-primers",
     "Two short sequences. No room for error.", "A primer is about twenty letters long. It is ordered in a minute, arrives in a day or two, and if one letter is wrong the week is gone. The workspace exists so that nobody has to copy those letters by hand.",
     triple(("From a selection", "Mark a region, get a pair", "Choose where the product begins and ends and how long the primers should be. Both sequences are taken from the construct itself."),
            ("The second primer", "Reversed and complemented for you", "The primer for the other end has to be read backwards from the partner strand. People get this wrong when they are tired. The program does not get tired."),
            ("Composition", "The share of G and C", "Shown for each primer, because it influences how firmly it binds."),
            ("Temperature", "An estimate, labelled as one", "The melting temperature comes from a rule of thumb based on composition alone. It is good for comparing two candidates and not good enough for choosing conditions."),
            ("Product length", "What should appear on the gel", "The distance between the primers, including both of them. The value can be shown as a band in the [gel preview](/platform/gel)."), h="What it gives you", tone="stone"),
     tab("An estimate, step by step", ["Step", "Result"],
         [["Take the first twenty bases of the pUC19 record", W[0]], ["Count A and T", str(W[1])], ["Count G and C", str(W[2])], ["Multiply the first by two and the second by four", f"{2 * W[1]} and {4 * W[2]}"], ["Add them up", f"{W[3]} degrees Celsius"]], "This is the best known rule of thumb in the field. It fits on a napkin, which explains both its popularity and its limits.", "black"),
     text("Why two calculators never agree", """Enter the same primer into three programs and you will receive three temperatures. People conclude that two of them are wrong. Usually all three are right about different things.

     A simple rule counts letters. A better method considers which letters are neighbours, because a pair of bases is held in place by the pairs next to it as well. A complete method also asks how much salt and how much primer is in the tube. Each step adds knowledge, and each needs information that the previous one did not ask for.

     The danger lies in comparing a number from one method with a number from another. If you use the estimate here to choose between two candidates, you are on firm ground. If you set an instrument by it, you are not. We say this beside the value, because nobody reads it anywhere else.

     ## What comes next

     The construction stage of the [roadmap](/company/roadmap) includes a method that takes neighbours and conditions into account, together with its source and its range of validity. We will publish how much the results differ from the present estimate, so that you can judge your older notes.""", "stone"),
     tab("What to check before you order", ["Check", "Why", "Does the workspace help?"],
         [["The letters come from the current version of the construct", "Old files are the most common cause of a primer that does not bind", "Yes, there is only one version open"], ["The direction of the second primer", "A reversed primer looks completely normal", "Yes, it is calculated"], ["Similar composition in both", "They have to work under the same conditions", "Yes, both values are shown"], ["No second binding site", "Otherwise you receive two products", "Not automatically"], ["No pairing between the primers", "They would amplify each other", "Not in the current build"], ["The spelling in the order form", "Copying by hand introduces errors", "Copy the text, never retype it"]], "Print it out and hang it above the desk where orders are placed.", "paper"),
     opens("Questions about primers",
           ("Can I add extra letters at the end?", "Not as a separate function in the current build. Tails for assembly are planned for the construction stage."),
           ("Does it check for primers that bind to themselves?", "No. Use a specialised tool for this check before you order."),
           ("How long should a primer be?", "For everyday work most people choose between 18 and 25 bases. The workspace lets you set the length and does not impose one."),
           ("Does it send my sequences to a supplier?", "No. You copy the text yourself. The application contains no network functions, as described under [security](/trust/security)."), tone="black"),
     nxt=(("Gel", "/platform/gel", "surface-black"), ("Quality", "/company/quality", "objective")))

view("/platform/crispr", "CRISPR", "CRISPR Guide View", "The SPILHENST CRISPR workspace lists candidate guide sites on both strands of the open construct with a simple score for a first sorting.", "cells-glow",
     "A short list, and an honest score.", "Finding candidate sites in a construct is a matter of searching. Knowing which of them will work is a matter of experiment. This workspace does the first and does not pretend to do the second.",
     triple(("Both strands", "Sites point in two directions", "The search covers the strand you are reading and its partner. Each candidate is listed with its position and direction."),
            ("One system", "The most common nuclease type", "The current build evaluates one type. We prefer to describe one properly and to add others when we can say how reliable the result is."),
            ("On the map", "Where it lies matters", "A candidate can be seen in the context of the construct, next to the features that surround it."),
            ("The score", "Between 0 and 100", "A simple estimate based on the sequence of the candidate. It puts unlikely candidates at the end of the list. It says nothing about the order of the good ones."), h="What the view shows", tone="stone"),
     text("What the score is not", """People trust numbers between 0 and 100. They look like marks at school. So we would like to be precise about this one.

     It is not a probability. A candidate with 80 will not work in eighty cases out of a hundred.

     It is not a statement about safety. The program knows only the molecule that is open on your screen. It does not know the genome of the organism, and it cannot tell you where else a similar sequence occurs. For any work in cells, this question has to be answered with a specialised tool and the correct reference genome.

     It is not a trained model. The score follows from a short written rule. You can recalculate it, and you can disagree with it.

     ## What it is good for

     It saves you from reading a list of sixty candidates from the top. You look at the first ten, throw out those in the wrong place and take the rest to a tool that was made for the next step.""", "black"),
     tab("Who answers which question", ["Question", "This workspace", "A specialised tool", "The experiment"],
         [["Where are the candidates in my construct?", "Yes", "Yes", ""], ["Which are clearly unsuitable?", "Roughly", "Yes", ""], ["Where else in the genome does something similar occur?", "", "Yes", ""], ["How efficiently does it work in my system?", "", "Estimate", "Yes"], ["Is the work permitted and approved?", "", "", ""]], "The last row is empty on purpose. The answer comes from your institution and from the law.", "paper"),
     text("Limits we set ourselves", """The workspace is meant for research on constructs. It is not intended for the treatment of people, for diagnosis or for changes that could be passed on to children, and we will not support such uses.

     It does not suggest targets, and it does not connect sequences with traits or diseases. A view that shows positions in a plasmid should not grow into something that offers opinions about human beings.

     The complete policy, including the way we handle doubtful requests, is published under [responsible use](/trust/responsible-use).""", "panel"),
     opens("Questions about the view",
           ("Can I use a different nuclease?", "Not in the current build."),
           ("Why does my candidate have a different score elsewhere?", "Because the other tool uses a different method. Scores from different tools cannot be compared, even if both run from 0 to 100."),
           ("Can I export the list?", "Not in the current build. If you write a candidate down, note the position and the version of the construct it belongs to."),
           ("Will the score be improved?", "Only if we can show with published data that the new one sorts better. Otherwise we would rather remove it."), tone="black"),
     nxt=(("Responsible use", "/trust/responsible-use", "bubbles"), ("Artificial intelligence", "/trust/artificial-intelligence", "wafer-grid")))
