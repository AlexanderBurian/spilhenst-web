from kit import *
M = SITE["email"]
mailto = lambda s, t=M: f'<a class="link" href="mailto:{M}?subject={s.replace(" ", "%20")}">{t}</a>'

co("/contact", "Contact", "Contact", "How to reach SPILHENST: questions about the product, support, partnerships, press, security and privacy, each with the right subject line.", "corridor",
   opening("Write to us. A person will read it."),
   f'<section class="on-paper band-s"><div class="grid"><h2 class="t-1 c-5">One address for everything</h2><div class="c-6 at-7"><p class="t-1"><a href="mailto:{M}">{M}</a></p><p class="t-lead t-soft pad-t">Use one of the subject lines below and your message will reach the right desk without a detour. We aim to answer within five working days.</p></div></div></section>',
   scene("corridor"),
   triple(("Product questions", "Subject: Product", "What the software does, whether it suits your work and when it will be available. Many answers are already under [questions](/company/questions)."),
          ("Support", "Subject: Support", "Something does not work or a result looks wrong. The [support page](/contact/support) explains what to include so that the first reply can be the useful one."),
          ("Partnerships and suppliers", "Subject: Partnership, or Supplier", "Joint work, early testing or services you would like to offer. See [partnerships](/company/partnerships) and [suppliers](/company/suppliers)."),
          ("Education", "Subject: Education", "Teaching, theses and course material. See [education](/company/education)."),
          ("Press", "Subject: Press", "Interviews, facts and images. The [press page](/press) has material that is ready to use. Please state your deadline in the first line."),
          ("Careers", "Subject: Careers", "Vacancies are listed under [open roles](/careers/open-roles). Read [how we hire](/careers/how-we-hire) before you send documents."),
          ("Security", "Subject: Security", "Do not describe a vulnerability in detail in the first message. The procedure is under [vulnerability disclosure](/trust/vulnerability-disclosure)."),
          ("Privacy", "Subject: Privacy", "Requests about your personal data. Your rights and our deadlines are listed under [your data rights](/legal/your-rights)."),
          ("Corrections and complaints", "Subject: Correction, or Complaint", "An error on this website, a scientific mistake or a commitment that we did not keep. See [complaints](/legal/complaints)."), h="Choose a subject line"),
   block("Legal details", facts({"Operator": "{{operator name}}", "Registered address": "{{street, city, postcode}}", "Company ID (IČO)": "{{number}}", "Email": f"[{M}](mailto:{M})"}), "stone", "The complete information required by law is in the [legal notice](/legal/notice)."),
   text("Before you attach a file", """Please do not send confidential sequences, patient information or anything you are not allowed to share. If a file is needed to understand a problem, we will ask for the smallest example that shows it.

   Email is not a secure channel by default. If your message needs protection, write first without the details and we will agree on a safer way.""", "black"),
   pair(("Support", "/contact/support", "own-sequencer", "sage"), ("Questions", "/company/questions", "glass-rods", "stone")), kind="contact")

co("/contact/support", "Support", "Support", "How to report a fault in SPILHENST so that it can be reproduced and fixed, what happens next and how priorities are set.", "own-sequencer",
   opening("A good report is half of the repair."), bleed("own-sequencer"),
   lead("We can fix what we can see. The five details below take two minutes to collect and often save a week of correspondence."),
   numbered("What to include",
            ("Version", "Which version were you using?", "Copy the full version text from the application and add the name of your operating system.", "wafer-disc", None),
            ("Steps", "What did you do, in order?", "Number the steps, starting with opening the program. If you cannot repeat the fault, say so. It is still worth reporting.", "own-rotor", None),
            ("Expectation", "What did you expect to see?", "One sentence. Sometimes the software is right and the design is misleading, and this sentence is how we find out.", "lightbox", None),
            ("Result", "What happened?", "The exact message, the wrong value or a picture of the screen. Remove anything confidential from the picture first.", "objective", None),
            ("Consequence", "What is it stopping you from doing?", "This decides the order in which we work. A wrong result that somebody is relying on goes first.", "own-campus", None), tone="stone"),
   block("How we set priorities", table(["Level", "Meaning", "What we aim to do"],
         [["Critical", "A result is wrong and looks right, or data is lost", "Start work on the next working day and warn other users if needed"], ["High", "A main function cannot be used and there is no workaround", "Fix in the next correction release"], ["Normal", "Something is inconvenient or unclear", "Plan it into a regular release"], ["Suggestion", "Something could be better", "Read it, record it and consider it at the next planning"]], "These levels apply from the first public release."), "paper"),
   scene("racks"),
   opens("Common questions",
         ("Is support available now?", "There is no public release yet, so there is no support service. Reports from people who are testing a build with us are welcome and are handled in the same way."),
         ("Do you connect to my computer remotely?", "No. If we need to see something, we will ask for a picture or for the smallest file that shows the fault."),
         ("Will you keep my file?", "It is deleted once the report is closed, unless you allow us to turn it into a test. In that case we ask for written permission and remove the names."),
         ("Can I get help with the biology?", "We can explain what the software does and why. We cannot advise on your experiment. Your institution knows its materials, its safety rules and its goals, and we do not.")),
   pair(("Contact", "/contact", "corridor", "sage"), ("Known limits", "/trust/known-limits", "surface-black", "stone")))

co("/press", "Press", "Press", "Press information about SPILHENST: approved company text, facts, brand files, images and how to arrange an interview.", "lightbox",
   opening("For people who have to get it right by six o'clock."), bleed("lightbox"),
   lead("Everything on these pages may be quoted without asking. If you need something that is not here, put your deadline in the first line of the message."),
   index([("Company text", "/press/company-text", "Approved descriptions in three lengths, ready to paste"), ("Brand", "/press/brand", "Logo files, the name and a few rules"), ("Media policy", "/press/media-policy", "What we comment on, how we correct and what off the record means here"), ("At a glance", "/company/at-a-glance", "The essential facts on one page"), ("Photo credits", "/legal/photo-credits", "Authors and licences of the photographs on this website")], "Material", "paper"),
   triple(("Name", "SPILHENST, in capitals", "It is a name and not an abbreviation, so there is nothing to spell out. In running text it takes no article."),
          ("What we make", "Software for circular DNA and RNA", "Please avoid describing it as genetic testing, diagnostics or artificial intelligence. It is none of the three."),
          ("Status", "In development", "There is no public release and there are no customers. The next development phase starts on 1 January 2027. If you have read something else, we would like to know where."),
          ("Images", "Illustrations, not evidence", "The photographs on this website and one of the films come from independent authors. The other films and the drawings are our own computer renderings. None of them shows our premises, our staff or our results. Please do not caption them as if they did.")),
   scene("own-lobby"),
   opens("Interviews and requests",
         ("How do I arrange an interview?", "Send the subject, the outlet, the format, the length and the deadline to the address on the [contact page](/contact) with the subject line Press."),
         ("Can you explain a scientific topic?", "We can explain how software handles genetic sequences. For questions about medicine, safety or ethics we will gladly suggest that you speak to someone who is qualified, and we will not pretend to be."),
         ("Can I see the software?", "Demonstrations of the current build can be arranged. We will tell you which parts are finished and which are not."),
         ("Do you pay for coverage?", "No. Neither do we send gifts or ask to approve an article. We may offer to check technical passages for accuracy, and you are free to decline.")),
   pair(("Company text", "/press/company-text", "wave-lines", "sage"), ("Brand", "/press/brand", "surface-black", "stone")))

co("/press/company-text", "Company text", "Company Text", "Approved descriptions of SPILHENST in one sentence, one paragraph and one page, free to reprint without changes.", "wave-lines",
   opening("Descriptions that are ready to print."),
   doc("""## One sentence

   SPILHENST develops desktop software for reading, editing and planning circular DNA and RNA constructs.

   ## One paragraph

   SPILHENST is an independent software company from the Czech Republic. It develops a desktop application in which the map of a genetic construct, its sequence and the plan for building it are views of a single model. The application runs locally, needs no account or internet connection and has an interface in five languages. The next phase of development begins in January 2027.

   ## One page

   SPILHENST is an independent software company from the Czech Republic that develops tools for working with circular DNA and RNA.

   Circular molecules such as plasmids are among the most common objects in molecular biology, yet much of the software used to handle them was designed around linear sequences. SPILHENST starts from the circle. Its application keeps one model of a molecule and draws every view from it, so that the map, the paired strands and the construction plan cannot fall out of step with one another.

   The application is a native desktop program written in C++ with the Qt framework. It works without an internet connection, does not require an account and stores projects in readable files that remain under the control of the person who made them. The interface is available in English, Czech, German, Japanese and Chinese.

   The company publishes its principles, the known limits of its software and its policy on responsible use. The software is intended for planning and teaching. It is not a medical device and is not used for diagnosis.

   The next phase of development begins on 1 January 2027. The order of work is public.

   ## Terms of use

   You may reprint these texts in full or shorten them, provided that the meaning does not change. No approval is needed. Please do not use them to suggest that SPILHENST endorses a product, an event or an opinion.

   ## Facts you can check

   - The order of work is on the [roadmap](/company/roadmap).
   - What the software cannot do is under [known limits](/trust/known-limits).
   - The operator is named in the [legal notice](/legal/notice)."""),
   scene("helix", "wafer-grid"),
   pair(("At a glance", "/company/at-a-glance", "wafer", "sage"), ("Media policy", "/press/media-policy", "own-facade", "stone")))

co("/press/brand", "Brand", "Brand", "The SPILHENST logo, name and colours, with files to download and the few rules that apply to their use.", "surface-black",
   opening("One name, one mark, very few rules.", "black"),
   '<section class="on-black"><div class="grid"><div class="c-12 mark-field"><img src="/assets/img/logo.svg" alt="SPILHENST wordmark, white on black" width="1552" height="100"></div><div class="c-12 mark-field light"><img src="/assets/img/logo.svg" alt="SPILHENST wordmark, black on a light surface" width="1552" height="100"></div></div></section>',
   triple(("The wordmark", "Nine letters, one of them a helix", "The letter I is drawn as a double helix. The wordmark is always used whole. Download it as [SVG](/assets/img/logo.svg) or [PNG](/assets/img/logo.png) in white with a transparent background."),
          ("The helix", "For very small spaces", "When there is no room for the wordmark, such as in an icon, the helix may stand alone. [Download the icon](/assets/img/icon-256.png)."),
          ("Space", "Give it the height of one letter", "Leave a clear margin around the wordmark equal to its own height. Below a width of 120 pixels use the helix."),
          ("Colour", "White on dark or black on light", "The wordmark has no coloured version. It may sit on a photograph when the area behind it is calm enough to read."),
          ("In text", "SPILHENST", "Write the name in capitals and do not try to imitate the logo with a symbol in place of the letter I."), tone="black"),
   block("Colours", '<div class="swatches">' + "".join(f'<div><span style="background:{c}"></span><b>{n}</b><p>{c}<br>{u}</p></div>' for n, c, u in [("Black", "#040505", "Main surface"), ("Panel", "#0D0F10", "Raised surface"), ("Stone", "#8D9392", "Secondary surface"), ("Paper", "#F2F0EB", "Reading surface"), ("Sage", "#4F5443", "Links to next pages"), ("Sand", "#BDAD96", "Invitations to act"), ("Gold", "#DCAE4E", "State and data only")]) + "</div>", "black", "The palette is neutral so that colour in the application can carry meaning."),
   opens("What you may do",
         ("Without asking", "Use the wordmark to refer to SPILHENST in an article, a talk, a course or a list of tools. Show screenshots of the software in teaching and research, with the version stated."),
         ("Only with written permission", "Use the name or the mark in the title of a product, company, domain or event, on goods for sale, or in any way that suggests partnership or endorsement."),
         ("Never", "Redraw, stretch, recolour or animate the mark, or combine it with another logo into a new one."), intro="The legal side is under [trademarks](/legal/trademarks).", tone="black"),
   pair(("Trademarks", "/legal/trademarks", "own-lobby", "sage"), ("Design", "/company/design", "wave-lines", "stone")))

co("/press/media-policy", "Media policy", "Media Policy", "How SPILHENST deals with journalists: what we comment on, how we correct mistakes and what our terms mean.", "own-facade",
   opening("How we deal with the press, in writing."),
   doc("""## Who speaks for us

   Statements on behalf of SPILHENST come from the address on the [contact page](/contact). Anything said elsewhere, including on social networks, is a personal opinion. We do not currently operate official social media accounts. An account that claims to be ours is not.

   ## What we comment on

   We answer questions about our software, our plans, our policies and the general problem of representing genetic sequences on a computer.

   We do not comment on individual users, on security incidents that are still being investigated, on rumours about ownership, or on other companies' products beyond facts that can be checked.

   ## Our terms

   - **On the record** is the default. You may quote it and attribute it.
   - **Background** means that you may use the information but not attribute it to us by name. It has to be agreed before the conversation and not after it.
   - **Off the record** is something we avoid. If we cannot stand behind a sentence, we prefer not to say it.

   ## Accuracy

   If we give you a fact and later discover that it was wrong, we will tell you as soon as we know. If you publish something about us that is wrong, we will write to you privately first, name the sentence and give the evidence. We do not ask for changes of tone or opinion.

   ## Embargoes

   We use embargoes rarely and only for scientific publications where the journal requires them. An embargo has to be accepted before the material is sent.

   ## Scientific claims

   Articles about our work should be able to point to a source. If a claim of ours has not been reviewed by independent experts, we say so and ask you to do the same.

   ## Images and recordings

   Screenshots and brand files may be used under the rules on the [brand page](/press/brand). Photographs on this website and the film of a microscope belong to their authors. The other films and the drawings are ours. Recording a conversation requires the consent of everyone taking part.

   ## Contact

   Use the subject line Press and put the deadline first. If the deadline is today, say so, and we will tell you honestly whether we can meet it."""),
   scene("window-silhouette"),
   pair(("Press", "/press", "lightbox", "sage"), ("Contact", "/contact", "corridor", "stone")))
