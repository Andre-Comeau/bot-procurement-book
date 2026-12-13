---
id: bp-stakeholder-lawyers
title: "Stakeholders: what legal departments need before they bless a bot"
type: stakeholder
status: draft
summary: >
  For buyers who let contracts worth millions, legal questions are the gate to adopting AI, not an
  afterthought. A legal department blesses a method only when it can see how the method will hold up
  before a tribunal: a person must decide and be seen to decide, the reasons must stand without the
  tool, and what the tool contributed must be disclosed. Bot Procurement, a proposal, is built around
  that.
updated: 2026-12-13
audience: [lawyers, buyers, public owners]
questions:
  - What does a legal department need before approving AI in procurement?
  - Can a bot's number stand alone in a public procurement decision?
  - Is an authentic AI record enough to show a decision was reasonable?
  - Can a bidder recover its loss when its own AI prices a bid too low?
  - What should the harm from an AI's error be measured against?
  - How long does a supplier have to complain about a Canadian federal tender?
  - What two contract clauses does a legal department need before piloting an AI price check?
  - Which copy governs when a machine-readable tender and the PDF disagree?
related:
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: has-part}
  - {id: bp-bot-bids-alone-law, relation: has-part}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
sources:
  - {title: "Maarten Herbosch, 'Liability for AI Agents', North Carolina Journal of Law & Technology 26, no. 3 (2025): 391"}
  - {title: "American Institute of Architects, AIA Document A701-2018, Instructions to Bidders, section 3.2.1"}
  - {title: "Triax Pacific, Inc. v. West, 130 F.3d 1469 (Fed. Cir. 1997)"}
  - {title: "Safarian v. Canada (Citizenship and Immigration), 2023 FC 775, Federal Court of Canada, 2 June 2023"}
  - {title: "Ledcor Construction Ltd. v. Northbridge Indemnity Insurance Co., 2016 SCC 37, [2016] 2 S.C.R. 23, Supreme Court of Canada, paragraph 4 (the meaning of a standard-form contract as a question of law)"}
  - {title: "Canadian Free Trade Agreement, Chapter Five, 'Government Procurement', Article 509, 'Technical Specifications' (a buyer that names a brand must consider equivalents)", url: "https://www.cfta-alec.ca/cfta-agreement/chapter-five-government-procurement"}
  - {title: "Martel Building Ltd. v. Canada, 2000 SCC 60, [2000] 2 S.C.R. 860, Supreme Court of Canada (a buyer's implied duty to treat all bids fairly and equally)"}
book: [the-legal-department.md]
terms: [Keyholder]
allow_words: [conforming]
---
# Stakeholders: what legal departments need before they bless a bot

> The tool, however good, arrives second. The record of who decided, on what, and why, arrives first. Nothing here is legal advice.

## In short

- A deck builder can price a job with a chatbot and eat the difference if it is wrong; nobody calls a lawyer. Buyers who let contracts worth millions cannot.
- **The order of the road:** the book says that deck builder was long the picture behind the project (build a working tool, let rough consensus form, deal with legal questions as they appear), and that writing the book changed it. For this audience legal questions are the gate to adoption: a legal department blesses a method only when it can see how the method will hold up in front of a tribunal, under today's law.
- A legal department is not there to stop things. It is there to make sure that, when a decision is challenged, the organisation can show it was made properly, by someone entitled to make it, for reasons recorded at the time.
- **Its checklist:** a person must decide and be seen to decide; the reasons must be the person's own and make sense without the tool; whatever the tool contributed must be disclosed, because a court can order it into the record anyway.
- **Procedure comes first.** A complaint about a Canadian federal tender has ten working days, and a damages claim against the Ontario government needs 60 days' notice. So the record has to be ready on the first day, and readable by a claim committee or an adjudicator, not only by a judge.
- So three things have to hold up together, under today's law: the documents the bot reads, the test that says what a conforming bot must do, and the sign-off of the person who relies on it.

## What the courts have taught so far (Canada and the US)

**A person decided, so the tool did not matter.** In *Haghshenas v Canada* (2023), a Federal Court judge reviewed an immigration refusal made with the help of a software tool called Chinook. The applicant argued that a machine had decided his case. The court held that an officer had decided, and that the decision stands or falls on its reasons. A later refusal, *Safarian v Canada* (2023), was set aside because the officer's main finding was unreasonable on the applicant's evidence, not because of the tool; its notes appeared to come from Chinook. The tool was never the problem; thin reasons were.

{{cite: lawyers-officer-decided}}

**Hidden method, void decision.** In *May v Ferndale Institution* (2005), the Supreme Court of Canada set aside prison transfers made after inmates were reclassified with a computer scoring tool whose scoring matrix was never disclosed. The transfers fell because the people affected could not see how they had been scored, not because the scores were wrong.

{{cite: lawyers-hidden-method}}

**AI output goes on the record.** In 2026 a US court ordered an agency's AI evaluations into the record of an army contract protest because officials had looked at them ([the Trax case](bp-trax-case.md)).

## Getting a dispute heard: short deadlines, and a first reader who is not a judge

Before anyone argues about whether a bot read a tender correctly, someone has to get a dispute heard, and the book's legal chapter points out that this part of the law is mostly procedure with short deadlines. The book gives two Canadian examples, and the project's research adds one from Texas.

A supplier who thinks a federal tender in Canada was run unfairly complains to the Canadian International Trade Tribunal. Its Procurement Inquiry Regulations give the supplier ten working days from the day the basis of the complaint became known, or reasonably should have.

{{cite: lawyers-citt-ten-days}}

The Tribunal then has five working days to decide whether the complaint goes ahead. Under the Procurement Inquiry Regulations it asks whether the information discloses a reasonable indication of three things: that the complainant is a potential supplier, that the complaint concerns a designated contract, and that the procurement was not conducted in accordance with the trade agreements.

{{cite: lawyers-citt-screening}}

Someone suing the Ontario government for damages has to give notice first. Ontario's Crown Liability and Proceedings Act, 2019 asks for the notice at least 60 days before the proceeding starts, and a proceeding brought without it is a nullity.

{{cite: lawyers-ontario-crown-notice}}

In Texas, where the project's price data comes from, a dispute on a state highway contract starts inside the transportation department. Under the contract claim procedure in the Texas Administrative Code, the prime contractor files a claim, the department's Contract Claim Committee tries to resolve it and gives a written decision, and a contractor that disagrees has 20 days to ask for an administrative hearing.

{{cite: lawyers-texas-contract-claim}}

None of those doors asks for the bot. They ask whether the claimant is the right person, in the right place, on time. The book draws two consequences for the design. The record has to be ready on the first day of a dispute, because ten working days is not long enough to reconstruct anything. And its first reader will probably not be a judge: most construction disputes end inside the contract's own claim process, in adjudication or in arbitration, in front of a few experienced people with a deadline, reading a file. On the project's reading the Texas claim committee is a better picture of that audience than a courtroom. A record that only a computer scientist can read fails it ([the reading record](bp-reading-record.md)).

## Admissible is not the same as reliable

A legal department asks two questions. First, would the record survive a challenge: kept at the time, by whom, unchanged since? That has good, cheap answers ([the reading record](bp-reading-record.md)). Second, was the method reasonable to rely on at all? An authentic signature proves a named person approved a number, not that a careful person should have. If the tool can be wrong by an amount nobody has measured, the signature shows that someone signed something they could not quantify. That is why the project insists on a stated error.

The law already separates the two questions. Vermont has a statute that presumes a record verified on a blockchain is authentic and dated, and the same statute stops the presumption short of whether the record's contents are true.

{{cite: lawyers-authentic-not-true-vermont}}

The Canada Evidence Act makes the same split in different words. For an electronic document, it asks whether the system that kept the record had integrity, not whether the record is right.

{{cite: lawyers-authentic-not-true-canada}}

## The bidder's own loss

Under today's law, a bidder whose bot prices a job too low carries its own loss. Three points in the book's legal chapter lead there.

- **The loss is the wrong kind for a lawsuit.** Some legal scholars argue that the developer of an AI agent should pay for the harm it causes, with insurance alongside; Maarten Herbosch makes that case in a 2025 law review article. That argument is built for injury and damaged property. A price that is too low causes neither. It causes pure economic loss, which products liability does not cover and negligence rarely reaches.
- **The bid binds.** In Canada a bidder is held to a price it did not mean, even when it tells the owner about the error before the contract is awarded ([the liability gap](bp-liability-gap.md)). American law is often kinder to a proven clerical slip, and where it lets the bidder withdraw, the bonding company is released from the bid bond too ([sureties](bp-sureties.md)). A price that is plausible but wrong is not a slip.
- **A well-informed user carries more.** The better a user knows a tool's risks, the more of the loss it is expected to carry, and a published test with known error rates makes a bidder very well informed. That is the project's own reading, and it is the reason a bidder would buy insurance, not an argument against the test.

So the realistic routes are contract terms and insurance, not a claim against the vendor. The vendor knows its own bot's error record better than anyone, which makes it the natural seller of the insurance even when the bidder carries the loss ([margin insurance](bp-margin-insurance.md)). The book does not ask for the insurance to be made mandatory. The case for mandatory insurance rests on benefits that spill over to everyone, such as safer roads. In bidding, most of the benefit goes to the bidder and the buyer, and they can price it between themselves, so a voluntary policy priced per job is enough. The book adds that the insurance that does exist for AI is priced the way a scientist would test a tool: the insurer wants to know where the tool is valid, how large its errors are and how often they come, and whether the tests behind those numbers are sound ([who insures AI](bp-insurance-who-insures-ai.md)).

The book also expects a hard case to challenge the bid that binds. In Carol Rose's terms that rule is a crystal, and Rose found that such rules soften after a forfeiture, a loss far out of proportion to the lapse. Her example of the way back is title insurance, which made buying land crisp again after courts had muddied the land records, and the book reads margin insurance the same way ([crystals and mud](bp-crystals-and-mud.md)).

{{cite: rose-title-insurance}}

## What the harm is measured against

Herbosch's 2025 article also proposes a measure for the harm itself. Harm, he writes, should be assessed not only by comparison with a world that has no AI agent in it, but also with the outcomes reasonably achievable with AI systems and agents.

{{cite: herbosch-achievable}}

The book reads that as close to what it calls the reasonable bot, and adds that a published test with a known miss rate is how a court would learn what was reasonably achievable ([the standard bot](bp-reference-bot.md), [the tool test](bp-tool-test.md)). Two cautions go with it. Herbosch makes the point about strict liability towards third parties, so carrying it over to a bidder's own loss is the book's step and not his. And it is a scholar's proposal, which no court has adopted as far as the project found.

## What the book leaves to counsel

The book raises three questions here and leaves them to counsel.

- **A sealed record and a duty to speak.** Some duties to speak already exist, and the book proposes no new one. The American Institute of Architects' standard instructions to bidders, A701, have the bidder notify the architect of the errors, inconsistencies or ambiguities it discovers. On American federal contracts, a patent ambiguity, one a reasonable bidder should have seen, is read against a contractor who did not ask about it before bidding (*Triax Pacific v. West*, 1997). A bot's record can show what the bidder discovered, and once a reasonable bidder's bot would have found an error, the error is patent. How a sealed record sits with a duty to report what was discovered is a question for the bidder's counsel.
- **The signer's own insurance.** Whether a signer's professional insurance answers for a signature on a bot's reading, and whether an employee who signs stands differently from a consultant, depends on policies being rewritten now. Each signer would have to ask their own insurer ([the sign-off](bp-sign-off.md)).
- **Competition.** A reference that many bidders check their prices against could pull their bids toward one number. The book does not claim the question is settled: it is one for competition counsel, and one to put to a competition authority before any part of the standard goes beyond trial use ([the competition risk](bp-competition-risk.md)).

## What a legal department needs to start: two clauses

The book says a survey of who is liable under today's law is useful but is not what a legal department needs to start. It needs two clauses.

- **A scope written as a contract term:** which kinds of contract, which sizes and which kinds of line the method applies to, in words the buyer's procurement policy can adopt and a tribunal can read. "This is what the tool is not for" in a manual is a description. In a policy it is a limit.
- **A clause for a trial run** that says who carries the risk when the method is wrong. Without it, a pilot is a liability nobody has priced, sitting on the buyer's books.

From the same chapter, a list of what the standard must do so that a legal department and its insurer can live with it: say clearly who is relying on what; make the human decision visible; come with tests good enough to price, tails included; and be written so that following it is strong evidence of care, even though it can never be a shield ([who is liable](bp-liability-gap.md)).

## Each of the three standards has to hold up in law

- **The documents standard** has to settle which copy wins when the machine-readable tender and the PDF disagree. Courts often treat the meaning of a standard-form contract as a question of law (*Ledcor Construction v. Northbridge Indemnity*, Supreme Court of Canada, 2016), and a court will want to know which words the parties agreed to ([the tender template](bp-tender-template.md)).
- **The tool test** has to be one any vendor's bot can pass, not a mandate to use one particular bot, because Canada's trade agreements bar a buyer from naming one brand without accepting equivalents (Canadian Free Trade Agreement, Article 509). The bot that sits it has to be a fixed and identified version, scoped, with what it is not for written down so the scope can go into a contract ([the tool test](bp-tool-test.md)).
- **The sign-off** has to name the person who relied on the reading and record what they checked, because that is the decision a tribunal will review ([the sign-off](bp-sign-off.md)).

The book's summary: none of this makes the bot more accurate, and all of it makes the bot's accuracy something a legal department can point to. In its words, "The deck builder can keep his chatbot. The legal department needs a witness."

How a court would treat the bot's own reasoning is on [a bot's reasoning in court](bp-bot-evidence-in-court.md), and what contract law makes of a bid nobody signed is on [when a bot bids on its own](bp-bot-bids-alone-law.md).

## What this means for the design

The keyholder, the named person who signs with a reason, is the part a legal department will look for first. A bot's number will not stand alone for this audience until a standard exists that a court already trusts. Until then, the bot's job is to make the person's reasons better and faster and leave a trail. The project's long-term goal is a bot that can bid on its own, and the signature is today's step toward it ([autonomous bidding](bp-autonomous-bidding.md)).
