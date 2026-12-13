---
id: bp-margin-insurance
title: "Margin insurance for construction bids: how the proposed policy would work"
type: proposal
status: draft
summary: >
  The project's proposal for insuring bidders who rely on an estimating bot: on the day a contract is
  awarded, the bid is set beside a published reference price for the same job, the bidder keeps the
  first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond that, never
  more than the job really lost. It is a proposal; no insurer offers it, the reference price is not
  built, and a draft term sheet exists for an underwriter to mark up.
updated: 2026-12-13
audience: [insurers, AI vendors, bidders, sureties]
questions:
  - Can you insure an AI construction estimating tool?
  - Why not insure a low bid directly?
  - What is the insurable event for a pricing bot?
  - How would margin insurance stop a bidder inflating costs?
  - Is it fair to call the gap between a bid and the reference price the AI's error?
related:
  - {id: bp-buyer-as-insurer, relation: contrasts}
  - {id: bp-stakeholder-insurers, relation: part-of}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-ai-strengths, relation: see-also}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-sureties, relation: contrasts}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: next}
  - {id: bp-overview, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-insurance-crop-model, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: has-part}
  - {id: bp-one-bid-walkthrough, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
sources: []
book: [insuring-the-bidders-margin.md, pilot-term-sheet.md, insuring-an-ai-estimator.md, the-legal-department.md]
terms: [Margin insurance, Reference price, Trigger, Range, Estimate file, Deductible, Typical miss]
---

# Margin insurance for construction bids: how the proposed policy would work

> A proposal to test with underwriters. The policy pays for the bot's error, fixed on the day of award, and never more than the job really lost.

## In short

- **The trigger:** on the day a contract is awarded, the bid is set beside a published reference price for the same job on the same dates. The gap between them is treated as the bot's error, and it is fixed that day. Whatever happens to prices afterwards stays with the bidder, as it does now.
- **The bidder keeps the small misses:** the first 5 percent of the contract price, $400,000 on an $8 million job. The policy pays 80 percent of the gap beyond that.
- **The ceiling:** the job's real cost enters the claim in one way only. The policy never pays more than the job really lost, so a low bid on a job that turned out well pays nothing.
- **The range:** a bot's price more than 15 percent below the reference price goes back to a person before the bid is sent, and a bid sent in at that price anyway is not covered.
- **The insurable event:** a shortfall in margin on a job won at a bot's price, as far as the bot's price caused it.
- **Why not insure the low bid:** the bidder controls costs and could make every line pay out; a clever bot may bid low on purpose when the firm can still profit, so a low bid can be a strategy and not an error; and every winning low bid makes the bidder's finances worse before data arrives.
- **What it might cost:** in the project's insurance analysis, for a bot that typically misses by 4.5 percent, about 0.037 percent of the contract when sold by the software vendor with its bot ($3,000 on an $8 million job). A figure from the analysis, not an insurer's quote; [what it might cost and who would buy it](bp-margin-insurance-pricing.md) gives the table.
- **Guards:** the payment is fixed by the gap on award day, so inflating costs on site cannot raise it beyond what the gap allows; the job's real cost, which sets the ceiling, can be audited, as bonding companies audit the books; the bidder declares its own costs in the estimate file on bid day, and a false declaration voids coverage for that bid.
- **Two other designs,** an average across a bidder's jobs and a guarantee across a vendor's clients, are kept for underwriters (see the last aside).

## The model it follows: crop insurance

One working program already does most of what this proposal needs. Crop insurance in the United States insures a business result that the farmer partly controls, a farm's revenue or its margin, and it works by three habits. It fixes what is expected before planting. It pays on published numbers, such as county yields and market prices, that neither side can move. And it leaves the first part of any loss with the farmer, so it still pays to farm well.

The price of paying on published numbers is basis risk. The US Department of Agriculture's Margin Protection plan, which the project's first design followed, measures a farm's operating margin across a county, not on the one farm, so a farm's margin can fall with no payment, and a farm whose own margin held can still be paid.

{{cite: insurance-area-margin}}

The policy in this module borrows all three habits, and the basis risk comes with them: the bid is set beside a reference price fixed on the day of award, the reference price is published, and the bidder keeps the first 5 percent. The proposal is not crop insurance. It is called margin insurance for construction bids because what it protects is the margin on a job won at a bot's price.

## One $8 million bid

| The reference price on award day | Where the bid sits | What the policy does |
|---|---|---|
| $8.4 million or less | Above it, or no more than $400,000 below | Pays nothing; a gap that small is the bidder's own |
| $8.8 million | $800,000 below | The bidder keeps the first $400,000, and the policy pays 80 percent of the other $400,000, which is $320,000 |
| $9.41 million | 15 percent below, at the edge of the range | Pays the most it can, about $810,000 |
| More than $9.41 million | More than 15 percent below, outside the range | Pays nothing: a bid sent in outside the range is not covered |

[The companion primer](https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/) works this bid through in full, and [Appendix H](https://books.andrecomeau.xyz/bot-procurement/insuring-an-ai-estimator/) sums it up.

The book adds a made-up claim to show what the policy leaves with the bidder. On an $8 million contract the job cost $1.3 million more than the bid. The policy looks only at the $800,000 that the bot caused, and the $500,000 of price rises after the bid stays with the bidder.

Lost margin is where an estimating bot's failure would hurt a bidder most, the book says, so it is the risk a bidder would want insured before relying on an outside AI: anyone can bid low to get the job, and the trick is still making money afterwards. The bot itself would be instructed to design a bid that meets a target margin while understanding the bidder's internal costs. The bidder declares those costs, such as owned equipment, crew rates or a nearby yard, in the estimate file on bid day. The file stays the bidder's own: an insurer, or a vendor settling claims for it, would read the declared costs only to audit them or to settle a claim, and would never show them to another bidder. The book adds that character can still play a role, as it does with bid bonds, in how much the insurer is willing to insure.

## The draft term sheet (Appendix E, placeholders in brackets)

| Term | Draft |
|---|---|
| Insured | The software vendor whose bot prepares the bids; each bidder an additional insured, with recovery from a bidder who breaks a condition. Precedent for the vendor as the insured: Barker, which warrants asset valuations, is insured by Munich Re for what it owes its customers under that warranty ([who insures AI today](bp-insurance-who-insures-ai.md)). Alternative: each bidder holds its own policy, bought through the vendor as the insurer's licensed agent |
| Insured event | A shortfall in margin on a contract won with a bid the bot prepared, as far as the bot's price caused it |
| Trigger | The bid sits more than [x] percent of the contract price below the reference price on award day, and the contract goes on to lose money. Alternative: the average margin across the vendor's covered contracts falls more than [x] points below target |
| Measurement | The gap is fixed on award day; contracts are followed to completion, up to [number] months after the policy period |
| Payment | [y] percent of the gap beyond the first [x] percent of the contract price, never more than the contract finally lost; the bidder carries the rest |
| Premium | [p] percent of the contract price on each contract won, paid at award |
| Limits | [$] per contract; total no more than [number] times the premiums paid in the policy period |
| Key conditions | Bid and estimate file fixed and time-stamped before close; the bot's price within the range set by the reference standard, the range in force on bid day governing; a bid the bidder could see was outside the range on bid day is not covered |

Suggested starting values, from the project's insurance analysis: trigger 5 percent of the contract price; payment 80 percent of the gap beyond that; range edge a bid 15 percent below the reference price; limit per contract about 10 percent of the contract price ($810,000 on an $8 million contract); a yearly cap for each version of the bot of about twice the payouts expected in a year; premium about 0.037 percent sold by the vendor, 0.025 percent with the yearly cap and 0.050 percent through a broker.

The project does not sell insurance and has no stake in the terms an insurer chooses.

## Four open questions for underwriters

The book ends chapter 2 with four questions it cannot answer alone, and with its answer to the view that a tool right nine times in ten needs no insurance. The questions are: where a probabilistic product's normal error ends and a defect begins, whether insurance could speed up adoption by replacing long trial periods (Munich Re's public material makes this argument for AI insurance generally), how the tails should be covered, and whether a shared standard would lower premiums. Each question in full, with the effect on bid prices the book expects and the four games it foresees, is on the page about [the open questions](bp-margin-insurance-open-questions.md).

## Aside: the trigger has precedents

A trigger that pays for the AI's own error, and not for what the market did, is not the project's invention. The mortgage policy in the book's insurance primer was described in the same terms: it pays for "excess errors" in the AI, and not for what interest rates or the housing market did. Another case is the warranty that Barker, a company that values hard assets, gives on loans secured by GPU servers. Its lending partner USD.AI says the warranty is suspended during a market-wide shock.

{{cite: insurers-barker-shock}}

What is new here is the benchmark. Those policies measure the AI against something that happened, such as a loan that defaulted. This one measures it against another estimate. If the reference price is itself wrong, the claim is wrong by the same amount. The primer calls that basis risk, and it is the main open question in the design.

## Aside: a loss has no single cause

The trigger treats the gap between the bid and the reference price as the bot's error, as if each dollar of a loss had one cause. Cook, a physician who studied how complex systems fail, argued in his short treatise "How Complex Systems Fail" that this is the wrong picture of any failure.

{{cite: insurance-cook-root-cause}}

His reason is plain once stated. Small faults are common in any complicated job, and nearly all of them are caught. A real failure needs several at once, each one necessary and none of them enough alone. Take any one away and nothing fails, so afterwards any one of them can be called the cause. A losing job is like that: a low price, an unclear drawing, a decision to bid anyway, a price rise, a slow crew.

The book's insurance primer lists this among the design's weak points and gives its answer. The design does not look for the true cause. It pays on a number fixed on award day and calls that number the bot's error by agreement, the way a crop policy treats the county's result as the farm's ([crop insurance as the model](bp-insurance-crop-model.md)). That is why a claim is quick to settle, and why, for any one job, a payment can be too large or too small.

## Aside: title insurance, an old precedent for keeping a rule crisp

The book's chapter 11 compares margin insurance with title insurance, using Carol Rose's essay "Crystals and Mud in Property Law". Once courts began asking what a buyer of land should have known, a title came to be judged by whether it was open to reasonable doubt, and a title insurance industry grew up to carry that doubt for buyers.

{{cite: rose-title-insurance}}

The book reads margin insurance the same way. The bid still binds, so the tender stays crisp for the buyer and the other bidders, and the insurer carries part of the loss that might otherwise move a court to soften the rule, at a price fixed in advance. The project's reading adds that the payment terms are matched to the fault, which Rose finds courts accept where they refuse a penalty: the bidder keeps the first 5 percent, the policy pays 80 percent of the rest, and never more than the job really lost ([crystals and mud](bp-crystals-and-mud.md)).

## Aside: why a market-tracking score is not enough

In a reverse auction the winning bid is often the one that most underestimated the cost. A bot that is right on average still wins disproportionately the jobs it got wrong. Unlike poker, the loss can exceed the stake. This is why a bidder's market-tracking score alone does not tell an insurer what it needs.

## Aside: why a bid below the range is not covered

The standard would be public, so a bidder could run it on its own bid before the tender closes and see a claim coming. Each firm would do so privately, and nobody else would see the result before the bids are in. Without the rule, a bidder could bid below that range on purpose to win the job and leave the insurer to pay for the gap. A bidder who prices below the range is free to do so, but that bid is not covered. The range in force on bid day governs, even if the standard changes later.

The check has to come before the bid is sealed, because that is the last moment a wrong price costs nothing to change. Once the bids are opened, a bidder whose bot priced the job far too low can only build the job at a loss, or refuse to sign and forfeit its bid bond ([sureties](bp-sureties.md)).

## Aside: the two other designs

The book keeps two other ways of measuring a shortfall. **An average across jobs** was the project's first design: the margin on each completed job is measured against a cost breakdown built from the costs declared on bid day, costs on site never enter the claim, and the software is deemed in default when its margins keep falling short across many tenders, not when one job loses money. The draft term sheet keeps it as the alternative trigger. **A guarantee across a vendor's clients** is the form insurers already sell for other AI products: the vendor promises its customers that the bot performs to an agreed level, an insurer stands behind the vendor, and the shortfall is measured across all of the vendor's clients ([stakeholders: insurers](bp-stakeholder-insurers.md)). The project's insurance analysis measures each job's miss on its own, so every figure in this module belongs to the per-job design. The book asks underwriters which of the three they would rather write.
