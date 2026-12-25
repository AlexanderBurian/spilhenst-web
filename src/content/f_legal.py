from kit import *
OP = "{{operator name}}"; AD = "{{registered address}}"; IC = "{{company ID}}"; M = f"[{SITE['email']}](mailto:{SITE['email']})"
WHO = f"""| Item | Detail |
   | Operator | {OP} |
   | Address | {AD} |
   | Company ID (IČO) | {IC} |
   | Email | {M} |"""


def law(path, name, title, desc, intro, body, photo=None):
    page(path, name, title, desc, f'<section class="plain-open on-paper"><h1>{esc(title)}</h1><p>{inline(intro)}</p></section>', doc(body, UPDATED),
         index([("All legal documents", "/legal", "Every document that applies to this website and to our software"), ("Contact", "/contact", "One address for questions and requests")], tone="paper"), photo=photo)


page("/legal", "Legal", "Legal", "All legal documents of SPILHENST: privacy, cookies, terms of use, legal notice, licence, trademarks, credits, rights and complaints.",
     opening("The documents that bind us, in language you can read."),
     index([("Legal notice", "/legal/notice", "Who operates this website and which authorities supervise it"), ("Terms of use", "/legal/terms", "The rules for using this website"), ("Privacy policy", "/legal/privacy", "Which personal data we process, why and for how long"), ("Cookies", "/legal/cookies", "Why this website does not use them"), ("Your data rights", "/legal/your-rights", "How to access, correct or delete your data"), ("Candidate privacy", "/legal/candidate-privacy", "What happens to the data of job applicants")], "Website and personal data", "paper"),
     index([("Software licence", "/legal/software-licence", "The principles on which the licence will be based"), ("Open source notices", "/legal/open-source", "Components and their licences"), ("Trademarks", "/legal/trademarks", "Use of the name and the mark"), ("Copyright", "/legal/copyright", "Use of our content and reporting an infringement"), ("Photo credits", "/legal/photo-credits", "Authors of the photographs"), ("Export control", "/legal/export-control", "Rules for transfers across borders")], "Software and content", "paper"),
     index([("Supplier code", "/legal/supplier-code", "What we expect from those we buy from"), ("Complaints", "/legal/complaints", "How to complain and where to turn next")], "Conduct", "paper"),
     text("How to read these documents", """We try to write law in ordinary sentences. If a summary elsewhere on the site differs from a document in this section, the document applies. Each one shows the date of its last change.

     The documents are written in English. Before anything is sold to consumers in the Czech Republic, a Czech version will be available, and for those consumers it will take precedence.""", "black"), photo="own-lobby", kind="collection")

law("/legal/notice", "Legal notice", "Legal Notice", "Identification of the operator of the SPILHENST website, contact details, register entry and supervisory authorities.",
    "Information about the operator, provided under section 435 of the Czech Civil Code and the Act on Certain Information Society Services.",
    f"""## Operator

   {WHO}
   | Register | {{{{entry in the trade or commercial register}}}} |
   | VAT number | {{{{VAT number, or a note that the operator is not registered for VAT}}}} |
   | Data mailbox | {{{{ID of the data mailbox, if there is one}}}} |

   The marked fields have to be completed before this website is made public.

   ## Responsibility for content

   The operator named above is responsible for the content of this website. We check it with care. If you find an error, write to us with the subject line Correction and we will correct it or explain why we disagree.

   ## Nature of the information

   The website describes software and general scientific facts. It is not medical, legal or professional advice. The descriptions of the software do not constitute an offer to conclude a contract.

   ## Supervisory authorities

   - Trade obligations: the trade licensing office responsible for the registered address
   - Consumer protection: [Czech Trade Inspection Authority](https://www.coi.gov.cz)
   - Personal data: [Office for Personal Data Protection](https://uoou.gov.cz)

   ## Links to other websites

   We link to other sites where they are useful. We have no influence on their content and are not responsible for it. If a link leads to something unlawful, tell us and we will remove it.

   ## Photographs

   Photographs come from independent authors named on the [photo credits](/legal/photo-credits) page. They do not show our premises, employees, products or results. Films and pictures of molecules, cells and buildings that we made ourselves are computer renderings, and the same applies to them.""")

law("/legal/privacy", "Privacy policy", "Privacy Policy", "How SPILHENST processes personal data: controller, purposes, legal grounds, recipients, retention periods and your rights under the GDPR.",
    "This policy explains what personal data we process, for what purpose, on what legal ground and for how long. A shorter version is on the [privacy page](/trust/privacy).",
    f"""## Who is responsible

   The controller of your personal data is the operator of this website.

   {WHO}

   We have not appointed a data protection officer, because the law does not require us to have one. Send all questions to the address above with the subject line Privacy.

   ## Visiting this website

   When your browser requests a page, the server of our hosting provider processes your IP address, the time of the request, the address of the page, the type of browser and the amount of data transferred.

   - **Purpose:** delivery of the page, security and the investigation of faults and attacks
   - **Legal ground:** our legitimate interest in the secure operation of the website, Article 6(1)(f) of the GDPR
   - **Retention:** {{{{number of days according to the hosting provider, at most 30}}}}, or longer if a record is needed to investigate a specific incident

   We do not combine these records with other data and do not use them to identify visitors. The website uses [no cookies](/legal/cookies), no analytics and no advertising.

   ## Writing to us

   If you send us a message, we process your address, your name if you give it, and the content.

   - **Purpose:** to answer and to deal with the matter
   - **Legal ground:** steps before entering into a contract or performance of a contract, Article 6(1)(b), or our legitimate interest in answering those who write to us, Article 6(1)(f)
   - **Retention:** for as long as the matter is open, and then for no more than three years, which corresponds to the general limitation period under Czech law

   Please do not send us health information, genetic data of identifiable people or other sensitive data. If we receive it without having asked, we delete it as soon as we notice.

   ## Support files

   A file attached to a report is used only to understand the fault. It is deleted when the report is closed. If we would like to keep a part of it as a test, we ask for your written permission first.

   ## Using the application

   The application contains no network functions and sends us no data. We are not the controller of personal data that you process with it on your own computer. You or your institution are.

   ## Job applicants and suppliers

   Job applicants will find their information in the [candidate privacy notice](/legal/candidate-privacy). With suppliers we process contact and payment details to perform the contract, Article 6(1)(b), and to meet accounting and tax duties, Article 6(1)(c). Accounting records are kept for the periods laid down by law.

   ## Who receives the data

   - Hosting provider: {{{{name and country}}}}
   - Email provider: {{{{name and country}}}}
   - Accountants and lawyers, to the extent necessary and bound by confidentiality
   - Public authorities, where the law requires it

   Processors act on our instructions under a written contract. We do not sell personal data.

   ## Transfers outside the European Economic Area

   We choose providers that process data within the European Economic Area. If a transfer elsewhere is unavoidable, it will rest on an adequacy decision of the European Commission or on standard contractual clauses, and the provider will be named above.

   ## Automated decisions

   We do not make decisions based solely on automated processing and we do not create profiles.

   ## Your rights

   You have the right of access, rectification, erasure, restriction of processing and data portability, and the right to object to processing based on legitimate interest. The procedure is described under [your data rights](/legal/your-rights).

   You may lodge a complaint with the [Office for Personal Data Protection](https://uoou.gov.cz) or with the authority in the country where you live or work.

   ## Must you provide data?

   No. Without an address we cannot answer you, and without technical data the server cannot deliver a page. Nothing else depends on it.

   ## Changes

   When the policy changes, we change the date and describe the difference here. This is the first version.""")

law("/legal/cookies", "Cookies", "Cookie Statement", "The SPILHENST website does not use cookies or similar technologies. What that means and how to verify it yourself.",
    "This website does not store cookies on your device and does not read any.",
    """## The short version

   We use no cookies for statistics, advertising, personalisation or anything else. That is why no banner asks for your consent.

   ## What the law says

   Under section 89(3) of the Czech Electronic Communications Act and the European directive behind it, a website needs your consent before it stores information on your device or reads it from there, unless this is strictly necessary to provide the service that you asked for. We do neither.

   ## Similar technologies

   - **Local storage and session storage:** not used
   - **Tracking pixels:** not used
   - **Fingerprinting:** not used
   - **Fonts and scripts from other servers:** not used, everything comes from this site
   - **Embedded videos and social buttons:** not used

   Your browser keeps copies of pages and images in its own cache so that they load faster. This is an ordinary function of the browser. We cannot read it.

   ## Search on this site

   The search runs in your browser. A list of pages is downloaded and searched on your device. The words you type are not sent to us.

   ## How to check

   1. Open the developer tools of your browser, usually with the F12 key.
   2. Choose the section called Application or Storage.
   3. Look under Cookies and Local storage for this site. Both should be empty.

   If you find something there, please tell us. It would be a mistake.

   ## If this changes

   Should we ever need a cookie that requires consent, we will ask before it is stored. Refusing will be as easy as agreeing, and the site will work either way.""")

law("/legal/terms", "Terms of use", "Terms of Use", "The rules for using the SPILHENST website: permitted use, intellectual property, accuracy, liability and governing law.",
    "These terms apply to the use of this website. The software will have its own licence.",
    f"""## Who these terms are between

   You, as a visitor, and the operator named in the [legal notice](/legal/notice). By using the website you accept these terms. If you do not agree with them, please do not use it.

   ## What you may do

   You may read, print, link to and quote from the pages. You may use them in teaching with attribution. The details are under [copyright](/legal/copyright).

   ## What you may not do

   - Interfere with the operation of the site or try to gain access to parts that are not public
   - Copy a substantial part of the site in order to publish it elsewhere
   - Present the content as your own, or suggest that we endorse you
   - Use the site for an unlawful purpose

   Security research in good faith is welcome within the limits of our [disclosure policy](/trust/vulnerability-disclosure).

   ## No offer and no contract

   The description of the software, its functions and its schedule is information and not an offer. Plans may change. No contract to supply software arises from using this website.

   ## No professional advice

   The content is general. It does not replace the judgement of a qualified person, the instructions of a manufacturer or the rules of your institution. It is not medical advice and must not be used to make decisions about anyone's health.

   ## Accuracy

   We do our best to keep the content correct and correct errors when we learn of them. We do not guarantee that every statement is complete or current. Before you rely on a value in practical work, verify it from an independent source.

   ## Availability

   The website is provided free of charge. We may change it, interrupt it or close it, and we will try to announce lasting changes in advance.

   ## Liability

   We are liable for damage as laid down by law. We do not exclude or limit liability for harm to a person's natural rights, for harm caused intentionally or by gross negligence, or in any case in which the law does not allow it. Beyond that, we are not liable for loss caused by relying on general information published here free of charge.

   If you are a consumer, nothing in these terms reduces the rights that you have under mandatory law.

   ## Governing law

   These terms are governed by the law of the Czech Republic. Disputes are decided by Czech courts. A consumer who lives in another member state of the European Union keeps the protection of the mandatory rules of that state and may also bring proceedings there.

   Before you go to court, please try the [complaints procedure](/legal/complaints). It is faster and costs nothing.

   ## Changes

   We may amend these terms. The new version applies from the date shown on it. It has no effect on earlier visits.

   ## Validity

   If one provision proves invalid, the others remain in force.""")

law("/legal/software-licence", "Software licence", "Software Licence Principles", "The principles on which the SPILHENST software licence will be based: ownership of results, permitted use, transfer, support and end of use.",
    "No version is on public release, so there is no licence to accept yet. These are the principles on which it will be based, published now so that you can comment on them.",
    """## Status of this document

   This page is a statement of intent. It is not a licence and grants no right to use the software. The binding text will be shown before you buy or install the product.

   ## Your results are yours

   You keep all rights in the sequences, designs, reports and files that you create. The licence will give us no right to them and will not require you to mention us in a publication, although we appreciate it when you do.

   ## What you will be allowed to do

   - Install and use the software within the number of users that you paid for
   - Make backup copies
   - Move the software to another computer
   - Use it at work, at home and while travelling
   - Observe, study and test how it works, and decompile it to the extent that the law allows for interoperability

   ## What you will not be allowed to do

   - Pass copies to others outside the licence
   - Remove notices about authorship and licences
   - Use the software in breach of the [responsible use policy](/trust/responsible-use)
   - Use it as a medical device or as the only basis for a decision about a person's health

   ## No remote switch

   The software will not stop working because it cannot reach us. If activation is needed, there will be a way to do it on a computer without a connection.

   ## Updates and support

   The licence will state how long updates are included and until when security fixes are provided. The principles are in the [release policy](/company/releases). After that period you may continue to use the last version that you received.

   ## Faults

   Consumers have statutory rights when digital content is defective, and the licence will not limit them. For business customers it will state clearly what we guarantee and what we do not.

   ## Components by others

   Parts that come under open source licences remain under those licences. They are listed in the [notices](/legal/open-source), and our own licence will not restrict the rights that they give you.

   ## Education

   There will be separate, simpler terms for schools and universities.

   ## Comments

   If a principle on this page would cause trouble in your institution, tell us now. It is much easier to change a sentence before the contract exists.""")

law("/legal/trademarks", "Trademarks", "Trademarks", "Rules for using the SPILHENST name and mark, permitted references and trademarks that belong to others.",
    "The name SPILHENST and the wordmark with the helix identify our products. These rules protect readers from confusion as much as they protect us.",
    """## Our signs

   The signs are the name SPILHENST, the wordmark in which the letter I is drawn as a double helix, and the helix used on its own as an icon. Whether a sign is registered, and where, will be stated here after registration. Until then we do not use the ® symbol.

   ## Use without permission

   You may use the name to refer truthfully to our company and its products, for example:

   - "This figure was prepared with SPILHENST" followed by the version
   - in a review, a comparison or a news report
   - in a list of the software used in a course or a facility

   You may use the wordmark in the same situations if you follow the rules on the [brand page](/press/brand).

   ## Use that needs written permission

   - In the name of a company, product, event, domain or account
   - On goods, whether sold or given away
   - In advertising
   - Together with your own logo in a way that suggests a partnership

   ## What is not permitted

   Do not use a sign so similar that people could confuse it with ours, and do not alter the wordmark.

   ## Signs that belong to others

   Names of other companies and products that appear on this site belong to their owners. We use them only to identify what we are talking about. Qt is a trademark of The Qt Company. Windows is a trademark of the Microsoft group of companies. Mentioning them does not mean that their owners support us.

   ## Reporting misuse

   If you see our name used in a misleading way, write to the [contact address](/contact) with the subject line Trademark and include a link or a picture.""")

law("/legal/copyright", "Copyright", "Copyright", "What you may do with texts, figures and code from the SPILHENST website, how to attribute them and how to report an infringement.",
    "The texts, layout and figures on this website are protected by copyright. Many uses are welcome. This page says which.",
    """## What you may use freely

   - **Quotations** of a reasonable length, with the source
   - **Teaching:** pages may be shown, printed and handed out in a course
   - **Company text** on the [press pages](/press/company-text), in full or shortened
   - **Links** to any page, without asking

   ## How to attribute

   Give the title of the page, the name SPILHENST, the address of the page and the date on which you read it. For example: *Known Limits, SPILHENST, read on 5 January 2027*, followed by the address.

   ## What needs permission

   Republishing whole pages or a large part of the site, translating them for publication, and including them in a commercial product. Write to us. We often agree.

   ## Figures drawn from public data

   Some figures are generated from public sequence records. The records themselves are not ours, and you can obtain them from the databases named under [sources](/company/sources). Our copyright covers only the drawing.

   ## Photographs

   Photographs belong to their authors and are not covered by the permissions above. See [photo credits](/legal/photo-credits).

   ## Text and data mining

   Search engines may index the site. We reserve the right to text and data mining for the training of commercial models within the meaning of Article 4 of Directive (EU) 2019/790. Research organisations keep the rights that the law gives them.

   ## If you believe that we have infringed your rights

   Write to the [contact address](/contact) with the subject line Copyright and include:

   1. what the work is and who owns the rights,
   2. the address of the page on which it appears,
   3. what you ask us to do,
   4. how we can reach you.

   We look into the notice without delay. If it appears justified, we remove the content while we clarify the matter.""")

law("/legal/open-source", "Open source notices", "Open Source Notices", "Third-party components used in the SPILHENST application and on its website, with licences, copyright holders and links to the full texts.",
    "We are grateful to the authors of the following works. Their licences continue to apply to these components.",
    """## Application

   ### Qt 6

   Copyright The Qt Company Ltd. and other contributors. The modules Core, Gui and Widgets are used. They are available under the GNU Lesser General Public License version 3 and under commercial licences.

   If we distribute the application with Qt under the LGPL, you will receive the text of the licence, information on how to obtain the corresponding source code and the possibility of replacing the Qt libraries with your own version. The final choice of licence will be stated here before the first public release.

   - [Qt licensing](https://www.qt.io/licensing)
   - [Text of the LGPL version 3](https://www.gnu.org/licenses/lgpl-3.0.html)

   ## Website

   ### Inter Tight

   Copyright The Inter Project Authors. SIL Open Font License, version 1.1.

   ### Geist Mono

   Copyright The Geist Project Authors. SIL Open Font License, version 1.1.

   Both typefaces are stored on this site in a reduced form that contains the characters we need. The licence allows this. The full text is available at [openfontlicense.org](https://openfontlicense.org).

   ## Photographs

   Photographs are listed separately with their authors under [photo credits](/legal/photo-credits).

   ## Reference sequences

   Public records from the National Center for Biotechnology Information are listed under [sources](/company/sources).

   ## Is something missing?

   If we use your work and it is not listed here, or if the notice is wrong, write to the [contact address](/contact) with the subject line Licence. We will put it right with priority.""")


def credits():
    r = [[ALT[n], c["author"], f'[{"Pexels" if "pexels" in c["page"] else "Unsplash"}]({c["page"]})'] for n, c in sorted(CREDITS.items(), key=lambda x: x[1]["author"].lower()) if n in USED and c["page"]]
    return f'<section class="on-paper band-s"><div class="grid"><div class="c-12">{table(["Photograph", "Author", "Original"], r, f"{len(r)} photographs used on this website")}</div></div></section>'


page("/legal/photo-credits", "Photo credits", "Photo Credits", "Authors and licences of the photographs used on the SPILHENST website, with links to the originals.",
     '<section class="plain-open on-paper"><h1>Photo Credits</h1><p>The photographs on this website were made by independent authors who published them on Unsplash and, in one case, on Pexels. We thank each of them. One film comes from Pexels as well. The other films and the drawn pictures are our own.</p></section>', credits,
     text("Licence and editing", """The photographs are used under the [Unsplash License](https://unsplash.com/license), which permits commercial use without charge and does not require attribution. We name the authors because it is the right thing to do.

     The film of a microscope in the opening sequence was made by [Edward Jenner](https://www.pexels.com/video/laboratory-medical-medicine-virus-4114797/) and published on Pexels under the [Pexels License](https://www.pexels.com/license/), which also permits commercial use without charge. We shortened it, cropped it and made it darker and colder.

     The man behind the desk was photographed by [Mohamed Abdelghaffar](https://www.pexels.com/photo/elegant-young-man-in-a-black-suit-posing-indoors-33290974/) and published on Pexels under the same licence. We cut him out, adjusted the light and placed him on a stage that we drew on a computer. The desk, the screen and the room do not exist, and no such event took place. He is a model. He does not work for SPILHENST.

     We have cropped the photographs, reduced their size and toned down their colour and brightness so that they fit together. The originals look different and usually better.

     ## What the photographs do not show

     They are illustrations. None of them shows our premises, our employees, our products or our results. The same is true of the filmed microscope, which is not ours. No author is connected with SPILHENST, and none of them endorses us.

     ## Renderings

     The opening films, except the one of the microscope, and several still pictures were made by us on a computer. The molecules, the cells and the bacteria are drawn from imagination and from general knowledge. They are not micrographs, although some of them imitate the look of one. The buildings are designs. They have not been built, and none of them is our address. The machines that carry our name are designs as well. We do not make them and we do not sell them. The laptops in the opening films are drawings as well, and so is everything on their screens. They show an idea of the work, not a recording of the application.

     ## If you are one of the authors

     If a name is misspelled or you would prefer that we did not use your photograph, write to the [contact address](/contact) and we will act on it promptly.""", "paper"))

law("/legal/your-rights", "Your data rights", "Your Data Rights", "How to ask SPILHENST for access, correction, deletion, restriction or transfer of your personal data, with deadlines and steps.",
    "The General Data Protection Regulation gives you rights over your personal data. This page explains how to use them with us.",
    """## Your rights in brief

   | Right | What it means | When it applies |
   | Access | You learn whether we hold data about you, which data and why, and you receive a copy | Always |
   | Rectification | We correct inaccurate data and complete incomplete data | Always |
   | Erasure | We delete your data | If it is no longer needed, if you withdraw consent, or if you object and no stronger reason prevails |
   | Restriction | We keep the data but do not use it | While accuracy or an objection is being examined, or if you need the data for a legal claim |
   | Portability | You receive data in a machine-readable format | For data that you provided, processed by automated means under a contract or consent |
   | Objection | We stop processing based on legitimate interest unless compelling reasons prevail | At any time, on grounds relating to your situation |
   | Withdrawal of consent | We stop what you had allowed | At any time, with effect for the future |

   ## How to make a request

   1. Write to the [contact address](/contact) with the subject line Privacy.
   2. Say which right you want to use and what the request concerns.
   3. Write from the address that we know, if possible. It makes it easier to be sure that it is you.

   No form is required and you do not have to quote an article of law.

   ## What happens next

   We confirm receipt and answer without undue delay, within one month at the latest. If a request is complex, the law allows an extension by a further two months. We would tell you within the first month and give the reason.

   ## Proof of identity

   If we have reasonable doubt about who is asking, we will ask for additional information. We do not ask for a copy of an identity card if something less will do.

   ## Cost

   Requests are free. The law allows a reasonable fee or a refusal only for requests that are manifestly unfounded or excessive, and we would have to justify it.

   ## Data in your own projects

   We cannot give you access to the content of projects made in the application, because we do not have it. If your data is in somebody else's project, contact that person or institution.

   ## If you are not satisfied

   You may complain to the [Office for Personal Data Protection](https://uoou.gov.cz) or go to court. You do not have to write to us first, but we would appreciate the chance to put things right.""")

law("/legal/candidate-privacy", "Candidate privacy", "Candidate Privacy Notice", "How SPILHENST processes the personal data of job applicants: purposes, legal grounds, retention and rights.",
    "This notice applies to everyone who applies for a job, an internship or a thesis placement, or who introduces themselves to us.",
    f"""## Controller

   {WHO}

   ## What we process

   - Your name and contact details
   - What you send: a letter, a sample of work, information about your experience
   - Notes from conversations and the assessment of the paid work sample
   - Details needed for payment of the work sample

   Please do not send a photograph, your date of birth, information about family, health, religion or political opinions. We do not need it and we will not take it into account.

   ## Purpose and legal ground

   | Purpose | Legal ground under the GDPR | Kept for |
   | Selection for a specific role | Steps before entering into a contract, Article 6(1)(b) | Until the selection ends |
   | Defence against possible claims | Legitimate interest, Article 6(1)(f) | Six months after the selection ends |
   | Contact about future roles | Your consent, Article 6(1)(a) | Six months, or until you withdraw consent |
   | Payment for the work sample | Contract and legal duty, Article 6(1)(b) and (c) | For the period required by accounting and tax law |

   ## Who sees it

   Only the people who take part in the selection, and our email provider as a processor. We do not use recruitment agencies without telling you, and we do not look for information about your private life on social networks.

   ## References

   We contact a former employer or teacher only with your permission and only after you have told them.

   ## Automated selection

   We do not use software that ranks or rejects candidates. A person reads every application.

   ## Your rights

   They are the same as for everybody else and are described under [your data rights](/legal/your-rights). You may withdraw an application at any time without giving a reason, and we will delete the data that we no longer have a legal ground to keep.

   ## If you are hired

   Data needed for employment becomes part of your personnel file and is covered by a separate notice that you will receive with the contract.""")

law("/legal/export-control", "Export control", "Export Control", "Export control and sanctions rules that apply to SPILHENST software and the responsibilities of users who transfer it across borders.",
    "Software and technical knowledge can be subject to export rules in the same way as goods. This page describes our approach and your part in it.",
    """## Which rules apply

   - Regulation (EU) 2021/821, which governs the control of dual-use items
   - Sanctions adopted by the European Union
   - Czech implementing laws
   - Depending on where you are, the rules of your own country

   ## Classification

   We will assess the software against the European list of dual-use items before its first public release and publish the result here. Until the assessment has been made we do not distribute the software. Planning software for general laboratory work is not usually a listed item, but a general impression does not replace an assessment.

   ## What we do not do

   We do not supply software or services to persons or entities on the sanctions lists of the European Union, to destinations where the law prohibits it, or for any purpose connected with chemical, biological or nuclear weapons.

   ## Your responsibility

   When you take the software abroad, send it to a colleague or give access to it from another country, you may be exporting it. Before you do so, check:

   1. whether the destination or the recipient is subject to sanctions,
   2. whether the intended use is lawful,
   3. whether your institution has its own procedure. Most universities do.

   ## Technical data

   Project files created with the software are yours, and so is the duty to assess whether they may be transferred. The software cannot tell you whether the content of a sequence is subject to control.

   ## Doubts

   If an order or a request looks suspicious, we do not carry it out until the matter is clear. If necessary, we contact the Licensing Administration of the Czech Ministry of Industry and Trade. See also [responsible use](/trust/responsible-use).

   ## Note

   This page is general information and not legal advice about your particular transfer.""")

law("/legal/supplier-code", "Supplier code", "Supplier Code of Conduct", "The standards SPILHENST expects of its suppliers on working conditions, safety, environment, integrity and data protection.",
    "These standards apply to everyone who supplies us with goods or services, and to those whom they use to do so. They become part of the contract.",
    """## People

   - Work is freely chosen. Forced labour, debt bondage and the withholding of identity documents are not tolerated.
   - Children do not work. The minimum age is set by law and may not be lower than the age at which compulsory schooling ends.
   - Pay is at least the legal minimum, is paid on time and is explained in a way that people understand.
   - Working hours and rest follow the law.
   - Nobody is treated worse because of origin, sex, age, disability, belief, orientation or membership of a union.
   - People may organise and bargain collectively.

   ## Safety

   The workplace is safe, risks are known, and people have the training and protection that they need. They may refuse work that puts them in immediate danger.

   ## Environment

   Suppliers comply with environmental law, know their main impacts and work to reduce them. We appreciate figures more than slogans.

   ## Integrity

   - No bribes, given or received, including through third parties
   - No agreements that restrict competition
   - Conflicts of interest are disclosed
   - Records are true

   ## Data and confidentiality

   Suppliers protect what we entrust to them, use it only for the agreed purpose and return or delete it when the work ends. They tell us about a security incident that affects us without delay, and within 24 hours at the latest.

   ## Tools based on artificial intelligence

   Suppliers tell us if they use such tools for a substantial part of the work. Our confidential material may not be entered into them without written consent.

   ## Checking

   We ask questions before we start working together and may ask for evidence later. We do so in proportion to the risk. A small studio will not receive a questionnaire that was designed for a factory.

   ## When something is wrong

   We expect openness and a plan. If a supplier is working on the problem honestly, we do not leave at the first difficulty. We end the relationship when the breach is serious or when nothing changes.

   ## Raising a concern

   Anyone, including employees of a supplier, may write to the [contact address](/contact) with the subject line Concern. We protect the identity of the person and do not accept retaliation.""")

law("/legal/complaints", "Complaints", "Complaints", "How to make a complaint to SPILHENST, how long it takes and which authorities and dispute resolution bodies you can turn to.",
    "If we have let you down, this is the shortest way to put it right.",
    """## How to complain

   1. Write to the [contact address](/contact) with the subject line Complaint.
   2. Tell us what happened, when, and what you would consider a fair solution.
   3. Add anything that helps, such as a message, a picture or a version number.

   ## What happens then

   | Step | Time limit |
   | Confirmation of receipt | Three working days |
   | Answer, or a message about why it takes longer | Fourteen days |
   | Final answer | Thirty days |

   The answer will say whether we agree, what we will do and by when. If we do not agree, it will say why.

   ## Ask for a review

   If you are not satisfied with the answer, ask for a review in one sentence. The matter is examined again from the beginning, together with your objections.

   ## Consumers

   No product or service is sold through this website at present. When sales begin, consumers will be able to use out-of-court dispute resolution at the [Czech Trade Inspection Authority](https://www.coi.gov.cz), which is free of charge, and the complaint procedure for defective products under the Civil Code and the Consumer Protection Act will be described here.

   Consumers in other countries of the European Union, Norway and Iceland can obtain advice from the [European Consumer Centres Network](https://www.eccnet.eu).

   ## Personal data

   You can complain to the [Office for Personal Data Protection](https://uoou.gov.cz) at any time.

   ## Accessibility, science and conduct

   Problems of access are handled as described in the [accessibility statement](/trust/accessibility), scientific errors under our [scientific standards](/company/scientific-standards), and concerns about conduct under [governance](/company/governance). You do not have to choose the right category. We will sort it out.

   ## What we do with complaints

   We record them, look for repetition and change what caused them. Once we have users, we will publish a short yearly summary with the number of complaints and what they led to.""")
