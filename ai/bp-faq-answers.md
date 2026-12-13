---
id: bp-faq-answers
title: "AI construction procurement in short answers"
type: reference
status: draft
summary: >
  Short answers to the questions people most often ask about Bot Procurement, each in a few sentences,
  each linked to the module that explains it.
  Bot Procurement is a proposal; its test has not been run and no standards body has adopted it.
updated: 2026-12-13
audience: [everyone]
questions:
  - What are the short answers about Bot Procurement?
  - What are the four answers to a flood of AI-written bids?
  - What is slack in construction bidding?
  - Who would pay for the estimator and the evaluator?
  - How was the project's estimator checked?
  - Can anyone run the Bot Procurement estimator or standard today?
  - Does the evaluator only cut prices?
  - What is margin insurance for bidders?
  - What is the standard bot?
  - Does Bot Procurement want to replace estimators or reviewers?
  - Can AI bid on a construction tender on its own?
  - Who would buy margin insurance for construction bids?
  - Who decides whether the buyer's reference price was wrong?
  - Does Bot Procurement make construction bidding more rigid or more flexible?
  - Why not run construction bids as smart contracts?
  - Where do the book's facts come from?
related:
  - {id: bp-overview, relation: see-also}
  - {id: bp-glossary, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-about-the-book, relation: see-also}
sources:
  - {title: "Neil Clarke, 'A Concerning Trend', Clarkesworld editor's blog, 15 February 2023", url: "https://neil-clarke.com/a-concerning-trend/"}
  - {title: "NPR, 'A sci-fi magazine has cut off submissions after a flood of AI-generated stories', 24 February 2023", url: "https://www.kunc.org/npr-news/2023-02-24/a-sci-fi-magazine-has-cut-off-submissions-after-a-flood-of-ai-generated-stories"}
  - {title: "European Court of Auditors, Special Report 28/2023, Public procurement in the EU", url: "https://www.eca.europa.eu/ECAHTMLNews/NEWS-SR-2023-28/en/body.html"}
  - {title: "Auditor General of Ontario, Annual Report 2024, 'Procurement and Delivery of Selected Infrastructure Projects'", url: "https://www.auditor.on.ca/en/content/annualreports/arreports/en24/pa_infrastructureON_en24.pdf"}
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price' (the project's own checks on public Texas data; the review-cost figures are the author's experience)", url: "https://books.andrecomeau.xyz/bot-procurement/the-estimator-and-the-evaluator/"}
  - {title: "Rocha, Rezende and Oliveira, 'Alice: desafios, resultados e perspectivas...', Revista da CGU 14(26), 2022", url: "https://revista.cgu.gov.br/Revista_da_CGU/article/download/530/357"}
  - {title: "OECD, DAF/COMP/WP3/WD(2022)31, note by Korea", url: "https://one.oecd.org/document/DAF/COMP/WP3/WD(2022)31/en/pdf"}
  - {title: "Washington Technology, 'Trax loses White Sands protest, but judge hits government over AI disclosures', September 2026", url: "https://www.washingtontechnology.com/contracts/2026/09/trax-loses-white-sands-protest-judge-hits-government-over-ai-disclosures/416334/"}
  - {title: "TRAX International Corp. v. United States, No. 26-796 (Fed. Cl. 2026), opinion", url: "https://www.washingtontechnology.com/media/general/2026/9/trax_army_ai_protest_ruling_20260922.pdf"}
  - {title: "Open Contracting Data Standard", url: "https://standard.open-contracting.org/"}
  - {title: "Open Contracting for Infrastructure Data Standard (OC4IDS), Open Contracting Partnership and CoST", url: "https://standard.open-contracting.org/infrastructure/"}
  - {title: "Open Contracting Partnership, 'The OC4IDS: a new standard for infrastructure transparency', 17 April 2019", url: "https://www.open-contracting.org/2019/04/17/the-oc4ids-a-new-standard-for-infrastructure-transparency/"}
  - {title: "ISO 10845-1:2020, Construction procurement, Part 1: Processes, methods and procedures (first published 2010)", url: "https://www.iso.org/standard/72467.html"}
  - {title: "buildingSMART, IFC schema specifications (IFC 4.3 ADD2 = ISO 16739-1:2024)", url: "https://technical.buildingsmart.org/standards/ifc/ifc-schema-specifications/"}
  - {title: "buildingSMART, 'Information Delivery Specification (IDS) v1.0 is approved as a final standard', 4 June 2024", url: "https://www.buildingsmart.org/information-delivery-specification-ids-v1-0-is-approved-as-a-final-standard/"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick' (the 2035 test is the project's own forecast)", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
book: [prologue.md, the-tender-and-the-flood-of-ai-bids.md, insuring-the-bidders-margin.md, the-estimator-and-the-evaluator.md, three-standards.md]
terms: [Bot Procurement, Estimator (the project's), Fair and Reasonable Evaluator, Keyholder, Margin insurance, Buyer as its own insurer]
---

# AI construction procurement in short answers

> Bot Procurement is a proposal, made in 2026 by a public project. Its test has not been run and no standards body has adopted it. Each answer below is a summary; the linked module has the detail and the sources.

## The idea

**What is Bot Procurement, in one sentence?**
A proposal for how a bot that prices or checks a construction bid could be relied on, through three standards: documents written for machines to read, a public test of the bot, and a sign-off by the person who relies on its reading. See [the overview](bp-overview.md).

**What question does the book ask?**
Who is liable when a bot gets a construction price wrong? Today the answer is usually nobody but the bidder, because software vendors' terms disclaim the result. The book's answer starts with the buyer standing behind a published price. See [the liability gap](bp-liability-gap.md).

**Why now?**
Because AI makes preparing a bid nearly free. A science-fiction magazine closed its submissions in February 2023 when machine-written entries swamped it, and public buyers already draw fewer bidders on large projects than they did a decade ago. A process built for a handful of bids cannot read a flood. See [the tender as interface](bp-tender-as-interface.md).

**What are the four answers to a flood of AI-written bids?**
Software has four: a cap on how many anyone may send, a key that decides who may send, a fee for each request, and a published check that tests every request against rules everyone can read. Construction has a twin for the first three (the shortlist, prequalification and the bid bond) and, on highway work, a rough form of the fourth for prices. Bot Procurement builds on the published check, because the other three shut out honest bidders too. See [the glossary](bp-glossary.md#four-answers).

**What is slack in construction bidding?**
The time, money and cushion a system keeps so that nobody has to know everything. In construction the long wait is in the design, which tries to settle every question before anyone bids; the tender itself is short, often about three weeks on private work. The buyer's long requirements and risk-shifting contract terms come back as a higher price in two parts, cost for the extra work and margin for the shifted risk, and they thin the field to a short list a committee can read. The book argues for more capacity to read the documents instead of more slack. See [the glossary](bp-glossary.md#slack).

## The tools

**What will the estimator do?**
It will put a price on each line of a tender from what bidders have charged for the same items before, as a second opinion before the tender closes. It is in development and not public yet. See [the estimator](bp-estimator.md).

**How accurate is it so far?**
The version checked in October 2026, on public Texas highway data, missed the average of the three lowest bids by a median of 21 percent line by line, against 29 percent for the state's own engineer's estimate, and typically missed a whole contract by about 10 percent, level with the engineer's estimate. On the same lines the three lowest bidders disagreed with each other by a median of 50 percent. The version rebuilt in November, scored against the winning bid, typically misses by about 18 percent and leans about 8 percent high. The two were scored in different ways, so their numbers cannot be set side by side, and the estimator should not be bid from yet. See [the estimator](bp-estimator.md), and for how far human estimates miss, [estimate accuracy](bp-estimate-accuracy.md).

**How was the project's estimator checked?**
The versions checked in October learned from Texas contracts let before May 2026 and were scored on contracts let after, which they had not learned from. Three versions were scored on the same contracts, each built knowing how the last did, so the figures probably flatter them a little. The version rebuilt in November was checked in a walk-forward test, which prices each contract using only records from before its own date. A check on newer contracts, left alone so far, waits until there is a product and someone who wants the answer. See [the estimator](bp-estimator.md).

**Can anyone run the estimator, the Model or the standard today?**
Not yet. The estimator and the Model behind it are private while they are being built, and a public version is expected in spring 2027. The working draft of the standard is not public either; the standard will be made public once a working model has been built, so that anyone can run it. Until then nobody outside the project can rerun its figures. See [the estimator](bp-estimator.md) and [the Model](bp-model.md).

**What will the evaluator do?**
It will check the price of a change after the contract is let: price each line from past tenders, cite every tender it used, flag items it has seen too rarely, and draft the fair-and-reasonable memo for a named person, the keyholder, to decide and sign. See [the evaluator](bp-evaluator.md).

**Does the evaluator only cut prices?**
No. It is meant to ask the same question of a change priced too low as of one priced too high, and the book says plainly that a pair of bots that only ever cut would give every contractor a reason to claim. A change approved in days instead of weeks is also paid sooner. See [the evaluator](bp-evaluator.md).

**Who would pay for the estimator and the evaluator?**
The first payer is a buyer: the evaluator's savings arrive after the tender, in reviews not paid for and claims never started, which a buyer can count. The review bill the book cites ($7,500 to $20,000 per million dollars of work) is the author's experience, not a survey. See [the change-pricing problem](bp-change-pricing-problem.md).

**Why not just use existing estimating software?**
Most of it is built for bidders, to check they have not bid too low, and it needs structured data that owners' records rarely have. See [why not existing software](bp-why-not-existing-software.md).

## People and risk

**Does Bot Procurement want to replace estimators or reviewers?**
It wants to end the line-by-line check, not the person. Today every design in the book ends with a named person who decides and signs, and the bot's job is to draft and cite. The long-term goal is a bot whose test, record and insurance answer for the draft, so that the person may still sign but does not have to. Deciding what to bid on, changing a price and appealing a decision stay with people. See [autonomous bidding](bp-autonomous-bidding.md).

**Can AI bid on a construction tender on its own?**
Not yet. Today a named person signs every bid a bot drafts. The book names four things that have to exist first: a published test of the bot, a public reference price, insurance for the bot's errors, and tenders a bot can read without guessing. It gives no date. See [autonomous bidding](bp-autonomous-bidding.md).

**What are the strongest objections to AI bidding on its own?**
Four, drawn from a software vendor's published guides: tender data is not structured enough for a machine to decide on, language models give fluent wrong answers that people trust, pricing stays with people and the rules in the firm's own systems, and a public client may ask how a price was built. The book grants part of each and answers the rest with a published test, a public reference price and insurance for the bot's errors. See [the case against autonomous bidding](bp-case-against-autonomy.md).

**Does a bot's flag change anything if nobody has to act on it?**
No. Korea's and Brazil's tender-screening machines sat nearly unused because no one was obliged to act on their flags. A flag needs a named person whose job is to answer it. See [procurement machines](bp-procurement-machines.md).

**What happens when an AI misreads a tender?**
Today the bidder carries it. The book sorts AI failures into four kinds, by whether words or deeds went wrong and whether anyone meant it, and gives each a remedy; a published reading of the tender narrows all four. See [AI failure modes](bp-ai-failure-modes.md).

**Who carries the risk under the proposal?**
In the base case the buyer has the standard bot read its tender and the Model price it, publishes that number as the reference price, and carries the loss if the number was wrong, so no insurer is needed. The rule that would govern the promise is not written yet, and the saving is not proven. See [buyer as insurer](bp-buyer-as-insurer.md).

**Who decides whether the buyer's reference price was wrong?**
The book points to construction adjudication. In Ontario, since 2019, either party to a construction contract can send a payment dispute to an adjudicator, who decides within 30 days of receiving the documents, and the decision binds until a court or an arbitrator decides otherwise. The parties can agree to send other disputes the same way, so the buyer's promise could be one of them, with the standard's record as the file. See [buyer as insurer](bp-buyer-as-insurer.md).

**What is margin insurance for bidders?**
A proposed policy that would pay part of the shortfall on a job won at a bot's price. On the day of award the bid is set beside a published reference price for the same job; the bidder keeps the first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond that, never more than the job really lost. A bid more than 15 percent below the reference price is not covered. No insurer offers it yet. See [margin insurance](bp-margin-insurance.md).

**Who would buy margin insurance for construction bids?**
In the project's insurance analysis, a firm that one bad year can hurt, buying the policy from the software vendor with its bot. For a bot at the 4.5 percent target the lowest workable price is about 0.037 percent of the contract sold by the vendor ($3,000 on an $8 million contract) and about 0.050 percent through a broker ($4,000). Through a broker, or for a firm with deep pockets, it is not worth buying. These are the analysis's figures, not quotes. The policy is most useful to a smaller firm reaching for a bigger job, but the book expects the first buyers to be large private firms that trade risk for profit, which may buy it to have the risk side handled for them. See [margin insurance](bp-margin-insurance.md).

**Has any court looked at AI in a public tender?**
Yes, once so far. In Trax v. United States (2026) a losing bidder challenged a US Army award; the court ordered the agency's AI evaluations into the record and let the award stand. See [the Trax case](bp-trax-case.md).

**Why can't a public buyer just let AI evaluate the bids?**
Public tender rules ask for bids to be judged on objective criteria published in advance, and an AI asked twice can give two answers to the same bid. Whoever decides which run counts, or chooses the tool, its settings and its instructions, gains a say in who wins, and a losing bidder would always have grounds for a claim. The book's answer is a standard that does not promise the same answer every time but sets the range a reasonable bot's answers should fall within, the way courts use the reasonable person. See [the tool test](bp-tool-test.md#why-a-range-and-not-one-answer) and [the Trax case](bp-trax-case.md).

**Could a shared reference price help bidders collude?**
It could, which is why the project's rule is to check and record a price, never to set one. Each firm runs the check privately on its own bid, and nobody else sees the result before the bids are in. The book does not claim the question is settled. See [competition risk](bp-competition-risk.md).

## The standard and the road ahead

**What is the standard bot?**
A published bot, frozen at a named version, that reads a tender the way the standard says it should be read. Anyone can run it again on the same documents and find its readings within a published range, so a court, an insurer or a buyer has a reasonable reading to compare a bot's reading with. It reads; the price comes from the project's Model. Earlier versions of this edition called it the reference bot. See [the standard bot](bp-reference-bot.md).

**Does Bot Procurement make bidding more rigid or more flexible?**
Mostly more rigid. In Carol Rose's terms from property law, the documents, the record and the trigger are crystals, rules fixed in advance, and judgement is kept to a published range and a named signature. What the proposal adds that looks like flexibility is relief from a loss far out of proportion to the bot's lapse, and it delivers that relief as insurance priced before the bid, the way title insurance made buying land crisp again. See [crystals and mud](bp-crystals-and-mud.md).

**Why not run construction bids as smart contracts?**
Because a rule with no room for error tends to be softened after a large enough loss, even by people who built it as code. In 2016 the Ethereum network reversed an attacker's gains from the DAO, a fund run by code, about a month after the hack. Bot Procurement keeps code for the record and the trigger and leaves the payment ceiling, the sign-off and disputes to people. See [why not smart contracts](bp-why-not-smart-contracts.md).

**Is there a standard yet?**
No. There is a draft, which is not public yet, and the project's plan is to bring something working to existing standards bodies rather than write a new one alone. See [existing standards](bp-existing-standards.md).

**Which existing standards does it build on?**
The Open Contracting Data Standard for the record of a public contract, its infrastructure version written with CoST in 2019, ISO 10845 for procurement procedure, and the open formats for building models (IFC and IDS). See [existing standards](bp-existing-standards.md).

**What would a machine-readable tender look like?**
The items, units and quantities written as plain data beside the PDF, so a bot can read them without guessing and a person can read them without software. The sealed drawings stay. See [the tender template](bp-tender-template.md).

**When would we know the idea has failed?**
The book commits to a test: if by 2035 no public owner anywhere runs a tender whose questions, addenda, bids and evaluation pass through bots on a published data format, the forecast failed. See [the future](bp-future.md).

**Where does this lead?**
Past the standard lie documents written for machines, bots that keep track of the work rather than the people, and robots on site set up by the trades who use them. See [the future](bp-future.md).

**Where do the book's facts come from?**
Each module names its sources. Where the project has opened a source and checked the words, a note sits directly under the claim with the passage, a link, the place in the source and the day it was read. [SOURCES.md](SOURCES.md) lists every source once. Not every claim has its note yet. Claims that rest on the author's experience or on the project's own data are labelled that way in the text, and the book's own sources are in its bibliography ([Appendix D](bp-bibliography-a-c.md)).
