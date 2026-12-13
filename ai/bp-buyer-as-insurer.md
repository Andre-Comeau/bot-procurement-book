---
id: bp-buyer-as-insurer
title: "The buyer as its own insurer: who stands behind the reference price"
type: proposal
status: draft
summary: >
  The book's base case for who carries the risk of a bot's price is a proposal: the buyer has the
  standard bot read its tender and the Model price it, publishes that number as the reference price and
  stands behind it, with third-party insurance for the smaller buyers and bidders it would not cover.
  The rule that would govern the promise is to be fixed before the bids open and is not written yet. The
  book argues that over enough tenders cheaper bids should outweigh the occasional payout, and says the
  saving is not proven.
updated: 2026-12-13
audience: [buyers, insurers, lawyers, bidders]
questions:
  - Who should pay when a reference price is wrong?
  - Can a public buyer self-insure an AI price?
  - What would a buyer's lawyer ask before standing behind a reference price?
  - How would a buyer stop bidders from bidding low and claiming high?
  - What happens with lump-sum contracts?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-liability-gap, relation: answers}
  - {id: bp-margin-insurance, relation: contrasts}
  - {id: bp-reading-record, relation: depends-on}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/"}
  - {title: "US Federal Acquisition Regulation 52.211-18, Variation in Estimated Quantity", url: "https://www.acquisition.gov/far/52.211-18"}
book: [insuring-the-bidders-margin.md, the-buyers.md]
terms: [Buyer as its own insurer, Standard bot, Reference price, Model]
---

# The buyer as its own insurer: who stands behind the reference price

> This is the book's base case, and it is a proposal. The book says the rule that would govern the promise is not written yet. The mechanism sketched below is the project's own working sketch, not the book's rule, and has not been checked by counsel.

## In short

- **The tension:** a probabilistic process that lowers costs for all parties, against the question of who carries the cost when it is wrong.
- **The move:** the buyer has the standard bot read its tender and the Model price it, publishes that number as the reference price, and stands behind it. If the number was wrong, the buyer carries the loss, not the bidder. The buyer insures the reference price, not the bidder's performance.
- **Why it could pay:** a reliable number draws the bids closer together, and for a buyer with many tenders the cheaper bids across a year should outweigh the occasional payout. The saving is not proven, and a pilot would have to show it.
- **What is not written:** the rule. The book lists five questions a buyer's lawyer would want answered first, and outlines answers to four of them.
- **Who else:** third-party insurance remains essential for small buyers and for marginal bidders the self-insurer will not sponsor. The book's examples are a small town that awards two jobs a year, which cannot carry the promise alone, and the thinly financed firms a buyer would rather not back but cannot shut out of an open competition. The insurer sits beside the buyer for them, and above the buyer for the rare year when every bot misses together.

## Why the buyer

The buyer already controls its cost through the reverse auction and already carries estimate risk on unit-price jobs: when a real quantity departs far from the tendered one, the price is reset (the US federal clause FAR 52.211-18 uses a 15 percent band; many highway agencies use about 25). The book adds that clauses for unexpected ground conditions do the same for the ground. That reset is negotiated from the costs of the overrun, which is where claims live, so it is a warning about how not to settle, not a model. The bidder has no matching control: it shifts risk down to subcontractors and keeps the upside when costs come in low.

{{cite: buyer-quantity-reset}}

## Five questions before the promise

A buyer's lawyer would want five answers before agreeing to stand behind the number.

1. What decides, before the bids open, when the number counts as wrong, and what the buyer pays when it does?
2. Who works that out after a loss, and from which record?
3. What keeps a bidder from bidding low on the strength of the number and claiming high when the job goes wrong?
4. Does the buyer let enough tenders to carry a bad year itself, or does it need an insurer behind it?
5. Does the buyer's own procurement law let it make the promise at all?

The book gives the outline of the first four: the rule is fixed before the bids open, the standard's record settles what happened, and a buyer with few tenders insures the promise.

For who decides, the book points to construction adjudication. Ontario's Construction Act has let either party to a construction contract send a payment dispute to an adjudicator since 2019, and the adjudicator must decide within 30 days of receiving the documents.

{{cite: ontario-adjudication-time}}

The Ontario decision binds until a court, an arbitrator or the parties' written agreement settles the matter.

{{cite: ontario-adjudication-binding}}

The Construction Act also lets the parties agree to send other disputes the same way, so the book suggests the buyer's promise could be one of them, with the standard's record as the adjudicator's file.

{{cite: ontario-adjudication-matters}}

The fifth question is for each buyer's own counsel. Turning the outline into a clause is work for a pilot, with a buyer willing to try it on a few tenders.

## The saving is not proven

The nearest evidence is about a number that was published but not stood behind. When Oklahoma began releasing its engineer's estimate before the bids were opened, the bids on each job drew closer together and the average bid fell by about 5 percent against Texas, but the winning bids did not change by an amount the study could tell from chance ([the competition risk](bp-competition-risk.md)). A pilot would have to show the saving.

## One sketch of the rule

The project's working sketch answers the first three questions this way. It is not the book's rule.

1. Before bids open, the buyer fixes the reference price and its method and records a fingerprint of both, so it can never be revised. The book has the buyer publish the number and does not say when; whether it is revealed to bidders before the bids close is an open question ([the competition risk](bp-competition-risk.md)).
2. After opening, a neutral party compares the reference with the market: the bids received and the same items in other lettings that quarter.
3. If the reference missed by more than the agreed band, the buyer pays a set amount (the gap times the quantity, minus a deductible, capped). Otherwise nothing.

The trigger uses the market, never the winning firm's own costs. This is parametric insurance, like area-yield crop insurance, which pays on the county's harvest rather than one farm's.

## Gaming, and what stops it

| Who | The game | What stops it |
|---|---|---|
| Bidder | Bid low, claim high | Its own costs never enter the formula; unbalanced-bid rules still apply; payouts are capped and shared |
| Buyer | Shade the reference low to pull bids down, then deny | The reference is fixed and fingerprinted before opening; anyone can rerun it on the same version of the standard bot and the Model; a third party computes the trigger |
| Bidders together | Steer the market average | The trigger uses many lettings and regions; existing bid-rigging screens |

## Where it is hardest

Lump-sum jobs. Counterparties would argue hard about whether other jobs are comparable. On unit-price roadwork, line items make comparison straightforward; on lump sums the comparison set itself has to be fixed before opening. Basis risk (the formula paying when the bidder was fine, or not paying when it was not) is the price of avoiding a cost-based dispute.

## Aside: adjudication elsewhere, and why it fits

The United Kingdom has required a quick adjudicated decision in construction contracts since the Housing Grants, Construction and Regeneration Act 1996: 28 days from referral unless the parties agree a longer period, with the decision binding until legal proceedings, arbitration or agreement settle the dispute.

{{cite: uk-adjudication}}

On the project's reading, adjudication suits the promise because the question it leaves, whether the number was wrong or the work was done badly, is a judgement that can only be made after a loss. Carol Rose would call it mud. Adjudication keeps that mud quick, bounded and read from a file, and the rule fixed before the bids open keeps the rest crisp ([crystals and mud](bp-crystals-and-mud.md)).

## Aside: alike bots fail together

A standard makes bots alike, and alike bots make the same mistake in the same week. An insurer cannot spread that risk across bidders, which is one reason the buyer, who sees the whole market, is a better first insurer than a carrier pricing one bidder at a time.
