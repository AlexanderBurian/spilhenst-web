from kit import *

more("/trust/security",
   tab("What could go wrong, and what stands in the way", ["Threat", "Consequence", "Protection"],
       [["A sequence is intercepted on its way to a server", "Loss of unpublished work", "There is no server and no way to it"], ["Somebody steals an account", "Access to projects", "There are no accounts"], ["A manipulated file is opened", "The program crashes, or in the worst case runs foreign code", "Hardening of file reading in the foundation stage. Until then, open only files from people you know"], ["A false version is offered elsewhere", "Malicious software under our name", "Signed downloads from this website only, once there is a release"], ["A component contains a fault", "Depends on the component", "Few components, fixed versions, public warnings followed"], ["A computer is lost", "Access to the files on it", "Disk encryption by the operating system. The application does not encrypt files"], ["Somebody at SPILHENST makes a mistake", "Wrong or harmful release", "Automated checks and a release that takes several deliberate steps"]], "We write down threats before we write down measures. Otherwise one protects what is easy to protect.", "black"),
   text("What we ask of you", """Security is a chain, and a part of it is in your hands.

   - Keep your operating system up to date. The application depends on it.
   - Do not work with an administrator account when you do not have to.
   - Open files from strangers with the same caution as attachments from strangers.
   - Keep copies of important projects in a second place and occasionally try to open one.
   - If you find a file with our name on another website, do not start it. Send us the address.

   ## Security by default

   A safe setting that has to be found in a menu protects almost nobody. Whatever we add in the future will be off if it sends something out, and on if it protects you. If a convenience requires a weaker setting, the application will say so in a sentence and let you decide.""", "stone"))

more("/trust/privacy",
   tab("Compared with a typical website", ["Practice", "Typical", "Here"],
       [["Analytics", "One or several services follow every page", "None"], ["Advertising networks", "Often", "None"], ["Fonts from another server", "Often, which reveals your address to a third party", "Stored on this site"], ["Videos and maps from other companies", "Often", "None"], ["Newsletter pop-up", "After a few seconds", "None, and there is no newsletter"], ["Contact form", "Your message passes through another service", "You write from your own email program"], ["Search", "Your words go to a server", "The search runs in your browser"]], "Every row can be verified with the tools in your browser in a few minutes.", "stone"),
   text("Why we can afford it", """Companies collect data for three reasons: to improve the product, to sell advertising, and because everybody does it.

   We improve the product by talking to people who use it. That gives us fewer data points and better ones. A chart can show that a button is rarely pressed. It cannot show that people are afraid of it.

   We do not sell advertising.

   The third reason is not a reason.

   ## The price we pay

   We do not know how many people read this page, or whether you liked it. If something here helped or annoyed you, the only way for us to find out is for you to [tell us](/contact). We consider this a fair exchange.""", "black"))

more("/trust/data-handling",
   tab("What a project file contains", ["Part", "Content", "Could it be sensitive?"],
       [["Sequence", "The letters of the molecule, its form and type", "Yes, this is usually the most valuable part"], ["Annotations", "Names, positions, direction, colours", "Yes, names can reveal the purpose"], ["Notes", "Whatever you wrote", "It depends on you"], ["Settings of the views", "Zoom, selected workspace and the like", "No"], ["Information about your computer", "Not included", "No"]], "It is a text file. Open it in any editor and look."),
   text("Working under strict rules", """Some institutions do not allow research data to leave a certain building, network or computer. The application suits such places, because nothing in it needs the outside world.

   For your documentation you may state the following about the current build. The program has no functions for network communication. It writes only to locations chosen by the user. It requires no account and no licence server. It creates no copies on other computers.

   What you have to arrange yourself: access rights to folders, encryption, backups, and rules for removable media.

   ## Personal data in sequences

   A sequence from a person can be personal data, and genetic data belong to the special categories under Article 9 of the General Data Protection Regulation. SPILHENST is not intended for the analysis of individuals. If you nevertheless store such sequences on your computer, you or your institution are the controller, with all the duties that follow.""", "black"))

more("/trust/known-limits",
   text("How a limit gets on this list", """There are three ways. We know about it because we designed it that way. We found it in a test. Or somebody told us.

   A limit is described from the point of view of the person who runs into it, and not from the point of view of the code. *No import of annotated formats* means something to a biologist. *Parser incomplete* does not.

   ## How it gets off the list

   Only when a released version removes it completely. A partial improvement changes the wording and not the presence of the row. We keep the removed limits in the release notes, because somebody will continue to use the older version.

   ## Limits of the subject itself

   Some things no program of this kind can know. Whether a fragment will ligate on a Thursday afternoon. Whether the tube contains what the label says. Whether the published sequence has a mistake in it, which happens more often than one would like.

   A plan on a screen describes what should happen if everything written in it is true. The list above concerns our part of that sentence.""", "black"))

more("/trust/responsible-use",
   tab("How we decide in doubtful cases", ["Question", "If the answer is yes", "If the answer is no"],
       [["Is the use legal in the place where it happens?", "Continue", "We refuse"], ["Is there a responsible institution behind it?", "Continue", "We ask for more information"], ["Would its biosafety committee know about it?", "Continue", "We recommend that it should, and wait"], ["Could the result cause serious harm if it left the room?", "We involve somebody independent before we help", "Continue"], ["Would we be comfortable if our part in it were public?", "Continue", "We refuse"]], "The questions apply to requests for support, partnerships and custom work. They do not replace the assessment by your institution.", "stone"),
   text("What we ask of teachers", """Students learn from what is taken for granted. When you use the software in class, please mention that a plan is not a permission, that biosafety rules exist because of real accidents, and that asking is a sign of competence.

   ## Consequences

   If a user seriously violates this policy, we end the licence without a refund where the law allows it, and we do not provide further help. If there is a danger, we inform the authorities.

   Before we act, we give the person an opportunity to explain, unless the delay could cause harm. We make mistakes as well, and a wrong accusation is a serious matter. A decision can be reviewed on request under the [complaints procedure](/legal/complaints).

   ## Freedom of research

   This policy is not intended to make legitimate research more difficult. Work on dangerous subjects is necessary, and it is done by people who live with strict rules every day. We respect their expertise and have no wish to replace it with our opinion. We only want to avoid being the tool that somebody used in order to get around them.""", "black"))

more("/trust/accessibility",
   tab("What we checked on this website", ["Area", "How", "Result"],
       [["Contrast of text", "Calculated for every combination of text and surface", "At least 4.5 to 1 for body text"], ["Headings", "One main heading on every page, no skipped levels in the text", "Checked by a script on all pages"], ["Images", "Text alternative, or marked as decorative", "Checked by a script on all pages"], ["Keyboard", "Menu, search, tabs, disclosures and side panels operated without a mouse", "Operated by a script on sample pages"], ["Zoom", "Pages at a width of 390 pixels", "No sideways scrolling except in wide tables"], ["Motion", "With the system setting for reduced motion", "No animation runs"], ["Screen reader", "Not yet tested with real users", "Open"]], "The last row is the most important one, and it is still open.", "stone"))

more("/trust/artificial-intelligence",
   tab("Tasks, tools and people", ["Task", "May a tool help?", "Who is responsible"],
       [["Draft of a text for this website", "Yes", "The person who publishes it"], ["Scientific value or citation", "Only to find a source, never as the source", "The person who checked the original"], ["Program code", "Yes", "The person who submits it and can explain it"], ["Translation of the interface", "To suggest candidates", "The reviewer who knows the field"], ["Answer to a support question", "To search the documentation", "The person who signs it"], ["Selection of job candidates", "No", "People only"], ["Decision on responsible use", "No", "People only"], ["Images that look like a laboratory result", "No", "We do not make them"]], "The table applies to everybody who works for us, including suppliers.", "stone"),
   text("Questions to ask of any scientific software", """You may find these useful with other products as well, and with ours in the future.

   1. Which results come from a rule, and which from a trained model?
   2. What was the model trained on, and does my case resemble it?
   3. How often is it wrong, and who measured that?
   4. Does it say when it is unsure?
   5. Can I switch it off and still work?
   6. Does my data leave my computer?
   7. Who is responsible if I follow a wrong suggestion?

   A seller who cannot answer the first question has answered the others.""", "black"))

more("/trust/supply-chain",
   tab("Questions before a component is accepted", ["Question", "What we want to see", "What makes us refuse"],
       [["Do we need it?", "It saves us more than a week and we would not do it better", "It replaces thirty lines of our own"], ["Who maintains it?", "Several people, or one with a long history", "Nobody for two years"], ["How does it handle faults?", "A public procedure and quick answers", "Reports that remain without a reply"], ["What does it bring along?", "Few further components, or none", "A tree that nobody can survey"], ["What is the licence?", "Clear and compatible", "Missing, changed recently or restricted to certain uses"], ["How would we get rid of it?", "It sits behind a boundary of our own", "It would reach into every part of the program"]], "We answer them in writing. The answers are read again when the component is updated.", "black"),
   text("When a component has a fault", """The first question is whether it affects us at all. Many faults are in parts of a library that a program never uses. We say so if that is the case, and we explain how we know.

   If it affects us, we follow the same path as with our own faults: assessment, correction, a notice. We do not wait for somebody to ask. The notice names the component and the versions of our software that contain it.

   If a component is abandoned by its authors, we look for a successor, take over the maintenance of the part that we use, or remove the function. Continuing to hope is not on the list.

   ## The tools behind the tools

   A compiler, a build system and a signing key can be attacked as well. From the foundation stage onward, releases will be built on a clean machine from a recorded state of the source, so that the same source gives the same result. The key for signing will not be stored on a computer that is used for daily work.

   ## Fonts and pictures

   They are part of the chain too. A font file is a small program, and a picture is read by complicated code. On this website both are stored on our own site, in formats that current browsers read safely.""", "stone"))

more("/trust/vulnerability-disclosure",
   tab("How we grade what you report", ["Grade", "Example", "Target for a fix"],
       [["Critical", "Opening a file runs foreign code", "Within 7 days, and a warning at once"], ["High", "A file can destroy other data of the user", "Within 30 days"], ["Medium", "The program can be made to crash repeatedly", "Next correction release"], ["Low", "A message reveals more than necessary", "Next regular release"]], "The targets apply from the first public release. We will tell you the grade and the reason. If you disagree, say so.", "paper"))

more("/trust/incident-response",
   tab("Grades of an incident", ["Grade", "Meaning", "Who is informed, and when"],
       [["Red", "People or their data are at risk now", "Those affected at once, the authorities within the legal time limit, the public on this website on the same day"], ["Amber", "Damage is possible but has not been shown", "Those potentially affected within two working days"], ["Yellow", "A weakness without an effect so far", "Mentioned in the next release notes or in the yearly summary"]], "In case of doubt we choose the higher grade. Lowering it later is easy.", "black"),
   text("A template that is ready to be filled in", """Under pressure people write badly. That is why the first version of the notice already exists.

   > On [date] at [time] we learned that [what happened]. It affects [whom]. According to what we know now, [what is certain]. We do not yet know [what is open].
   >
   > Please [one action]. We have [what was done] and are working on [next step].
   >
   > We will write again on [date and time], even if there is nothing new.

   The last sentence is the one that matters most. Silence is interpreted, and always for the worse.""", "stone"))

more("/legal/privacy",
   doc("""## How we protect personal data

   We keep as little as possible, which is the most effective protection. Access is limited to the people who need it for their work. Accounts that contain correspondence are protected by a second factor. Computers on which we store personal data have encrypted disks. Providers are bound by contract to an appropriate level of security.

   These measures will be reviewed at least once a year and after every incident.

   ## If there is a breach

   If a breach is likely to result in a risk to your rights and freedoms, we notify the supervisory authority within 72 hours of becoming aware of it. If the risk to you is high, we also inform you directly and without undue delay, in plain language, and tell you what you can do. The internal procedure is described under [incident response](/trust/incident-response).

   ## Children

   This website is not directed at children. We do not knowingly collect their data. If a child has written to us, we answer and then delete the message, unless a parent or a school needs something else.

   ## Sensitive data

   We do not ask for special categories of personal data, such as data on health or genetic data that can be linked to a person. If you have to mention something of the kind, for example when you ask for an accessible format or an adjustment during selection, we use it only for that purpose and delete it as soon as the purpose ends.

   ## Social networks

   We have no official profiles there. If we open one, this section will explain what the operator of the network does with your data and what we are jointly responsible for.

   ## Links

   When you follow a link to another website, its own rules apply. We do not pass any information to that website. Our pages tell the browser to send no more than the address of our domain.

   ## Terms used on this page

   - **Personal data** means any information relating to an identified or identifiable person. An email address is personal data, and so is an IP address in many cases.
   - **Processing** means anything that is done with personal data, including storage and deletion.
   - **Controller** means the one who decides why and how the data is processed. For this website it is the operator.
   - **Processor** means a company that processes data on behalf of the controller, such as a hosting provider.
   - **Legitimate interest** means a reason of ours that has been weighed against your interests. In our case it is the security of the website and the ability to answer letters.

   ## How we weighed the legitimate interest

   The law allows processing on this ground only if your interests do not override ours. For security logs we considered that the data is technical, is kept for a short time, is not combined with anything and is necessary to detect an attack. For correspondence we considered that you wrote to us yourself and expect an answer. In both cases we concluded that you would not be surprised by the processing. If you see it differently in your situation, you have the right to object.""", None))

more("/legal/terms",
   doc("""## Explanation of terms

   - **Website** means all pages under our domain, including files offered on them.
   - **Software** means the SPILHENST desktop application. These terms do not cover it.
   - **Content** means texts, tables, drawings, photographs and the layout of the website.
   - **Consumer** means a person who acts outside a trade, business or profession.

   ## Suggestions that you send us

   If you send us an idea for improving the product, we may use it without payment and without an obligation to carry it out. This does not apply to anything that you mark as confidential before you send it, or to your designs and sequences. If you would like to be named as the author of an idea, tell us.

   ## Language

   The terms are written in English. If there is a Czech version and the two differ, the Czech version takes precedence for consumers in the Czech Republic.

   ## Links to this website

   You may link to any page. Please do not display our pages inside a frame on your own website in such a way that a reader cannot tell where the content comes from.""", None))

more("/legal/software-licence",
   tab("Open questions on which we would like advice", ["Question", "Options we are considering"],
       [["Named users or simultaneous users?", "Named users are easier to explain. Simultaneous users suit a shared laboratory computer"], ["One purchase or a subscription?", "A purchase with a period of updates included. If there is a subscription, files must remain usable after it ends"], ["How should a shared instrument computer be counted?", "As a single place, regardless of how many people use it"], ["What about students who leave?", "They may continue to open and export their work without charge"], ["How long should security fixes be provided?", "At least five years for each major version"]], "We have not decided these points. If you buy software for an institution, your experience would help us.", "paper"))

more("/legal/supplier-code",
   tab("How the code applies in practice", ["Size of the relationship", "What we ask for"], [["A single small order", "That you have read the code and see no conflict with it"], ["Regular work", "A written confirmation, and answers to questions about your own suppliers where there is a risk"], ["Access to data or code", "Evidence of security measures, in addition to the confirmation"], ["Production in countries with a higher risk to labour rights", "The place of manufacture and the results of an independent audit"]], "Proportion matters. The aim is decent conditions and not a full folder.", "paper"))
