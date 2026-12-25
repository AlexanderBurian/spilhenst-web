"""Articles whose numbers come from data/experiments.json, data/reference.json and data/site-weight.json. They can stay online after launch."""
from m_news import *

S = EXP["shared"]; ROT, FP, LAB = EXP["rotation"], EXP["fingerprint"], EXP["labels"]


def seqs(*rows, at=()):
    """Aligned letters. at: positions (from 0) that are marked."""
    r = "".join(f'<div><span>{esc(n)}</span><b style="font-weight:400">{"".join(f"<mark>{c}</mark>" if i in at else c for i, c in enumerate(s))}</b></div>' for n, s in rows)
    return f'<div class="seqs" tabindex="0" role="img" aria-label="{esc("; ".join(n + " " + s for n, s in rows))}">{r}</div>'


def fig(inner, cap, cls="draw"): return f'<figure>{f"<div class={cls} tabindex=0>{inner}</div>" if cls else inner}<figcaption>{inline(cap)}</figcaption></figure>'


given = lambda ref, a, b: REF[ref]["seq"][a - 1:b]
article("one-letter-two-plasmids", "One letter separates two famous plasmids", "One Letter Separates pBR322 and pUC19",
    "pBR322 and pUC19 share a stretch of 1,262 bases with a single difference. We found it by accident, and the literature knew it since 1992.",
    "2026-12-24", "Research", "helix-dust",
    "Over a stretch of 1,262 bases, pBR322 and pUC19 are the same molecule, except for one position. That position is among the best known in molecular cloning. We ran into it while testing something else.",
    f"""## How we got there

We were building a way to give circular molecules a name that does not depend on where their file begins. The method is described in [a separate article](/newsroom/a-name-for-a-circle). It rewrites every circle so that it starts at the same, reproducible place.

The rewritten forms of pUC19 and pBR322 began with the same letters. That was no surprise, because both plasmids carry relatives of the same replication origin. We were curious how long the agreement would last. It lasted for {S["at"] - 1} letters. Then came one difference. Then the two sequences agreed again for hundreds of letters more.

## What we measured

We took the longest region around that place in which the two records differ at only one position. It covers bases 2,347 to 3,608 of pBR322 and bases 680 to 1,941 of pUC19. Both parts are {S["total"]:,} bases long, and {S["total"] - 1:,} of these bases are identical.

| Record | Region | Length | The different position | Letter |
| pBR322, J01749.1 | 2,347 to 3,608 | 1,262 bp | 2,975 | G |
| pUC19, L09137.2 | 680 to 1,941 | 1,262 bp | 1,308 | A |

%%pair%%

The next letter on each side of this region also differs. This is why it ends where it ends.

## What the literature says about this position

We did not discover a mutation. We found our way to a known one from an unusual direction, and that is worth more to us as a test.

In 1992 Lin-Chao, Chen and Wong reported in [Molecular Microbiology](https://doi.org/10.1111/j.1365-2958.1992.tb02206.x) that the high copy number of pUC plasmids comes from a single point mutation in RNA II, the transcript that primes replication. According to the abstract, its effect can be suppressed by the Rom/Rop protein or by growth at 30 degrees Celsius.

The [map of pUC19 published by New England Biolabs](https://www.neb.com/-/media/nebus/page-images/tools-and-resources/interactive-tools/dna-sequences-and-maps/puc19_map.pdf) gives the coordinates of the change: G at 2975 in pBR322 to A at 1308 in pUC19. These are the two positions in our table. Our script had no knowledge of the map. It only compared letters.

## The second half of the story

One letter is not the whole explanation. pBR322 also carries a gene for the Rop protein, which keeps the number of copies low. In the record we used, it lies at positions 1,915 to 2,106.

We looked for it in pUC19. The longest piece of the gene that we could find on either strand is 36 letters out of 192. The gene is gone, and with it the brake that would hold the mutation back. The same map from New England Biolabs puts pUC19 at about 75 copies per cell at 37 degrees Celsius and at more than 200 at 42 degrees.

So a student who isolates several times more plasmid from one culture than from another may be looking at the effect of one changed letter and one missing gene.

## Why a software company cares

Comparison is one of the jobs our software cannot do yet. It stands in the [roadmap](/company/roadmap) under the stage called Review. This little case tells us what a useful comparison has to say.

- **Not a percentage.** The number 99.92 describes this region correctly and helps nobody.
- **The position in both molecules.** 2,975 and 1,308 are the same place. A reader needs both numbers, because the two maps are open side by side.
- **What lies there.** A difference in the origin of replication and a difference in a spacer look the same in an alignment. They are not the same news.
- **What is missing.** The absent gene matters as much as the changed letter, and a plain alignment shows it only as a gap.

## Repeat it yourself

Download the two records from NCBI under the accession numbers in the table. Cut out the two regions. Compare them letter by letter in any language or by hand, if you have an evening. You should find one difference.

If you find two, [write to us](/contact). Either a record has changed or we made a mistake, and we would like to know which.
""", {"pair": fig(seqs(("pBR322", given("pbr322", 2945, 3005)), ("pUC19", given("puc19", 1278, 1338)), at=(30,)), "Sixty-one bases around the only difference, written as in the records. pBR322 from 2,945 to 3,005 and pUC19 from 1,278 to 1,338.", "")},
    basis="[Two public records](/company/sources)", also=("/company/sources", "/company/scientific-standards", "/platform/plasmid-map", "/company/roadmap"))

w = ROT["puc19"]
article("sites-a-line-cannot-see", "The sites a straight line cannot see", "Restriction Sites Across the Origin",
    "We started three circular molecules at every possible base and searched each version for restriction sites. A simple search failed where it hurts most.",
    "2026-12-22", "Research", "rings",
    "A program that reads a circular plasmid as a line of text misses every site that crosses the end of the file. How often does that happen? We tried all possible beginnings of three molecules and counted.",
    f"""## The problem in one sentence

A circle has no first base, but a file has one. A recognition site that begins in the last letters of a file and ends in the first ones is cut in two by the file, although nothing cuts it in the molecule.

The record of pBR322 is an example in itself. Its site for EcoRI begins at base 4,359 of 4,361. Anyone who searches the text for `GAATTC` from the beginning to the end does not find it, and may conclude that EcoRI does not cut pBR322. It does, exactly once.

## The experiment

We took pUC19, pBR322 and phiX174. Each was rewritten so that it started at base 1, then at base 2, and so on around the whole circle. The molecule stays the same in every version. Only the beginning of the file moves.

Every version was searched for the recognition sequences of the [fourteen enzymes](/reference/enzymes) in our reference table, in two ways. The first search treats the file as a line. The second closes the circle before it looks.

| Molecule | Beginnings tried | Sites | Line search wrong | Share | Circle search wrong |
| pUC19 | {ROT["puc19"]["starts"]:,} | {ROT["puc19"]["sites"]} | {ROT["puc19"]["line_wrong"]} | {ROT["puc19"]["share"]}% | {ROT["puc19"]["circle_wrong"]} |
| pBR322 | {ROT["pbr322"]["starts"]:,} | {ROT["pbr322"]["sites"]} | {ROT["pbr322"]["line_wrong"]} | {ROT["pbr322"]["share"]}% | {ROT["pbr322"]["circle_wrong"]} |
| phiX174 | {ROT["phix174"]["starts"]:,} | {ROT["phix174"]["sites"]} | {ROT["phix174"]["line_wrong"]} | {ROT["phix174"]["share"]}% | {ROT["phix174"]["circle_wrong"]} |

Together that makes {sum(v["starts"] for v in ROT.values()):,} files. In {sum(v["line_wrong"] for v in ROT.values())} of them the simple search missed a site. The search that closes the circle missed none.

## Less than two percent, and still bad news

A share of {w["share"]}% sounds harmless. It would be, if people started their files at random places. They do not.

A site of six letters is broken by five beginnings, those that fall between its letters. In pUC19 nine of our enzymes cut once, and all nine sites lie between bases 396 and 452. This is the cloning region, the place built for cutting. Nine times five is 45. The result is 44 because one beginning, at base 413, breaks two overlapping sites at once.

%%mcs%%

So the dangerous beginnings are not scattered around the circle. They are packed together: 44 of the 56 beginnings from base 397 to base 452 break a site, and this is where a person who works with inserts is likely to put the start of a new file. Somebody who opens the plasmid at a cloning site and saves the result as a line of text has a good chance of hitting one.

## The failure is silent

An error message would be fine. What happens instead is that a list appears, it looks complete, and an enzyme is missing from it. The person who reads the list then chooses that enzyme because it seems not to cut the backbone.

We know how this feels from the inside. The current build of our own application searches the line, and we published this under [known limits](/trust/known-limits) as soon as we noticed. The present build is not offered for download. The correction belongs to the first stage of the [roadmap](/company/roadmap).

## The repair is short

For a site of six letters, copy the first five letters of the file to its end and search again. Sites found in the copy belong to the beginning. In a program this takes a line or two.

The hard part is remembering it everywhere. Sites, primers, guide sequences, open reading frames and features all have the same seam. A rule repeated in five places will be forgotten in a sixth. That is why the [sequence model](/technology/sequence-model) of the next version makes the closed form a property of the molecule, so that no tool has to think of it.

## Test the program you use

You can check any software in two minutes.

1. Open pBR322 from record J01749.1 as a circular molecule.
2. Ask for the sites of EcoRI. The right answer is one site, at 4,359.
3. If the program shows no site, look for a setting called circular and try again.
4. If it still shows none, check the seam by hand before you order an enzyme.

## How we did it

The script tries every beginning, counts overlapping matches and compares the count with the count on the closed circle. All fourteen recognition sequences read the same on both strands, so one strand is enough. The records are listed under [sources](/company/sources).
""", {"mcs": fig(duplex("puc19", 391, 460), "The cloning region of pUC19, bases 391 to 460. The marked letters belong to the sites of nine enzymes.")},
    basis="[Three public records](/company/sources)", also=("/technology/sequence-model", "/trust/known-limits", "/reference/enzymes", "/platform/enzymes"))

article("a-name-for-a-circle", "A name for a circle", "A Name for a Circular DNA Molecule",
    "Two files can hold the same plasmid and share almost no line of text. We tested a method that gives both the same name, whichever base comes first.",
    "2026-12-21", "Research", "glass-sphere",
    "Two colleagues send you the same plasmid. One file starts at the origin, the other at the insert and on the opposite strand. No text comparison will tell you that they are equal. A good name would.",
    f"""## Why the usual comparison fails

Computers compare files letter by letter. For a novel this is fine. For a plasmid it asks the wrong question, because a circle of 2,686 base pairs can be written down in 5,372 ways: it can start at any base and it can be read on either strand. All of these texts describe one molecule.

A freezer with ten years of history contains such pairs. The names on the tubes differ and the files differ. Whether the molecules differ is something nobody has time to find out.

## The idea is old, and not ours

Take all possible ways to write the circle and put them in alphabetical order. The first one in the list is always the same, no matter which of them you started from. Use it as the official spelling.

Nobody has to write out the whole list. Kellogg Booth published a fast method in 1980, in a paper called [Lexicographically least circular substrings](https://doi.org/10.1016/0020-0190%2880%2990149-0). It finds the first spelling in a time that grows only in proportion to the length of the text.

Checksums for circular DNA based on this principle exist too. [SEGUID v2](https://doi.org/10.1371/journal.pone.0346164) defines them for linear and circular molecules with one or two strands, and there is free software for it. We would rather support a public definition than invent a private one. What follows is our own test of the principle, written from scratch in order to understand it.

## The test

We generated {FP["molecules"]:,} random circular molecules between 1,000 and 3,000 base pairs long. Each was then disguised: turned to a random beginning and, in about half of the cases, rewritten on the opposite strand. For the original and the disguised copy we calculated the first spelling and from it a short fingerprint with the standard function SHA-256.

| Question | Result |
| Disguised copies recognised as the original | {FP["recognised"]:,} of {FP["molecules"]:,} |
| Different molecules with different fingerprints | {FP["distinct"]:,} of {FP["molecules"]:,} |
| Copies with one changed letter told apart | {FP["single_change_detected"]} of {FP["single_changes"]} |
| Average time for one molecule | about {round(FP["ms_each"])} milliseconds |

The time was measured in Python on an ordinary desktop computer, with no effort to make it fast. The last row but one comes from a separate set of 300 molecules in which we changed a single base.

These results are what the mathematics promises. A test with no surprises is still useful. It shows that we wrote the thing correctly.

## Three real molecules

| Record | First letters of the official spelling | Beginning of the fingerprint |
| pUC19, L09137.2 | `{FP["records"]["puc19"]["first"]}` | `{FP["records"]["puc19"]["hash"][:12]}` |
| pBR322, J01749.1 | `{FP["records"]["pbr322"]["first"]}` | `{FP["records"]["pbr322"]["hash"][:12]}` |
| phiX174, NC_001422.1 | `{FP["records"]["phix174"]["first"]}` | `{FP["records"]["phix174"]["hash"][:12]}` |

Look at the first two rows. The spellings begin with the same letters, and the fingerprints have nothing in common. A fingerprint tells you whether two molecules are equal. It says nothing about how similar they are. We followed the similarity of these two by hand, and it led to [a story of its own](/newsroom/one-letter-two-plasmids).

## What a fingerprint cannot do

- **It does not forgive.** One changed letter gives a different name. For identity this is right. For the question whether two plasmids are relatives it is useless.
- **It knows letters only.** Methylation, supercoiling and what is really in the tube are outside its view.
- **It needs a clean alphabet.** An unknown base, written N, has to be treated by a rule on which everyone agrees. This is one more reason to use a public standard.
- **It ignores annotation.** Two files with the same sequence and different features get the same name. We think that this is correct, and that the program should say so.

## Where it could be used

A name like this fits in a notebook, on a label and in the methods section of a paper. It would let a program say: you already have this plasmid, it is in the project from March, and it starts at another base.

It fits the [sequence model](/technology/sequence-model) we are preparing, in which the beginning of a circle is a matter of display. It is not in the application today. If it arrives, the [release notes](/company/releases) will name the definition we use, so that you can calculate the same value without us.
""", basis="1,800 generated molecules and [three public records](/company/sources)", also=("/technology/sequence-model", "/company/sources", "/company/releases", "/trust/data-handling"))


def label_drawing():
    """The example from experiments.json: the same ten features with labels in place and moved apart. Heights are measured from the centre."""
    a, z = LAB["example"]; o = []; mid = 255; at = lambda cx, t, r: f"{cx + r * math.sin(t):.1f} {mid - r * math.cos(t):.1f}"
    for left, ys, title in ((0, a, "Labels where they belong"), (430, z, "Labels moved apart")):
        cx = left - 170; o.append(f'<text x="{left + 6}" y="30" font-size="17">{title}</text><path d="M{at(cx, .85, 300)}A300 300 0 0 1 {at(cx, 1.75, 300)}" fill="none" stroke="currentColor" stroke-width="2"/>')
        for i, (y0, y1) in enumerate(zip(a, ys)):
            t = math.acos(-y0 / 300)
            o.append(f'<path d="M{at(cx, t, 300)}L{at(cx, t, 314)}L{cx + 392} {mid + y1:.1f}" fill="none" stroke="var(--gold)" stroke-width="1.2"/><text x="{cx + 398}" y="{mid + y1 + 5:.1f}" font-size="15">Feature {i + 1}</text>')
    return f'<svg class="figure" viewBox="0 0 760 330" role="img" aria-label="Two drawings of the same crowded part of a plasmid map. On the left ten labels cover each other. On the right they are moved apart and stay in order.">{"".join(o)}</svg>'


article("ten-thousand-crowded-maps", "Ten thousand crowded maps, no overlapping label", "Label Placement on Crowded Plasmid Maps",
    "Labels on plasmid maps collide where most happens. We compared ways to move them apart on ten thousand generated maps and measured the damage.",
    "2026-12-18", "Engineering", "wave-lines",
    "The most interesting part of a plasmid is usually the most crowded one. Features sit side by side, and their names fall on top of each other. We looked for the smallest movement that makes all of them readable.",
    f"""## Two rules and one wish

A label on a circular map should stand next to the thing it names. If there are many things, it cannot. Something has to move, and three demands compete.

- Labels must not cover each other. This is a rule.
- Labels must keep the order of the features, or their lines would cross. This is a rule too.
- Labels should move as little as possible. This is a wish, and it can be measured.

## The obvious method and its flaw

The first idea of every programmer is to start at the top and push. If the second label touches the first, move it down. If the third touches the second, move it down as well. This is short, fast and correct as far as the rules go. The map on our own website is drawn this way.

Its flaw is that all the damage flows in one direction. The first label of a crowd stays where it is and the last pays for everybody.

## The better method

The other possibility is to let the labels share. When two labels collide, they form a group. The group settles where the sum of the squared movements of its members is the smallest, which is around the middle of the places they came from. If the group now touches a neighbour, the neighbour joins and the calculation is repeated.

In statistics this procedure is known as pooling adjacent violators and has been used for decades to fit rising curves. It needs one pass through the list. We did not invent it. We only noticed that a column of labels is the same problem.

%%labels%%

## The measurement

We generated {LAB["maps"]:,} half circles with {LAB["labels"]} labels each. In one half of them the features were spread evenly. In the other they were packed around one place, as they are in a real cloning region. The circle had a radius of 300 units and a label needed {LAB["gap"]} units of height.

| Measure | Spread evenly | Crowded |
| Maps with overlapping labels before | {LAB["even"]["before"]:,} of {LAB["even"]["maps"]:,} | {LAB["crowded"]["before"]:,} of {LAB["crowded"]["maps"]:,} |
| Maps with overlapping labels after, either method | {LAB["even"]["after"]} | {LAB["crowded"]["after"]} |
| Average movement of a label, pushing | {LAB["even"]["push_mean"]} units | {LAB["crowded"]["push_mean"]} units |
| Average movement of a label, sharing | {LAB["even"]["share_mean"]} units | {LAB["crowded"]["share_mean"]} units |
| Label that moved most, pushing | {LAB["even"]["push_worst"]} units | {LAB["crowded"]["push_worst"]} units |
| Label that moved most, sharing | {LAB["even"]["share_worst"]} units | {LAB["crowded"]["share_worst"]} units |

Both methods remove every overlap. This follows from how they work, and the count only confirms that we wrote them down correctly.

On an even map the difference is one unit, which nobody can see. On a crowded map a label moves {round(LAB["crowded"]["push_mean"])} units when it is pushed and {round(LAB["crowded"]["share_mean"])} when the labels share. The label that suffers most ends {round(LAB["crowded"]["push_worst"])} units from its place in one case and {round(LAB["crowded"]["share_worst"])} in the other. That is more than four lines of text against two and a half.

In {LAB["crowded"]["push_off_sheet"]} crowded maps, pushing also drove the last label off the edge of the sheet.

## We got this wrong the first time

Our first run reported a difference of about one unit for everything. We had already written a paragraph that explained why such a small number was still important.

Then we looked at the crowded maps separately, and they were not crowded. A mistake in the generator had chosen a new centre for every label instead of one centre for every map. We had measured the easy case twice.

We mention it because it is the most useful thing we learned. The number was plausible, the script ran without an error and the explanation read well. Only a second question to the same data showed that something was missing.

## What it does not solve

Forty features in a quarter of a circle do not fit, whatever the method. There is not enough paper. At that point a program has to choose: smaller letters, a second column, or hiding something and saying that it did. We prefer the last option, provided that the map states how many labels are hidden and shows them when you come closer.

The generated maps also had labels of one line and equal height. Real names are longer, and some people write whole sentences into them. We know, because we do.

## What happens next

The method is a candidate for the map in the next version. Dense maps are one of the five questions listed under [research](/research), and this answers the easy part of it. Whether people find a feature faster with it is a separate question. It needs people and not generated maps, and we have not tested it.
""", {"labels": fig(label_drawing(), "The same ten features twice, drawn from one of the generated examples. On the right no label is covered and the order is the same.")},
    basis="10,000 generated maps", also=("/platform/plasmid-map", "/research", "/company/design", "/company/engineering"))

HR = REF["lambda"]["sites"]["HindIII"]["fragments"]; HT = [23130, 9416, 6557, 4361, 2322, 2027, 564, 125]; EC = REF["lambda"]["sites"]["EcoRI"]["fragments"]
article("the-lambda-in-the-tube", "The lambda in the tube is not the lambda in the database", "Lambda DNA HindIII Digest: 7 or 8 Fragments",
    "The reference genome of phage lambda gives seven HindIII fragments. The DNA on the bench gives eight. Four letters explain why, and only one of them counts here.",
    "2026-12-17", "Research", "virions",
    "Calculate a HindIII digest of phage lambda from the reference genome and you get seven fragments. Buy lambda DNA, cut it with HindIII, and the ladder has eight. Both results are right.",
    f"""## A mismatch that looks like a mistake

Lambda DNA cut with HindIII is one of the most common size standards in the world. It is also a popular exercise: students calculate the fragments and compare them with the gel.

With the reference record NC_001416.1 our script finds six sites for HindIII and therefore seven fragments, because lambda is a linear molecule. The usual list of the size standard has eight. The third band is 6,557 base pairs long and not {HR[2]:,}, and there is a tiny piece of 125 at the end of the list that nobody ever sees.

| Fragment | Reference record | DNA sold for laboratories |
""" + "\n".join(f"| {i + 1} | {HR[i]:,} | {HT[i]:,} |" if i < 7 else f"| 8 | none | {HT[i]:,} |" for i in range(8)) + f"""

The two numbers that differ add up: 6,557 plus 125 is 6,682. There is one more cut in the same piece.

%%gel%%

## The tube contains a mutant, on purpose

The DNA that suppliers sell comes from a strain that is convenient to grow. New England Biolabs [describes its mutations](https://www.neb.com/en/faqs/what-are-the-mutations-in-your-lambda-dna). One of them, called ind1, changes a C to a T at position 37,589 and creates a HindIII site at 37,584. The wild type does not have it.

We checked this in the reference record. Bases 37,584 to 37,589 read `AAGCTC`. The word that HindIII recognises is `AAGCTT`. One letter is wrong, and it is the one that the mutation repairs. After we changed that letter in a copy of the sequence, the script reported seven sites and eight fragments, with the lengths known from the size standard.

## Two kinds of truth

The reference genome says what the phage is. The tube contains what somebody grew. A program that calculates from a file can only speak about the file.

This is harmless for a size standard, because the correct list is printed on the package. It is less harmless for a plasmid from a colleague whose file was last updated before somebody repaired a mutation in it, or introduced one.

- If a gel disagrees with the calculation, the calculation may be right about the wrong sequence.
- If one band is replaced by two whose lengths add up to it, look for a gained site.
- If two bands are replaced by one, look for a lost one.
- A fragment of 125 base pairs runs off most gels. The absence of a small band proves nothing.

## A detail for the careful reader

The first and the last fragment, 23,130 and 4,361, carry the two ends of the phage. These ends are single-stranded and match each other. In a tube they can hold together and appear as one larger band. Warming the sample briefly before loading separates them, which is why the instructions of suppliers ask for it.

Our [gel view](/platform/gel) does not know this. It places bands by length and nothing else, which is one of our [known limits](/trust/known-limits).

## An exercise for a class

We like this case for [teaching](/solutions/teaching) because the first answer is correct and still does not match.

1. Calculate the digest from the reference record.
2. Compare it with the list on a commercial HindIII ladder.
3. Find the fragment that changed, and work out where the new site must be.
4. Look at the six bases there and name the mutation.

The last step is the one worth waiting for. The answer is a single letter, and it can be found with a pencil.
""", {"gel": fig(gel([("Reference", HR), ("Laboratory", HT)]), "Calculated positions. Left lane: reference record. Right lane: the same sequence with the ind1 change. The band at 125 is close to the lower edge.")},
    basis="[One public record](/company/sources) and the data of a supplier", also=("/reference/enzymes", "/platform/gel", "/solutions/teaching", "/company/education"))

P = WEB["pages"]; HOME, CO, PR = P["Homepage"], P["Company"], P["Privacy policy"]
MB = lambda k: f"{k / 1024:.1f} MB" if k > 1000 else f"{k} KB"
by = sorted(HOME["desktop"]["by"].items(), key=lambda x: -x[1]); top_ = by[0][1]
bars = "".join(f'<div><span>{k}</span><i style="width:{100 * v / top_:.1f}%"></i><b>{v:,} KB</b></div>' for k, v in by)
article("what-this-website-weighs", "What this website weighs", "What the SPILHENST Website Weighs",
    "We weighed four of our own pages: every picture, font and script. Here are the numbers, the decisions behind them and the parts we are not happy with.",
    "2026-12-24", "Engineering", "surface-black",
    "Companies like to say that their website is fast. We put ours on a scale instead. The result includes one page we are proud of and one that could lose some weight.",
    f"""## The numbers

We opened four pages in a browser with an empty cache and added up everything it received. Then we scrolled to the end, because pictures further down are loaded only when they are needed. Measured again on 25 December 2026, after the homepage had received its films.

| Page | Before scrolling | Whole page | On a phone, whole | Requests |
""" + "\n".join(f"| {n} | {MB(v['desktop']['first'])} | {MB(v['desktop']['whole'])} | {MB(v['phone']['whole'])} | {v['desktop']['requests']} |" for n, v in P.items()) + f"""

The files are counted as they are stored, without the compression that a web server usually adds to text. The real transfer is smaller.

## What the homepage consists of

%%bars%%

It is moving pictures, and after them still ones. Two short films and six stills form the opening sequence. They make up most of the weight, and they are the reason why the homepage weighs {HOME['desktop']['whole'] / max(v['desktop']['whole'] for n, v in P.items() if n != 'Homepage'):.1f} times as much as the next heaviest page in the table.

## What we decided

**One stylesheet.** All pages share a single file of {HOME["desktop"]["by"]["Styles"]} KB. A page may only use what is defined there. This rule was made for the sake of a consistent look. The low weight came as a gift.

**One script.** {HOME["desktop"]["by"]["Script"]} KB, written by us and readable in the browser. It opens menus, runs the search and draws the plasmid on the homepage. If it does not run, every page can still be read and every link works.

**Fonts from our own server.** Two families in three files. The browser asks only for the files whose letters appear on the page.

**Modern pictures with a fallback.** Each photograph exists in three widths in the AVIF format and once as a JPEG for old browsers. The browser takes the one that fits the screen. The films exist in two sizes, and phones receive the smaller one.

**Nothing from anybody else.** All files on all four pages came from {"one server" if WEB["hosts"] == 1 else str(WEB["hosts"]) + " servers"}. No analytics, no embedded video, no font service, no advertising network. Afterwards we counted what the site had stored on the computer: {WEB["cookies"]} cookies and {WEB["stored"]} other entries. This is also why you were not asked to [accept any cookies](/legal/cookies).

## What we are not happy with

The homepage is still the heaviest page we have. We changed one thing about it: the opening sequence now fetches each shot only when it is one of the next two, so a visitor who scrolls on after a few seconds does not pay for the rest. The films remain large. Grain is what makes them look the way they do, and grain is the hardest thing to compress.

On the other end, the [privacy policy](/legal/privacy) weighs {MB(PR["desktop"]["whole"])}, of which {PR["desktop"]["by"]["Fonts"]} KB are fonts. The names of Czech laws need letters that live in a second file, and that file is twice as large as the first. For a page of text this is acceptable and not admirable.

## Why it matters for a company that makes scientific software

Because of who reads it. Our visitors sit in basements next to centrifuges, on institute networks shared with a sequencer, and in teaching rooms where thirty people open the same page in the same minute. A heavy page punishes them for our decoration.

It is also a sample of our work. If we cannot keep a page of text light, you should not believe that we will keep a program light. The same thinking applies to the application, as described under [engineering](/company/engineering).

## Check our scale

Open the developer tools of your browser, choose the network view, switch off the cache and load a page. The sum is at the bottom. If yours differs much from ours, look first at the width of your window and at the density of your screen, because they decide which pictures are chosen.
""", {"bars": fig(bars, "Homepage on a desktop screen, scrolled to the end. Kilobytes by type of file.", "bars")},
    basis="Our own measurement", also=("/company/engineering", "/legal/cookies", "/trust/accessibility", "/trust/privacy"))

article("development-starts-in-january", "Development of the next version starts on 1 January 2027", "Next Version: Development Starts January 2027",
    "SPILHENST begins work on the next version of its application on 1 January 2027. What comes first, what has to wait and why there is no release date.",
    "2026-12-23", "Company", "tunnel",
    "On 1 January 2027 we begin to build the next version of SPILHENST. The first stage will produce almost nothing that you could show in a picture. We think that this is the right way to start.",
    """## What exists today

There is a working build. It draws plasmid maps, edits sequences, finds restriction sites, designs primers, suggests CRISPR guides, plans cloning and calculates gels. The [platform pages](/platform) describe it view by view.

It is not offered for download. It has [limits that we have published](/trust/known-limits), and some of them concern the foundation. There is no undo. A feature cannot cross the first base of a circle. A site that lies across this point is not found. We do not want to hand such a program to strangers and apologise later.

## What comes first

The first stage is called Foundation, and it is about being right.

- **The sequence model.** Circular and linear molecules, both strands, and features that may lie anywhere, including across the origin.
- **Undo and redo.** For every action, in every view.
- **The file format.** One format, documented field by field, so that your work can be read without us.
- **The test collection.** Public reference molecules with known answers, checked after every change.

The stage is finished when every edit can be undone, and when a file that is saved and opened again is identical. If there is a known case around the origin that gives a wrong position, it is not finished.

## Why not the visible things

Because the invisible ones are inherited. A mistake in the model would be repeated by every view above it and stored in every project made in the meantime. A button in the wrong place can be moved in an afternoon.

We also know ourselves. Visible work is pleasant and gets praise. Unless the order is written down in public, the foundation will always wait until next month.

## What follows

After the foundation come four more stages: exchange with other programs, construction from plan to expected result, review by a second person, and release. The [roadmap](/company/roadmap) says what belongs to each and, more importantly, how you can tell that it is not finished yet.

There are no dates beyond the first of January. We could print some. They would be guesses dressed as promises, and you would remember them longer than we would.

## What will not change

The application will continue to run on your own computer. Sequences stay where you put them, as explained under [data handling](/trust/data-handling). Accounts and shared workspaces are not part of this plan.

It will not interpret people. SPILHENST is a tool for constructs, and what a person's genes say about them is outside its purpose.

## How you can influence it

Send us one construct that was painful to handle, and tell us what you did instead. A concrete case is worth more to us than a list of wishes. If your group wants to test early versions, tell us that as well. We will ask for testers from the exchange stage onward, when files from other programs become the most valuable thing we can get.

The address is on the [contact page](/contact). Until January there is time to read everything.
""", also=("/company/roadmap", "/platform", "/trust/known-limits", "/contact"))

# Links from the pages that an article is about
N = {"one": ("One letter separates two famous plasmids", "/newsroom/one-letter-two-plasmids", "pBR322 and pUC19 compared, base by base"),
     "line": ("The sites a straight line cannot see", "/newsroom/sites-a-line-cannot-see", "What happens to a site that crosses the first base"),
     "name": ("A name for a circle", "/newsroom/a-name-for-a-circle", "One fingerprint for a molecule, whichever base comes first"),
     "maps": ("Ten thousand crowded maps, no overlapping label", "/newsroom/ten-thousand-crowded-maps", "How labels can share the space around a circle"),
     "lambda": ("The lambda in the tube is not the lambda in the database", "/newsroom/the-lambda-in-the-tube", "Seven fragments on the screen, eight on the bench"),
     "weight": ("What this website weighs", "/newsroom/what-this-website-weighs", "Every picture, font and script on the scale"),
     "start": ("Development of the next version starts on 1 January 2027", "/newsroom/development-starts-in-january", "What comes first and what has to wait")}
for path, keys in {"/research": ("one", "line", "name"), "/technology/sequence-model": ("name", "line"), "/reference/enzymes": ("line", "lambda"), "/platform/gel": ("lambda",), "/platform/plasmid-map": ("maps",), "/solutions/teaching": ("lambda", "line"),
                   "/company/engineering": ("maps", "weight"), "/company/roadmap": ("start",), "/company/sources": ("one", "lambda"), "/trust/known-limits": ("line",)}.items():
    more(path, index([N[k] for k in keys], "From the newsroom"))
more("/press", index([("Newsroom", "/newsroom", "Articles about research, engineering and the company")], "Latest news"))
