"""The closing call of each company page: one band, one thing to do. Pages that end in programmes have theirs already."""
from kit import *

CALLS = {
 "/company": ("Work with us early", "We are looking for groups whose constructs the current tools handle badly.", ("Read about partnerships", "/company/partnerships"),
              ["A group that inherits constructs from others", "A group that builds in series", "A group that teaches"], "Three kinds of groups would help us the most in the first year."),
 "/company/principles": ("Caught us breaking one?", "Name the principle and the page. That is the most useful form a complaint can take.", ("Write to us", "/contact")),
 "/company/commitments": ("Quote the line back to us", "If a first answer does not settle it, there is a procedure with steps and outside bodies.", ("Open a complaint", "/legal/complaints")),
 "/company/roadmap": ("Send us the awkward ones", "One concrete case moves the plan more than ten feature requests.", ("Write to us", "/contact"),
              ["A file that another program reads wrongly", "A construct that was painful to draw", "A format that nobody supports any more"], "Outside files matter most from the exchange stage onward."),
 "/company/engineering": ("Bring a file that breaks things", "The smallest example that shows a fault is worth more than a long description of it.", ("How to report a fault", "/contact/support")),
 "/company/quality": ("Found a wrong number?", "A result that looks right and is not goes ahead of everything else we are doing.", ("Report it", "/contact/support"),
              ["The version you were using", "The steps, in order", "The value you expected, and why"], "Three things let us begin at once."),
 "/company/design": ("Use the name and the mark", "The files are free to download for a talk, a course or an article.", ("Open the brand page", "/press/brand")),
 "/company/scientific-standards": ("Disagree with a number", "We answer with a correction or with an explanation, and we thank you for either.", ("Write to us", "/contact"),
              ["The page or view", "The value", "The source that you trust more"], "Please include three things."),
 "/company/sources": ("Repeat our numbers", "Every figure in the reference section was calculated from these four records.", ("Open the reference", "/reference")),
 "/company/languages": ("A word that sounds wrong?", "Tell us the language, the place where you saw it and the word you would use.", ("Suggest a term", "/contact")),
 "/company/releases": ("Read the manual first", "The documentation describes the current build, including what it does badly.", ("Open the documentation", "/docs")),
 "/company/suppliers": ("Offer your services", "One page is enough: what you do, for whom, and one example you are proud of.", ("Write to us", "/contact")),
 "/company/governance": ("Raise a concern", "Use the subject line Concern. Your name is shared only with those who need it.", ("Write to us", "/contact")),
 "/company/environment": ("Put us on the scale", "We weighed four of our own pages and published the result, including the part we are not happy with.", ("Read the measurement", "/newsroom/what-this-website-weighs")),
 "/company/open-source": ("Maintain something we use?", "If we have missed an obligation, a message from you is treated as urgent.", ("Write to us", "/contact")),
 "/company/at-a-glance": ("Take the short version", "Approved descriptions in one sentence, one paragraph and one page.", ("Copy the company text", "/press/company-text")),
 "/company/questions": ("Not answered here?", "The documentation goes deeper, and the support page explains how to ask so that the first reply is the useful one.", ("Open the documentation", "/docs"),
              [("First steps in the application", "/docs/first-steps"), ("Files and formats", "/docs/files"), ("What to do when something fails", "/docs/troubleshooting")], "Three pages that most questions lead to."),
 "/careers": ("See what is open", "Every genuine vacancy is on one page. When there is none, the page says so.", ("Open roles", "/careers/open-roles"),
              [("How we work", "/careers/how-we-work"), ("Early careers", "/careers/early-careers"), ("How to recognise a false offer", "/careers/recruitment-fraud")], "Worth reading before you write."),
 "/careers/how-we-work": ("Would this week suit you?", "Six kinds of work share it. Each has a page that also says whom it will not suit.", ("See the work", "/careers")),
 "/careers/how-we-hire": ("Received an odd offer?", "Nobody is hired without a conversation, and nobody is asked for money.", ("Check it in two minutes", "/careers/recruitment-fraud")),
 "/careers/early-careers": ("Bring your own question", "For a thesis, write about four months before you want to begin.", ("Propose a topic", "/contact")),
 "/careers/open-roles": ("Introduce yourself", "One page, in your own words. We keep it for six months if you agree to that in the message.", ("Write to us", "/contact")),
 "/careers/recruitment-fraud": ("Tell us about it", "Forward the message with the subject line Fraud. We warn others and report the sender.", ("Find our address", "/contact")),
 "/press": ("Deadline today?", "Put it in the first line of the message, and we will tell you honestly whether we can meet it.", ("Write to us", "/contact")),
 "/press/company-text": ("Need a picture to go with it?", "The wordmark, the helix and the colours, with the few rules that apply.", ("Open the brand page", "/press/brand")),
 "/press/brand": ("Take the wordmark", "White on transparent, 3104 by 200 pixels. It turns black on a light page with one line of CSS.", ("Download the PNG file", "/assets/img/logo.png")),
 "/press/media-policy": ("Quote us correctly", "Three approved descriptions that you may reprint without asking.", ("Open the company text", "/press/company-text")),
 "/contact": ("Found a security problem?", "It has its own route, so that a fault can be repaired before it is described in public.", ("Report it safely", "/trust/vulnerability-disclosure")),
 "/contact/support": ("Try this page first", "The most common difficulties are described with their causes and their remedies.", ("Open troubleshooting", "/docs/troubleshooting")),
}
for path, c in CALLS.items(): more(path, call(*c))

for name in ("engineering", "scientific-software", "design", "quality", "documentation", "localisation"):
    more(f"/careers/{name}", call("Next steps", "Current vacancies, if there are any, are on one page.", ("See open roles", "/careers/open-roles"),
         [("How we hire", "/careers/how-we-hire"), ("How we work", "/careers/how-we-work"), ("Early careers", "/careers/early-careers")], "What to read before you send anything."))
