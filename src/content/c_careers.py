from kit import *

ROLES = [
 ("Engineering", "/careers/engineering", "The sequence model, the interface and the files", "wafer-grid"),
 ("Scientific software", "/careers/scientific-software", "Methods that hold up when a specialist checks them", "microscope-dark"),
 ("Design", "/careers/design", "Dense information that a tired person can read", "lightbox"),
 ("Quality", "/careers/quality", "Finding the plausible wrong answer first", "objective"),
 ("Documentation", "/careers/documentation", "Explanations that end the search", "glass-rods"),
 ("Localisation", "/careers/localisation", "One meaning in five languages", "window-silhouette"),
]
PANEL = {
 "Engineering": ("You build the part that everything else trusts.", "Most of the work is C++ and Qt. The hard part is rarely the language. It is deciding what a position means on a circle, keeping thousands of elements responsive and writing code that a stranger can change safely in five years."),
 "Scientific software": ("You stand between a published method and a person who will act on it.", "You read the original paper, build the slow and obvious version, find out where it breaks and write down the limits. Then you help engineering make it fast without changing the answer."),
 "Design": ("You decide what a person sees first when they are thinking about something else.", "The subject is dense and the readers are experts. Success is measured in questions that nobody has to ask any more."),
 "Quality": ("You are paid to be suspicious.", "Crashes are easy to find. Your subject is the result that looks right and is not. You collect awkward cases, build checks that need no reference and defend the right to stop a release."),
 "Documentation": ("You write the sentence that saves somebody's afternoon.", "Good documentation begins with the reader's problem and stops when it is solved. You work beside engineering from the first page of a proposal and not after the release."),
 "Localisation": ("You keep a term honest across borders.", "You maintain a glossary, review wording in place on the screen and argue, politely and with sources, about what specialists really say."),
}
def role_cards(): return cards_panel("The work", *[(n, l, p, None, PANEL[n][0], PANEL[n][1] + f"\n\n[Read the full description]({h})") for n, h, l, p in ROLES], intro="Six kinds of work. Open a card for the short version, or read the full description of each.", tone="stone")

co("/careers", "Careers", "Careers", "Work at SPILHENST: engineering, scientific software, design, quality, documentation and localisation for tools that laboratories rely on.", "window-silhouette",
   opening("Do the careful version of the work you already know how to do.", "black"), bleed("window-silhouette"),
   lead("Some people cannot leave a wrong label alone. They reread a formula because the answer came out too neatly. If that sounds familiar, this page was written for you.", "black"),
   big("Precision is a temperament", "black"), role_cards(),
   triple(("What you will find", "Problems with a correct answer", "Much software work is a matter of taste. A good part of ours can be checked against nature or arithmetic. It is a rare pleasure to know that you are done because the numbers agree."),
          ("What you will not find", "Urgency for its own sake", "There is no prize for answering at midnight. Deadlines exist where another person depends on them. The remaining work takes the time that good work takes."),
          ("What we ask", "Write clearly, disagree early", "Most of our decisions are made in writing. You do not have to be a stylist. You do have to be able to say what you mean, and to say no while it is still cheap."),
          ("What we give", "Reasons, credit and quiet", "You will know why something is being built, your name will be on what you made, and your calendar will leave room for thinking."), tone="black"),
   scene("own-quantum", tone="black"),
   opens("Before you write to us",
         ("Are there open roles now?", "Look at [open roles](/careers/open-roles). It is always current. If it says there are none, there are none."),
         ("I do not know any biology. Is that a problem?", "Not for engineering, design or quality. Curiosity is required and the rest can be learned. For scientific software, experience with real sequences is necessary."),
         ("I do not have a degree.", "We ask to see work, not certificates. The exception is any role in which the law requires a qualification."),
         ("How does selection work?", "Every step, including how long it takes and what we look at, is described under [how we hire](/careers/how-we-hire).")),
   index([("How we work", "/careers/how-we-work", "Writing, focus, meetings and the shape of an ordinary week"), ("How we hire", "/careers/how-we-hire", "The four steps from first message to offer"), ("Early careers", "/careers/early-careers", "Internships, theses and first jobs"), ("Open roles", "/careers/open-roles", "Current vacancies"), ("Recruitment fraud", "/careers/recruitment-fraud", "How to recognise a message that is not from us"), ("Candidate privacy", "/legal/candidate-privacy", "What happens to your data when you apply")], "More about working here"),
   pair(("How we work", "/careers/how-we-work", "own-lobby", "sage"), ("How we hire", "/careers/how-we-hire", "corridor", "stone")))


SCENE = {"Engineering": "own-lobby", "Scientific software": "helix", "Design": "droplets-dark", "Quality": "droplets-amber", "Documentation": "own-facade", "Localisation": "own-node"}


def role(path, name, desc, photo, h, ld, rows, day, look, notfor, nxt):
    co(path, name, f"Careers in {name}", desc, photo, opening(h), bleed(photo), lead(ld), triple(*rows, h="What the work consists of"), scene(SCENE[name]),
       numbered("A piece of work from start to finish", *day, tone="stone"),
       opens("How to tell whether it suits you", *look), text("It is probably not for you if", notfor, "stone"), pair(*nxt))


role("/careers/engineering", "Engineering", "Engineering work at SPILHENST: a C++ and Qt desktop application, a circular sequence model, file formats and performance.", "wafer-grid",
     "Write the code that other certainty rests on.", "Our application is a native program in C++ and Qt. Under the interface sits a model of the molecule that must never be wrong. Around it is everything that people see. You could spend a career in either half.",
     [("The core", "A model of circular and linear molecules", "Positions, strands, topology and annotations, together with the edits that must keep all four consistent. It is small, heavily tested and deliberately boring to read."),
      ("The views", "Drawing that stays fast", "Maps, paired strands, charts and tables that redraw while a hand is still moving. You will care about milliseconds, and about what a font does at eleven pixels."),
      ("The files", "Formats that outlive us", "Reading what others wrote, including what they wrote incorrectly. Writing files that will still open in ten years. Reporting honestly on anything that could not be kept."),
      ("The build", "From source to a signed installer", "Reproducible builds, automated tests, few dependencies and a release that can be made on a calm afternoon.")],
     [("Read", "Understand the page.", "A task starts as one page of prose. You question it before you accept it. Often the best contribution is to discover that a simpler problem is hiding inside.", "surface-black", None),
      ("Test", "Fail on purpose.", "You write the test that describes the finished behaviour, including what happens around the origin, and you watch it fail for the right reason.", "objective", None),
      ("Build", "Make it work, then make it plain.", "The first version proves that it can be done. The second is the one we keep.", "wafer", None),
      ("Explain", "Leave a trail.", "You describe the change for the person whose result might be different, and for the person who will maintain your code.", "lightbox", None)],
     [("You enjoy boundaries", "Off-by-one errors interest you more than they annoy you. You have opinions about where a circle begins."),
      ("You measure before you optimise", "You have been wrong about performance often enough to reach for a profiler first."),
      ("You know C++ well, or something equally strict", "We work in C++17. If you come from Rust, Ada or careful C, the language can be learned. The caution cannot."),
      ("You can delete your own code", "You are proud of the change that removed four hundred lines.")],
     """You want to work mainly on web services, or you like to replace the foundations once a year. We change slowly at the bottom so that we can move quickly at the top.

     You also might not enjoy it here if a long discussion about a single definition feels like wasted time. Those discussions are where most of our bugs are prevented.""",
     (("Scientific software", "/careers/scientific-software", "microscope-dark", "sage"), ("How we engineer", "/company/engineering", "racks", "stone")))

role("/careers/scientific-software", "Scientific software", "Scientific software roles at SPILHENST: turning published methods into dependable, documented calculations with stated limits.", "microscope-dark",
     "Turn a published method into something a stranger can rely on.", "Papers describe methods in the best light. Users meet them in the worst. The people in this role close the gap: they rebuild the method, look for the place where it stops being true and make sure the software says so.",
     [("Reading", "The original, including the supplement", "You trace a formula to its source, check the units and find out which conditions were quietly assumed. You are comfortable discovering that three popular tools copied the same typing error."),
      ("Reference implementations", "Slow, obvious and correct", "You write the version that anybody can verify by reading. The fast one is judged against it for ever."),
      ("Limits", "Where a method ends", "You describe the range in which a result means something and what the program should do outside it. Often the right behaviour is to decline."),
      ("Conversation", "Between bench and code", "You explain to engineers why a detail matters and to scientists why a shortcut is acceptable. Both sides have to believe you.")],
     [("Question", "What decision will this result support?", "A number without a decision behind it can wait. You find out who needs it and what they will do differently.", "window-silhouette", None),
      ("Source", "What is really known?", "You gather primary sources and write a short summary of where they agree, where they do not and what we will assume.", "glass-sphere", None),
      ("Model", "The plainest form that works.", "You choose the simplest method that supports the decision, and you write down what was left out.", "rings", None),
      ("Challenge", "Try to break it.", "You look for real records on which it gives the wrong answer. Each one becomes a test or a documented limit.", "colonies", None)],
     [("You have worked with real sequences", "You know from experience how strange an ordinary laboratory file can be."),
      ("You write code that others can read", "The language matters less than clarity. Most reference work can be done in Python."),
      ("You are at ease with uncertainty", "You can say how sure you are and what would change your mind."),
      ("You credit people", "You know who had the idea first, and you say so without being asked.")],
     """You are looking for a pure research position with publication as the goal. We encourage publishing when there is something to say, but the product comes first.

     It is also not the right place if you prefer predictions to explanations. A method that nobody can interpret has to be much better than one that people can check before we will use it.""",
     (("Quality", "/careers/quality", "objective", "sage"), ("Scientific standards", "/company/scientific-standards", "glass-sphere", "stone")))

role("/careers/design", "Design", "Design roles at SPILHENST: interfaces for dense scientific information, typography, data graphics and accessibility.", "lightbox",
     "Make density feel like clarity.", "Our users look at more information in an hour than most interfaces show in a year. They do not want it simplified. They want it organised by somebody who took the trouble to understand it.",
     [("Views", "From question to layout", "You begin with the question that a view must answer and work toward the arrangement that answers it fastest."),
      ("Data graphics", "Maps, strands and charts", "You decide what a line weight means and when a label may be dropped. Here a drawing error is a factual error."),
      ("Type and language", "Five scripts, one voice", "You make a system of type that survives German compounds and Japanese line heights, and you write most of the labels yourself."),
      ("Access", "Usable by more people than you imagined", "Keyboard, contrast, magnification, screen readers. This is part of the work from the first sketch, because the current build has a lot of ground to make up.")],
     [("Watch", "Sit beside someone who is working.", "You learn more from a person muttering at a screen than from a survey. You take notes on the muttering.", "window-silhouette", None),
      ("Sketch", "Ten bad ideas before lunch.", "Quick, cheap and in the real data from the start. Placeholder text hides every interesting problem.", "wave-lines", None),
      ("Prove", "Put it in front of a tired expert.", "If they find the answer without a hint, it works. If they praise the colours, it does not.", "lightbox", None),
      ("Finish", "Stay until it ships.", "You review the built version, adjust the last two pixels and write the rule that will spare the next person from doing the same.", "wafer", None)],
     [("You can design a table", "And you find that more satisfying than designing a landing page."),
      ("You write", "Labels, errors and empty states are half of the interface, and you have strong feelings about them."),
      ("You are curious about the subject", "You do not have to know the biology. You have to want to."),
      ("You show unfinished work", "Early enough for someone to stop you.")],
     """You measure your work by how it looks in a portfolio. Our best improvements are invisible in a still image.

     It will also be frustrating if you expect to redefine the visual style regularly. The [system](/company/design) is strict on purpose. The freedom is in what you do with the information.""",
     (("Design at SPILHENST", "/company/design", "wave-lines", "sage"), ("Documentation", "/careers/documentation", "glass-rods", "stone")))

role("/careers/quality", "Quality", "Quality roles at SPILHENST: test design, reference data, conservation checks and the authority to stop a release.", "objective",
     "Find the wrong answer that looks right.", "A crash announces itself. A plausible mistake travels into a notebook, a thesis and a grant application. This role exists to catch the second kind, and it carries the authority to stop a release.",
     [("Test design", "Cases with teeth", "You choose the inputs that a hurried author would forget: the empty file, the feature that covers everything, the edit at the last position."),
      ("Invariants", "Truths that need no answer key", "You look for properties that must hold for every input, then let a machine try a million of them overnight."),
      ("Reference data", "A collection worth publishing", "You curate public records and document why each is there. One day other people will test their software with your collection."),
      ("Release", "The last signature", "You decide whether a version goes out. Nobody can overrule a well-founded no with a date.")],
     [("Suspect", "Ask what could be quietly wrong.", "Before running anything you list the ways a result could be false and still look convincing.", "surface-black", None),
      ("Isolate", "Shrink the case.", "A fault in a large file becomes a fault in twelve characters. By that time the cause is usually visible.", "own-rotor", None),
      ("Grade", "Judge by consequence.", "How many people, how bad, and would they notice? The third question matters most.", "objective", None),
      ("Close", "Make it impossible to repeat.", "The case becomes a permanent test, and if a class of errors is behind it, you propose the change that removes the class.", "own-node", None)],
     [("You are polite and relentless", "You can deliver bad news without making enemies, and you will deliver it again if it was not heard."),
      ("You can program", "Well enough to build your own tools, because nobody else is going to build the ones you need."),
      ("You think in consequences", "You care less about the number of faults than about what the worst one could do."),
      ("You keep records", "Six months later you can show what was tested, on which version and with what result.")],
     """You think of testing as following a script. There will be scripts. You will be the person who writes them, and mostly the person who asks what they fail to cover.

     It is also a poor fit if you dislike being the reason that something is late. It happens, and we consider it part of the service.""",
     (("How we verify", "/company/quality", "own-chrom", "sage"), ("Engineering", "/careers/engineering", "wafer-grid", "stone")))

role("/careers/documentation", "Documentation", "Documentation roles at SPILHENST: user guides, method notes, release notes and error messages for scientific software.", "glass-rods",
     "Write the explanation that ends the search.", "People open documentation in the middle of something, slightly annoyed. The best page answers the question, shows the reason and lets them go. Writing it takes longer than anyone expects, and we plan for that.",
     [("Guides", "One task, one page", "Written from the reader's side, tested by somebody who has never done the task, and updated in the same change as the feature."),
      ("Method notes", "How a number is made", "For every calculation there is a note: the formula, the source, the assumptions and the limits. You will become the most demanding reader our scientists have."),
      ("Release notes", "What could change for you", "You translate a list of changes into consequences and put the uncomfortable one first."),
      ("Messages", "The shortest documents we publish", "An error message should say what happened, what it means and what to do. You own all of them.")],
     [("Ask", "What is the reader trying to do?", "You collect the words that people use when they are stuck. Those words become the headings.", "window-silhouette", None),
      ("Do", "Perform the task yourself.", "On the real version, with a real file, writing down each hesitation. A hesitation is either a missing sentence or a design fault.", "own-sequencer", None),
      ("Cut", "Remove everything that does not help.", "Background moves to its own page. Reassurance goes entirely.", "surface-black", None),
      ("Watch", "Hand it over and say nothing.", "You sit on your hands while somebody follows the page. Wherever they stop, you rewrite.", "glass-rods", None)],
     [("You write plainly about hard things", "Send us a page you are proud of. The subject does not matter."),
      ("You ask the question again", "You are not embarrassed to say that you still do not understand, because the reader will not either."),
      ("You know your way around text tools", "Our documentation lives next to the code and goes through the same review."),
      ("You notice contradictions", "Two pages that disagree bother you until they do not.")],
     """You prefer to receive finished information and polish it. Here the writer is present when the thing is being decided, and often changes it.

     It also will not suit you if you like to be entertaining in a manual. Personality has a place on this website and very little of one in an error message.""",
     (("Localisation", "/careers/localisation", "window-silhouette", "sage"), ("Design", "/careers/design", "lightbox", "stone")))

role("/careers/localisation", "Localisation", "Localisation roles at SPILHENST: terminology and interface translation for scientific software in five languages.", "window-silhouette",
     "Keep the meaning intact when the words change.", "A wrong term in a scientific interface is worse than a missing one. This role looks after the language of the product in English, Czech, German, Japanese and Chinese, and whatever comes after them.",
     [("Terminology", "The glossary is the product", "Each concept has one definition and one approved term per language, with a source. When the field changes its mind, you notice first."),
      ("Review in place", "Words on the actual screen", "You read translations where they will live and check that they fit, make sense beside their neighbours and break lines in decent places."),
      ("Coordination", "Specialists who know the bench", "You work with reviewers who use the vocabulary every day and you protect their time with well-prepared questions."),
      ("Engineering contact", "Plurals, units and order", "You help developers avoid building sentences out of fragments, which works in English and nowhere else.")],
     [("Collect", "Gather new wording early.", "You see text while a feature is still being designed, when a confusing English sentence can be repaired at its source.", "wave-lines", None),
      ("Clarify", "Add context.", "Each phrase gets a note about where it appears and what it means. Half of all translation errors are questions that nobody asked.", "glass-sphere", None),
      ("Review", "Check with a practitioner.", "A person who works in the field reads the result aloud. Awkwardness is audible.", "window-silhouette", None),
      ("Release", "All languages together.", "You confirm that every supported language is complete, or that the gap is clearly marked.", "rings", None)],
     [("You are a native-level writer in one of our languages", "And you read scientific English without effort."),
      ("You enjoy a good argument about a noun", "With references."),
      ("You are organised", "Several languages and one release date leave little room for improvisation."),
      ("You know what you do not know", "And whom to ask about it.")],
     """You translate best with complete freedom. Interface text is short, constrained and repeated, and consistency beats elegance.

     It is also not the right role if you would like to leave terminology to a machine. We use tools to find candidates. A person who understands the subject makes the choice.""",
     (("Languages", "/company/languages", "rings", "sage"), ("Documentation", "/careers/documentation", "glass-rods", "stone")))

co("/careers/how-we-work", "How we work", "How We Work", "The working habits of SPILHENST: written decisions, protected time, few meetings, honest estimates and credit where it is due.", "own-lobby",
   opening("An ordinary week, described without decoration.", "black"), bleed("own-lobby"),
   lead("Every company page promises trust and flexibility. We would sooner describe habits, because you can check a habit on your second day. These are the ones we are setting up for the development phase that starts in January 2027.", "black"),
   triple(("Writing before meeting", "The page comes first", "Proposals are written and read before they are discussed. It is slower on Monday and much faster by Thursday. A meeting without a page to discuss is moved."),
          ("Protected time", "Mornings belong to the work", "No internal meetings before noon. If you need somebody, you write, and they answer when they surface."),
          ("Estimates", "A range with a reason", "We ask how long something will take and what could make that wrong. Nobody is held to a guess, and everybody is expected to say early when a guess has failed."),
          ("Mistakes", "Described, not performed", "When something breaks we write down what happened, what made it possible and what we will change. The document contains no names. Apologies are welcome and not required."),
          ("Credit", "Your name stays on it", "Release notes, method notes and articles name the people who did the work. If you leave, your name stays."),
          ("Rest", "Leave is taken", "Unused leave is a planning failure and we treat it as one. Nobody is contacted on holiday unless something is on fire and only they know where the water is."), tone="black"),
   scene("own-campus", tone="black"),
   numbers("The week in three figures",
           (0, "", "Meetings before noon", "Mornings are kept for the work. Whoever needs an answer writes, and reads it at lunch."),
           (1, "page", "Before anything is discussed", "The proposal is written and read first. A meeting without one is moved to another day."),
           (3, "sentences", "From everyone on Monday", "What matters this week, what might block it and who is needed. Reading them all takes five minutes."),
           intro="Three habits that can be counted, planned for the phase that begins in January 2027."),
   numbered("Five days",
            ("Monday", "Decide what would make it a good week.", "Each person writes three sentences: what matters this week, what might block it and who is needed. Reading everyone's takes five minutes.", "corridor", None),
            ("Tuesday", "Work.", "No recurring meetings. The best day of the week by common consent.", "wafer-grid", None),
            ("Wednesday", "Read each other.", "A day with extra room for reviews and proposals. Reading somebody's work properly is counted as work.", "lightbox", None),
            ("Thursday", "Try it.", "We use our own software on a task from the real world and note everything that irritated us.", "own-sequencer", None),
            ("Friday", "Finish or hand over.", "Loose ends are closed or written down. Nothing is released on a Friday.", "own-facade", None), tone="stone", intro="This is the rhythm we are setting up for the development phase that begins in January 2027. We expect to adjust it, and we will change this page when we do."),
   opens("Practical matters",
         ("Is the work remote?", "Most of it can be. Each role description will state where you can live, which hours need to overlap and how often we meet in person."),
         ("Which language do you work in?", "Czech and English. Everything written for the product is in English."),
         ("What equipment do I get?", "What the work needs. You choose within a sensible budget and we do not hand out leftovers."),
         ("Do you support learning?", "Yes: books, courses and time to use them, agreed with you and written into your plan so that they do not lose to the next deadline."), tone="black"),
   pair(("How we hire", "/careers/how-we-hire", "corridor", "sage"), ("Open roles", "/careers/open-roles", "own-quantum", "stone")))

co("/careers/how-we-hire", "How we hire", "How We Hire", "The SPILHENST hiring process in four steps: application, conversation, paid work sample and decision, with timing and what we look at.", "corridor",
   opening("Four steps, no riddles."), bleed("corridor"),
   lead("Hiring is the only product that most people ever see from a company. We would like ours to be well made: short, predictable and respectful of the fact that you have a life."),
   numbered("From first message to offer",
            ("Apply", "Send one page and one example.", "Tell us which role, why it suits you and what you would want to change about our work. Add one thing you made and are willing to discuss. We do not need a cover letter, a photograph, your age or your family situation, and we ask you not to include them.", "glass-rods", None),
            ("Talk", "Forty-five minutes, both directions.", "A conversation about real work. You receive the topics in advance. Half of the time is for your questions, and it counts against us and not against you if there are none.", "window-silhouette", None),
            ("Work", "A paid sample, up to one day.", "A task close to what you would really do, at a time of your choosing. You are paid for it at a rate agreed beforehand, whatever the outcome. We never use the result in our product.", "own-sequencer", None),
            ("Decide", "An answer with reasons.", "You hear from us within ten working days of the last step. An offer comes in writing with the salary, the terms and enough time to think. A refusal comes with a reason if you want one.", "corridor", None), tone="stone"),
   numbers("How much of your time we ask for",
           (45, "minutes", "For the conversation", "With the topics sent in advance and half of the time reserved for your questions."),
           (1, "day", "For the work sample, at the most", "It is paid at a rate agreed beforehand, whatever the outcome."),
           (10, "working days", "Until you hear from us", "Counted from the last step, with a reason if you would like one.")),
   scene("own-facade", tone="black"),
   triple(("What we look at", "Evidence of care", "How you handled something difficult, what you noticed, what you left out and how you talk about the people you worked with."),
          ("What we ignore", "Signals that prove nothing", "The name of your university, gaps in your history, the number of years you have used a tool and whether you do this in your spare time as well."),
          ("Fairness", "Same steps, same questions", "Everyone who applies for a role goes through the same process and is judged by criteria written before the first application is opened."),
          ("Adjustments", "Tell us what you need", "More time, written questions, a different format, an interpreter. You do not have to explain why, and it does not influence the decision."),
          ("Salary", "Stated at the beginning", "Every vacancy names a range. We will not ask what you earn now.")),
   opens("Questions candidates ask",
         ("May I use AI tools in the work sample?", "Tell us what you used and for what. We are interested in your judgement, so be ready to explain every line of the result."),
         ("Can I apply again?", "Yes. If we suggested something to work on, six months is a sensible gap."),
         ("What happens to my data?", "It is used for this selection and deleted afterwards, unless you ask us to keep it. The details are in the [candidate privacy notice](/legal/candidate-privacy)."),
         ("I received an offer that looks odd.", "Read [recruitment fraud](/careers/recruitment-fraud). We never ask candidates for money and we never make an offer without a conversation.")),
   pair(("Open roles", "/careers/open-roles", "own-quantum", "sage"), ("How we work", "/careers/how-we-work", "own-lobby", "stone")))

co("/careers/early-careers", "Early careers", "Early Careers", "Internships, student theses and first jobs at SPILHENST: what they involve, who supports you and how to propose a topic.", "own-sequencer",
   opening("Start with a real problem and somebody who will read your answer."), bleed("own-sequencer"),
   lead("Early work is usually either busywork or being thrown into deep water. There is a third way: a small, complete problem that matters, and a person who has time for you."),
   numbered("What to expect",
            ("Ownership", "Something with your name on it.", "Each placement has one question that belongs to you. It is small enough to finish and real enough for the answer to change what we do.", "own-vessel", None),
            ("Guidance", "One person, every week.", "You have a named supervisor and an hour a week that does not get cancelled. Between those hours you may ask anything in writing.", "window-silhouette", None),
            ("Craft", "Your work is reviewed properly.", "You will receive more comments than you expect. They are about the work. By the end you will be writing them for others.", "lightbox", None),
            ("Record", "You leave with proof.", "A written summary, a reference that describes what you actually did and, where possible, work that you can show in public.", "glass-rods", None), tone="stone"),
   programmes(("sand", "Internships", "Two to six months, paid", "For students in computing, biology, design or languages.", "Interns are paid. We do not offer unpaid placements, and an exciting topic is no excuse for one. Placements are announced with the other vacancies.", ("See open roles", "/careers/open-roles")),
              ("stone", "Theses", "Your degree, a shared question", "We can suggest a topic or listen to yours.", "Your university sets the academic requirements. We provide a problem, access to people and an honest opinion. You own your thesis.", ("Propose a topic", "/contact")),
              ("sage", "First jobs", "The same process, a different yardstick", "We do not expect experience you could not have had.", "We look at how you learn, how you handle being wrong and whether you finish things. The four steps are the same for everybody.", ("Read how we hire", "/careers/how-we-hire"))),
   opens("Topics that would interest us",
         ("Reading old files", "How do annotated sequence files differ between the programs that write them, and what is lost on a round trip?"),
         ("Drawing crowded circles", "How should labels be placed when forty features want the same quarter of a map?"),
         ("Explaining uncertainty", "How do experienced readers interpret an approximate value, and which wording makes them check it?"),
         ("Access for screen reader users", "What does a circular map sound like? There is little published work on this and we would like to see more."),
         ("Your own idea", "One paragraph is enough. Tell us the question, why it is open and how you would know that you had answered it."), intro="None of these is reserved. They are examples of the size and kind of question that works."),
   text("How to get in touch", """Placements are announced under [open roles](/careers/open-roles). Thesis proposals can be sent at any time to the address on the [contact page](/contact) with the subject line Thesis. Please include the name of your programme and the dates that you have to respect.

   We answer every proposal. If we cannot supervise it well, we will say so, because a neglected student is worse than a declined one.""", "stone"),
   pair(("Education", "/company/education", "own-chrom", "sage"), ("How we hire", "/careers/how-we-hire", "corridor", "stone")))

co("/careers/open-roles", "Open roles", "Open Roles", "Current vacancies at SPILHENST. The page is kept up to date and says so plainly when nothing is open.", "own-quantum",
   counted("Open roles", 0, "Open roles at the moment"),
   lead("We publish a vacancy when there is a budget, a task and a person ready to work with you. At present there is none. The next phase of development begins on 1 January 2027, and roles that follow from it will appear here first.", "black"),
   scene("own-facade", tone="black"),
   index([(n, h, l) for n, h, l, p in ROLES], "The kinds of work we expect to need"),
   opens("While you wait",
         ("May I send an application anyway?", "You may introduce yourself in one page. We read introductions and keep them for six months if you agree to that in the message. We cannot promise a reply that says more than thank you."),
         ("Will you publish vacancies elsewhere?", "Perhaps, but every genuine vacancy will also be on this page. If you see a SPILHENST vacancy that is not listed here, please read [recruitment fraud](/careers/recruitment-fraud)."),
         ("What will a vacancy contain?", "The task, the salary range, the place and hours, the name of the person you would work with, the closing date and the criteria for the decision."), tone="black"),
   text("Why we show an empty list", """Many companies keep permanent advertisements open in order to collect applications. It makes them look busy and wastes the time of everyone who replies. We think that an empty list is more useful to you than a false one.""", "stone"),
   pair(("Careers", "/careers", "window-silhouette", "sage"), ("Early careers", "/careers/early-careers", "own-sequencer", "stone")))

co("/careers/recruitment-fraud", "Recruitment fraud", "Recruitment Fraud", "How to recognise job offers that misuse the name SPILHENST, what we never ask candidates to do and what to do if you were contacted.", "surface-black",
   opening("If someone asks you to pay for a job with us, it is not us.", "black"), bleed("surface-black"),
   lead("Criminals borrow the names of real companies to collect money and identity documents from people looking for work. This page lets you check a message in two minutes.", "black"),
   triple(("We never ask for money", "Not for training, equipment, visas or checks", "No fee, no deposit, no purchase that will be refunded later. There is no exception to this."),
          ("We never hire without talking to you", "An offer follows a conversation", "Nobody receives an offer after a text chat or a form. The real steps are described under [how we hire](/careers/how-we-hire)."),
          ("We never ask for documents early", "No passport scans, no bank details", "Identity and payment details are needed only after a written contract has been agreed."),
          ("We list every vacancy here", "One place to check", "If the role is not under [open roles](/careers/open-roles), it does not exist.")),
   scene("racks-panel"),
   opens("If you have received a suspicious message",
         ("Do not reply or click", "A reply confirms that your address works. Links may lead to copies of real websites."),
         ("Check the sender", "Look at the full address and not only at the displayed name. Genuine messages come from the domain shown on our [contact page](/contact)."),
         ("Tell us", "Forward the message to our contact address with the subject line Fraud. We cannot recover money, but we can warn others and report the sender."),
         ("If you have already paid or sent documents", "Contact your bank immediately and report the matter to the police. In the Czech Republic call 158. If you sent an identity document, ask the authority that issued it how to block it."), tone="black"),
   text("What we do about it", """We report false accounts and websites to the services that host them and keep a record of the reports we receive. We cannot prevent somebody from using our name, so the most effective protection is a public page that a careful person can find. If you found it, please pass it on.""", "stone"),
   pair(("Open roles", "/careers/open-roles", "own-quantum", "sage"), ("Contact", "/contact", "corridor", "stone")))
