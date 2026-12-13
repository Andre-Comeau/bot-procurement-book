---
id: bp-reading-record
title: "The reading record: what an AI read, when, and who relied on it"
type: proposal
status: draft
summary: >
  The project's proposal that every bot reading someone relies on leaves a record: the documents read
  (by fingerprint), the bot and its version, its settings, what it found, when, and who chose to rely
  on it. After a loss, only the record can settle whether the bot's price was wrong or the work went
  badly. It is a proposal.
updated: 2026-12-13
audience: [lawyers, insurers, buyers, bidders, auditors, standard writers]
questions:
  - What should be recorded when an AI prices or checks a construction bid?
  - How do you prove which version of a bot read which document?
  - Why does a record matter after a loss?
  - Who keeps the record, the buyer or the bidder?
  - How would a forged bid record or forged price data be caught?
  - Does the project train its estimator on synthetic prices?
  - Why can a bot's log or a signed declaration mislead a buyer?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-reference-bot, relation: supports}
  - {id: bp-sign-off, relation: supports}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-buyer-as-insurer, relation: supports}
  - {id: bp-evaluator, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-model, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price'", url: "https://books.andrecomeau.xyz/bot-procurement/the-estimator-and-the-evaluator/"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Calm Tech Institute, 'Calm Technology Workshop Report: AXIS Gallery Tokyo', 2026 (Amber Case's banana peel, from her talk at the AXIS Gallery, Tokyo, on 4 March 2026)", url: "https://www.calmtech.institute/post/calm-technology-workshop-report-axis-gallery-tokyo"}
book: [the-estimator-and-the-evaluator.md, three-standards.md, the-legal-department.md, how-ai-fails.md]
terms: [Record, Keyholder, Witness and Oracle]
---

# The reading record: what an AI read, when, and who relied on it

> The project proposes a record for every bot reading someone relies on. It is a proposal. In the human book this is kept backstage, as methodology; here it is set out in full.

## In short

- **Fields:** the documents read, by fingerprint; the bot, its version, its prompt and settings; what it found and flagged; when; who asked; who chose to rely on it and with what reason.
- **Chained:** each entry carries the fingerprint of the one before, so a later edit would show.
- **Two copies:** bidders will keep a record only if it is theirs, so the buyer and each bidder keep their own.
- **Forgery:** a fingerprint preserves a fake as faithfully as a real file, so every input is fingerprinted when it arrives, with its source and the time, checked against a second source, and checked for the impossible.
- **Where it sits:** the record is a clause in two of the book's three standards, the tool test and the [sign-off](bp-sign-off.md), not a standard of its own. The book's reason is that logging is cheap for a machine. Without it the test cannot be rerun and the sign-off has nothing to point at.
- **Purpose:** after a loss, each side tells the story differently; only the record settles whether the bot's price was wrong or the bidder built badly.

## Why it matters more than accuracy

An accurate bot without a record cannot defend a single number after the fact. A less accurate bot with a record can show exactly what it read and what it said, and a court can rerun it. The project's legal research points the same way: in the first US challenge over an agency's AI-assisted evaluation, the court ordered the AI evaluations into the record ([the Trax case](bp-trax-case.md)). Considered AI output is becoming part of the procurement record whether anyone designed for it or not.

## What a court would ask for

Chapter 16 of the book imagines a case that has not happened yet: a tender with an excavation line twice what the ground needs, three bidders' bots reading it, one bidder pricing the line cheap and saying nothing, and a losing bidder who sues. To answer, the book says, a court needs four things: a reasonable reader, a published version of the standard bot that anyone can rerun ([the standard bot](bp-reference-bot.md)); how often that reader is wrong, measured on contracts it never saw ([the tool test](bp-tool-test.md)); a trail showing who read which version of the tender, and when, which is this record; and a person who chose to rely on the reading and signed ([the sign-off](bp-sign-off.md)). The case in full is on its own page ([the bot in the witness box](bp-bot-in-the-witness-box.md)). A hosted AI that changes underneath its users cannot be rerun, and a bot with pinned weights can, which is why the project's first version runs on an offline model whose weights do not change.

## Where the record could be kept

Two existing standards offer a home. An extension to the Open Contracting Data Standard for signed readings would put them beside the contract data governments already publish. The ISO 19650 common data environment gives each file a status, a revision and an approval, and the project's reading maps the bid as sent onto its published state and the record a court or insurer reads later onto its archived one ([existing standards](bp-existing-standards.md), [where the standards would attach](bp-standards-map.md)).

## What the evaluator records

The project's planned [Fair and Reasonable Evaluator](bp-evaluator.md) logs each request: who asked, when, which version of the model answered, which past tenders each price cites (contract, date, item, prices), what was flagged, and what the named reviewer decided and why.

## The bidder's fear

A record that proves a clerical slip also proves that the firm's bot saw an error in the drawings and the firm said nothing. That is why bidders will want their own sealed copy, and why the book treats disclosure of errors as the bidder's decision, not the bot's ([stakeholder: bidders](bp-stakeholder-bidders.md)).

## The banana peel: what a record should not claim

Amber Case, who writes about calm technology, has a simple test, as chapter 13 of the book tells it: the outside should tell you what is going on inside, the way a banana peel tells you when the fruit is ready. The Calm Tech Institute's report on a workshop at the AXIS Gallery in Tokyo on 4 March 2026 records her example.

{{cite: calm-banana-peel}}

The book doubts that tenders will ever earn her designation, and still takes the peel as a fair goal for the bots and for the standard they are read against. Its worry is that a peel can be dressed up. Ask bidders to log what their bots found, or to sign a declaration that they raised everything, and the logs and declarations become something to manage. An unscrupulous bidder will follow the letter and not the spirit. A scrupulous one will follow both, and the buyer will read the tidy log as a sign that the documents had no defects. Either way the peel claims to know more about the fruit than it does.

The honest design, the book says, admits the uncertainty and lets it change the price. The estimator is being built to work that way, with flagged lines and a published miss ([the estimator](bp-estimator.md)). A bidder who bids against a flagged line knows the risk is there, and so does the buyer ([what AI gets wrong](bp-ai-failure-modes.md)).

## Proving the record is the one made at the time

The book's legal chapter calls this an old problem with cheap answers: a fingerprint of every file, which is a short code that changes completely if a single character changes, and a dated copy held by someone who is not the buyer. The project's design adds three habits. Chain the entries, so that each one carries the fingerprint of the one before it and a deleted or reordered entry breaks the chain. Once a day, publish the latest fingerprint somewhere nobody controls alone, or have a timestamp service vouch for when it existed. And keep at least two copies, one of them with someone who is not the buyer.

A fingerprint proves when something was written down. It cannot prove that what was written down was true. The law makes the same split between a record that is authentic and a record that is right, so the record answers for admissibility and the tool test answers for reliability ([what legal departments need](bp-stakeholder-lawyers.md)).

## Forged readings and forged inputs

A public standard is one that anyone may build to. On the project's reading, a second vendor, a university or a contractor's own team should be able to build a bot from scratch, run it against the public test, and produce readings in the same format as the standard bot's ([the standard bot](bp-reference-bot.md)). The book names the problem that comes with that: if anyone can produce a reading in the standard's format, anyone can produce a fake one, such as a forged list of bid results, a doctored set of past prices fed in as history, or a record of a run that never happened. In the book's words, the deep fake of construction will not be a video. It will be a spreadsheet.

A fingerprint does not stop this, because it faithfully preserves whatever it is given, fakes included. The book puts the defences earlier, where data comes in.

- **Fingerprint every input when it arrives,** with its source and the time, so that a later dispute can fetch the source again and compare. In the project's design that means the bids at the moment of opening and the public bid tabulations at the moment of download, with the address they came from, before any bot touches them.
- **Check each input against a second source,** since award minutes, published low bids and contract totals should all agree with the line items.
- **Check each input for the impossible:** quantities no job could have, prices outside anything ever bid, the same bid appearing twice.

The book adds that the defences can be tried in turn: by a second, independently built bot that prices the same lines, by a red team that hunts for the inputs that make the bot say something absurd, and by doctored bids planted in test runs on purpose, with a published count of how many the checks caught. The project's design adds one more trial: change something that should not matter, such as the order of the lines or the wording of a description, and confirm that the price does not move. The book's conclusion is that a standard that ignores forgery invites it ([what AI gets wrong](bp-ai-failure-modes.md)).

## Aside: Witness and Oracle

When outsiders see a bot's results, the project's design splits the bot in two: a Witness that reads the records and an Oracle that checks what leaves and never touches the files. A buyer running a plain program on its own records needs a simpler safeguard: the AI writes and tests the program on public data, and only the code moves onto the buyer's computer.

## Aside: a public log without a currency

A fingerprint of each issued document, written to a public, append-only, timestamped log that nobody in the tender controls, proves which version existed when. A transparency log of the kind used for web certificates does this without any blockchain or currency.

## Aside: where planted fakes come from

A generative adversarial network, or GAN, is a pair of programs trained against each other: one makes fakes, the other tries to catch them, and each gets better because of the other. It is one of the main ways deepfakes are made. On the project's reading the estimator does not need a GAN, and training it on synthetic prices would weaken the one claim it can make, that it learned from real ones. What the project borrows is the habit of mind: plant fakes on purpose, count how many the checks catch, and publish the count.
