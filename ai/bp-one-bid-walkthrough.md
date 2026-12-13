---
id: bp-one-bid-walkthrough
title: "One $8 million bid, with the check and the insurance: a walk-through for bidders"
type: proposal
status: draft
summary: >
  Chapter 7 of the book follows one $8 million bid through the proposal: the bot drafts from the
  owner's quantities, the bidder runs the public check privately, a named person signs, and if the
  bid wins it is set beside the published reference price on award day. With a reference price of
  $8.8 million the policy would pay $320,000. The book also sets four kinds of bidder side by side by
  what the check and the insurance are worth to each. None of it can be bought today.
updated: 2026-12-13
audience: [bidders, estimators, insurers, sureties, researchers]
questions:
  - How would margin insurance work on one $8 million bid?
  - What happens to a bid before it goes in under Bot Procurement?
  - What would a bidder have to do to be insured for a bot's pricing error?
  - Which kind of contractor would the insurance be worth buying for?
  - What kind of work would the first version of the estimator price?
related:
  - {id: bp-stakeholder-bidders, relation: part-of}
  - {id: bp-margin-insurance, relation: example-of}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-estimator, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 7, 'The bidders: what a check and insurance change'", url: "https://books.andrecomeau.xyz/bot-procurement/the-bidders/"}
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/"}
book: [the-bidders.md]
terms: [Second opinion, Record]
---

# One $8 million bid, with the check and the insurance: a walk-through for bidders

> Draft. A worked example from chapter 7 of the book. Every figure comes from the project's insurance analysis, which is a model and not a quote.

## In short

- **Before the bid goes in:** the bot drafts, the bidder checks the draft privately against the reference price, and a named person signs.
- **After the award:** the winning bid is set beside the published reference price. The bidder keeps the first 5 percent of the contract price, and the policy pays 80 percent of the rest of the gap, never more than the job really lost.
- **The example:** a bid of $8 million against a reference price of $8.8 million pays $320,000.
- **What it might cost:** about $3,000 on the job at the accuracy target, bought with the software.
- **Not for sale:** no insurer sells the policy, the reference price is not built, and the project's own estimator should not be bid from yet.

## The bid, step by step

The book follows one bid through the design.

1. **The draft.** The bot drafts the price from the owner's list of items and quantities, so it never has to count from a plan. The bidder declares its own costs in the estimate file, such as owned equipment, crew rates or a nearby yard. The estimate file is the record of the estimate and what went into it, fixed and time-stamped before the tender closes, and it stays the bidder's own.
2. **The check.** The bidder runs the public standard on its own bid, privately. The check compares the bot's price with the reference price: what the job should cost by a published method fed with published, dated prices. A price more than 15 percent below it goes back to be priced by hand.
3. **The signature.** Today a named person reads what the bot drafted, adjusts the lines it flagged, signs, and gives a reason. The book calls that signature today's step and not the destination ([autonomous bidding](bp-autonomous-bidding.md)).
4. **The award.** Suppose the bid wins and the published reference price for the same job is $8.8 million. The bid sits $800,000 below it. The bidder keeps the first 5 percent of the contract price, $400,000, and the policy pays 80 percent of the other $400,000, which is $320,000. The policy never pays more than the job really lost, which is where the bidder's books come in. Whatever happens to prices after the award stays with the bidder, as it does now.
5. **The cost.** In the project's insurance analysis, once a bot reaches its accuracy target, the policy would cost about $3,000 on the job, 0.037 percent of the contract, bought with the software, and about $4,000 (0.050 percent) through a broker. Most of the bidder's gain is cheaper estimating, about 1.6 percent of the work the firm wins, against pricing everything by hand.

What this asks of a bidder is to declare its own costs in the estimate file on bid day and to keep its books, as it already does for its bonding company. What stays with the person who signs is the work no bot takes over: deciding what to bid on, changing a price when they disagree, and appealing what was decided.

The first version is for one kind of work, probably civil work, where the owner issues the quantities, each line is bid at a unit price and the bid prices are public. The price method reads only bids opened in public, the general contractors' bids that owners publish. Trade prices are private, and the project has no data on them ([the trades](bp-stakeholder-trades.md)).

## Four bidders side by side

The book sets four kinds of bidder side by side, by what the check and the insurance are worth to each ([bidders](bp-stakeholder-bidders.md)). The insurance column draws on the project's insurance analysis ([what it might cost and who would buy it](bp-margin-insurance-pricing.md)).

| The bidder | What the check gives it | Is the insurance worth buying? | Its place in the plan |
|---|---|---|---|
| The small firm that holds the whole job in one head | Little it does not already have | No. It would turn profit into overhead | It needs the least from the project |
| The smaller firm reaching for a bigger job | A second opinion on a price it cannot discuss with anyone | Most useful here. A firm with a handful of bids a year cannot carry its own misses | The firm the system is built for |
| The medium or large firm | A bid from one office that another can trust | For a mid-sized firm, about what it costs, and about a third more if a yearly cap or a reinsurer takes the worst years | The market, and where a pilot would start |
| The large private firm that trades risk for profit | One more tool for capacity | By the arithmetic, no: it can carry its own misses. It may still buy, to have the risk side handled for it | The likeliest early adopter |

## Where the tools stand

None of this can be bought today. No insurer sells the policy, and the reference price is not built. The project's own estimator typically misses by about 18 percent against winning bids, where the target is 4.5 percent against a bidder's own cost, and it should not be bid from yet ([the estimator](bp-estimator.md)). A first step for a bidder, once a public version of the estimator is out, is to run it beside its own estimate on live tenders and compare. The rules of the policy, with the other outcomes for the same bid, are on [margin insurance](bp-margin-insurance.md).
