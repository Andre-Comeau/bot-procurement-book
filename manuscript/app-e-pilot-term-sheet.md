# Appendix E. A draft term sheet for a pilot policy

This appendix goes with [chapter 12, the insurers](06f-the-insurers.md), where the pilot it describes is the next step of the ask.

This is a starting point for an underwriter to mark up, not an offer. Every number in brackets is a placeholder. The project does not sell insurance and has no stake in the terms an insurer chooses. A marked-up copy, or an objection to the whole design, can be sent as an issue in the book's [repository on GitHub](https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose). Issues there are public.

**Insured:** The software vendor whose estimating bot prepares the bids, with each participating bidder named as an additional insured. The insurer may recover a payment from a bidder who breaks a condition or makes a false declaration, so the vendor does not carry risks only the bidder controls. *Precedent for the vendor as the insured:* Barker, which warrants asset valuations, is insured by Munich Re for what it owes its customers under that warranty (chapter 12). *Alternative:* each bidder holds its own policy and buys it through the vendor, which acts as the insurer's licensed agent. Chapter 2 prices the policy that way.

**Insured event:** A shortfall in margin on a contract won with a bid the bot prepared, as far as the bot's price caused it. The bot's part is fixed on award day, against a published reference price. Price rises after the bid stay with the bidder, and the contract's final cost enters the claim only as a ceiling on the payment.

**Trigger:** On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The policy pays when the bid sits more than [x] percent of the contract price below the reference price and the contract goes on to lose money. The gap is fixed that day. The companion primer works this trigger through on an $8 million contract, and Appendix H sums it up. *Alternative:* the policy pays when the average margin across the vendor's covered contracts falls more than [x] percentage points below the target margin. The margin on each completed contract is measured against a cost breakdown built from the costs the bidder declared in the estimate file on bid day, such as owned equipment, crew rates or a nearby yard. Costs on site never enter the claim, and one losing job does not trigger a payment.

![Schematic, not data, titled "One losing job is not a claim", for the alternative trigger. Each mug is a completed job, filled to the margin it made against the costs declared on bid day. Two lines run across the mugs: the target margin and, a little lower, the trigger. Top row, a normal year: eight mugs, six full and steaming and two short. Poured together into one large mug, the average sits above the trigger, so there is no payment, and the losses on single jobs stay with the bidder. Bottom row, a bad year: seven of the eight mugs fall short and only one is full. The average sinks below the trigger, and the policy pays: in the large mug, the gap below the trigger is filled in blue for the insurer's share, with a thin grey band for the bidder's own share. Under the alternative trigger, the policy only looks at the average across a broad spectrum of tenders.](../images/one-losing-job.png)

**Measurement period:** The gap is fixed on award day. Contracts won during the policy period are then followed to completion, for up to [number] months after the policy period ends, because a payment can be no more than the contract finally lost. Claims are settled once that period closes.

**Payment:** [y] percent of the gap beyond the first [x] percent of the contract price, and never more than the contract finally lost. The bidder carries the rest.

**Premium:** [p] percent of the contract price on each contract won, paid at award, the way a bond premium is. For scale, the project's insurance business analysis puts the lowest fair price, for a bot that typically misses by 4.5%, at about 0.037% sold by the vendor and 0.050% through a broker: about $3,000 to $4,000 on an $8 million contract (chapter 2 and Appendix H). With the yearly cap suggested below, the vendor's price falls to about 0.025%, about $2,000.

**Limits:** [$] per contract, and a total of no more than [number] times the premiums paid in the policy period.

**Policy period:** [12] months, on [number] tenders by [number] bidders.

**Conditions:**

1. The bid and the estimate file are fixed and time-stamped before the tender closes.
2. The bot's price falls within the range set by the reference standard, or the bid is not covered. The range in force on bid day governs, even if the standard changes later. The range is published by the body that keeps the standard, with its version and date. A bidder who sees the bot's price fall below the range may change the bid or send it in at its own risk. Either way, the policy does not cover a bid the bidder could see was outside the range on bid day.
3. The bidder keeps its books for [number] years after the contract ends.

**Audit right:** The insurer may check the bidder's books and the estimate file, as bonding companies already do.

**Confidentiality:** The estimate file and the books stay the bidder's own. The insurer, and the vendor where it settles claims, read them only to audit a declaration or to settle a claim, and never show one bidder's costs to another.

**Voiding:** A false declaration of costs in the estimate file voids coverage for that bid.

**Exclusions:** [to be set by the insurer, for example changes in scope after award, events covered by other insurance, and bids altered after the bot prepared them].

**Suggested starting values.** These are the project's suggestions, not terms, taken from its insurance business analysis (chapter 2). The analysis measured each job's miss on its own, as the lead trigger does. Under the alternative trigger, which pays on an average across jobs, an underwriter would need to convert them. Every percentage is of the contract price, which is the bid, except the range edge, which is measured on the reference price. A bid 15% below the reference price sits a little under 18% of its own price below it.

| Blank | Suggested value | Where it comes from |
|---|---|---|
| Trigger [x] | 5% of the contract price | The bidder keeps the first 5% of a miss |
| Payment [y] | 80% of the gap beyond the first 5% | The policy pays 80% of the rest |
| Range edge (condition 2) | A bid 15% below the reference price | Where a small bidder and the insurer meet |
| Limit per contract [$] | About 10% of the contract price, $810,000 on an $8 million contract | What the payment comes to for a bid at the range edge |
| Total limit | A yearly cap for each version of the bot, about twice the payouts expected in a year | Shared errors that more clients cannot average out |
| Premium [p] | Sold by the vendor, about 0.037% with no yearly cap and about 0.025% with it; through a broker with no cap, about 0.050% | The insurer's lowest price for a bot at the 4.5% target whose bids are checked |

The other blanks, the measurement period, the numbers of tenders and bidders and the years of books kept, are for the insurer and the pilot's partners to set.

**What the pilot reports:** claims and near misses, the spread of margins against the target, and which terms needed changing. The results go into the open standard.
