---
id: bp-evaluator
title: "The Fair and Reasonable Evaluator: a second opinion on every change order price"
type: tool
status: draft
summary: >
  A checking bot the project plans to build on its estimator: it will price each line of a construction
  change against what the market has paid, cite the past tenders behind each price, flag lines that are
  unusually high or low, and draft the fair-and-reasonable memo for a named person to decide and sign.
  It is in development.
updated: 2026-12-13
audience: [buyers, consultants, auditors, bidders]
questions:
  - Can AI check whether a change order price is fair and reasonable?
  - Who decides when an AI flags a change order price?
  - What should an AI price check cite?
  - Should a price check flag low prices as well as high ones?
  - How does the evaluator keep an AI from reading a buyer's private records?
  - Why does the book say the evaluator is where the money is?
related:
  - {id: bp-change-pricing-problem, relation: answers}
  - {id: bp-estimator, relation: depends-on}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-procurement-machines, relation: see-also}
  - {id: bp-cases, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-model, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-glossary, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price'", url: "https://books.andrecomeau.xyz/bot-procurement/the-estimator-and-the-evaluator/"}
book: [the-estimator-and-the-evaluator.md]
terms: [Fair and Reasonable Evaluator, Keyholder, Flag, Fair and reasonable]
---

# The Fair and Reasonable Evaluator: a second opinion on every change order price

> The tool drafts, a person decides. In development.

## In short

- **Prices** each line of a change against what the market has already paid.
- **Cites** the past tenders behind every price: contract, date, item and the prices used, so a reviewer can go to the source.
- **Flags** items it has seen too rarely, never pricing them silently, and prices well outside its usual error in either direction.
- **Drafts** the fair-and-reasonable memo and hands it to a named reviewer, the keyholder, who reviews, decides and signs with a reason.
- **Logs** each request: who asked, when, which model version answered, what was flagged, and what the reviewer decided and why ([the reading record](bp-reading-record.md)).

## One engine, pointed two ways

The book describes two bots built to live on either side of the afternoon the bids are opened. The estimator asks its question before the tender: how much should this cost? The evaluator asks it after: are we paying too much? They began as two tools and turned out to be one engine pointed in two directions, so entangled that the book finds it hard to describe one without the other. The estimator came first and gets most of the attention. The book says the evaluator is where the money is, because its benefits arrive after the tender, where the market can no longer help ([the change-pricing problem](bp-change-pricing-problem.md)).

## How the arithmetic works

If the estimator says a tonne of asphalt should cost about $95 and is usually right within 20 percent, the evaluator can call a change at $105 within range, ask why one at $150 is so high, and ask the same of one at $50. A price that low is rarely a gift: the builder has misread the work or plans to recover the difference elsewhere ([worked cases](bp-cases.md)). The estimator's price for a line is the evaluator's reference for the same line, and the estimator's error rate is the evaluator's tolerance. The evaluator's question ends in yes or no, so the arithmetic belongs more naturally to it than to the estimator, but the two share it. Every price the evaluator checks after award becomes evidence for the next estimate.

## Why a person signs

A flag is worth something only if someone has to act on it. A flag that nobody owns costs nothing to ignore: no one answers for missing it, so a busy office misses it ([procurement machines](bp-procurement-machines.md)). The evaluator is designed around the person who signs, whom the book's game map puts at the castle gate as the keyholder. The book's examples are two machines that read public tenders and flagged the suspicious ones, in Brazil and Korea, and sat nearly unused for years: Korea's flagged about ten thousand tenders in its first decade and its competition authority investigated seven, and Brazil's auditors found theirs in disuse in 2018. Brazil's came back when a critical flag began opening an audit task that someone had to close, and Korea's after a parliamentary audit forced a rebuild.

## Keeping the AI away from the buyer's data

When an AI reads the data or outsiders see the results, the design keeps two bots apart: a Witness that reads the records and an Oracle that checks what leaves, so the bot that faces outward never touches the files ([Witness and Oracle](bp-glossary.md#witness-oracle)). A buyer running a plain program on its own computer, on its own records, needs a simpler safeguard, which the book states this way: the AI builds the tool, and it does not read the data. The book names the AI. Claude writes and tests the program on public data, and only the code, which carries no data, moves onto the owner's computer to read the owner's records where they sit. The Witness and the Oracle wait in the design for the day the evaluator reaches beyond one owner.

## Why it is worth building even at 10 percent error

Reviewing changes costs a buyer, on the author's working figures, $7,500 to $20,000 per million dollars of work, and slow reviews give contractors reasons to claim ([the change-pricing problem](bp-change-pricing-problem.md)). A tool that answers in minutes need not be perfect: even with some minor overpayments, it pays for itself the first time it keeps a contractor from finding a reason to claim. The consultants' reviews the author has seen cost 2 to 10 percent of the work they check, so at the top of that range the review costs about as much as the tool would get wrong.

## Where it sits in the project's plan

The project is still working toward the estimator's first public version, which is meant to build momentum by being something people can use and to be the working tool from which the first standard can be reverse-engineered ([where the standards would attach](bp-standards-map.md)). The evaluator's job is proof of work, because the benefits a buyer can count, the claims never started and the reviews not paid for, arrive after the tender. A builder can count some too: a change approved in days instead of weeks is paid sooner and carries less overhead. On the book's ladder to a bot that bids on its own, an owner using the evaluator is the second rung ([autonomous bidding](bp-autonomous-bidding.md)).

The book adds that none of this is free for the builder. The evaluator narrows what a builder could once make up on changes after award, and whether margins shrink at all depends on the market: with many bidders chasing every job the owner gains leverage, and with two or three it mostly gains information. The book warns that a pair of bots that only ever cut would hand every contractor the motivation that slow reviews do, and a reason to start talking to its competitors. Its answer is that a builder who cannot win on price can still win on ideas, if the tender has a way to accept a better solution and to pay its author for it ([sealed alternates](bp-pdf-zombie.md#aside-the-treasure)).

The book calls the evaluator only the first step toward a fully automated estimator. Building it opens the door to the standard, which is World 2 on the book's map, and past it lie the worlds the book can only point at: BIM for bots, bot admin and, furthest out, robotic construction.

## Aside: counting the claims that never started

Of the two benefits the book says a buyer can count, the reviews not paid for show on the books, and the claims never started do not. Timber Stinson-Schroff's essay in The Protocol Reader, following Karl Weick, calls safety a dynamic non-event: a sustained absence of events that nobody notices or counts. On the project's reading, a buyer that wants to show the evaluator's largest saving has to count it against a baseline, such as disputes per change order before and after the evaluator, with the signed memos giving the count of changes checked ([ideas from The Protocol Reader](bp-protocol-ideas.md#safety-as-a-dynamic-non-event)).

{{cite: reader-dynamic-non-event}}

## Built for buyers, not bidders

Commercial estimating software is built for bidders: it checks that a bid is not too low to make money. The evaluator's question runs the other way: is the buyer paying more than the market has paid? ([why not existing software](bp-why-not-existing-software.md)).

## Aside: lump-sum contracts

The Texas data the project was built on is the easy case: contracts are tendered line by line, so every item carries its own price. Many owners price their contracts as a few lump sums, and there the evaluator must first read the contract, find past work that looks like it, and combine those prices. Matching work to similar work is reading, not arithmetic, and it is where AI earns its place.
