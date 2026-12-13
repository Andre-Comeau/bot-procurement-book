---
id: bp-stakeholder-one-pagers
title: "Bot Procurement on one page for each stakeholder: the problem, the gain, the ask and the first step"
type: stakeholder
status: draft
summary: >
  Appendix G of the book gives each of seven stakeholders the case for Bot Procurement, a proposal, on
  a single page: bidders and estimators, public buyers and owners, the trades, designers and
  consultants, software vendors, legal departments, and insurers, bonding companies and brokers. Each
  page has the same five parts: the problem, what the standard would give, what it asks, the first
  step and the chapters to read. The figures come from the project's insurance business analysis and
  not from insurers' quotes.
updated: 2026-12-13
audience: [bidders, estimators, public buyers, trades, designers, AI vendors, lawyers, insurers, sureties, brokers]
questions:
  - What does Bot Procurement offer a bidder, in one page?
  - What does Bot Procurement ask of a public buyer?
  - What is the first step for a software vendor, a designer or an insurer under Bot Procurement?
  - What would the standard give legal departments?
  - Which chapters of Bot Procurement should each stakeholder read?
related:
  - {id: bp-about-the-book, relation: part-of}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-who-to-talk-to-first, relation: see-also}
sources:
  - {title: "Bot Procurement, Appendix G, 'One page for each stakeholder'", url: "https://books.andrecomeau.xyz/bot-procurement/one-page-for-each-stakeholder/"}
book: [one-page-for-each-stakeholder.md]
terms: [Estimate file, Margin insurance, Reference price, Template, Tool test, Sign-off, Record, Jigbot, Bid depository, Pure economic loss, Autonomous bidding, Second opinion]
---

# Bot Procurement on one page for each stakeholder: the problem, the gain, the ask and the first step

> Summaries of the book's stakeholder chapters. Nothing here has been adopted, the standard has not been run against any test, and no insurer offers the policy described.

## In short

- **What it is:** Appendix G of the book. Each page summarizes one stakeholder chapter, for a reader who wants the case on a single page before reading the chapter.
- **The shape:** every page has the same five parts: the problem, what the standard gives, what it asks, the first step, and where to read more.
- **The figures:** they are the book's own, in dollars and as a percent of the contract. They come from the insurance business analysis in chapter 2 and not from quotes.
- **How to answer an ask:** open an issue in the book's [repository on GitHub](https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose). Issues there are public.

## For bidders and estimators

- **The problem.** Most bids lose, about five in six, and estimating is paid for out of the jobs a firm wins. On a typical highway job the two lowest bids differ by about 5 to 8 percent, which is about the whole profit on that job. A bot can price faster, but a bot that misses low wins the jobs it got wrong.
- **What the standard gives.** A check before the bid goes in: the bidder's price against a public reference, with the far misses sent back to be priced by hand. Insurance on the margin for the misses that get through. In the project's insurance analysis, a policy for a checked bot at the 4.5 percent target costs about 0.037 percent of the contract when bought with the software, about $3,000 on an $8 million job, or about 0.050 percent, about $4,000, through a broker. Most of the gain comes from cheaper estimating and not from the insurance: about 1.6 percent of the work won, against pricing everything by hand.
- **What it asks.** Declare your own costs in the estimate file on bid day, such as owned equipment, crew rates and a nearby yard. Keep your books, as you already do for your bonding company.
- **First step.** Once a public version of the estimator is out, run it beside your own estimate on live tenders and compare.
- **Read.** Chapters 7, 2 and 15 ([bidders](bp-stakeholder-bidders.md), [margin insurance](bp-margin-insurance.md), [the estimator](bp-estimator.md)).

## For public buyers and owners

- **The problem.** AI makes bids cheap to write, so more of them arrive, they look alike, and every small difference in scoring becomes a protest. A buyer cannot hire its way out, and the law will not let it shut the door.
- **What the standard gives.** A published check that sets a reasonable baseline for every bid, with a measured miss rate, so that the person who signs the award signs a rule applied and not a judgment made. A second opinion on every change order after award. Tenders written as data, so every bidder's bot reads the same thing.
- **What it asks.** Publish your bid tabulations under an open licence: they are the market's record that the check reads against. Issue the template beside the PDF and say which one governs. Answer any bot's question to every bidder. The base case of the plan asks one thing more: publish a reference price for the job and stand behind it, carrying the loss if the number was wrong.
- **First step.** Pilot one tender with the template beside the PDF, with every reading signed.
- **Read.** Chapters 6, 2, 1 and 15 ([buyers](bp-stakeholder-buyers.md), [the buyer as its own insurer](bp-buyer-as-insurer.md), [the evaluator](bp-evaluator.md)).

## For the trades

- **The problem.** More people now manage the work than do it. Paperwork, not skill, decides who gets to be a principal.
- **What the standard gives.** Cleaner tenders and cheaper paperwork, so a small team can bid as a principal. In time, the jigbot: a robot the tradesperson sets up and teaches, the way they build a jig today.
- **What it asks.** Say whether a second protocol, this one for bots, fits the hand that built the first. The first is the bid depository, where a trade contractor's price goes in sealed and time-stamped for the general contractors to collect. The trades helped build it, out of an envelope and a clock, to keep a price where it was put.
- **First step.** One trade, one bid depository, one tender run with the template.
- **Read.** Chapters 8 and 18 ([the trades](bp-stakeholder-trades.md), [where this leads](bp-future.md)).

## For designers and consultants

- **The problem.** A design firm earns its fee on the documents and loses it afterwards, in questions, addenda and changes that trace back to gaps in the documents.
- **What the standard gives.** A check of the documents before issue, in stages. First, bots read the set and list conflicts. Then several bots that have passed the tool test count the quantities, each alone. Later, bots rebuild the model and compare. The result is fewer questions during construction, and quantities counted twice.
- **What it asks.** Share which questions on your last project a check would have caught. Keep the seal and the last word on what the documents mean.
- **First step.** Run the reading stage on a set before it goes out.
- **Read.** Chapters 9 and 4 ([designers](bp-stakeholder-designers.md), [tenders as data](bp-tenders-as-data.md)).

## For software vendors

- **The problem.** No vendor publishes how far its prices miss, so a buyer, a bonding company or an insurer cannot tell a good bot from a cheap one. General-purpose AI is coming for the specialized tools.
- **What the standard gives.** A public test that lets a good bot prove itself and a cheap one earn trust. Insurance on the outputs, which needs a measured error rate and gives the vendor a premium market. A vendor can sell the insurance with the bot as a licensed agent, as Procore already does for builder's risk through its own brokerage. In the project's insurance analysis that cuts the premium by about a quarter, from about $4,000 to about $3,000 on an $8 million job, which is from about 0.050 percent to about 0.037 percent of the contract.
- **What it asks.** Sit the test in public, with a fixed, identified version and a stated scope.
- **First step.** Run your bot on the public test set and publish the score. No public test set exists yet.
- **Read.** Chapters 10, 16 and 2 ([vendors](bp-stakeholder-vendors.md), [the tool test](bp-tool-test.md)).

## For legal departments

- **The problem.** A wrong price causes pure economic loss, which products liability does not cover and negligence rarely reaches, and in Canada the bid binds even when the bidder spots the error. In the book's words, a legal department needs a witness, not a chatbot.
- **What the standard gives.** A record of what the bot read, when and in which version, that a court can check. A published test and tolerance to show care. A person who signs today, and a route to autonomous bidding that the law already allows: the bid binds, and margin insurance carries the plausible errors.
- **What it asks.** Say what you would need to see before relying on a bot's reading, and whether the three standards answer it.
- **First step.** Review the sign-off and the record against your own procurement rules.
- **Read.** Chapters 11 and 16 ([lawyers](bp-stakeholder-lawyers.md), [the reading record](bp-reading-record.md), [the sign-off](bp-sign-off.md)).

## For insurers, bonding companies and brokers

- **The problem.** Insurers already insure AI performance, one product at a time, with a custom assessment for each. Nobody insures construction prices, and there is no loss history.
- **What the standard gives.** One public test and reference standard that every product is measured against, so the assessment is done once. A policy that pays only the bot's part of a shortfall: the gap between the bid and a published reference price on the day of award, a number neither the bidder nor the insurer can move. A pilot whose lessons go into an open standard, and first-hand experience before anyone else.
- **What it asks.** Mark up the draft term sheet in Appendix E. The suggested starting values: the bidder keeps the first 5 percent of the contract price, the policy pays 80 percent of the rest of the gap, and the range ends at a bid 15 percent below the reference price. The premium is about 0.037 percent of the contract on each job won, about $3,000 on an $8 million job, or about 0.025 percent, about $2,000, with a yearly cap, paid at award like a bond premium.
- **First step.** A small pilot on a few bidders, reporting claims, near misses and the spread of margins.
- **Read.** Chapters 12 and 2, and Appendix E ([insurers](bp-stakeholder-insurers.md), [sureties](bp-sureties.md), [the pilot term sheet](bp-pilot-term-sheet.md)).
