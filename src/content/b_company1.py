from kit import *

co("/company", "Company", "Our Mission", "SPILHENST builds software for reading, editing and constructing circular DNA and RNA. Why we do it, how we work and what we hold ourselves to.", "own-facade",
   opening("Making the molecule as workable as the document that describes it."), bleed("own-facade"),
   lead("A construct exists in several places at once: as a drawing, as a string of letters, as a list of steps and as liquid in a tube. SPILHENST is the company building the place where the first three are the same thing."),
   scene("helix"),
   big("Every base accounted for"),
   triple(("Our technology", "One sequence model beneath every view",
           """The map, the paired strands and the planned construct are drawn from a single model of the molecule. Edit a base and each view recalculates from the same source. There is no second copy to forget and no export step at which two versions quietly part ways.

           The application is native. It is written in C++ with Qt, it opens ordinary files from your own disk, and it does its work without a network connection. [How we engineer it](/company/engineering)"""),
          ("Our business", "Tools first, claims second",
           """We make software and we intend to earn our living by selling software. We do not sell data about the people who use it, we do not sell advertising, and we do not sell opinions about anybody's biology.

           That narrows what we can do, and it keeps the incentives simple. The product has to be good enough to choose. [What you can expect from us](/company/commitments)"""),
          ("Our method", "A result you can check by hand",
           """Every number on the screen should have an explanation that fits on a page. Where the software uses a simplified model we say which one, what it leaves out and where to look for a better answer. The list of things it cannot do is public. [Known limits](/trust/known-limits)"""),
          ("Our place", "Built in the Czech Republic, written for laboratories anywhere",
           """The interface already speaks five languages. The documents that govern our work, from privacy to responsible use, are written in the open so that a laboratory's own reviewers can read them before they ever speak to us. [Languages](/company/languages)""")),
   text("Why circular molecules", """Most of the tools a laboratory uses to handle genetic sequences grew up around long, straight strings. A great deal of everyday work happens on circles. A plasmid has no first base and no last one. The position called number one is a convention, a feature can run across it, and cutting the molecule once leaves one fragment, where a straight molecule would leave two.

   Software that treats the circle as a line with its ends hidden gets these cases right only when someone remembered to handle them. Our current build is not free of this fault, and we [say so](/trust/known-limits). The next version starts from the circle. A linear molecule is then the simpler case, with two ends added.

   The same reasoning carries over to RNA, where circular forms are studied for their stability and where the order of elements around the ring matters as much as their content. A tool that understands closure from the start has a head start on both.""", "black"),
   numbered("What we are building toward",
            ("One source", "A construct should have a single definition.", "Drawings, sequence files and protocols drift apart because they are maintained separately. We want each to be a view of the same object, so that agreement between them is a property of the system and never a task on somebody's list.", "rings", None),
            ("Readable plans", "A plan should be legible before it is carried out.", "Bench work is slow and materials cost money. The cheapest place to discover a mistake is on the screen, while the plan is still only a plan. Showing the expected outcome early is the most useful thing planning software does.", "lightbox", None),
            ("Open files", "Your work should outlive our software.", "Projects are stored as files you own, in formats that can be read without us. If you stop using SPILHENST you keep everything you made with it, in a form another program can open.", "racks-panel", None),
            ("Honest models", "A simplification should announce itself.", "All prediction is approximation. The difference between a useful one and a dangerous one is whether the reader knows. We write the assumption next to the number.", "glass-sphere", None)),
   opens("The questions we are asked first",
         ("Can I use SPILHENST today?", "Not yet as a public release. The next phase of development begins on 1 January 2027 and the order of work is published on the [roadmap](/company/roadmap). Until a release exists we describe the software as what it is: a working build that is not offered for download."),
         ("Who is it for?", "People who design, check or teach genetic constructs: research groups, core facilities, and the students who will run both one day. It is not a consumer product, it is not a medical device, and it does not interpret anyone's personal genome."),
         ("Who runs the company?", "SPILHENST is independent. How decisions are made, and who is legally responsible for them, is set out under [governance](/company/governance) and in the [legal notice](/legal/notice)."),
         ("Do you work with institutions?", "We want to. Universities, core facilities and suppliers can read how we approach joint work under [partnerships](/company/partnerships) and [education](/company/education).")),
   pair(("Principles", "/company/principles", "own-campus", "sage"), ("Roadmap", "/company/roadmap", "own-quantum", "stone")), kind="about")

co("/company/principles", "Principles", "Our Principles", "The ten principles SPILHENST uses to decide what to build, what to refuse and how to behave when the two are hard to tell apart.", "own-campus",
   opening("Ten principles, and what each of them costs us.", "black"), bleed("own-campus"),
   lead("A principle that never costs anything is a slogan. Each one below comes with the thing we give up in order to keep it, because that is the part that shows whether we mean it.", "black"),
   triple(("The molecule is the reference", "When a view and the sequence disagree, the view is wrong",
           "All drawings, tables and reports are derived. We never store a picture of a construct as if it were the construct. **What it costs:** some views are slower to build, because we refuse to cache a result that could go stale without anyone noticing."),
          ("Say what the model leaves out", "Every simplification is named where it is used",
           "Laboratory software is full of numbers that look more certain than they are. We put the assumption beside the value. **What it costs:** our screens admit doubt in places where a competitor's might not, and doubt is harder to sell."),
          ("Work without us", "The software has to be useful on a disconnected computer",
           "Instruments sit in basements, networks fail and some projects are not allowed near the internet. Nothing essential may depend on a server of ours. **What it costs:** we cannot fix a mistake quietly from our side. We have to ship an update and say why."),
          ("The file belongs to the person who made it", "Leaving must be as easy as arriving",
           "Every export has a matching import, and every project can be opened as text. **What it costs:** we give up the oldest way of keeping customers, which is making it painful to go."),
          ("Refuse the flattering feature", "We do not build things that only look clever",
           "A feature earns its place by removing a step or preventing an error. If it exists to look impressive in a demonstration, it goes. **What it costs:** shorter lists on comparison tables."),
          ("Slow is a defect", "Response time is part of correctness",
           "A tool that hesitates teaches people to check less often. We treat a sluggish view as a fault and fix it with the same priority as a wrong label. **What it costs:** engineering time that produces nothing new to announce."),
          ("Design for the tired reader", "The end of a long day is the normal case",
           "Labels are words, contrast is high and nothing important is carried by colour alone. **What it costs:** interfaces that photograph less dramatically than they could."),
          ("Ask what else it could be used for", "Capability comes with responsibility",
           "Before a feature is accepted we ask how it might be misused, and the answer can stop it. The policy is public under [responsible use](/trust/responsible-use). **What it costs:** some requests will be declined, including some that would pay."),
          ("Publish the correction", "Mistakes are announced with the same care as releases",
           "If a result we shipped was wrong, we say which versions, which results and what to recheck. **What it costs:** embarrassment, which is cheaper than somebody else's lost month."),
          ("Be smaller than the promise requires", "Do less, finish it",
           "We would sooner ship five instruments that agree with each other than fifty that do not. **What it costs:** patience, ours and yours."), tone="black"),
   scene("helix-dust", tone="black"), big("Accuracy before speed", "black"),
   text("How principles meet decisions", """Every proposal for new work is written down in one page before anyone starts: the problem, who has it, the simplest thing that would solve it, and which of the ten principles it strains. A proposal that strains none of them is usually too vague to build.

   When two principles collide, the earlier one on the list wins unless there is a written reason. The most common collision is between speed and accuracy. Accuracy is higher on the list.

   ## When we get it wrong

   Principles are applied by people, and people miss things. If you see us acting against something on this page, write to [the address on our contact page](/contact) and name the principle. That is the most useful form a complaint can take.""", "panel"),
   pair(("Commitments", "/company/commitments", "own-node", "stone"), ("Scientific standards", "/company/scientific-standards", "objective", "sage")))

co("/company/commitments", "Commitments", "What You Can Expect From Us", "The commitments SPILHENST makes to the people who use its software: ownership of files, notice of changes, corrections, support and an exit.", "own-node",
   opening("What you can expect from us, in terms you can hold us to."), bleed("own-node"),
   lead("Companies are easy to believe at the start and hard to question later. This page is meant for later. It lists what we commit to, how you can tell whether we kept it, and what to do if we did not."),
   triple(("Your files are yours", "We claim no rights in what you make",
           "Sequences, maps, notes and reports created with SPILHENST belong to you or to the institution you work for. The licence says so, and nothing in the [terms](/legal/terms) takes it back. We do not see your projects unless you send one to us."),
          ("Notice before change", "No silent alterations to results",
           "If an update changes how something is calculated, the release notes say so at the top, name the affected views and explain when the old and new values differ. The way versions are numbered is described in the [release policy](/company/releases)."),
          ("Corrections in public", "A wrong result gets its own notice",
           "When we find that a shipped version produced an incorrect value, we publish a correction. It states the versions, the conditions, the size of the effect and what to recheck. It stays online."),
          ("A person at the other end", "Support is answered by someone who can act",
           "Questions sent to us are read by someone who works on the product. We aim for a first answer within five working days. If the honest answer is that we do not know yet, that is the answer you will get."),
          ("A way out", "Leaving takes minutes",
           "Every kind of data the software can hold can also be exported from it. If we ever end the product, we will say so at least twelve months ahead and leave a final version that keeps opening your files."),
          ("No surprise in the price", "What you were quoted is what you pay",
           "SPILHENST is not on sale yet. When it is, the price will be on the website, including what happens at renewal. You will not have to request a call to find out.")),
   scene("own-lobby"),
   numbers("Three figures to hold us to",
           (5, "working days", "For a first answer", "We aim for a first answer within five working days, written by somebody who works on the product. This one already applies."),
           (12, "months", "Of notice before an end", "If we ever end the product, we will say so at least a year ahead and leave a final version that keeps opening your files."),
           (0, "", "Rights we claim in your work", "Sequences, maps, notes and reports belong to you or to your institution. Nothing in the [terms](/legal/terms) takes that back.")),
   opens("How to hold us to it",
         ("Start with the page itself", "Every policy on this website carries the date of its last change. If a commitment is ever weakened, the change will be described in the text of the page and will apply from that date forward, never backwards."),
         ("Write to us and quote the line", "Use the [contact page](/contact) and copy the sentence you believe we have broken. It goes to the person responsible for that commitment, not into a queue of general questions."),
         ("Escalate", "If the answer does not settle it, ask for a review. The steps, and the outside bodies you can turn to, are listed under [complaints](/legal/complaints).")),
   pair(("Release policy", "/company/releases", "wafer-disc", "stone"), ("Contact", "/contact", "corridor", "sage")))

co("/company/roadmap", "Roadmap", "Roadmap", "What SPILHENST is working on, in what order and why. Development of the next version begins on 1 January 2027.", "own-quantum",
   opening("The order of work, and the reasons for the order.", "black"), bleed("own-quantum"),
   lead("Development of the next version starts on 1 January 2027. Below is the sequence we intend to follow. It has stages in place of dates wherever a date would be a guess.", "black"),
   today("What exists today", "own-campus",
         ("The current build", "Ten connected workspaces", "May 2026. Not offered for download"),
         ("Its interface", "Five languages", "English, Czech, German, Japanese and Chinese"),
         ("Test records", "Four public sequences", "Their published properties are the answers we must reproduce")),
   ahead("Stages ahead",
         ("Starts 1 January 2027", "Foundation", """**Make the core provably right.** The sequence model comes first: circular and linear molecules, both strands, features that cross the origin, and edits that keep every annotation in its proper place.

         - A test collection built on public reference sequences
         - Undo and redo through the whole application
         - One file format, documented field by field""", "own-node"),
         ("After foundation", "Exchange", """**Read what laboratories already have.** A new tool is only useful if existing work can move into it. This stage is about formats.

         - Import of annotated sequence files
         - Export that survives a round trip without loss
         - Clear reports on anything a file contained that we could not keep""", "racks"),
         ("After exchange", "Construction", """**Follow a construct from plan to expected result.** The planning views join into one path, so that the output of a step becomes the input of the next.

         - A history that shows where each part came from
         - Expected outcomes shown beside the plan
         - Printable summaries for a bench notebook""", "robot-arm"),
         ("After construction", "Review", """**Let a second person check the work.** Most mistakes are found by someone who did not make them. This stage is about handing work over.

         - Comparison of two versions of a construct
         - Comments that live with the file
         - A read-only mode for reviewers""", "lightbox"),
         ("Last", "Release", """**Ship it, and keep it supported.** A public version with an installer, complete documentation and a stated support period.

         - Signed downloads
         - Documentation for every view
         - A published schedule for fixes""", "corridor")),
   triple(("What comes before everything", "Correctness and files",
           "It is tempting to start with what is visible. We start with the parts that are expensive to change later. A mistake in the sequence model or the file format would be inherited by every view above it and by every project saved in the meantime."),
          ("What we are leaving for later", "Things that depend on a server",
           "Shared workspaces and accounts would require us to hold other people's data. We will not take that on until the desktop application stands on its own and the security work described under [trust](/trust) has been done for real."),
          ("What we will not do", "Interpretation of individuals",
           "SPILHENST will not tell people what their genes say about them. That is a different product with different duties, and it is outside our purpose."), tone="black"),
   opens("Reading this roadmap",
         ("Why are there no dates?", "Because we do not have them yet. The start date is fixed. The rest depends on what the first stage teaches us. When a stage has a date we can defend, it will appear here."),
         ("Can the order change?", "Yes, and the page will say that it did. We expect to learn things in stage one that alter stage three. We do not expect stage one to stop being first."),
         ("How do I influence it?", "Tell us about a real construct that was painful to handle, and what you did instead. One concrete case moves the plan more than ten feature requests. The address is on the [contact page](/contact)."),
         ("Is there a test programme?", "There will be, from the exchange stage onward, because that is when outside files become the most valuable thing anyone can give us. Write to us if your group would like to take part."), tone="black"),
   pair(("Engineering", "/company/engineering", "wafer-grid", "sage"), ("Release policy", "/company/releases", "wafer-disc", "stone")))

co("/company/engineering", "Engineering", "How We Engineer", "How SPILHENST is built: a native C++ and Qt application, one sequence model, files on your own disk, and the rules that keep it fast and dependable.", "wafer-grid",
   opening("Built like an instrument, because it sits next to them.", "black"), bleed("wafer-grid"),
   lead("A laboratory expects a balance to give the same answer on Friday as it did on Monday. We think software on the next bench should be held to that standard, and we make engineering choices that let us meet it.", "black"),
   triple(("Native by choice", "C++ and Qt, compiled for the machine it runs on",
           "SPILHENST is a desktop application written in C++17 on the Qt 6 framework. It starts quickly, draws thousands of elements without a pause and does not need a browser, an account or a connection. The trade is that we compile and test for each system we support. We think that is our job and not yours."),
          ("One model", "Every view reads from the same object",
           "The molecule is held once: its bases, its topology, its strands and its annotations. Views ask it questions and never keep private copies of the answer. When an edit happens, the model announces it and each view recalculates."),
          ("Coordinates are a type", "Positions are never bare numbers",
           "Counting from zero or from one, on a circle or on a line, on the top strand or the bottom: more sequence bugs come from this than from anything else. The next version converts at the border and uses one convention inside. The conversion is written once and tested to exhaustion."),
          ("Plain files", "Projects are text that a person can read",
           "A saved workspace is a structured text file. It can be opened in an editor, stored in version control and compared line by line. If the application disappeared tomorrow, the content would still be legible."),
          ("Few dependencies", "Each library has to justify itself",
           "The current application rests on the C++ standard library and three modules of Qt. Every addition brings its own faults, licence and maintenance, so we add slowly. The list is public under [software supply chain](/trust/supply-chain)."), tone="black"),
   scene("own-node", tone="black"),
   numbered("How a change travels",
            ("Describe", "It begins as a page of prose.", "Before code there is a short document: the problem, the people who have it, the smallest useful solution and the ways it could go wrong. Anything that cannot be explained at this length is not ready to be built.", "surface-black", None),
            ("Prove", "The test is written against a known answer.", "Where a public reference or a hand calculation exists, it becomes the test. The change is finished when the known answer comes out, and when the awkward cases around the origin come out as well.", "microscope-dark", None),
            ("Review", "It has to make sense to a cold reader.", "A change is read again from the beginning, away from the moment it was written, by someone looking for the line that needs reading twice. That line is where the next mistake will be made.", "lightbox", None),
            ("Measure", "Speed is compared with yesterday.", "Common operations have a time budget. A change that exceeds it goes back, even if it is correct. Slowness arrives one reasonable exception at a time.", "wafer", None),
            ("Release", "It ships with an explanation.", "Release notes are written for the person whose result might change. They describe effects first and implementation last.", "racks", None), tone="stone"),
   text("Where we are today", """The current build is a complete application with ten connected workspaces and an interface in five languages. It has been used to prove the design and to find the places where the design was wrong.

   ## What we are carrying forward

   The idea of a single model beneath every view, the native interface and the plain project files. These have held up.

   ## What we are rebuilding

   Undo, the structure of the code and automated testing. The first build grew quickly, and it shows. The next version starts from a clean separation between the scientific core and the interface, so that the core can be tested without a window ever opening.

   ## What that means for you

   Nothing on this website should be read as a claim that the finished product already exists. Where we describe the current build we use the present tense. Where we describe plans we send you to the [roadmap](/company/roadmap).""", "panel"),
   pair(("Quality", "/company/quality", "objective", "sage"), ("Careers in engineering", "/careers/engineering", "own-campus", "stone")))

co("/company/quality", "Quality", "Quality and Verification", "How SPILHENST checks its own results: public reference sequences, hand calculations, boundary cases, regression tests and published corrections.", "objective",
   opening("We check the arithmetic, then we check the checker."), bleed("objective"),
   lead("Software is trusted long before it deserves to be. A clean interface makes a wrong number look right. This page sets out the standard that the next version is being built to. The current build predates it, which is one of the reasons it is not offered for download."),
   triple(("Known answers", "Public sequences with published properties",
           "We test against reference records that anyone can download from public databases. Their lengths, compositions and landmarks are documented by others, so a disagreement points at us. The records we rely on are listed under [sources](/company/sources)."),
          ("Conservation checks", "Things that must add up",
           "Some truths need no reference. The pieces of a divided molecule have to sum to the whole. A strand reversed and complemented twice has to return to itself. A file written and read back has to be identical. These checks run on every sequence we touch."),
          ("The awkward places", "Tests begin where the bugs live",
           "Around position one on a circle. At the last base of a line. In a feature that covers the entire molecule. In an empty file. We write these cases first, because ordinary cases tend to look after themselves."),
          ("Two independent paths", "Important results are computed twice",
           "For calculations that people act upon, a second, deliberately simple implementation runs in the test suite. It is slow and easy to read. If the fast version and the simple version disagree, the simple one is believed until proven otherwise."),
          ("Regression", "A bug may only happen once",
           "Every confirmed fault becomes a permanent test before it is fixed. The collection only grows.")),
   scene("pipette-bottle"),
   big("Correct first. Then fast. Then beautiful."),
   opens("What happens when a fault is found",
         ("It is reproduced", "We need the smallest case that shows the problem. If you report a fault, the most helpful thing you can include is the version number and the steps. Please remove anything confidential from the file before sending it."),
         ("It is graded by consequence", "A wrong result that looks right is the most serious kind, ahead of a crash. A crash is annoying and honest. A plausible wrong number can cost somebody weeks."),
         ("It is fixed with its test", "The test comes first and has to fail. Then the correction is made and the test has to pass. Both go into the same change."),
         ("It is disclosed", "If a released version was affected we publish a correction that describes the conditions, the size of the error and what to recheck. See [release policy](/company/releases)."), intro="The same five steps apply whether a fault is found by us or by you."),
   text("What we do not claim", """SPILHENST is planning software. It has not been validated for clinical, diagnostic or regulated manufacturing use, and it holds no certification of that kind. A laboratory that works under a quality system needs to carry out its own validation for its own purpose.

   We intend to make that easier by publishing the test collection with each release, so that a validation can begin from evidence and not from a blank page. Until then, please treat every result as a well-prepared proposal that a qualified person still has to approve.""", "stone"),
   pair(("Known limits", "/trust/known-limits", "surface-black", "sage"), ("Scientific standards", "/company/scientific-standards", "glass-sphere", "stone")))
