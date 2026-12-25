from kit import *

more("/careers",
   numbered("The first ninety days",
            ("Day one", "You use the product before you read the code.", "A real task, a real file and a notebook for everything that confuses you. Those notes are the most valuable thing a newcomer can give us, and nobody can write them twice.", "window-silhouette", None),
            ("Week one", "You change something small and finish it.", "It may be a label, a test or a paragraph. The size does not matter. You travel the whole road once, from the page that describes the change to the note that announces it.", "glass-rods", None),
            ("Month one", "You own a question.", "Something that matters, that nobody else is working on, and that you can answer without asking permission at each step.", "wafer-grid", None),
            ("Month two", "You disagree with us in writing.", "By now you have seen something that we do badly. We ask every newcomer for one page about it, and we answer in the same form.", "lightbox", None),
            ("Month three", "We both decide.", "A conversation about whether this is the right place for you and whether you are the right person for the work. Neither answer should be a surprise by then.", "corridor", None), tone="stone", intro="Every kind of work begins in the same way."),
   tab("What we mean when we say it", ["We say", "We mean", "We do not mean"],
       [["Careful", "You check the result that agrees with your expectation as strictly as the one that does not", "Slow, or afraid to decide"], ["Direct", "You raise a problem with the person who can solve it, early and politely", "Rude"], ["Independent", "You move forward without instructions and say when you are stuck", "Alone"], ["Flexible", "You choose when you do your best work, within hours that we agree on", "Always available"], ["High standard", "We return work that is not finished, and we explain why", "Nothing is ever good enough"]], "Advertisements for jobs use words that can mean anything. These are our definitions.", "paper"),
   text("Equal treatment", """We decide on the basis of the work and of the ability to do it. Origin, sex, gender identity, age, disability, belief, sexual orientation, family situation and nationality are not criteria, and neither is an unusual path through life.

   Good intentions are not enough here, because everybody has them. So we use the same questions for every candidate, we write the criteria before we see the first application, and we ask you not to send information that we should not take into account.

   If you need an adjustment in order to show what you can do, ask for it. The answer is almost always yes, and it takes less effort than people fear.

   ## Pay

   Every vacancy states a salary range. Two people who do the same work at the same level are paid the same. How well somebody negotiates is not a skill that we need, except from those whose job it is.

   ## Working time

   We plan for a normal week. Work beyond it is an exception with a reason, an end date and time off in return. If it becomes a habit, the plan was wrong and not the people.

   ## Leaving

   People leave. We try to make it a good experience: an honest reference, credit for the work that remains, and an open door.""", "black"),
   opens("More questions from candidates",
         ("Do I have to move to the Czech Republic?", "Each vacancy will say where you can live. Employment across borders depends on tax and social insurance rules, so the answer may differ from one country to another."),
         ("Do you help with a work permit?", "If a role needs it and the law allows it, we will. We will tell you before the first conversation whether it is realistic."),
         ("Can I work part time?", "For most kinds of work, yes. Say so at the beginning so that we can plan the task around it."),
         ("Will I be able to publish or speak in public?", "Yes, about your own work and after a short check that nothing confidential is included. The check takes days and not months."),
         ("Can I contribute to other projects in my free time?", "Yes. We ask only that you do not build a direct competitor and that you tell us if there could be a conflict."),
         ("Do you use personality tests?", "No."), tone="black"))

FIRST = {
 "engineering": ("Insert a run of bases into a circular molecule. The insertion falls inside one feature, before another and exactly on the boundary of a third. What should happen to each of them, and what should the person see?", "There is no single correct answer for the boundary. We are interested in which cases you name, how you decide and how you would tell the user what you decided.",
                 [["Languages", "C++17 today. Python for tools and reference calculations"], ["Framework", "Qt 6: Core, Gui, Widgets"], ["Build", "CMake"], ["Data", "Readable text files"]]),
 "scientific-software": ("Two published formulas estimate the same property and differ by four degrees for a typical input. Both are widely cited. Which one should the software use, and what should it say?", "We look for the way you handle the disagreement. Do you check the conditions under which each was measured? Do you ask what the number will be used for? Do you consider showing both?",
                 [["Reading", "Original papers, supplements and corrections"], ["Writing", "Method notes of one to three pages"], ["Code", "Python for reference versions, some C++"], ["Data", "Public records and published measurements"]]),
 "design": ("A circular map has to show forty features on a laptop screen. Ten of them lie within one eighth of the circle. Sketch two solutions and say what each of them hides.", "Every solution hides something. The best answers say what it is and explain why that is the right thing to hide.",
                 [["Sketching", "Whatever you think in: paper, a vector program, code"], ["Prototypes", "With real sequences from the first day"], ["Type", "Five scripts, two families"], ["Standards", "WCAG 2.2 at level AA as the minimum"]]),
 "quality": ("You receive a program that calculates the fragments of a cut molecule. You have no list of correct answers and one hour. What do you do?", "A good answer finds properties that must hold without knowing the result. The sum of the fragments is the first. We would like to hear the next four.",
                 [["Tests", "Known answers, properties, boundaries, regressions"], ["Code", "Python and enough C++ to read what you are testing"], ["Records", "Public sequences, documented one by one"], ["Authority", "The right to stop a release"]]),
 "documentation": ("Explain in 120 words why the first position of a circular molecule is a convention. The reader is a student, and it is late in the evening.", "We look at what you leave out, whether the example comes before the definition and whether we want to read the second sentence.",
                 [["Forms", "Guides, method notes, release notes, messages"], ["Tools", "Text files, version control"], ["Language", "English, reviewed by readers for whom it is not the first language"], ["Measure", "Whether the reader can do the task"]]),
 "localisation": ("The English interface contains the word *feature* in three meanings. Suggest how to handle it in your language, with reasons and a source.", "There may be three different translations. We want to see how you find out what specialists say and what you do when the sources disagree.",
                 [["Languages", "English, Czech, German, Japanese, Chinese"], ["Work", "Glossary, review on the screen, questions to specialists"], ["Rules", "Whole sentences, never fragments"], ["Tools", "Translation memory, used with caution"]]),
}
MONTHS = {
 "engineering": (("Repair", "You mend small faults across the whole program, which is the fastest way to learn where everything lives."),
                 ("Take over", "One part of the model is yours, together with its tests."),
                 ("Propose", "You suggest a change to that part and carry it through to the release note."), "somebody asks you about a piece of code that you did not write."),
 "scientific-software": (("Repeat", "You redo one of our existing calculations from the original source, without looking at our code, and compare."),
                 ("Describe", "You write a method note for something that lacks one."),
                 ("Challenge", "You suggest a limit that we ought to publish, or show that a published one is too strict."), "you have proved us wrong and it felt normal."),
 "design": (("Watch", "You see people use the current build and write down what happens, without suggesting anything."),
                 ("Redesign", "One small view is yours from beginning to end, including its empty state and its errors."),
                 ("Change a rule", "You alter one rule of the design system and update everything that depends on it."), "a person uses your view and does not mention it."),
 "quality": (("Collect", "Every known fault, every awkward file, every assumption that is written nowhere."),
                 ("Automate", "You take over the checks that a person is still doing by hand."),
                 ("Draw the line", "You describe the condition under which you would stop a release, and we sign it."), "somebody asks for your opinion before writing the code."),
 "documentation": (("Perform", "You carry out every task in the product and note where you had to guess."),
                 ("Rewrite", "The ten error messages that people see most often."),
                 ("Hand over", "You write a guide from beginning to end and watch a stranger follow it."), "a feature is changed because it was too hard to explain."),
 "localisation": (("Read", "The interface in your language, from the first screen to the last. You mark everything that sounds translated."),
                 ("Repair", "You mend the glossary and discuss the disputed terms with two specialists."),
                 ("Carry through", "You take a new feature through all five languages."), "a user is surprised to learn that the original was in English."),
}
for k, (q, w, t) in FIRST.items():
    more(f"/careers/{k}",
       text("A question of the kind we would ask", f"""> {q}

       {w}

       You would receive a question like this before the conversation and not during it. We are not interested in how you think under pressure on a subject you have not seen before, because the work never looks like that.""", "black"),
       tab("Tools and materials", ["Area", "What we use"], t, "None of them is a condition. We expect you to learn what you do not know and to tell us what we should be using.", "paper"),
       steps("The first three months in this role", *MONTHS[k][:3], tone="black", after="You will know that it is going well when " + MONTHS[k][3]))

more("/careers/early-careers",
   tab("An internship of twelve weeks", ["Weeks", "What happens", "What you will have at the end"],
       [["1", "You use the product, meet the people and read about your question", "A list of everything that confused you"], ["2 and 3", "You describe the question in one page and agree on what an answer would look like", "A plan that you helped to write"], ["4 to 6", "First attempt. It usually fails, and it is planned that way", "A clear idea of why the simple solution is not enough"], ["7 to 9", "Second attempt, with weekly reviews", "Something that works in the ordinary case"], ["10 and 11", "Difficult cases, tests and an explanation", "Something that another person can use"], ["12", "You present it and hand it over", "A written summary, a reference and an honest conversation"]], "The length varies. The order does not.", "paper"),
   scene("pipette-tray"),
   text("What we expect from you", """Curiosity that survives the third week. The beginning is interesting for everyone. We look for people who are still interested when it becomes tedious.

   Questions. If you have been stuck for longer than an hour, ask. The person who answers was stuck in the same place once, and has probably forgotten how it felt.

   Notes. Write down what you tried, including what did not work. It is useful to you, to the next person and to the reference that we will write.

   Honesty about time. University comes first in the examination period. Tell us when it is, and we will plan around it.

   ## What we do not expect

   Experience with our tools. A finished opinion about your future. A project in your free time that proves your passion. Quick answers.

   ## What you should expect from us

   A task that was prepared before you came. A desk or a computer that works on the first day. A supervisor who has reserved the time. Payment on time. If any of these is missing, you are entitled to say so, and we would like you to.""", "black"),
   opens("Frequently asked questions",
         ("Am I eligible if I am not studying computer science?", "Yes. We need people from biology, design, languages and other fields. Say what you can do and what you would like to learn."),
         ("Is there a minimum grade?", "No. If your grades are poor for a reason that you would like to explain, one sentence is enough."),
         ("Can I combine an internship with a thesis?", "Often, if your university agrees. Start the conversation early, because its deadlines are stricter than ours."),
         ("Who owns what I make?", "Work done as an employee or intern belongs to the company under the contract. A thesis belongs to you, under the rules of your university. We settle the boundary in writing before you start."),
         ("Can an internship turn into a job?", "It can, if there is a role and both sides want it. We will not hint at an offer that does not exist."),
         ("Can I do it remotely?", "Partly. We have found no good replacement for sitting next to somebody in the first weeks, so we will plan some time together."),
         ("When should I apply?", "When a placement is announced under [open roles](/careers/open-roles). For a thesis, about four months before you want to start."),
         ("I am still at secondary school.", "Write to us if you have a question about the field. We cannot employ you yet, but we can answer.")),
   triple(("For parents", "A few plain facts", "Placements are paid and based on a written contract. We do not ask applicants for money, and we do not ask for copies of documents by email. If somebody does so in our name, read [recruitment fraud](/careers/recruitment-fraud)."),
          ("For universities", "A partner who reads the rules", "We respect your requirements for supervision, examination and publication. A thesis will not be delayed because we would like to keep something confidential. If confidentiality could be a problem, we choose a different topic."),
          ("For supervisors", "Two people, one student", "Before a thesis starts, we speak with the academic supervisor for half an hour. It prevents most of the misunderstandings that students otherwise have to solve on their own.")))

more("/careers/how-we-work",
   tab("Where things are written", ["Kind", "Where it belongs", "How long it is valid"],
       [["A question", "A message to one person or to a group", "Until it is answered"], ["A proposal", "One page, open to everyone", "Until it is decided"], ["A decision", "The decision record, with the reason", "Until another decision replaces it"], ["Knowledge", "The documentation next to the product", "Until the product changes"], ["A joke", "Anywhere", "Not for long"]], "Most confusion in a company comes from a decision that lives in a chat.", "black"),
   text("How we disagree", """Disagreement is cheap on Monday and expensive in the week of the release. So we ask for it early, and we try to make it easy.

   First, repeat the other person's position in words that they accept. Half of all disagreements end here, because there was none.

   Then say what would change your mind. If the answer is nothing, it is a matter of taste, and the person who has to live with the result decides.

   If two people cannot settle it within a day, a third decides on the basis of the written arguments. Whoever loses supports the decision, and may write *I still think that this is wrong* below it. We have a look at those sentences when the review date comes.

   ## Working across distance

   Whatever is decided in a room is written down before people leave it. Somebody who was not there must be able to understand the decision without asking.

   We do not expect immediate answers. If something really cannot wait, use the telephone. This happens less often than you would think.""", "stone"))

more("/careers/how-we-hire",
   tab("What we assess, and when", ["Criterion", "Application", "Conversation", "Work sample"],
       [["Care for detail", "Yes", "", "Yes"], ["Clear writing", "Yes", "", "Yes"], ["Knowledge of the field", "", "Yes", "Yes"], ["Dealing with uncertainty", "", "Yes", "Yes"], ["Working with others", "", "Yes", ""], ["Interest in the subject", "Yes", "Yes", ""]], "Each criterion is assessed at least once, and the most important ones twice. For each vacancy we publish the weights.", "paper"),
   text("What a good application looks like", """It is short. It names one thing about our work that you think is wrong or missing, and says what you would do about it. We learn more from this paragraph than from two pages of experience.

   It contains one example. A piece of code, a document, a drawing, a report, a repaired machine. Tell us what was difficult about it, what you would do differently today and which part was done by somebody else.

   It is written by you. It may contain mistakes in English. We are not testing your English, unless the role is about language.

   ## What the conversation is about

   You receive the topics at least two days in advance. They are usually these:

   1. A piece of work that you are proud of, in detail
   2. A piece of work that went wrong, and what you noticed too late
   3. One of our real problems, discussed together
   4. Your questions

   We do not ask where you see yourself in five years. We do not ask riddles. We do not ask you to write code on a whiteboard.

   ## After a refusal

   If you ask, you will receive two or three sentences with the actual reason. We do not hide behind the phrase that there were many strong candidates, even when there were.""", "black"))

more("/careers/open-roles",
   tab("When we expect to need whom", ["Stage of the roadmap", "Kind of work that grows with it"], [["Foundation", "Engineering and quality"], ["Exchange", "Scientific software and engineering"], ["Construction", "Design and scientific software"], ["Review", "Design and documentation"], ["Release", "Documentation and localisation"]], "This is an expectation and not a promise. The stages are described on the [roadmap](/company/roadmap).", "stone"))

more("/careers/recruitment-fraud",
   tab("How a false offer usually reads", ["What it says", "Why it is suspicious"],
       [["Congratulations, you have been selected", "You did not apply, or nobody has spoken to you"], ["The position is remote, the salary is high and no experience is needed", "The three rarely come together"], ["Please continue the interview in a messaging application", "It leaves no trace and hides the real sender"], ["Purchase the equipment from our approved supplier. We will refund you", "The supplier is the fraud"], ["Send a copy of your passport to prepare the contract", "A document is worth money to a criminal, and no contract exists yet"], ["Reply today, the place is about to be given to somebody else", "Haste prevents you from checking"], ["The address ends in something similar to ours", "One letter or one hyphen is enough to deceive"]], "One of these signs may be a coincidence. Two are not.", "stone"),
   steps("Check in two minutes",
         ("Type our address yourself", "Open this website from your own browser and not through a link in the message."),
         ("Look for the role", "Every genuine vacancy is under [open roles](/careers/open-roles). If it is not there, stop."),
         ("Compare the sender", "Read the full address, not only the name, and hold it against the one on our [contact page](/contact)."),
         ("Ask us", "If you still have doubts, write to us from a new message. A genuine recruiter will respect you for it."), tone="black"))

more("/press",
   tab("Ready answers to frequent questions", ["Question", "Answer you may quote"],
       [["What does SPILHENST do?", "It develops desktop software for working with circular DNA and RNA."], ["Is it a biotechnology company?", "No. It is a software company. It does not run a laboratory and does not produce genetic material."], ["Is it artificial intelligence?", "The application contains no built-in trained model. Its results come from written rules and formulas."], ["Does it analyse human DNA?", "It does not interpret the genomes of individuals and is not intended for diagnosis."], ["Is the product available?", "Not yet. The next phase of development starts on 1 January 2027."], ["How many people work there?", "The company does not publish this figure at present."], ["How is it financed?", "The company is independent. It will publish information about financing when there is something to publish."]], "You may use these sentences word for word and attribute them to SPILHENST.", "stone"))

more("/press/brand",
   tab("Common mistakes", ["Instead of", "Please use"], [["Spilhenst, spilhenst, SpilHenst", "SPILHENST"], ["The SPILHENST", "SPILHENST"], ["SPILHENST's software solution", "SPILHENST, or the SPILHENST application"], ["A logo on a busy photograph", "A logo on a calm area, or on black"], ["A logo with a shadow, a glow or an outline", "The file as it is"]], "None of them is a tragedy. All of them are easy to avoid.", "black"))

more("/contact",
   opens("Before you write",
         ("How quickly will I get an answer?", "We aim for five working days. Security reports are confirmed within three. If it takes longer, we made a mistake, and you are welcome to write again."),
         ("In which language can I write?", "In Czech or English. We will try to understand other languages, but the answer will be in one of these two."),
         ("Why is there no telephone number?", "Most questions need somebody to look something up. A message gives us time to answer properly. If a conversation makes more sense, we will suggest one."),
         ("Why is there no form?", "A form would send your message through another system and would need more information than your own email program does. You also keep a copy this way."),
         ("Can I visit you?", "By arrangement. Please write first and tell us the purpose of the visit."),
         ("I would like to sell you something.", "Read the [suppliers page](/company/suppliers). One page with the subject line Supplier is welcome. Repeated messages are not.")))

more("/contact/support",
   text("An example of a report we can act on", """**Subject:** Support: label in the wrong place on a small circle

   **Version:** as shown in the application, on Windows 11

   **Steps:** 1. Open a new project. 2. Paste a sequence of 60 bases. 3. Set the form to circular. 4. Add a feature from 50 to 58.

   **Expected:** The label appears next to the feature, near the top of the circle.

   **Result:** The label appears at the bottom, on the opposite side.

   **Consequence:** Annoying, not serious. I noticed because I use short sequences for teaching.

   ## Why this is a good report

   It can be repeated in one minute, the example is artificial and therefore not confidential, and the last line tells us how urgent it is. The author did not guess at the cause, which is considerate, because guesses send people in the wrong direction.

   ## If you cannot repeat it

   Tell us how often it happened, what you were doing beforehand and whether the file was large. Rare faults are found by comparing several reports. Yours may be the one that completes the picture.""", "black"))
