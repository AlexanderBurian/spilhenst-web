from kit import *
from k_platform import VIEWS, fig, L, P3, PX, PU


def sol(path, name, title, desc, photo, h, ld, *blocks, nxt):
    a, b = nxt
    page(path, name, title, desc, opening(h, "black"), bleed(photo), lead(ld, "black"), *blocks, pair((a[0], a[1], a[2], "sage"), (b[0], b[1], b[2], "stone")), photo=photo)


sol("/solutions/molecular-cloning", "Molecular cloning", "Software for Molecular Cloning", "How research groups can use SPILHENST to plan a construct, predict the result and keep the plan together with the sequence it belongs to.", "tubes",
    "Most failed constructs failed on paper first.", "Cloning is a craft of small steps, and each of them can be done well while the plan behind it is wrong. This page follows one construct from the first idea to the archive, and says where our software helps and where it does not.",
    triple(("Before", "Is the plan sound?", "Parts, direction, reading frame and the choice of enzymes. A mistake found here costs minutes."),
           ("During", "What should I see now?", "An expected length and an expected pattern for each check. A mistake found here costs days."),
           ("After", "What did we actually make?", "The sequence that came back from the sequencing service, compared with the plan. A mistake found here costs weeks."),
           ("Years later", "Can anybody still understand it?", "A file that opens, with names that mean something. A mistake found here usually costs the whole construct."), h="Four chances to find a mistake", tone="stone"),
    numbered("One construct, five decisions",
             ("Choose", "Begin with the vector you really have.", "Open its sequence in the [editor](/platform/sequence) and draw the [map](/platform/plasmid-map). Compare it with the label on the tube and with the drawing in the group folder. Resolve every difference now.", "tubes", None),
             ("Cut", "Find the enzymes that help.", "The [enzymes workspace](/platform/enzymes) shows single cutters. Then ask the opposite question of the insert: which of these enzymes must not be used, because they would cut it?", "colonies", None),
             ("Join", "Look at the joints.", "The [cloning workspace](/platform/cloning) shows which ends meet. Read the letters across each joint, and check the frame if a protein continues there.", "glass-rods", None),
             ("Predict", "Write down what success looks like.", "The [gel preview](/platform/gel) draws the pattern of the right product. Do the same for the most likely failure, the vector that closed without its insert. If the two look alike, choose another enzyme.", "surface-black", None),
             ("Keep", "Save the plan with the result.", "One project file for one construct, with a note on what was confirmed and how. Your successor will not know you, but they will think well of you.", "corridor", None), tone="black"),
    text("The most expensive sentence in the laboratory", """*It should be the same as the old one.*

    It is said in good faith and often it is true. But a construct has a history. Somebody replaced a marker, somebody corrected a mutation, somebody renamed a file. The name stayed, because everybody knew what was meant.

    We believe that a construct needs one place where the truth about it is kept, and that this place has to be the sequence. The name can be wrong. The drawing can be old. The letters are what will be put into the cell.

    That is why everything in SPILHENST is drawn from the letters. If the map contradicts your memory, it is worth ten minutes to find out which of them is right.""", "stone"),
    tab("Where the software stops", ["Task", "What SPILHENST does", "What remains with you"],
        [["Choosing a strategy", "Shows the consequences of each option", "The decision"], ["Ends that fit", "Judges them by a simplified rule", "An independent check before ordering"], ["Primers", "Takes the letters from the construct and estimates the temperature", "Conditions, second binding sites, the order"], ["Digest", "Predicts the pieces", "Buffer, time, temperature and the real gel"], ["Sequencing", "Not included. Results cannot be aligned with the plan yet", "Comparison in a specialised tool"], ["Safety and approval", "Nothing", "Everything"]], "An honest division of labour. The [list of known limits](/trust/known-limits) has the details.", "paper"),
    text("For groups that build a lot", """If you build in series, small irregularities multiply. Ten constructs with ten styles of naming are a nuisance. A hundred are an archive that nobody dares to open.

    We suggest three rules that cost nothing and work with any software.

    1. A name says what the construct is and not who made it or when.
    2. Every file has an owner, and the owner has a deputy.
    3. A construct is finished when somebody else has opened the file and understood it.

    Tools for comparing versions and reviewing them in a group belong to the later stages of our [roadmap](/company/roadmap). If your group would like to try them early, read how [partnerships](/company/partnerships) work.""", "black"),
    opens("Questions from research groups",
          ("Can we use it now?", "Not yet. The current build is not offered for download. This page describes what it does and what it is being developed into."),
          ("Can it replace our present software?", "We do not know your present software. If it reads annotated files from several programs and you depend on that, the answer today is no. This belongs to the exchange stage."),
          ("Does our data leave the building?", "No. The application contains no network functions. See [data handling](/trust/data-handling)."),
          ("Is there a price for academic groups?", "There will be separate terms for schools and universities. No price has been set. The principles are under [software licence](/legal/software-licence)."), tone="stone"),
    nxt=(("Cloning workspace", "/platform/cloning", "own-cloning"), ("Synthetic biology", "/solutions/synthetic-biology", "molecule")))

sol("/solutions/synthetic-biology", "Synthetic biology", "Software for Synthetic Biology", "How teams that design constructs from many parts can keep them readable: naming, direction, versions and an honest view of what software can know.", "cell-texture",
    "Many parts. One thing that has to make sense.", "Synthetic biology borrows its language from engineering: parts, devices, circuits. The comparison is useful as long as one remembers that these parts are alive to their surroundings. Our contribution is modest and practical. We keep the design readable.",
    triple(("Order", "Which part comes after which", "The map shows the sequence of the parts and their directions. In a design with twelve parts this is the first thing a reviewer wants to see."),
           ("Identity", "A part keeps its name", "An annotation has a name, a kind, a position and room for notes. Where a part came from belongs in the notes, on the day you add it."),
           ("Boundaries", "Where one part ends and the next begins", "Scars, linkers and spare bases are parts of the design as well. Give them names. Unnamed letters between two features are where questions come from."),
           ("Repetition", "The same part twice", "Repeated sequences cause trouble in assembly and in cells. Naming every copy makes the repetition visible before it becomes a problem."), h="What keeps a design readable", tone="stone"),
    text("A part is a promise with conditions", """In electronics, a resistor does the same thing in every circuit. In a cell, a part behaves differently depending on its neighbours, on the host, on the temperature and on how much else the cell has to do.

    So a design tool should be careful with its vocabulary. A symbol on a map that means *strong* is a claim, and the claim was true in one strain, in one medium, in one laboratory. We would rather show you the name and the origin of a part and leave adjectives to the publication in which it was measured.

    For the same reason SPILHENST does not simulate the behaviour of circuits. Good models exist, and they are the work of specialists. A quick simulation inside a drawing program would look convincing, and that is precisely the danger.

    ## What a clean design gives you

    When a design does not work, there are always two suspects: the biology and the bookkeeping. If the sequence, the drawing and the list of parts are the same object, you can acquit the bookkeeping at once and think about the biology.""", "black"),
    tab("Names that survive", ["Instead of", "Write", "Because"],
        [["Promoter 2", "The name used in the source, with the number of the record", "There is always a promoter 2 somewhere else"], ["GFP new", "The exact variant", "New is a matter of time"], ["Final", "A version number", "It never is"], ["Insert", "What it encodes", "Everything was an insert once"], ["Test, do not use", "The reason why it must not be used", "In two years somebody will want to use it"]], "Collected from ordinary experience. Every group has its own examples and laughs at the ones of others.", "paper"),
    numbered("How a large design stays manageable",
             ("Sketch", "Write the order of the parts in words.", "One line, from left to right, before opening any program. If the line is not clear, the construct will not be either.", "wave-lines", None),
             ("Compose", "Build the sequence part by part.", "Add a part, annotate it and look at the map. It is slower than pasting everything at once and faster than searching for a mistake in the whole.", "molecule", None),
             ("Challenge", "Let somebody else explain it to you.", "Give the project to a colleague who has not seen it and ask them to describe it aloud. Correct the names and not the colleague.", "lightbox", None),
             ("Freeze", "Mark the version that was built.", "From the moment DNA exists, the file that describes it must not change. Continue with a copy.", "concrete-level", None), tone="stone"),
    text("Responsibility grows with ability", """The easier it becomes to design a construct, the more important the question of whether it should be built. Software does not answer it, and we distrust software that claims to.

    Our position is public. SPILHENST is intended for legitimate research and teaching. It does not check sequences for hazards, and no result from it should be read as a statement about safety. For work that could cause harm outside the laboratory, we ask for the involvement of a biosafety committee before we provide any help.

    Read the complete [responsible use policy](/trust/responsible-use), including the kinds of requests that we refuse.""", "panel"),
    opens("Questions from design teams",
          ("Does it support a standard for exchanging designs?", "Not yet. Annotated exchange formats belong to the second stage of the [roadmap](/company/roadmap). Tell us which one your team depends on."),
          ("Can we keep a library of parts?", "Not as a separate function in the current build. A folder with one project for each part is a simple substitute that works well."),
          ("Can it combine parts automatically in all variants?", "No. This is a different kind of tool."),
          ("Does it work with circular RNA?", "A molecule can be set as RNA and as circular, so it can be drawn, read and annotated. Views that only make sense for DNA do not apply."), tone="black"),
    nxt=(("Plasmid map", "/platform/plasmid-map", "own-plasmid"), ("Responsible use", "/trust/responsible-use", "bubbles")))

sol("/solutions/teaching", "Teaching", "Software for Teaching Molecular Biology", "How teachers can use SPILHENST to show circular DNA, restriction sites and expected gels: a complete lesson with a public plasmid and checked answers.", "lightbox",
    "Let them be wrong on the screen.", "A student who has cut a plasmid in the wrong place on a computer has learned something and broken nothing. The best teaching tool is one in which a mistake is cheap, visible and interesting.",
    triple(("Nothing to register", "No accounts, no records", "Students do not have to give their names to anyone. The application stores nothing about them and sends nothing anywhere."),
           ("Works offline", "Also in the room with the bad connection", "Everything runs on the computer in front of the student."),
           ("Five languages", "Terms in the language of the class", "The interface can be shown in English, Czech, German, Japanese and Chinese. See [languages](/company/languages)."),
           ("Real molecules", "Public records in place of invented ones", "A lesson with a real plasmid can be checked in a textbook, and the student will meet the same molecule again in a laboratory.")), 
    fig("The molecule for this lesson", pmap("pbr322", feats=[]), "pBR322, a plasmid from 1977 with 4,361 base pairs and several enzymes that cut it exactly once.", "black", "Drawn from the public record J01749.1. The sites of fourteen enzymes are marked."),
    numbered("A lesson of forty-five minutes",
             ("Predict", "Ten minutes without a computer.", "Show the map. Ask the class: how many pieces will there be if one enzyme cuts this circle once? Most will say two. Do not correct them yet.", "lightbox", None),
             ("Discover", "Five minutes with a paper ring.", "Let them cut a ring of paper once. It becomes a strip, and it is still one piece. This moment stays with people for years.", "rings", None),
             ("Calculate", "Fifteen minutes with numbers.", "HindIII cuts at position 29 and BamHI at 375. How long are the two pieces? The students calculate 346 and 4,015 and check that the sum is 4,361.", "wave-lines", None),
             ("Compare", "Ten minutes with the preview.", "Draw the expected bands on paper and then compare them with the calculated pattern. Where are the big pieces, and why are they at the top?", "surface-black", None),
             ("Explain", "Five minutes for one sentence.", "Each student writes down why one cut in a circle gives one piece. Whoever can explain it has understood the lesson.", "window-silhouette", None), tone="stone", intro="It works with our software, with other software or with paper alone. You may use it freely."),
    tab("Answers for the teacher", ["Question", "Answer", "A common mistake"],
        [["One cut in a circle", "One linear piece of 4,361 base pairs", "Two pieces, because people think of a rope"], ["HindIII and BamHI together", "346 and 4,015 base pairs", "375 and 29, the positions in place of the distances"], ["Sum of the pieces", "Always 4,361", "Forgetting the piece that contains position one"], ["EcoRI alone", "One piece. Its site lies across position one, from 4,359 to 3", "None, because a search in the text does not find it"], ["The smaller piece on a gel", "Further from the start", "Closer, because small sounds like near"]], "Calculated from the public record and checked by our own script.", "paper"),
    text("The trap in the fourth line", """Give advanced students the sequence as a text file and ask them to search it for GAATTC, the word that EcoRI recognises. They will find nothing. Then tell them that EcoRI has been used to open this plasmid since the seventies.

    Let the silence last. Somebody will ask what happens at the end of the file, and this is the moment you were waiting for. The last three letters and the first three letters together make the word.

    You may add that professional programs fall into the same trap. The current build of ours does, and it is listed among our [known limits](/trust/known-limits). Students like this part best.""", "black"),
    text("What we would like to add", """A small collection of lessons like this one, each with a public molecule, a schedule that was tried in a real class, the answers and the mistakes. They will be free to use, also for people who never use our software.

    If you teach and have a lesson that works, or one that failed in an instructive way, we would be glad to hear about it. The way we work with schools is described under [education](/company/education).""", "stone"),
    opens("Questions from teachers",
          ("Can my school use it now?", "The application is not on public release yet. The lesson above works without it."),
          ("From what age is it suitable?", "The lesson was written for students from about sixteen. The paper ring works from ten."),
          ("Will there be a price for schools?", "There will be separate and simpler terms for education. Nothing has been fixed yet."),
          ("Do you collect data about students?", "No, neither in the application nor on this website. See [privacy](/trust/privacy)."),
          ("May I translate the lesson?", "Yes, for teaching, with a note on the source. See [copyright](/legal/copyright)."), tone="black"),
    nxt=(("Education", "/company/education", "petri-hand"), ("Enzyme reference", "/reference/enzymes", "own-enzymes")))

# Technology and reference
page("/technology/sequence-model", "Sequence model", "The Sequence Model", "How SPILHENST represents a circular molecule: one definition, positions on a circle, features across the origin and a readable file format.",
     opening("Where does a circle begin?", "black"), plasmid(), 
     lead("Nowhere. That is the whole difficulty. A file has a first letter and a plasmid does not, and everything that goes wrong between the two goes wrong at that point. This page explains how the next version of SPILHENST represents a molecule, and why.", "black"),
     triple(("One definition", "The molecule is stored once", "Bases, form, type, features. Everything else, including the second strand, the map and the pattern on a gel, is calculated from these when it is needed."),
            ("Form is data", "Circular or linear", "Whether the ends meet is a property of the molecule and not a setting of the drawing. Every operation has to ask for it."),
            ("Positions", "Counted from one", "This is how biologists count, so it is how the program speaks to them. Internally it uses one convention throughout, and the conversion takes place in a single spot."),
            ("Features", "A start, a length and a direction", "A start and an end are ambiguous on a circle, because there are two ways from one to the other. A start and a length are not."),
            ("Views", "They ask and never remember", "A view that keeps its own copy will be wrong one day. So no view keeps one."), h="Five decisions", tone="stone"),
     text("Two ways around", """Imagine a round table with a hundred chairs. You are told that the family Novák sits from chair 95 to chair 10. How many people is that?

     If you go forward, it is sixteen: six chairs from 95 to 100 and ten from 1 to 10. If somebody calculates 10 minus 95, the result is minus 85, and no family is that small.

     Now suppose that you are told only *from 10 to 95*. Are there eighty-six people, or is it the other family, who sit on the rest of the chairs and were described backwards? Without a rule about direction you cannot know.

     Say *sixteen people, beginning with chair 95*, and there is nothing left to discuss. That is why a feature in our model has a start and a length. The end is calculated for the reader, who wants to see it.

     ## Moving the first chair

     If the numbering of the chairs starts elsewhere, nobody has to stand up. In the same way, moving the first position of a plasmid must not change the plasmid. Every start is shifted by the same amount, every length remains, and the molecule is what it was.

     This gives us a strong test. We can shift the first position to every possible place, one after the other, and require that lengths, sites and pieces stay the same. It is described under [quality](/company/quality).""", "black"),
     tab("The same question on a line and on a circle", ["Question", "Line", "Circle"],
         [["What comes after the last base?", "Nothing", "The first base"], ["How many pieces do three cuts give?", "Four", "Three"], ["Where can a word of six letters begin?", "Anywhere except in the last five places", "Anywhere"], ["What remains if a region is taken out?", "Up to two regions", "Exactly one"], ["Can a feature be longer than the molecule?", "No", "No, although a careless program will allow it"], ["What does the first position mean?", "A real end", "An agreement"]], "Six small questions that every operation in the program has to answer correctly.", "paper"),
     text("The file", """A project is saved as structured text in the widely used JSON format. You can open it in any editor, read it, compare two versions line by line and store it in an archive that has never heard of us.

     The next version will publish a complete description of the format, with an example for every field. The description will say what happens to files from older versions, and it will be written so that somebody else could build a program that reads them.

     We consider this part of the product. Data that can be read by only one program does not really belong to the person who made it.

     ## What we store and what we do not

     We store what a person has decided: letters, form, type, features, notes. We do not store what can be calculated, because stored results become outdated without telling anybody. The melting temperature of a primer is not in the file. If the method improves, the value changes, and the release note says so.""", "stone"),
     tab("Where the current build stands", ["Property", "Current build", "Next version"],
         [["One sequence beneath all views", "Yes", "Yes"], ["Circular and linear form", "Yes", "Yes"], ["Second strand calculated and not stored", "Yes", "Yes"], ["Feature across the first position", "No", "Yes"], ["Restriction site across the first position", "Not found", "Found"], ["Pieces of a linear molecule", "Counted as on a circle", "Counted correctly"], ["Undo", "No", "Yes"], ["Published file format", "No", "Yes"]], "The middle column is a fact and the right one is a plan. Both are on the [roadmap](/company/roadmap) and on the list of [known limits](/trust/known-limits).", "paper"),
     opens("Questions about the model",
           ("Why not simply store the sequence twice in a row?", "It is an old and clever trick: write a circle twice, and everything that crosses the beginning becomes visible. It works for searching. It then produces duplicates, which have to be removed, and it does not solve the problem of editing."),
           ("Which position should be number one?", "The one that your group agreed on. For published plasmids, use the position in the public record, so that others can follow you."),
           ("What about molecules with a single strand?", "They can be described. A virus such as phiX174 carries a single circular strand. Views that depend on a second strand have to know this."),
           ("Can the model represent modified bases?", "Not at present. A note can record them, but calculations do not take them into account."), tone="black"),
     pair(("Engineering", "/company/engineering", "wafer-grid", "sage"), ("Plasmid map", "/platform/plasmid-map", "own-plasmid", "stone")), photo="rings", kind="page")

CUT = {"EcoRI": 1, "BamHI": 1, "HindIII": 1, "NotI": 2, "XhoI": 1, "XbaI": 1, "PstI": 5, "SacI": 5, "NheI": 1, "SalI": 1, "KpnI": 5, "BglII": 1, "ApaI": 5, "SmaI": 3}
ORDER = sorted(MOTIF)


def short(v, n=8): return ", ".join(f"{x:,}" for x in v[:n]) + (f" and {len(v) - n} more" if len(v) > n else "") if v else "None"


def sites_table(k):
    r = REF[k]; hit = [e for e in ORDER if r["sites"][e]["starts"]]; none = [e for e in ORDER if e not in hit]
    t = table(["Enzyme", "Sites", "Positions", "Pieces in base pairs"], [[e, len(r["sites"][e]["starts"]), short(r["sites"][e]["starts"]), short(sorted(r["sites"][e]["fragments"], reverse=True))] for e in hit], f'{r["name"]}, record {r["accession"]}, {r["length"]:,} base pairs, {"circular" if r["circular"] else "linear"}')
    return t + f'<p class="t-soft pad-t">No site: {", ".join(none) or "none of the fourteen"}.</p>'


page("/reference/enzymes", "Restriction enzymes", "Restriction Enzyme Reference", "Recognition sequences, positions and fragment sizes of fourteen restriction enzymes in pUC19, pBR322, phiX174 and lambda, from public records.",
     opening("Fourteen enzymes in four molecules.", "black"), bleed("wafer-disc"),
     lead("Positions and sizes, calculated from public records with a method short enough to repeat by hand. Use the tables to check a plan, to test a program or to win an argument.", "black"),
     block("Recognition sequences", table(["Enzyme", "Recognition sequence", "Cut", "Length of the word", "Ends"], [[e, MOTIF[e], f"{MOTIF[e][:CUT[e]]} / {MOTIF[e][CUT[e]:]}", f"{len(MOTIF[e])} letters", "Blunt" if CUT[e] * 2 == len(MOTIF[e]) else "Overhang of four letters"] for e in ORDER], "The slash marks the cut in the strand shown, read from 5' to 3'"), "black", "Each of these words reads the same on both strands, so a single search finds every site."),
     *[block(f"Sites in {REF[k]['name']}", (lambda k=k: sites_table(k))(), t) for k, t in (("puc19", "paper"), ("pbr322", "stone"), ("phix174", "paper"), ("lambda", "stone"))],
     text("How to read the tables", """**Position** is the first base of the recognition site, counted from one. To get the place of the cut, add the number of letters before the slash and subtract one. The result is the last base before the cut.

     **Pieces** are listed from the longest to the shortest. Their sum is the length of the molecule. On a circle there are as many pieces as cuts. On a line there is one more.

     **Record** is the exact version used. A different version of the same plasmid may differ by a few bases, and then the positions differ as well.

     ## Two rows worth a second look

     EcoRI in pBR322 begins at position 4,359 of 4,361. Its word continues at the beginning of the record. A program that treats the record as a line will miss it, and [ours currently does](/trust/known-limits). The tables on this page come from a separate script that handles circles correctly.

     HindIII in lambda gives seven pieces here. The lambda DNA sold as a size marker usually gives eight, because it comes from a strain with an additional site. Neither table is wrong. They describe two slightly different molecules.""", "black"),
     text("How the tables were made", """1. The records were downloaded from the National Center for Biotechnology Information.
     2. Everything except the letters was removed, and the number of letters was compared with the length stated in the record.
     3. For circular molecules, the first letters were appended to the end for the search, so that a word across position one is found as well.
     4. Each word was searched and the positions were noted.
     5. The distances between neighbouring cuts were calculated, and their sum was compared with the full length.

     The accession numbers are listed under [sources](/company/sources).

     ## What the tables cannot tell you

     A site in the sequence is not a guarantee of a cut in a tube. Methylation, the buffer, the temperature and the distance from an end play a part. Follow the instructions of the manufacturer.

     ## If you find a mistake

     Send us the enzyme, the record and your result through the [contact page](/contact). A correction will be noted here with its date.""", "stone"),
     index([("Enzymes workspace", "/platform/enzymes", "How the application shows restriction sites"), ("Gel preview", "/platform/gel", "The same sizes, drawn as bands"), ("Teaching", "/solutions/teaching", "A lesson built on one of these tables")], "Continue"),
     pair(("Enzymes", "/platform/enzymes", "own-enzymes", "sage"), ("Sources", "/company/sources", "racks-panel", "stone")), photo="wafer-disc", kind="page")

more("/platform", index(VIEWS, "Look inside"))
more("/solutions", index([("Molecular cloning", "/solutions/molecular-cloning", "One construct from the first idea to the archive"), ("Synthetic biology", "/solutions/synthetic-biology", "Designs with many parts that stay readable"), ("Teaching", "/solutions/teaching", "A complete lesson with checked answers")], "In detail"))
more("/technology", index([("Sequence model", "/technology/sequence-model", "How a circular molecule is represented"), ("Engineering", "/company/engineering", "How the software is built"), ("Quality", "/company/quality", "How it is tested")], "In detail"))
more("/reference", index([("Restriction enzymes", "/reference/enzymes", "Positions and fragment sizes in four molecules"), ("Sources", "/company/sources", "The public records behind the numbers")], "All tables"))
