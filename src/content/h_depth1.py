from kit import *

more("/company",
   text("One construct, followed through a day", """At nine in the morning a doctoral student opens a file that a colleague left behind two years ago. It contains 5,400 letters and a name that meant something to the person who chose it. There is a drawing as well, in a slide. The drawing shows six features. The file has four.

   This is the ordinary condition of the work. Nobody was careless. The slide was made for a talk, the file was made for an order, and each was correct on the day it was created. Then somebody replaced a part, updated the one they needed and moved on.

   Our software is meant for that morning. The student opens the file and sees a map drawn from the letters themselves. Two features are missing because nobody ever wrote them down, and the map shows it. They add them once, with positions, and the drawing, the paired strands and the list of features are correct from then on, because all three are the same thing.

   By noon they have changed one region and compared the expected pattern with the one from last year. By the afternoon the plan is ready to show to a supervisor, who can open the same file and ask a better question than *where did this come from*.

   None of it is spectacular. It is two hours returned to a person who had better things to do with them.""", "paper"),
   scene("colonies-dense", "own-rotor"),
   tab("Where the current tools leave people", ["Moment", "What usually happens", "What we want to happen"],
       [["Receiving a construct", "A file, a slide and an email that disagree", "One file that contains the drawing, the letters and the notes"], ["Making a change", "The sequence is edited and the drawing is forgotten", "The drawing is a view, so it cannot be forgotten"], ["Planning a step", "Sizes are worked out on paper or in a second program", "The expected result appears beside the plan"], ["Handing over", "The recipient asks what the abbreviations mean", "Names, notes and origin travel with the file"], ["Coming back after a year", "Nobody remembers which version was used", "The file says what it is and when it changed"]], "Anyone who has worked with constructs will recognise most of these. They set the order of our [roadmap](/company/roadmap).", "stone"))

more("/company/principles",
   tab("Decisions these principles have already made", ["Question", "Decision", "Principle that settled it"],
       [["Should the application contact a server to check for updates?", "No. It contains no network functions at all", "Work without us"], ["Should we publish what the software cannot do?", "Yes, on its own page, linked from the footer", "Say what the model leaves out"], ["Should the software comment on a person's genes?", "No. It is outside our purpose, permanently", "Ask what else it could be used for"], ["Should this website measure its visitors?", "No. There is no analytics of any kind", "The file belongs to the person who made it"], ["Should we show customer logos before we have customers?", "No. The space stays empty until it is true", "Refuse the flattering feature"], ["Should a public version wait until editing can be undone?", "Yes. Editing without undo punishes curiosity", "Be smaller than the promise requires"]], "Principles are easier to judge by what they have prevented or delayed than by how they sound.", "stone"),
   text("How to argue with a principle", """A principle can be wrong, or right in general and wrong in one case. Both deserve a serious answer.

   If you think that one of the ten should change, tell us three things. Which decision did it lead to that you consider bad? What would have happened under the wording you propose? Who would have been worse off? The third question is the important one. A rule that harms nobody when it is removed was not doing anything.

   When a principle changes, the old wording remains visible on this page with the date and the reason. We expect this to happen. Ten sentences written before the first public release will not all survive contact with the people who use the product.

   ## What is not a principle

   Preferences about tools, styles of work and matters of taste are not on the list, even when we hold them strongly. Those belong in working documents and can be changed on any Tuesday. If everything is a principle, nothing is.""", "black"))

more("/company/commitments",
   tab("How to check whether we kept our word", ["Commitment", "Evidence you can look at", "Applies from"],
       [["Your files are yours", "The licence text and the absence of any clause that grants us rights", "First public release"], ["Notice before a change in results", "The first section of the release notes", "First public release"], ["Corrections in public", "A permanent page for each correction", "First public release"], ["A first answer within five working days", "The dates on your own correspondence", "Now"], ["Every export has an import", "Save, open and compare. The two files must match", "First public release"], ["Twelve months of notice before an end", "The date of the announcement", "First public release"], ["Prices shown in public", "The website", "Start of sales"]], "A commitment without evidence is a mood. For each one we name the thing you can look at, and the day from which it counts."),
   text("What we deliberately do not promise", """We do not promise that the software will be free of faults. We promise what happens when one is found.

   We do not promise a date for the first release. We promise to say when we have one, and to say when it moves.

   We do not promise to build what you ask for. We promise to read it, to tell you whether it fits and to avoid the word *soon*.

   We do not promise that a plan which looks right on the screen will work in a tube. Biology has the final word, and any company that tells you otherwise is selling something else.

   ## Why the list is short

   Every commitment has to be kept on a bad day by somebody who is tired. Seven that survive a bad day are worth more than twenty that look good in a presentation. When we find that we can reliably keep an eighth, it will be added here with its date.""", "black"))

more("/company/roadmap",
   tab("When is a stage finished?", ["Stage", "It is finished when", "It is not finished if"],
       [["Foundation", "Every edit can be undone, and a file that is saved and reopened is identical", "Any known case around the origin gives a wrong position"], ["Exchange", "Annotated files from the common programs open with a report of everything that could not be kept", "Something disappears without a message"], ["Construction", "A plan of several steps can be followed from the first part to the final product", "A person has to copy a sequence from one view to another by hand"], ["Review", "Two versions can be compared and the differences are listed in words", "The reviewer needs the author in the room to understand them"], ["Release", "A stranger can install it, complete a real task and find help without writing to us", "The documentation describes a different version"]], "Each stage has a test that can be failed. Without one, stages tend to end when people are tired of them.", "black"),
   triple(("What could slow us down", "Known risks, stated early", "Reading files written by other programs is always harder than it looks, because every program has its own habits. Accessibility of a circular map has few examples to follow. Both are planned with room for surprises."),
          ("What could speed us up", "Real files from real groups", "A collection of awkward files, given with permission, would save us months. If your group has some that can be made public, please read [partnerships](/company/partnerships)."),
          ("What will not change the order", "A louder request", "An offer of money for a feature from the fourth stage does not move it ahead of the first. The order follows from what depends on what."), tone="stone"),
   text("How this page is kept honest", """The page is reviewed at the end of every quarter, beginning in March 2027. A review can have three results: nothing changed, something moved, or something was dropped. In the second and third case the reason is added below the stage in one paragraph and the date at the top changes.

   Stages that are finished stay on the page. It should be possible to read, years later, what we thought we would do and compare it with what we did.""", "black"))

more("/company/engineering",
   text("An example: the feature that crosses the beginning", """Take a circular molecule of 4,361 bases. A feature starts at position 4,300, runs forward through the last base, continues at position 1 and ends at position 120. How long is it?

   A program that thinks in lines subtracts 4,300 from 120, gets a negative number and does something unfortunate. A program that thinks in circles counts the 62 bases from 4,300 to 4,361 and adds the 120 that follow. The feature is 182 bases long.

   Now delete ten bases between positions 50 and 59. The molecule has 4,351 bases and the feature has 172. Its end moves to position 110 and its start to 4,290, because everything after the cut slides back by ten. Had we deleted positions 200 to 209, outside the feature, it would keep all 182 bases. The start would still move to 4,290, while the end would stay at 120.

   Nobody should have to think about this while planning an experiment. That is why the next version solves it once, in the model, with a test for every case, and never again in any view.

   ## The rule we took from it

   Any operation that touches positions has to state what it does to a feature that ends before the change, starts after it, contains it, lies inside it, overlaps it on either side or crosses the origin. Seven cases. If one of them is missing from the tests, the operation is not finished.""", "black"),
   numbers("Time budgets for the next version",
           (16, "ms", "Redrawing the map while it is moved", "One frame on an ordinary display."),
           (50, "ms", "Response to a key or a click", "Below this, the program feels like an extension of the hand."),
           (100, "ms", "Searching 50,000 bases for all enzymes", "Fast enough to run after each edit."),
           (300, "ms", "Opening a project of 10,000 bases", "Short enough not to look away."),
           (2, "s", "Starting the program", "Measured on a five-year-old laptop and not on ours."),
           intro="These are targets and not measurements. They are checked automatically once the foundation stage begins, and a change that breaks one is returned.", tone="stone"),
   opens("Choices people ask about",
         ("Why not a web application?", "A browser would make distribution easier for us. It would also need a server, an account and a connection, and it would put unpublished sequences on a computer that you do not control. The convenience would be ours and the risk would be yours."),
         ("Why C++ in 2027?", "Because the drawing has to be fast, the libraries are mature and programs written in it still run after twenty years. We use modern C++, avoid manual memory management and let tools check every build for common mistakes."),
         ("Why Qt?", "It gives us text in five scripts, sharp drawing and native windows from a single source. Its licence and its long history make it a dependency that we can plan around."),
         ("Why text files and not a database?", "Because a text file can be read by a person, compared by a tool and opened after we are gone. Projects of this size do not need anything else."),
         ("What about other operating systems?", "The framework supports them. What takes time is testing, packaging and signing on each one. We will announce a system when we are ready to support it and not when it first starts."), tone="black"))

more("/company/quality",
   tab("The kinds of tests, with an example of each", ["Kind", "Question it answers", "Example"],
       [["Known answer", "Do we agree with the literature?", "The circular plasmid pBR322 has 4,361 base pairs. If we count anything else, we stop"], ["Conservation", "Did anything appear or vanish?", "The fragments of a digested molecule have to add up to its full length, for every enzyme and every record"], ["Round trip", "Does a file survive us?", "Save, open and save again. The second file has to equal the first, byte for byte"], ["Symmetry", "Does a double reversal change anything?", "The reverse complement of a reverse complement is the original"], ["Rotation", "Does the choice of position one matter?", "Moving the origin of a circle must not change the number of sites or the sizes of the fragments"], ["Boundary", "What happens at the edges?", "Empty molecule, one base, a feature that covers everything, a site that spans the origin"], ["Regression", "Did an old fault return?", "Every fault we have ever confirmed, repeated on every build"]], "Most of these need no expert to judge the result. That is their strength. They can run thousands of times while everyone is asleep."),
   numbers("Four answers we have to reproduce",
           *[(f'{REF[k]["length"]:,}', u, n, f'{t} [Where the record comes from](/company/sources).') for k, u, n, t in [
               ("puc19", "bp", "The length of pUC19", "Circular, and short enough to check by hand."),
               ("pbr322", "bp", "The length of pBR322", "Circular, and documented since 1977."),
               ("phix174", "bases", "The length of phiX174", "Circular, with genes that overlap."),
               ("lambda", "bp", "The length of lambda", "Linear, which keeps the other three honest.")]],
           intro="Four public records, counted by us and by everybody else who has used them. If our count differs, nothing else on the screen can be trusted."),
   text("Why rotation is our favourite test", """The first base of a circular molecule is chosen by a person. Nature has no opinion about it. So if the same plasmid is written down starting from a different base, everything that is physically true about it has to stay the same: its length, its composition, the number of places where an enzyme cuts and the sizes of the pieces.

   The test is simple to state. Take a real record, start it from every possible position in turn, and check that the answers do not move. For a molecule of 2,686 bases that means 2,686 versions of the same question.

   A program that treats a circle as a line fails this test quickly, usually where a site happens to be divided between the end of the text and its beginning. The fault is invisible in most files and very visible in the one that matters to you.

   ## What it teaches

   The best tests express something that is true about the world and not something that happens to be true about the program. When such a test fails there is nothing to discuss. The program is wrong.""", "black"))

more("/company/design",
   tab("One message, rewritten", ["Version", "Text", "What is wrong or right about it"],
       [["First", "Error 0x12: invalid input", "It tells the reader that they failed and nothing else"], ["Second", "The sequence contains invalid characters", "True, but which ones and where?"], ["Third", "Line 14 contains the letter J, which does not stand for any base", "The problem and the place are clear. The reader still has to work out what to do"], ["Final", "Line 14 contains the letter J, which does not stand for any base. Open the file at line 14, or import the rest and mark this position as unknown", "Problem, place and two ways forward"]], "Error messages are the part of an interface that people read most carefully, because they have no choice.", "stone"),
   triple(("Type", "Two families, five sizes", "One typeface for reading and one with letters of equal width for sequences, where column 60 has to sit exactly under column 60. Five sizes are enough for any screen we have designed. A sixth has always turned out to be indecision."),
          ("Space", "One unit, repeated", "Distances are multiples of a single unit. It is invisible when it is right. When it is missing, a screen looks busy and nobody can say why."),
          ("Contrast", "Measured, not judged by eye", "Body text has to reach a contrast of at least 4.5 to 1 against its background. Our own eyes are not a reliable instrument, because we already know what the text says."),
          ("Position", "Things stay where they were", "A control never moves between two uses. The hand learns positions faster than the eye learns shapes, and it resents being corrected."),
          ("Silence", "No news is no message", "The interface does not congratulate you for saving a file. It speaks when something needs your attention, so that you still listen when it does."), tone="black"),
   text("What the next version will do differently", """Rebuilding an application is a rare chance to settle questions that a first version leaves open. These are settled.

   **One way to select.** A region is selected in the same manner on the map, in the sequence and in a table. Whatever a person learns in one workspace is true in the next.

   **Warnings have a form of their own.** Colour on a map belongs to the features. On a map with twelve of them, a coloured warning would be nothing more than the thirteenth. Warnings therefore have a shape and a fixed place.

   **Small screens first.** The first review of any new view takes place on the smallest display that we support. A layout that works there has room to breathe everywhere else. The opposite is not true.

   **Nothing important on hover alone.** Information that appears only under a pointer does not exist for a person who uses a keyboard, a touch screen or a projector in a lecture.

   **Text can be copied.** Every value on the screen can be selected and copied, including the ones inside a drawing.""", "panel"))

more("/company/scientific-standards",
   tab("The same fact, written four ways", ["Wording", "Problem"],
       [["pUC19 is about half GC", "No number, no source. True and useless"], ["pUC19 has a GC content of 50.63216679%", "Eight decimal places that nobody needs and that suggest a precision without meaning"], ["pUC19 has a GC content of 50.6%", "Correct. But of which record? There are several versions of this molecule in circulation"], ["The pUC19 record L09137.2 (2,686 bp) has a GC content of 50.6%, calculated from the sequence", "This is the form we use: what, which version, how much, and how we know"]], "The rules are easier to see on an example than in a list."),
   text("Three words we handle with care", """**Accurate.** We use it only when we can say compared with what. A calculation can agree exactly with its formula and poorly with a tube, and both statements are worth making separately.

   **Validated.** In regulated laboratories the word has a precise meaning: documented evidence that a system fits a defined use. We have not validated the software in this sense, so we do not use the word about it.

   **Novel.** Almost nothing is. If we believe that something of ours is new, we describe what existed before and let the reader decide.

   ## Who may correct us

   Anyone. We have no interest in your title. A second-year student who points at the right line of the right table is right. We record who reported the error and offer to name them in the correction.

   ## The time limit we set ourselves

   A reported scientific error on this website receives a first answer within five working days. If we agree that the value is wrong and cannot replace it at once, we mark it as disputed until we can. A page that is silent about a known error is worse than a page with a hole in it.""", "black"))

more("/company/sources",
   ahead("Records in use",
         ("L09137.2", "pUC19", "**2,686 base pairs, circular.** A small cloning vector described by Celeste Yanisch-Perron, Jeffrey Vieira and Joachim Messing in 1985. A short region packed with recognition sites made it a standard in teaching and research. We use it because every length and landmark can be checked in a textbook.", None),
         ("J01749.1", "pBR322", "**4,361 base pairs, circular.** One of the first widely used artificial plasmids, constructed in the laboratory of Herbert Boyer and described by Francisco Bolivar and Raymond Rodriguez with colleagues in 1977. Generations of size markers were prepared from it.", None),
         ("NC_001422.1", "phiX174", "**5,386 bases, circular.** The first DNA genome to be sequenced, by Frederick Sanger and colleagues in 1977. In the virus particle it is a single strand. Its genes overlap, which makes it an excellent test for any program that assumes they do not.", None),
         ("NC_001416.1", "Lambda", "**48,502 base pairs, linear.** The genome of a bacterial virus, published by Sanger's group in 1982. It is large enough to test speed and linear enough to keep us honest about the difference between a line and a circle.", None)),
   text("Why four, and why these", """A test collection grows easily and shrinks with difficulty. We began with the question of what each record would reveal that the others could not.

   One is small and crowded with sites. One is of medium size and exceptionally well documented. One has overlapping genes. One is ten times longer than the rest and is not a circle. Together they cover the mistakes that we have made so far.

   ## What we will add

   The foundation stage of the [roadmap](/company/roadmap) needs records that are difficult on purpose: very short ones, some with unusual letters, and some with annotations that contradict each other. Where nothing suitable is public, we will write artificial examples and mark them as artificial.

   ## How to repeat our numbers

   1. Download the record by its accession number, including the version after the dot.
   2. Remove everything except the letters of the sequence.
   3. Count the letters. That is the length.
   4. Count G and C, divide by the length and multiply by one hundred. That is the GC content.

   If your result differs from ours in the first decimal place, one of us has the wrong record.""", "stone"))

more("/company/languages",
   tab("Six terms in five languages", ["English", "Čeština", "Deutsch", "日本語", "中文"],
       [["plasmid", "plazmid", "Plasmid", "プラスミド", "质粒"], ["sequence", "sekvence", "Sequenz", "配列", "序列"], ["strand", "vlákno", "Strang", "鎖", "链"], ["primer", "primer", "Primer", "プライマー", "引物"], ["annotation", "anotace", "Annotation", "アノテーション", "注释"], ["restriction enzyme", "restrikční enzym", "Restriktionsenzym", "制限酵素", "限制酶"]], "Some terms travel unchanged, some are translated, and Japanese and Chinese often make opposite choices for the same word."),
   text("Where translation goes wrong", """The difficult cases are the short words. *Feature* is an everyday word in English and a technical one in sequence files. In Czech, a literal translation would describe a character trait. We use the Czech word for annotation and accept that the match is not perfect.

   *Cut* is a verb in one place and a noun in another. In German the two have different forms, and a program that stores the word only once will be wrong on one of the two screens. *Site* can be a place on a molecule or a page on the internet.

   Plurals are a trap for programmers. English has two forms. Czech has three that depend on the number: *1 řez*, *2 řezy*, *5 řezů*. Japanese and Chinese usually have one. A sentence glued together from a number and a word will be wrong in at least one language. We therefore translate whole sentences and not fragments.

   ## Numbers and dates

   A decimal point in English is a decimal comma in Czech and German. In exported files we always use the point, because files are read by programs. On the screen we follow the language. The difference is mentioned next to the export button, since it has cost people entire afternoons.""", "black"))

more("/company/releases",
   text("What a release note will look like", """This is an invented example. It shows the form and not a real version.

   **Version 2.1.1**

   **May change your results.** The estimated melting temperature of primers shorter than 14 bases was rounded down twice and could be up to one degree too low. Affected: versions 2.0.0 to 2.1.0, the Primers view and its export. What to do: recalculate primers in this range if a difference of one degree matters to you.

   **Fixed.** A label could cover the position of a neighbouring site on maps with more than thirty sites. The position itself was correct.

   **No other changes.**

   ## Why it is written like this

   The first paragraph answers the only question most readers have: do I need to do anything? It says which versions, which view, how large the effect was and in which direction. The word *improved* does not appear, because an improvement that changes a result is a correction and should admit it.""", "paper"),
   tab("The life of a version", ["Phase", "What you receive", "What we do not do"],
       [["Current", "New functions, corrections and security fixes", "Change existing results without a new major number"], ["Supported", "Corrections of wrong results, and security fixes", "Add functions"], ["Security only", "Security fixes", "Correct cosmetic faults"], ["Ended", "The program continues to run and open your files", "Switch it off, ask you to log in or hide the download from existing customers"]], "The dates of each phase will be printed next to the download.", "stone"))

more("/company/education",
   triple(("Exercise one: the moving origin", "Twenty minutes, from the age of sixteen", "Give the class one short circular sequence that begins at two different positions. Are the two molecules the same? Students decide before they are allowed to use the software. The discussion that follows is worth more than the answer."),
          ("Exercise two: adding up", "Thirty minutes, first year of university", "Students predict the fragment sizes of a public plasmid from a table of positions, by hand. The sum has to equal the full length. Those who get a different total find out for themselves which piece runs across the origin."),
          ("Exercise three: the missing label", "One hour, second year of university", "A map contains one feature that is drawn on the wrong strand. Students have the sequence and the map. They have to find the error, prove it and write the note that they would send to the author."),
          ("Exercise four: explain it to finance", "One hour, any level", "Describe in 150 words what a construct is for, without a technical term. Harder than the other three."), h="Four exercises you can use tomorrow", intro="They work with any sequence software, or with paper and patience. Use them freely.", tone="black"),
   text("What we would like to learn from teachers", """Which concept takes the longest to explain? Which one do students believe they have understood when they have not? What do they copy from each other?

   We are planning a small collection of exercises that is free to use. Each will contain the public record it works with, the expected answer, the mistakes that are likely and the time it really took in a real class. Authors will be named.

   If you have taught a lesson of this kind, successful or not, write to the [contact address](/contact) with the subject line Education.""", "panel"))

more("/company/partnerships",
   tab("What the one-page agreement contains", ["Point", "What it says", "Why it is there"],
       [["Question", "One sentence that the trial should answer", "Without it, every result looks like a success"], ["People", "One name on each side", "Two people who talk to each other are better than two committees"], ["Duration", "A start and an end, usually six to twelve weeks", "Open-ended trials fade away"], ["Ownership", "Your designs are yours, our software is ours", "It is easier to say this before there is something to argue about"], ["Confidentiality", "What may be mentioned, to whom and when", "Includes the fact that we are talking at all"], ["Cost", "Who pays for what", "Zero is an acceptable number, as long as it is written down"], ["End", "What happens with access, files and feedback", "A clean ending makes a second beginning possible"]], "It fits on a page because each point has a single sentence.", "paper"),
   text("Who we are looking for first", """Three kinds of groups would help us the most in the first year of development.

   A group that inherits many constructs from others. It will show us what files look like after ten years in different hands.

   A group that builds in series, where the same pattern repeats with small differences. It will show us where the software makes people do by hand what it should do for them.

   A group that teaches. It will show us what beginners misunderstand, which is usually what experts have stopped noticing.

   ## What we offer in return

   Direct contact with the people who write the software, early versions, an honest account of what we changed because of you, and terms for the finished product that take your help into account. What exactly that means is part of the one-page agreement.""", "black"))

more("/company/suppliers",
   tab("What we ask, depending on what you touch", ["Level", "Typical supplier", "What we ask for"],
       [["No access", "Printing, furniture, photography", "The supplier code and a correct invoice"], ["Access to confidential plans", "Consultants, translators, agencies", "A confidentiality agreement and secure transfer of files"], ["Personal data", "Email, hosting, accounting", "A data processing agreement, the place of processing, a list of subcontractors and notice of incidents"], ["Code or releases", "Contract developers, signing services", "All of the above, a second factor on every account, named individuals and access that ends with the contract"]], "The level is decided by what could go wrong and not by the size of the order."),
   text("How to write an offer that we can say yes to", """Tell us what you understood the task to be, in your own words. If we disagree with your description, it is good to learn that before the price.

   List what is not included. An offer without exclusions makes us nervous, because it means that they will be discovered later.

   Name the person who will do the work. We are happy to meet the person who sells it, but we would like to talk to the other one as well.

   Give a price and what would change it. A range with an explanation is more useful than a precise number with an asterisk.

   ## What you will not hear from us

   *We will pay you with exposure. It should only take five minutes. Can you match this other offer?*""", "black"))

more("/company/governance",
   tab("What the decision record contains", ["Field", "Example of an entry"],
       [["Question", "Should the first public version include an online update check?"], ["Date and person", "Entered on the day of the decision, with the name of the person responsible"], ["Options", "No check. A check on request. An automatic check that can be switched off"], ["Strongest objection", "Without a check, users may keep working with a version that contains a known fault"], ["Decision and reason", "No check. The promise that the program contains no network functions is worth more, and we can announce faults in other ways"], ["Review date", "Six months after the first public release"]], "The entry shows the form of a record, using a question that every desktop application has to answer.", "black"),
   steps("How governance grows with the company",
         ("The first employee", "There will be a second person who can receive a report of misconduct and who does not depend on the subject of the report."),
         ("The first paying customer", "There will be a yearly summary of complaints, corrections and security incidents on this website."),
         ("The first outside investment", "If there ever is one, this page will name the investor, the size of the share as a range and any rights over the product."),
         ("Before any sale", "Users will be told what happens to their licences, their correspondence and the commitments on this website."),
         intro="Rules that suit a large corporation would paralyse a small one, and the opposite is just as dangerous. So we have written down what changes and when.", tone="stone",
         after="""## What we consider a warning sign

         Decisions that are explained only orally. Exceptions with no end date. Phrases such as *just this once*. When we notice one of them, we write the decision down, and quite often that is enough to change it."""))

more("/company/environment",
   tab("Where a software company causes emissions", ["Source", "How much we can influence", "What we do"],
       [["Manufacture of computers", "A great deal", "Keep them longer, repair them, buy refurbished where it is suitable"], ["Electricity for work", "Partly", "Choose the supplier where we can, switch off what is not needed"], ["Hosting", "A great deal", "Static pages, no database, a provider that publishes its energy sources"], ["Automated tests", "A great deal", "Run what the change can affect, and the complete set once a day"], ["Travel", "Almost completely", "Travel when being there changes the result"], ["Computers of our users", "Through the software", "Do nothing in the background and stay usable on older machines"]], "In order of what we expect to matter. We will replace the expectation with measurements after the first year.", "stone"))

more("/company/open-source",
   tab("What we accept, by type of licence", ["Type", "Examples", "Our rule"],
       [["Permissive", "MIT, BSD, Apache 2.0", "Accepted. The notice goes into the list"], ["Weak copyleft", "LGPL, MPL 2.0", "Accepted if we can meet the conditions, including replacement of the library"], ["Strong copyleft", "GPL, AGPL", "Not used in the application. Fine for separate tools that we do not distribute"], ["Fonts", "SIL Open Font License", "Accepted, with the notice"], ["No licence", "Code found on a website or a forum", "Never. Without a licence there is no permission"], ["Non-commercial", "Various", "Not used, even while we earn nothing"]], "The rule is applied before the code enters the project, because removing it later costs ten times as much.", "stone"),
   text("How we report a fault to another project", """We look for an existing report first. If there is one, we add what is missing from it and not a comment that we have the same problem.

   We reduce the case until nothing can be removed. A maintainer who receives twelve lines will look at them today. One who receives a description of our application will look at it never, and will be right.

   We say what we expected, what happened and which version we used. We do not mention how important our project is.

   If we can repair it, we offer the repair in the style of the project and accept the judgement of the people who maintain it. If they decline, we keep our own patch in public and say why.""", "black"))

more("/company/at-a-glance",
   tab("Dates", ["When", "What"], [["May 2026", "The current application build, with ten workspaces and five interface languages"], ["December 2026", "This website and the policies published on it"], ["1 January 2027", "Start of the next phase of development"], ["To be announced", "First public release. A date will be given when it can be kept"]], "Only dates that have happened or have been fixed.", "stone"),
   numbers("Numbers",
           (10, "", "Workspaces in the current build", "Map, sequence, transcription, enzymes, primers, cloning, CRISPR, gel, analysis and signals."),
           (5, "", "Interface languages", "English, Czech, German, Japanese and Chinese."),
           (14, "", "Restriction enzymes included", "[Counted in four public records](/reference)."),
           (0, "", "Network connections made by the application", "There are no network functions in its code."),
           (0, "", "Cookies set by this website", "The [cookie statement](/legal/cookies) explains why it can be so short."),
           (0, "", "Public releases and customers", "Nothing has been sold yet. The order of work is on the [roadmap](/company/roadmap)."),
           intro="Each can be checked, by you or by anybody you trust.", tone="black"))

more("/company/questions",
   opens("About using it in practice",
         ("Can several people work on one construct?", "One at a time, by exchanging the file. Comparison of versions and comments are planned for the review stage of the [roadmap](/company/roadmap)."),
         ("How large a molecule can it handle?", "It is designed for plasmids and constructs up to tens of thousands of bases. It is not a genome browser and will not become one."),
         ("Can I print a map?", "Not in the current build. Printable maps and summaries for a bench notebook belong to the construction stage."),
         ("Can I use it for RNA?", "Yes. A molecule can be set as DNA or RNA, circular or linear. Some views, such as restriction enzymes, only make sense for DNA."),
         ("Can I mention it in a paper?", "Please do, with the version and the date. How to cite is described in the [release policy](/company/releases)."),
         ("What happens to my files if SPILHENST disappears?", "They are text, they are on your disk and their format will be documented. You would lose a tool and not your work."), tone="paper"),
   opens("About this website",
         ("Are the photographs of your laboratory?", "No. They are illustrations by independent photographers, who are named under [photo credits](/legal/photo-credits)."),
         ("Who wrote the texts?", "They were drafted with the help of a language model. A person decides what is published and answers for it. See [artificial intelligence](/trust/artificial-intelligence)."),
         ("Why is there so much about what you cannot do?", "Because you would find out anyway, at a worse moment."),
         ("May I link to a page?", "Yes, to any page, without asking."), tone="stone"))
