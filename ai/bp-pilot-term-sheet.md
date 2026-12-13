---
id: bp-pilot-term-sheet
title: "The draft term sheet for a pilot policy: every term and the starting values"
type: proposal
status: draft
summary: >
  The book's Appendix E is a draft term sheet for a first, small margin insurance policy on an
  estimating bot: who is insured, what triggers a payment, how much is paid, the conditions, and the
  project's suggested starting values. It is a proposal for an underwriter to mark up, not an offer.
  Every bracketed value is a placeholder, and no insurer has agreed to any of it.
updated: 2026-12-13
audience: [insurers, sureties, AI vendors, bidders]
questions:
  - What are the terms of the pilot policy the book proposes for an estimating bot?
  - Who is the insured under the draft term sheet, the vendor or the bidder?
  - What starting values does the project suggest for the deductible, the share, the limits and the premium?
  - What is the alternative trigger that pays on an average across jobs?
  - What would a pilot of margin insurance report, and where can an underwriter send comments?
related:
  - {id: bp-margin-insurance, relation: part-of}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-who-to-talk-to-first, relation: see-also}
sources:
  - {title: "Bot Procurement, Appendix E, 'A draft term sheet for a pilot policy'", url: "https://books.andrecomeau.xyz/bot-procurement/pilot-term-sheet/"}
  - {title: "Bot Procurement, chapter 12, 'The insurers: a pilot, then a standard'", url: "https://books.andrecomeau.xyz/bot-procurement/the-insurers/"}
  - {title: "The book's repository on GitHub, where issues are public", url: "https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose"}
book: [pilot-term-sheet.md, the-insurers.md]
terms: [Margin insurance, Reference price, Trigger, Range, Estimate file, Deductible, Share, Limit, Aggregate limit, Premium]
---
# The draft term sheet for a pilot policy: every term and the starting values

> A starting point for an underwriter to mark up, not an offer. No insurer has agreed to it, and the reference price it relies on is not built. Bot Procurement is a proposal; its test has not been run.

## In short

- **What it is:** Appendix E of the book, a draft of the terms for a first, small [margin insurance](bp-margin-insurance.md) policy, written for the pilot that chapter 12 of the book puts to insurers. Every value in square brackets is a placeholder.
- **Who is insured:** the software vendor whose estimating bot prepares the bids, with each participating bidder named on the policy. The alternative is a policy held by each bidder and bought through the vendor.
- **What it pays:** a share of the gap between the bid and a published reference price on the day of award, beyond a first slice the bidder keeps, and never more than the contract finally lost.
- **Suggested starting values:** the bidder keeps the first 5 percent of the contract price, the policy pays 80 percent of the gap beyond that, and a bid more than 15 percent below the reference price is not covered. For a bot at the project's 4.5 percent target, the project's insurance business analysis puts the lowest fair premium at about 0.037 percent of the contract price sold by the vendor and about 0.050 percent through a broker.
- **The project's position:** it does not sell insurance and has no stake in the terms an insurer chooses.
- **How to answer it:** a marked-up copy, or an objection to the whole design, can be sent as an issue in the book's [repository on GitHub](https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose). Issues there are public.

## The terms, one by one

The table gives each term as the book's Appendix E drafts it. Square brackets mark the blanks an insurer would fill.

| Term | Draft |
|---|---|
| Insured | The software vendor whose estimating bot prepares the bids, with each participating bidder named as an additional insured. The insurer may recover a payment from a bidder who breaks a condition or makes a false declaration, so the vendor does not carry risks only the bidder controls |
| Insured event | A shortfall in margin on a contract won with a bid the bot prepared, as far as the bot's price caused it. The bot's part is fixed on award day, against a published reference price. Price rises after the bid stay with the bidder, and the contract's final cost enters the claim only as a ceiling on the payment |
| Trigger | On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The policy pays when the bid sits more than [x] percent of the contract price below the reference price and the contract goes on to lose money. The gap is fixed that day |
| Measurement period | Contracts won during the policy period are followed to completion, for up to [number] months after the policy period ends, because a payment can be no more than the contract finally lost. Claims are settled once that period closes |
| Payment | [y] percent of the gap beyond the first [x] percent of the contract price, and never more than the contract finally lost. The bidder carries the rest |
| Premium | [p] percent of the contract price on each contract won, paid at award, the way a bond premium is |
| Limits | [$] per contract, and a total of no more than [number] times the premiums paid in the policy period |
| Policy period | [12] months, on [number] tenders by [number] bidders |
| Condition 1 | The bid and the estimate file are fixed and time-stamped before the tender closes |
| Condition 2 | The bot's price falls within the range set by the reference standard, or the bid is not covered. The range in force on bid day governs, even if the standard changes later. The range is published by the body that keeps the standard, with its version and date |
| Condition 3 | The bidder keeps its books for [number] years after the contract ends |
| Audit right | The insurer may check the bidder's books and the estimate file, as bonding companies already do |
| Confidentiality | The estimate file and the books stay the bidder's own. The insurer, and the vendor where it settles claims, read them only to audit a declaration or to settle a claim, and never show one bidder's costs to another |
| Voiding | A false declaration of costs in the estimate file voids coverage for that bid |
| Exclusions | To be set by the insurer. The book's examples are changes in scope after award, events covered by other insurance, and bids altered after the bot prepared them |
| What the pilot reports | Claims and near misses, the spread of margins against the target, and which terms needed changing. The results go into the open standard |

Condition 2 leaves the bidder a choice. A bidder who sees the bot's price fall below the range may change the bid or send it in at its own risk. Either way, the policy does not cover a bid the bidder could see was outside the range on bid day.

## Who holds the policy

The draft names the vendor as the insured. The book gives a precedent for that: Barker, a company that warrants its valuations of hard assets, is insured by Munich Re for what it owes its customers under that warranty ([who insures AI today](bp-insurance-who-insures-ai.md)). The alternative in the draft is that each bidder holds its own policy and buys it through the vendor, which acts as the insurer's licensed agent. Chapter 2 of the book prices the policy that second way ([what the policy would cost](bp-margin-insurance-pricing.md)).

## The alternative trigger: an average across jobs

The lead trigger looks at one contract at a time. The draft also offers an alternative. Under it, the policy pays when the average margin across the vendor's covered contracts falls more than [x] percentage points below the target margin. The margin on each completed contract is measured against a cost breakdown built from the costs the bidder declared in the estimate file on bid day, such as owned equipment, crew rates or a nearby yard. Costs on site never enter the claim, and one losing job does not trigger a payment.

The book draws this as a figure titled "One losing job is not a claim", which it labels a schematic and not data. Each completed job is a mug, filled to the margin it made against the costs declared on bid day, and two lines run across the mugs: the target margin and, a little lower, the trigger. In a normal year six of eight mugs are full and two fall short. Poured together, the average sits above the trigger, so nothing is paid and the losses on single jobs stay with the bidder. In a bad year seven of the eight fall short and the average sinks below the trigger. The policy then pays the gap below the trigger, less a thin band that is the bidder's own share. Under this trigger the policy looks only at the average across many tenders.

## Suggested starting values

These are the project's suggestions, not terms. They come from its insurance business analysis ([what the policy would cost](bp-margin-insurance-pricing.md)). The first three columns are Appendix E's table, and the dollar figures are the ones chapter 12 of the book gives for an $8 million contract.

| Blank | Suggested value | Where it comes from | On an $8 million contract |
|---|---|---|---|
| Trigger [x] | 5 percent of the contract price | The bidder keeps the first 5 percent of a miss | The bidder keeps the first $400,000, and 20 percent of the rest |
| Payment [y] | 80 percent of the gap beyond the first 5 percent | The policy pays 80 percent of the rest | $320,000 on a bid $800,000 below the reference price |
| Range edge (condition 2) | A bid 15 percent below the reference price | Where a small bidder and the insurer meet | The policy stops at a reference price above about $9.41 million |
| Limit per contract [$] | About 10 percent of the contract price | What the payment comes to for a bid at the range edge | About $810,000 |
| Total limit | A yearly cap for each version of the bot, about twice the payouts expected in a year | Shared errors that more clients cannot average out | About $3.1 million on a book of 1,000 insured jobs |
| Premium [p] | Sold by the vendor, about 0.037 percent with no yearly cap and about 0.025 percent with it; through a broker with no cap, about 0.050 percent | The insurer's lowest price for a bot at the 4.5 percent target whose bids are checked | About $3,000, $2,000 or $4,000 |

Chapter 12's table adds one row that the term sheet has no blank for, the capital the insurer holds: about 0.08 percent of the contract price on its own books, about $6,600 on an $8 million contract, and about a fifth of that, about $1,300, with a reinsurer.

Three notes from the book go with the table. The analysis measured each job's miss on its own, as the lead trigger does, so under the alternative trigger an underwriter would need to convert the values. Every percentage is of the contract price, which is the bid, except the range edge, which is measured on the reference price: a bid 15 percent below the reference price sits a little under 18 percent of its own price below it. And the other blanks, the measurement period, the numbers of tenders and bidders and the years of books kept, are for the insurer and the pilot's partners to set.

Chapter 12 puts the values in front of underwriters with two questions: which of them an underwriter would change first, and which of three ways of measuring a shortfall an underwriter would rather write, job by job against a reference price, as an average across jobs, or as a guarantee across a vendor's clients ([what insurers stand to gain](bp-stakeholder-insurers.md)).

## What the pilot is for

In the book's plan the pilot comes once the project's estimator and Model are good enough. One insurer would write a small, capped policy on them, used by a few willing bidders on real tenders. The pilot would produce real claims or near misses, and policy terms that have been tried in practice. Those terms would then become the first requirements of an industry standard, so what the pilot teaches would end up in an open text and not in one insurer's private product ([what insurers stand to gain](bp-stakeholder-insurers.md)).
