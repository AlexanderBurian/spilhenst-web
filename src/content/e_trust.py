from kit import *

co("/trust", "Trust", "Trust", "How SPILHENST handles security, privacy, accessibility, artificial intelligence, responsible use and the limits of its own software.", "racks",
   opening("Reasons to trust us, and the places to check them.", "black"), bleed("racks"),
   lead("Trust is what you extend when you cannot verify something yourself. We would like you to need as little of it as possible, so this section is mostly made of things that you can check.", "black"),
   triple(("No network code", "The strongest privacy control is an absent feature", "The desktop application contains no functions for communicating over a network. It cannot send your sequences anywhere, because nobody has written the part that would do it. [Data handling](/trust/data-handling)"),
          ("No tracking", "This website does not follow you", "There are no analytics, no advertising and no cookies. You can confirm it in the developer tools of your browser. [Privacy](/trust/privacy)"),
          ("Published limits", "What the software gets wrong or cannot do", "We keep a list of known limits and keep it as current as the list of features. [Known limits](/trust/known-limits)"),
          ("A written policy on misuse", "Some requests are refused", "Tools for biology can be misused. We state what we will not support and what we expect from users. [Responsible use](/trust/responsible-use)"), tone="black"),
   index([("Security", "/trust/security", "How the application, the website and our own accounts are protected"), ("Privacy", "/trust/privacy", "The short version of our privacy policy"), ("Data handling", "/trust/data-handling", "Where your files are, and what we never receive"), ("Known limits", "/trust/known-limits", "What the current build cannot do"), ("Responsible use", "/trust/responsible-use", "Permitted, restricted and prohibited uses"), ("Accessibility", "/trust/accessibility", "Where this site and the application stand today"), ("Artificial intelligence", "/trust/artificial-intelligence", "Where we use it, and where we do not"), ("Software supply chain", "/trust/supply-chain", "What our software is made of"), ("Vulnerability disclosure", "/trust/vulnerability-disclosure", "How to report a security fault safely"), ("Incident response", "/trust/incident-response", "What we do when something goes wrong")], "All documents", "stone"),
   text("What we do not have", """We hold no security certification such as ISO/IEC 27001 and no external auditor has examined our processes. If your organisation requires either one, we do not meet the requirement today and you should know that before you spend time on us.

   When this changes we will publish the scope and the date of the assessment. A badge without a scope tells you very little.""", "panel"),
   pair(("Security", "/trust/security", "racks-panel", "sage"), ("Known limits", "/trust/known-limits", "surface-black", "stone")))

co("/trust/security", "Security", "Security", "Security at SPILHENST: an application without network functions, a static website, protected accounts, and an honest list of what is still missing.", "racks-panel",
   opening("The smallest attack surface is the one you never build.", "black"), bleed("racks-panel"),
   lead("Our security begins with leaving things out. No server holds your projects, no account can be stolen and no connection can be intercepted. What remains is small enough to take seriously.", "black"),
   triple(("The application", "Local by construction", "It runs with the rights of the person who starts it, opens files that this person selects and writes where they say. It contains no network functions, installs no background service and does not update itself."),
          ("Files from strangers", "Untrusted until read", "A sequence file received by email is input from an unknown author. Hardening the way files are read, including damaged and hostile ones, belongs to the first stage of the [roadmap](/company/roadmap)."),
          ("Downloads", "Signed, with checksums", "When there is a public version it will be digitally signed and its checksum published on this website. Until then we do not offer any download. A file that claims to be SPILHENST did not come from us."),
          ("This website", "Plain files", "The site has no database, no login and no server code of its own. It loads nothing from other companies. Once it is online, it will be served over an encrypted connection only."),
          ("Our accounts", "Two factors and few keys", "Our rule for access to code, domain and email is a second factor, with rights given for a task and removed when it ends. It applies from the start of development in January 2027."),
          ("Backups", "Tested by restoring", "The rule for source code and documents is a second copy in a second place. A backup counts only after something has been restored from it."), tone="black"),
   block("What is in place and what is not", table(["Control", "State", "Note"],
         [["No network functions in the application", "In place", "Verified in the source code of the current build"], ["No third-party scripts on this website", "In place", "Everything is served from the site itself"], ["Public procedure for reporting faults", "In place", "[Vulnerability disclosure](/trust/vulnerability-disclosure)"], ["Digitally signed installer", "Planned", "Required before the first public release"], ["Automated hostile file testing", "Planned", "First stage of the roadmap"], ["List of components in a standard format", "Planned", "[Software supply chain](/trust/supply-chain)"], ["Independent security review", "Planned", "Before the first public release"]], "State of our security controls"), "stone"),
   opens("Security questions from institutions",
         ("Can it run on an isolated computer?", "Yes. It needs no connection for any function, including starting for the first time."),
         ("Does it require administrator rights?", "Running it does not. The installer for the public version has not been finished, so we cannot answer for installation yet."),
         ("Where are the logs?", "The application does not keep a log of your activity. If diagnostic logs are added, they will be off by default, stored on your computer and readable as text."),
         ("Will you complete our security questionnaire?", "Yes, truthfully, including the questions to which the answer is no. Send it to the [contact address](/contact) with the subject line Security.")),
   pair(("Vulnerability disclosure", "/trust/vulnerability-disclosure", "corridor", "sage"), ("Data handling", "/trust/data-handling", "concrete-level", "stone")))

co("/trust/privacy", "Privacy", "Privacy", "The short version of the SPILHENST privacy policy: no cookies, no analytics, no accounts, and only the data you send us yourself.", "glass-rods",
   opening("We cannot lose what we never collected."), bleed("glass-rods"),
   lead("This is the plain summary. The binding text, with legal grounds and retention periods, is the [privacy policy](/legal/privacy)."),
   triple(("When you read this website", "A technical record of the request", "The server that delivers a page has to know the address to send it to. Our hosting provider keeps short technical logs for security. We do not use them to learn who you are."),
          ("When you write to us", "Your message and your address", "We use them to answer. Ordinary correspondence is deleted after three years at the latest, and sooner if you ask and nothing prevents it."),
          ("When you use the application", "Nothing", "It does not report to us. We do not know how many people have opened it, let alone what they opened with it."),
          ("When you apply for a job", "What you send, for the selection only", "It is described separately in the [candidate privacy notice](/legal/candidate-privacy)."),
          ("When you are a supplier", "Contact and payment details", "We keep what a contract and tax law require, for as long as they require it.")),
   big("No cookies. No banner."),
   opens("What that means in practice",
         ("Why is there no cookie banner?", "Because there is nothing to ask you about. A banner is needed when a site wants to store or read information that is not strictly necessary. We do not. The details are in the [cookie statement](/legal/cookies)."),
         ("Do you share data with anyone?", "Only with those who have to process it on our behalf, such as the hosting and email providers named in the privacy policy, and with authorities when the law obliges us."),
         ("How do I see what you hold about me?", "Write to us. The procedure and deadlines are under [your data rights](/legal/your-rights)."),
         ("Will this change when the product is sold?", "Selling requires an invoice, and an invoice contains personal data. The policy will be updated before the first sale, and the application will still not report on you.")),
   pair(("Privacy policy", "/legal/privacy", "hall-dark", "sage"), ("Your data rights", "/legal/your-rights", "window-silhouette", "stone")))

co("/trust/data-handling", "Data handling", "Data Handling", "Where your SPILHENST projects are stored, what formats they use, what the company never receives and how to protect sensitive files.", "concrete-level",
   opening("Your sequences stay where you put them."), bleed("concrete-level"),
   lead("Unpublished sequences can be worth years of work. Here is exactly what happens to them in our software. It is a short story because very little happens."),
   numbered("The life of a project",
            ("Open", "You choose a file.", "The application reads the file you select and nothing else. It does not search your disk or build an index of what it finds there.", "glass-rods", None),
            ("Work", "It lives in memory.", "While you work, the project is in the memory of your computer. The current build does not save automatically, so unsaved changes are lost if the program closes.", "wafer", None),
            ("Save", "You choose the place.", "The project is written as a readable text file, in the folder you pick. If that folder is synchronised with a cloud service, the synchronisation is done by that service and not by us.", "concrete-level", None),
            ("Share", "You send it, if you want to.", "Sharing means sending a file by whatever route your institution approves. There is no link to forget about and no guest account to close.", "corridor", None),
            ("Delete", "Deleting is really deleting.", "Remove the file and it is gone from our point of view as well. There is no copy on a server and no recycle bin of ours.", "surface-black", None), tone="stone"),
   block("Who can see what", table(["Data", "On your computer", "At SPILHENST"], [["Sequences and annotations", "Yes, in files you save", "Never"], ["Project names", "Yes", "Never"], ["What you clicked", "Not recorded", "Never"], ["A file you attach to a support request", "Yes", "Until the request is closed"], ["Your email address, if you write to us", "Yes", "As stated in the privacy policy"]], "Applies to the current build"), "paper"),
   opens("Protecting sensitive work",
         ("Encrypt the disk", "The application does not encrypt project files. Use the disk encryption of your operating system, especially on a laptop."),
         ("Control the folder", "Access rights on the folder are the access rights to the project. Shared drives deserve an occasional look at who can open them."),
         ("Mind the clipboard", "A copied sequence can be read by other programs and may be kept in the clipboard history of your system."),
         ("Remember the one exception", "An experimental panel lets a user configure a command-line program of their own choice and pass a text summary to it. It is off until somebody sets it up. What that program does with the text is outside our control. See [artificial intelligence](/trust/artificial-intelligence).")),
   pair(("Security", "/trust/security", "racks-panel", "sage"), ("Privacy", "/trust/privacy", "glass-rods", "stone")))

co("/trust/known-limits", "Known limits", "Known Limits", "What the current SPILHENST build cannot do, which results are simplified and what to use instead until that changes.", "surface-black",
   opening("What our software cannot do.", "black"), bleed("surface-black"),
   lead("Every product page tells you what is included. This one tells you what is missing. It describes the current build, which is not offered for download, and it will be kept up to date for every release.", "black"),
   block("Missing functions", table(["Limit", "What it means for you", "Planned stage"],
         [["No undo", "A mistaken edit has to be repaired by hand. Save copies often", "Foundation"], ["Nothing can cross the start of a circle", "A restriction site that begins at the end of the sequence and continues at its start is not found, and a feature cannot span this point. Check the first and last bases by hand, or let the molecule start elsewhere", "Foundation"], ["No automatic saving", "Unsaved work is lost if the program closes", "Foundation"], ["No import of annotated formats", "Only plain FASTA and our own project files can be read. Annotations made elsewhere have to be entered again", "Exchange"], ["No version comparison", "Two states of a construct cannot be compared inside the application", "Review"], ["No comments or shared work", "One person works on one file", "Review"], ["No screen reader support", "Blind users cannot work with the application at present", "Foundation"], ["Measurements are not saved", "The points behind the signal view are not written to the project file, so they are gone when the file is opened again", "Measurement"], ["A FASTA file with several records is merged", "Everything in the file becomes one molecule, without a warning", "Exchange"], ["Shortening a sequence trims an annotation silently", "An annotation whose end falls outside the new length is pulled back to the last base, with no message and no undo", "Foundation"]], "Stages refer to the public roadmap"), "black"),
   block("Simplified results", table(["View", "Simplification", "What to do"],
         [["Primers", "Melting temperature comes from a rule of thumb based on composition alone", "Confirm with a method that takes salt and concentration into account"], ["Gel", "Band positions follow the logarithm of length. Shape, load and gel type are ignored, and the pieces of a linear molecule are counted as if it were a circle", "Use it to compare patterns and not to measure"], ["CRISPR", "Only the NGG pattern is searched whichever nuclease is chosen, the target region is ignored, and the score comes from four rules of thumb that can never add up to more than 75", "Treat it as a first sorting and check candidates with a specialised tool"], ["Cloning", "Compatibility of ends is judged by a simplified rule, and one of the methods is described but not simulated", "Verify the plan independently before you order anything"], ["Enzymes", "A set of fourteen is included", "Check others elsewhere"]], "These results are labelled as estimates"), "stone"),
   text("What it was never meant to do", """The software does not diagnose, does not predict traits of people and does not advise on treatment. It does not assess whether a construct is safe, legal or wise to make. It does not control instruments.

   ## How to use this page

   Read the row that touches your work before you depend on a result. If a limit is missing from the list, it is a fault in the list. Tell us through the [support page](/contact/support) and we will add it, usually before we fix it.""", "panel"),
   pair(("Roadmap", "/company/roadmap", "tunnel", "sage"), ("Quality", "/company/quality", "objective", "stone")))

co("/trust/responsible-use", "Responsible use", "Responsible Use", "The SPILHENST policy on responsible use: permitted, restricted and prohibited uses, duties of users and how concerns are handled.", "virions",
   opening("A tool for biology comes with a duty of care.", "black"),
   lead("Almost everything done with genetic constructs is ordinary, useful and well supervised. A small part could cause serious harm. This policy applies to everyone who uses our software or works with us, and it is a condition of the licence.", "black"),
   triple(("Permitted", "Research, teaching and development under supervision", "Work carried out by competent people, in a suitable place, with the approvals that the law and the institution require. This covers nearly all of our users."),
          ("Restricted", "Talk to your biosafety officer first", "Any work that is regulated where you are, that involves organisms or materials subject to control, or that your institution would want to review. The software cannot judge this for you, and a plan that looks correct on the screen is not a permission."),
          ("Prohibited", "Harm, evasion and pretence", """- Any work intended to injure people, animals, plants or the environment
           - Development of biological weapons, which international law forbids without exception
           - Attempts to avoid the safety screening carried out by suppliers of genetic material
           - Changes to human embryos or reproductive cells for reproductive purposes
           - Decisions about the health, ancestry or character of a person"""), tone="black"),
   opens("Your responsibilities",
         ("Know your rules", "In the European Union, contained use of genetically modified microorganisms and the release of modified organisms are regulated by law. In the Czech Republic the basis is Act No. 78/2004 Coll. Other countries have their own rules. You are responsible for knowing which ones apply."),
         ("Have the right approvals", "Before practical work starts, not after it. Your biosafety officer or committee is the right contact. We are not."),
         ("Buy from suppliers who check", "Choose suppliers of genetic material who screen orders and customers, and answer their questions fully."),
         ("Keep records", "Be able to show what was planned, who approved it and what was done."),
         ("Speak up", "If you see something that worries you, tell the responsible person at your institution. In an emergency call the emergency services."), tone="black"),
   numbered("What we do ourselves",
            ("Screen features", "Each proposal is asked how it could be misused.", "The answer is recorded, and it can stop the feature. Convenience for many does not automatically outweigh serious harm by a few.", "wafer-grid", None),
            ("Limit scope", "We leave some things out.", "SPILHENST does not design pathogens, does not optimise harmful properties and does not interpret human genomes. These are choices and not gaps that are waiting to be filled.", "surface-black", None),
            ("Refuse", "We decline work that crosses the line.", "That applies to customers, partners and employees, and there is no price that changes it.", "corridor", None),
            ("Cooperate", "We help when the law requires it.", "If we learn of a credible danger, we inform the competent authorities.", "hall-dark", None), tone="stone"),
   text("Raise a concern", """Write to the [contact address](/contact) with the subject line Responsible use. You do not need proof. Tell us what you saw and why it worries you. Reports are treated confidentially as described under [governance](/company/governance).

   Please do not include technical details that could themselves be dangerous. Say that you have them and we will arrange a suitable way to pass them on, or direct you to the authority that should receive them.""", "panel"),
   pair(("Software licence", "/legal/software-licence", "hall-dark", "sage"), ("Export control", "/legal/export-control", "tunnel", "stone")))

co("/trust/accessibility", "Accessibility", "Accessibility Statement", "How accessible the SPILHENST website and application are, what does not work yet and how to ask for content in another form.", "glass-sphere",
   opening("Who can use this, and who cannot yet."), 
   lead("The website is built to be used with a keyboard, with magnification and with a screen reader. The application is not there yet. This statement separates the two, because an average would mislead both groups."),
   doc("""## This website

   We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. The site has been checked by us with automated tools, including a script that operates it with the keyboard. It has not been examined by an independent expert, so we describe it as *partially verified* and not as compliant.

   What we have done:

   - All functions can be reached with a keyboard, and the focus is always visible.
   - Every page has one main heading, a logical outline and a link that skips to the content.
   - Text can be enlarged to 200 percent without loss of content.
   - Nothing is conveyed by colour alone.
   - Animation stops if your system asks for reduced motion, and the changing photographs on the homepage can be paused.
   - Pages can be read without JavaScript.

   ## Known problems on the website

   - Wide tables have to be scrolled sideways on small screens.
   - Some sequence figures are described only in summary for screen reader users.
   - The site is available in English only.

   ## The application

   The current build is not accessible to people who rely on a screen reader. Controls do not have accessible names, and the circular map has no equivalent in text. Parts of the interface can be operated with a keyboard, but not all of it.

   We consider this a serious shortcoming. Accessible names, complete keyboard control and a text equivalent of the map are part of the foundation stage of the [roadmap](/company/roadmap).

   ## Ask for another format

   If something on this site is difficult for you to use, write to the [contact address](/contact) with the subject line Accessibility. Tell us the page and the format you need, for example large print or plain text. We aim to answer within five working days.

   ## If you are not satisfied

   Tell us first, because it is usually the quickest way to a solution. If that does not help, follow the steps under [complaints](/legal/complaints).

   ## About this statement

   It was prepared on 24 December 2026 on the basis of our own assessment. It will be reviewed after every major change to the site and at least once a year.""", UPDATED),
   pair(("Design", "/company/design", "wave-lines", "sage"), ("Contact", "/contact", "corridor", "stone")))

co("/trust/artificial-intelligence", "Artificial intelligence", "Artificial Intelligence", "Where SPILHENST uses artificial intelligence and where it does not: the application, this website and our own working methods.", "wave-lines",
   opening("Where we use artificial intelligence, and where we do not.", "black"), bleed("wave-lines"),
   lead("The phrase has been attached to so many products that it says very little. Here is what is true of ours.", "black"),
   triple(("In the application", "No built-in model", "The results in the application come from written rules and formulas. The program contains no trained model, and it learns nothing from what you do."),
          ("One optional connection", "Off until you configure it", "An experimental panel can pass a text summary to a command-line program that you have installed and chosen yourself, and show its reply. We supply no such program. If you set one up, its provider's terms apply and the text leaves our application."),
          ("In our work", "As an assistant, with a responsible person", "We use language tools for drafting, programming and translation, including on this website. A person decides what is published and answers for it."),
          ("For training", "Your data is not material", "We have no access to your projects, and we would not use them to train anything if we had."), tone="black"),
   opens("Our rules",
         ("Generated text is checked", "Facts need a source other than the tool that wrote the sentence. This applies to numbers, names, laws and citations in particular."),
         ("Generated code is reviewed like any other code", "It has to pass the same tests and be understood by the person who submits it."),
         ("Confidential material is not entered", "Support files, candidate documents and unpublished information from partners do not go into external tools."),
         ("Predictions are labelled", "If the application ever includes a trained model, its output will be marked as a prediction, its origin will be described and it can be switched off."),
         ("People decide about people", "We do not use automated tools to select job candidates or to make decisions that have legal effects on anyone."), tone="black"),
   text("Why we are cautious", """A formula fails in the same way each time, which makes the failure possible to find. A trained model can be right a thousand times and then confidently wrong, in a way that nobody can trace. For some tasks that is an acceptable trade. For a number on which someone will act at the bench, it has to earn its place with evidence.

   We follow the European Union's Artificial Intelligence Act. In our present understanding the application is not an artificial intelligence system within the meaning of that law. If this changes, this page will say so.""", "stone"),
   pair(("Scientific standards", "/company/scientific-standards", "glass-sphere", "sage"), ("Data handling", "/trust/data-handling", "concrete-level", "stone")))

co("/trust/supply-chain", "Software supply chain", "Software Supply Chain", "The components SPILHENST is built from, how they are chosen and updated, and what we publish about them.", "wafer",
   opening("Know what is inside.", "black"), bleed("wafer"),
   lead("Every program contains other people's programs. You are entitled to know which ones, because their faults become yours.", "black"),
   block("Components of the application", table(["Component", "Purpose", "Licence"], [["Qt 6: Core, Gui, Widgets", "Windows, drawing, files and text", "LGPL version 3, or a commercial licence"], ["C++ standard library", "Basic data structures and algorithms", "Supplied with the compiler"]], "Current build, May 2026"), "black"),
   block("Components of this website", table(["Component", "Purpose", "Licence"], [["Inter Tight", "Main typeface", "SIL Open Font License 1.1"], ["Geist Mono", "Typeface for data", "SIL Open Font License 1.1"], ["Photographs", "Illustration", "[Unsplash License](/legal/photo-credits)"]], "The site uses no JavaScript library and loads nothing from other servers"), "black"),
   triple(("Choosing", "The question is who will maintain it", "Before we add a component we look at its licence, its history of faults, how many people look after it and how hard it would be to remove."),
          ("Fixing the version", "Builds do not change by themselves", "The exact version of each component is recorded. An update is a deliberate change with its own review."),
          ("Watching", "Public warnings are followed", "We follow security announcements for the components we use. If one affects our users, we say so even when the fault is not ours."),
          ("Publishing", "A list that machines can read", "Each public release will come with a software bill of materials in a standard format. European rules on the cyber resilience of digital products will require this of manufacturers, and we would do it anyway."), tone="stone"),
   pair(("Open source notices", "/legal/open-source", "molecule", "sage"), ("Vulnerability disclosure", "/trust/vulnerability-disclosure", "corridor", "stone")))

co("/trust/vulnerability-disclosure", "Vulnerability disclosure", "Vulnerability Disclosure", "How to report a security fault in SPILHENST software or on this website, what we promise in return and which tests are not allowed.", "corridor",
   opening("If you found a hole, we want to hear it from you."),
   lead("Reporting a security fault is a favour. This page tells you how to do it safely, what you can expect from us and where the limits are."),
   doc("""## How to report

   1. Write to the address on the [contact page](/contact) with the subject line Security.
   2. Say which product, version or page is affected and what kind of problem it is. Leave out the technical details for now.
   3. We will confirm receipt and agree on a protected way to receive the rest.

   If you prefer to stay anonymous, you may. It only means that we cannot ask you questions.

   ## What you can expect

   - Confirmation within three working days
   - A first assessment within ten working days
   - A message whenever the state of the matter changes, and at least every two weeks
   - Credit by name in the notice, if you want it

   We do not run a paid reward programme. If that matters to you, please take it into account before you invest your time.

   ## Coordinated publication

   We ask you to give us up to 90 days before you publish details. If a fix is ready earlier, we publish together. If the fault is already being exploited, we shorten the period and warn users as soon as we can say something useful.

   ## Good faith

   We will not take legal action against a person who follows this page, avoids harm and reports promptly. We cannot give permission on behalf of others, for example our hosting provider.

   ## What is not allowed

   - Accessing, changing or keeping data that belongs to somebody else
   - Overloading a service or disrupting its operation
   - Deceiving people, including false messages to our staff or partners
   - Physical attempts to enter premises
   - Automated scans that produce heavy traffic

   ## What is outside the scope

   Missing security headers without a demonstrable effect, version numbers visible in public, and reports generated by a scanner without explanation. You may still send them. We may only thank you.

   ## Legal duties

   European rules on the cyber resilience of products with digital elements require manufacturers to report actively exploited vulnerabilities to the authorities. Once we place a product on the market, we will fulfil that duty in addition to informing you.""", UPDATED),
   pair(("Security", "/trust/security", "racks-panel", "sage"), ("Incident response", "/trust/incident-response", "hall-dark", "stone")))

co("/trust/incident-response", "Incident response", "Incident Response", "What SPILHENST does when a security incident, a data breach or a harmful software fault occurs, step by step and with deadlines.", "hall-dark",
   opening("The plan for a bad day, written on a good one.", "black"), bleed("hall-dark"),
   lead("Nobody improvises well at three in the morning. This is the order in which we act when something goes wrong with our software, our website or the data we hold.", "black"),
   numbered("Six steps",
            ("Notice", "Someone says that something is wrong.", "A user, a researcher, a provider or our own checks. The time is written down, because deadlines count from this moment.", "window-silhouette", None),
            ("Contain", "Stop it from getting worse.", "Access is closed, a download is withdrawn, a page is replaced by a plain notice. Evidence is preserved before anything is cleaned up.", "surface-black", None),
            ("Assess", "Who is affected, and how badly?", "We separate what we know from what we assume, and we keep the two lists apart in everything we write.", "objective", None),
            ("Inform", "Tell the people who can act on it.", "If personal data is at risk, the supervisory authority is informed within 72 hours of our becoming aware, as the General Data Protection Regulation requires. People at high risk are told directly and without delay.", "corridor", None),
            ("Repair", "Fix the cause and not only the symptom.", "The repair is tested against the original problem. Services return when we understand what happened.", "wafer-grid", None),
            ("Learn", "Publish what can be published.", "A report describes what happened, why it was possible and what is different now. It appears on this website and stays there.", "lightbox", None), tone="stone"),
   triple(("What a notice will contain", "Facts in a fixed order", "What happened, when, who is affected, what you should do, what we are doing and when we will write again."),
          ("What it will not contain", "The usual phrases", "We will not write that we take your security seriously. We will not call an incident minor before we know that it is."),
          ("Practice", "Once a year on paper", "We go through an invented incident with this page in hand and correct whatever does not work."), tone="black"),
   text("Reporting something now", """If you believe that an incident is taking place, write to the [contact address](/contact) with the subject line Security. For faults that you discovered through research, use [vulnerability disclosure](/trust/vulnerability-disclosure).

   No incident has been recorded to date. The product has not been released and this website is new, so that sentence proves very little yet.""", "panel"),
   pair(("Vulnerability disclosure", "/trust/vulnerability-disclosure", "corridor", "sage"), ("Trust", "/trust", "racks", "stone")))
