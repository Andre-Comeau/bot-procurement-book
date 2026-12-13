---
id: bp-autonomous-bidding
title: "Autonomous AI bidding on construction tenders: the long-term goal, and what stands in the way"
type: future
status: draft
summary: >
  The long-term goal of Bot Procurement, a proposal made in 2026, is autonomous AI bidding: a bot that
  prices a construction tender and sends in the bid without a person checking every line. Today a named
  person signs every bid a bot drafts, and the book treats that signature as a step on the way. What
  stands between the two is a public test of the bot, a public reference price, insurance for the bot's
  errors, and tenders a bot can read without guessing.
updated: 2026-12-13
audience: [bidders, AI vendors, buyers, insurers, researchers]
questions:
  - Can AI bid on construction tenders on its own, without a person reviewing and signing the bid?
  - What has to exist before AI can bid on construction work autonomously?
  - Is autonomous AI bidding just hype?
  - Will a person still sign construction bids when AI prepares them?
  - Which construction firms are likely to adopt autonomous AI bidding first?
related:
  - {id: bp-sign-off, relation: depends-on}
  - {id: bp-tool-test, relation: depends-on}
  - {id: bp-margin-insurance, relation: depends-on}
  - {id: bp-tender-template, relation: depends-on}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-future, relation: part-of}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-two-names, relation: see-also}
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-overview, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-case-against-autonomy, relation: has-part}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-slack-and-capacity, relation: see-also}
  - {id: bp-about-the-book, relation: see-also}
  - {id: bp-one-bid-walkthrough, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
  - {id: bp-ai-strengths, relation: see-also}
sources: []
book: [the-proposal-in-brief.md, prologue.md, the-tender-and-the-flood-of-ai-bids.md, what-ai-gets-right.md, the-goal.md, insuring-the-bidders-margin.md, the-legal-department.md]
terms: [Keyholder, Sign-off, Tool test, Margin insurance, Template, Standard bot, Reference price]
---

# Autonomous AI bidding on construction tenders: the long-term goal, and what stands in the way

> The goal is a bot that bids on its own. Today a person signs. Nothing described here exists yet.

## In short

- **The goal:** autonomous AI procurement, with bots that prepare and send in bids on their own.
- **Today's step:** a named person, the keyholder, signs every bid a bot drafts and gives a reason. The book calls that signature a step on the way, not the destination.
- **What has to exist first:** a published test of the bot, a public reference price, insurance for the bot's errors, and tenders written so that a bot can read them without guessing.
- **What changes for the person:** they may still sign, and many will want to, but they will not have to. What stays with them is deciding what to bid on, changing a price when they disagree, and appealing what was decided.
- **Who moves first:** by the book's reckoning, larger private firms that trade risk for profit. The system is designed for public buyers and small firms, but the large firms are the likeliest to want it first.
- **The objection:** some software vendors call autonomous bidding hype. The book takes the objection seriously enough to answer it point by point ([the case against autonomous bidding](bp-case-against-autonomy.md)).

## Why the signature is a step and not the end

A person who must check every line of a bot's bid spends the hours the bot saved. The book's opening question is how the gains from automating procurement can ever be realised if people must always review the work of bots ([the liability gap](bp-liability-gap.md)).

Its answer is to make the signature cheaper to give and safer to rely on, until it is no longer needed. In the book's words, the aim is a bot whose record, test and insurance answer for the draft, so that the person may still sign but no longer has to.

## The rungs

The book sets out four rungs between today's signer and a bot that bids on its own, each trusting the bot a little further. The rungs carry no version numbers. The project is working toward the first rung now: its estimator and the Model behind it are not public yet, and a public version is expected in spring 2027.

| Rung | Who signs | Who carries a miss | Reached when |
|---|---|---|---|
| First rung, momentum | A person signs every line | The bidder carries every miss | A public version of the estimator is out for one kind of work |
| Second rung, proof of work | A named person signs each reading | A pilot policy covers a few bidders | An owner uses the evaluator, a first tender goes out with the template beside the PDF, and the committee work goes to the standards bodies that already meet |
| Third rung, the test | A person looks at what the test flags | Margin insurance covers checked bids | The tool test is built from the signed readings, and its range is published |
| The goal, autonomous bidding | Signing is a choice, not a rule | The insurance is sold with the bot | The tender meets the documents standard, the bot has passed the test, a reference price is published for it, and the policy is in force |

For the third rung, the book's insurance primer puts the test record the policy would need at about 540 bids to measure a bot's typical miss, and about 4,300 to count its very large misses.

## Four things that have to exist first

1. **A test of the bot.** A published miss rate, measured the same way for every vendor, so that anyone relying on the bot knows how far it can be wrong ([the tool test](bp-tool-test.md)).
2. **A public reference price.** What the job should cost by a published method fed with published, dated prices, which gives a court or an insurer something to compare a bot's price with. In the book's base case the buyer has the [standard bot](bp-reference-bot.md) read the tender, a reading anyone can rerun, and the [Model](bp-model.md) price it.
3. **Insurance for the bot's errors.** In Canada a bid binds the bidder even when the price was a mistake, and the loss is of a kind that is hard to recover from a software vendor. Insurance is what lets a firm send a bid nobody checked line by line ([margin insurance](bp-margin-insurance.md)).
4. **Tenders a bot can read without guessing.** The book argues most of this work is done. A public road tender in North America already comes with a schedule of items: a standard item number for each line, tied to the owner's standard specifications, with the quantities set by the buyer. Germany, Austria and Switzerland exchange bills of quantities as standard files. What is still loose is the edge of the tender: special provisions, addenda and drawings sent as PDFs ([the tender template](bp-tender-template.md)).

## The answer to "it is hype"

A common view in the software market is that a tool that is right nine times in ten is good enough, as long as a person checks the tenth. The book calls that a fair description of the market today and names two costs it leaves in place. The person's check is the estimating cost the bot was meant to cut. And checkers miss things too, more so when every firm runs similar bots and the misses line up across bids. Those two costs are what insurance prices, and paying for them is what lets the person stop checking every line.

The book also grants the critics two weak points in its own case. North American tenders are messier than a schedule of items suggests. And a bot can only price from a firm's own costs if the firm has kept records of them. The four objections and the book's answers to each are on their own page ([the case against autonomous bidding](bp-case-against-autonomy.md)).

## Who is likely to move first

Chapter 1 sorts firms by how much they lean on slack: the cushion of time, money and margin that construction has usually kept so that nobody has to know everything. Some larger private firms trade risk for profit, or invest heavily in their own capacity. They need slack least, and for them autonomous bidding would be one more capacity tool, with risks to manage. The book calls them the likeliest early adopters, wanting it as a turnkey way to manage the risk side of a bid.

Some small firms build on technology from the start and aim at capacity rather than cushion. The book says this is often how construction improves, but a slow road: bonding limits how much work a young firm can carry, and the tools that raise capacity often spread across the market faster than any one firm can grow. The system is designed to work for public buyers and for small firms looking to stretch their capacity, even though the large firms are the ones most likely to want it first.

## What does not change

The buyer still answers for its documents, and each bidder still answers for its own reading of them, whoever or whatever did the reading. Autonomous bidding does not move that line. It changes how the bidder satisfies itself that the reading is good enough to stand behind.

## Aside: will a bid with no signer stay binding?

The book's chapter 11 says the law already treats a program's bid as binding, which is good news for autonomous bidding and also its risk. It adds Carol Rose's warning from property law: hard-edged rules like the bid that binds tend to be softened after a loss far out of proportion to the lapse, and a small firm held to its bot's plausible error is that kind of case. The book's example from code is the DAO, where in 2016 the Ethereum network reversed an attacker's gains about a month after the hack ([why not smart contracts](bp-why-not-smart-contracts.md)).

{{cite: rose-forfeiture}}

The project reads the signer as the place where judgement enters before the bid. Remove the signer and the judgement moves after the bid, to judges, unless the design gives it another home. Bot Procurement gives it three: the published range of the tool test, margin insurance priced in advance, and, for the buyer's promise, an adjudicator who reads the record ([crystals and mud](bp-crystals-and-mud.md)).

## Aside: how far away is it

The book gives no date for autonomous bidding. Its one dated forecast is narrower: if by 2035 no public owner anywhere runs a tender whose questions, addenda, bids and evaluation pass through bots on a published data format, the forecast failed ([where this leads](bp-future.md)).
