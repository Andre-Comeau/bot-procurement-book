---
id: bp-glossary
title: "Glossary of AI construction procurement terms (Bot Procurement), one meaning each"
type: reference
status: draft
summary: >
  The terms used across the Bot Procurement modules, each with one meaning. Where a module uses one of
  these terms, it means what this glossary says. Bot Procurement itself is a proposal; its test has not been run.
updated: 2026-12-05
audience: [everyone]
questions:
  - What does a term used in Bot Procurement mean?
  - What is a keyholder?
  - What is a standard bot?
  - What is the difference between Bot Procurement and Bot Construction?
  - What is a bid spread?
  - What is a construction surety?
  - What do deductible, basis risk and aggregate limit mean for AI insurance?
related:
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-overview, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-two-names, relation: see-also}
sources:
  - {title: "Bot Procurement, appendix C, 'Glossary'", url: "https://books.andrecomeau.xyz/bot-procurement/working/app-c-glossary/"}
book: [app-c-glossary.md]
---

# Glossary of AI construction procurement terms (Bot Procurement), one meaning each

> Every Bot Procurement module uses these terms in the meanings below. Bot Procurement itself is a proposal; its test has not been run and no standards body has adopted it.

Each heading carries an anchor, so a term can be cited as `bp-glossary.md#<anchor>`. Where a term names something the project proposes, the definition says "proposal" in the same sentence.

### Bot Procurement {#bot-procurement}
A proposal, made in 2026 by a public project, for how a bot that prices or checks a construction bid could be relied on, through three standards: documents written for machines to read (the template), a public test of the bot (the tool test), and a sign-off by the person who relies on its reading. It is also the name of the book that argues for it.

Not to be confused with procurement of bots (buying AI software); the proposal is about bots used inside procurement.

### Bot Construction {#bot-construction}
The wider field Bot Procurement belongs to: construction work arranged, priced, administered and eventually built with bots, from documents written for machines to robots on site, built on what the trades already know. Bot Construction is where the work leads; Bot Procurement is the part kept small enough to test first.

### Tender {#tender}
The package a buyer issues to invite priced offers for construction work (drawings, specifications, a list of pay items with quantities, and the conditions of contract), and the competition that follows until the bids are opened.

Also called: solicitation, bid package, invitation to tender.

### The tender as the interface {#tender-as-interface}
The book's picture of the tender as the single point of contact between the design side and the building side, like a software interface: each side answers through it and neither has to show the other its internal workings. The bill of quantities is the call; the bid is the answer.

### Change (change order) {#change}
A priced alteration to the work after the contract is signed. Because only the builder already on site can practically do the work, every change is a purchase from a supplier of one, and the buyer has to justify the price without a market.

### Fair and reasonable {#fair-and-reasonable}
The test a public buyer applies to a price it cannot get from competition, such as a change: a written justification that the price is in line with what the work should cost, built from past tenders, price books and judgment.

### Engineer's estimate {#engineers-estimate}
The price a buyer's own engineers put on the work before the tender, used to judge the bids.

### Estimator (the project's) {#estimator}
A pricing bot the project is building, which will estimate the price of each line of a tender from past public bids. In development; its early versions were checked on public Texas highway bids. The version checked in October 2026 leaned low, having started from a floor; the version rebuilt in November leans high, about 8 percent above the winning bid.

### Fair and Reasonable Evaluator {#evaluator}
A checking bot the project plans to build on the estimator, which will price each line of a change, compare it with what the market has paid, flag lines that are unusually high or low, and draft the fair-and-reasonable memo for a named person to decide and sign.

### Second opinion {#second-opinion}
What a pricing bot's number is until its error is small enough and well enough known to stand on its own: a check beside the engineer's estimate and the reviewer's judgment, not a replacement for them.

### Keyholder {#keyholder}
The named person who reviews a bot's draft, adjusts the flagged lines, decides and signs, with a reason. A flag is sent to a keyholder; a bot does not sign. The signature is today's step; the goal is a bot that bids on its own, with the keyholder free to sign but not obliged to check every line.

### Flag {#flag}
A written note from a bot that a price, an item or a document needs a person's decision, sent to someone whose job it is to act on it. The book's rule of thumb: a flag without an owner is a flag nobody reads.

### Standard bot {#reference-bot}
A published, versioned bot that reads a tender the way the standard says it should be read, so that anyone can run it again and find its readings within a published range. It is the proposed measure for any other bot's reading. It reads, and the price comes from the Model. A proposal; no standard bot has been adopted.

Also called: reference bot, the name earlier versions of this edition used.

### Reasonable bot {#reasonable-bot}
The legal idea the book proposes: a standard of conduct for a bot's reading of a tender, modelled on the reasonable person of the common law, and given a concrete form by the standard bot.

### Template {#template}
The proposed form of a tender written for machines: plain text, Markdown for the parts people read, JSON for the parts machines count, an identifier on every requirement, a shared name for every pay item, and a new version of the file for every addendum. A proposal.

In the book: Template (tender template).

### Record {#record}
The entry kept for each bot reading someone relies on: which documents were read (by fingerprint), which bot and version, with what settings, what it found, when, and who chose to rely on it. It is what lets a dispute be settled after a loss. A proposal; it is a clause in the tool test and the sign-off rather than a standard of its own.

In the book: Record (run record).

### Tool test {#tool-test}
The second of Bot Procurement's three standards: a public set of tenders a pricing bot has never seen, one fixed way of scoring its prices against what bidders bid, and a published miss rate with a tolerance around it. A bot that lands inside the tolerance on that set passes. A proposal; it has not been run, and its tolerance waits for evidence from the project's estimator.

### Sign-off {#sign-off}
The third of Bot Procurement's three standards: before relying on a bot's reading of a tender, a named person confirms that the bot passed the tool test for that kind of work, that it read the version of the documents that governs, and that someone able to overrule it looked at what it found, then puts their name to the reading. A proposal.

### PDF zombie (the zombie garden) {#pdf-zombie}
The book's image for tender documents issued as PDFs: dead as a technology, still walking as a protocol, because the PDF inherited the stamped paper set's place in law. It is safe (nothing changes) and has no liveness (nothing can grow). The garden is the set of practices built to live with them.

### Witness and Oracle {#witness-oracle}
A design for an owner's bot split in two: the Witness reads the records; the Oracle checks what leaves and never touches the files. Used when outsiders see a bot's results.

### Listener {#listener}
A proposed buyer-side bot that collects bidders' questions during a tender, whether from people or bots. A question raised by any bidder's bot is answered to every bidder, by a new version of the template.

### Buyer as its own insurer {#buyer-as-insurer}
The book's base case for who carries the risk of relying on a bot's price: the buyer has the standard bot read its tender and the Model price it, publishes that number as the reference price and stands behind it, with third-party insurance for the smaller buyers and bidders it would not cover. The rule that would govern the promise is not written yet. A proposal.

### Margin insurance {#margin-insurance}
A proposed insurance product for bidders who rely on an estimating bot. In the book's main design, on the day of award the bid is compared with a published reference price for the same job; the bidder keeps the first 5 percent of the contract price, and the cover pays 80 percent of the gap beyond that, never more than the job really lost. A bid more than 15 percent below the reference price is not covered. The book keeps two other designs: an average across a bidder's completed contracts, which was the project's first design, and a guarantee across all of a vendor's clients. In full, margin insurance for construction bids. No insurer offers it.

### Adverse selection {#adverse-selection}
The firms keenest to buy a policy tend to be the ones most likely to claim. Cover sold with the bot, for every bid it prices, leaves none to pick.

### Aggregate limit {#aggregate-limit}
The most an insurer will pay in a year across every customer of one bot. With it, a shared bad year cuts every claim in proportion.

### Basis risk {#basis-risk}
The gap between what a policy that pays on published numbers pays and what the customer actually lost.

### Deductible {#deductible}
The first part of a loss, which the customer pays. In the book's design, the first 5% of the contract price.

### Moral hazard {#moral-hazard}
Being insured can make a customer less careful. A deductible, and a share of the rest kept by the customer, are the usual repair.

### Reference price {#reference-price}
A published price for a job, worked out by a published method from dated public prices, that a claim is settled against. The Model is the project's first attempt at one.

### Model {#model}
The project's published estimate of what a job should cost, given as four prices rather than one: the floor, then small firms working together, then a mid-sized firm, then a large firm with all its costs. The tool test measures those four prices against winning bids, and a sound bid below the floor counts against the Model first. It is in development ([the Model](bp-model.md)).

### Range {#range}
The published band around the standard's answer inside which another answer counts as reasonable. A tool whose answers land inside it on the test set can be deemed reasonable, and a policy covers only a price inside it. In the book's insurance design the range ends at a bid 15 percent below the reference price.

### Trigger {#trigger}
What sets off a payment under a policy. In the book's design it is a bid more than 5 percent of the contract price below the reference price on the day of award, on a job that goes on to lose money.

### Estimate file {#estimate-file}
The record of an estimate and what went into it, with the costs the bidder declared, fixed and time-stamped before the tender closes. It stays the bidder's own.

### Reinsurer {#reinsurer}
An insurer's insurer, which takes on the worst years in return for part of the premium.

### Risk tolerance {#risk-tolerance}
How large a swing in profit a firm can carry without real harm. The less it can carry, the more a policy is worth to it.

### Typical miss {#typical-miss}
The book's one number for how widely a bot's prices scatter: about two prices in three land within it, counted from the middle of the bot's prices. The realistic target is 4.5%, against the bidder's own cost.

### Patent and latent errors {#patent-latent}
Errors in tender documents that a careful bidder should see (patent) and those it could not reasonably find (latent). Tender law treats them differently, and a standard bot would sharpen the line between them.


### Bill of quantities {#bill-of-quantities}
A list of every item of work in a tender with its measured quantity, so that each bidder prices the same list. Highway agencies call the items pay items, and their bids already travel as a price per item.

### Hard bid {#hard-bid}
A tender won on price alone, usually as a lump sum, by the lowest bidder that meets the terms.

### Lump sum {#lump-sum}
One price for the whole of the work, or for a few large parts, instead of a price for each line. A lump-sum contract gives a price check no line prices to compare, so the check first has to break the work into parts it has seen before.

### Slack {#slack}
Time, money and cushion kept between the parts of a system so that nobody has to know everything: the long tender period, the bidder's cushion for errors in the drawings, the contingency. The book argues for more capacity to read instead of more slack.

### Cap, key, fee and published check {#four-answers}
The four ways software handles a flood of requests, used in the book for a flood of AI-written bids: a cap limits how many anyone may send (construction's shortlist), a key decides who may send (prequalification), a fee makes each sender pay (the bid bond and the cost of bidding), and a published check tests every request against rules everyone can read. Bot Procurement builds on the published check.

### Thicket {#thicket}
The crowd of new bids that springs up once preparing a bid becomes nearly free, as a thicket fills the gap where an old oak's heaviest limb was cut. The limb is the old cost of bidding, which kept the stack of bids small enough for a committee to read.

### Stipend {#stipend}
A payment from the buyer to losing bidders on a large job, to cover part of what their bids cost to prepare. United States design-build rules allow it.

### Bid depository {#bid-depository}
An office that receives trade contractors' sealed prices on bid day, stamps them with its own clock and passes them to the general contractors bidding the job. Some Canadian provinces and territories run them.

### Bid spread {#bid-spread}
The gap between the lowest bid and the next one, as a percentage. Bonding companies (sureties) read it first: one large bonding company asks its contractor for a letter of explanation when the next bid is more than 10 percent higher. On Texas and California highway contracts that happens about one time in three ([sureties](bp-sureties.md)).

### Surety {#surety}
The industry's word for a bonding company: a company that guarantees a builder's promise to the buyer through a bid bond and, if the builder wins, performance and payment bonds. The builder and its owners sign an indemnity agreement to repay any loss, so a surety underwrites the firm rather than the price ([sureties](bp-sureties.md)).

### Jigbot {#jigbot}
A robot a tradesperson sets up and teaches for the task at hand, the way they would build a jig: a device that holds the work and the tool in the right relation so a hard cut can be repeated safely. The setting stays with the person who made it. A term the book proposes.

### Bot admin {#bot-admin}
The project's name for the far stage where machines keep track of the work and the documents on a project, not the people. It replaced "bot monitoring".
