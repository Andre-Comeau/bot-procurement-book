---
id: bp-margin-insurance
title: "Margin insurance for construction bids: covering the error of an AI pricing tool"
type: proposal
status: draft
summary: >
  The project's proposal for insuring bidders who rely on an estimating bot: on the day a contract is
  awarded, the bid is set beside a published reference price for the same job, the bidder keeps the
  first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond that, never
  more than the job really lost. It is a proposal; no insurer offers it, the reference price is not
  built, and a draft term sheet exists for an underwriter to mark up.
updated: 2026-12-05
audience: [insurers, AI vendors, bidders, sureties]
questions:
  - Can you insure an AI construction estimating tool?
  - Why not insure a low bid directly?
  - What is the insurable event for a pricing bot?
  - How would margin insurance stop a bidder inflating costs?
  - What would insurance against AI bid pricing errors cost a contractor?
  - Which contractors would buy insurance against AI pricing errors?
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
  - {id: bp-overview, relation: see-also}
sources:
  - {title: "Kenneth J. Arrow, 'Uncertainty and the Welfare Economics of Medical Care', American Economic Review 53, no. 5 (1963): 941-973"}
  - {title: "Jan Mossin, 'Aspects of Rational Insurance Purchasing', Journal of Political Economy 76, no. 4 (1968): 553-568"}
  - {title: "David Mayers and Clifford W. Smith, Jr., 'On the Corporate Demand for Insurance', Journal of Business 55, no. 2 (1982): 281-296"}
  - {title: "Isaac Ehrlich and Gary S. Becker, 'Market Insurance, Self-Insurance, and Self-Protection', Journal of Political Economy 80, no. 4 (1972): 623-648"}
  - {title: "E. C. Capen, R. V. Clapp and W. M. Campbell, 'Competitive Bidding in High-Risk Situations', Journal of Petroleum Technology 23, no. 6 (1971): 641-653"}
  - {title: "Douglas Dyer and John H. Kagel, 'Bidding in Common Value Auctions: How the Commercial Construction Industry Corrects for the Winner's Curse', Management Science 42, no. 10 (1996): 1463-1475", url: "https://doi.org/10.1287/mnsc.42.10.1463"}
book: [06e-the-underwriters-chapter.md, app-e-pilot-term-sheet.md, app-h-ai-insurance-primer.md]
terms: [Margin insurance, Reference price, Trigger, Range, Estimate file, Deductible, Typical miss]
---

# Margin insurance for construction bids: covering the error of an AI pricing tool

> A proposal to test with underwriters. The cover pays for the bot's error, fixed on the day of award, and never more than the job really lost.

## In short

- **The trigger:** on the day a contract is awarded, the bid is set beside a published reference price for the same job on the same dates. The gap between them is treated as the bot's error, and it is fixed that day. Whatever happens to prices afterwards stays with the bidder, as it does now.
- **The bidder keeps the small misses:** the first 5 percent of the contract price, $400,000 on an $8 million job. The cover pays 80 percent of the gap beyond that.
- **The ceiling:** the job's real cost enters the claim in one way only. The policy never pays more than the job really lost, so a low bid on a job that turned out well pays nothing.
- **The range:** a bot's price more than 15 percent below the reference price goes back to a person before the bid is sent, and a bid sent in at that price anyway is not covered.
- **The insurable event:** a shortfall in margin on a job won at a bot's price, as far as the bot's price caused it.
- **Why not insure the low bid:** the bidder controls costs and could make every line pay out; a clever bot may bid low on purpose when the firm can still profit, so a low bid can be a strategy and not an error; and every winning low bid makes the bidder's finances worse before data arrives.
- **What it might cost:** in the project's pricing model, for a bot that typically misses by 4.5 percent, about 0.037 percent of the contract when sold by the software vendor with its bot ($3,000 on an $8 million job). A model figure, not an insurer's quote.
- **Guards:** the payment is fixed by the gap on award day, so inflating costs on site cannot raise it beyond what the gap allows; the job's real cost, which sets the ceiling, can be audited, as bonding companies audit the books; the bidder declares its own costs in the estimate file on bid day, and a false declaration voids cover.
- **Two other designs,** an average across a bidder's jobs and a guarantee across a vendor's clients, are kept for underwriters (see the last aside).

## The model it follows: crop insurance

One working program already does most of what this proposal needs. Crop insurance in the United States insures a business result that the farmer partly controls, a farm's revenue or its margin, and it works by three habits. It fixes what is expected before planting. It pays on published numbers, such as county yields and market prices, that neither side can move. And it leaves the first part of any loss with the farmer, so it still pays to farm well.

The price of paying on published numbers is basis risk. The US Department of Agriculture's Margin Protection plan, which the project's first design followed, measures a farm's operating margin across a county, not on the one farm, so a farm's margin can fall with no payment, and a farm whose own margin held can still be paid.

{{cite: insurance-area-margin}}

The cover in this module borrows all three habits, and the basis risk comes with them: the bid is set beside a reference price fixed on the day of award, the reference price is published, and the bidder keeps the first 5 percent. The proposal is not crop insurance. It is called margin insurance for construction bids because what it protects is the margin on a job won at a bot's price.

## One $8 million bid

| The reference price on award day | Where the bid sits | What the cover does |
|---|---|---|
| $8.4 million or less | Above it, or no more than $400,000 below | Pays nothing; a gap that small is the bidder's own |
| $8.8 million | $800,000 below | The bidder keeps the first $400,000, and the cover pays 80 percent of the other $400,000, which is $320,000 |
| $9.41 million | 15 percent below, at the edge of the range | Pays the most it can, about $810,000 |
| More than $9.41 million | More than 15 percent below, outside the range | Pays nothing: a bid sent in outside the range is not covered |

[Appendix H](https://books.andrecomeau.xyz/bot-procurement/app-h-ai-insurance-primer/) works this bid through in full.

## Who would buy it

The project's pricing model (28 November 2026) tries the cover on a medium Texas highway bidder: 31 bids a year on jobs of about $8 million, winning about one in six, with a bot that typically misses by 4.5 percent. Every price is checked before it goes out, and about 2 bids in 100 go back to be priced by hand.

| How the cover is sold and carried | Premium on an $8 million job | Worth to the bidder |
|---|---|---|
| By the vendor; the insurer carries the shared bad year on its own capital | About $3,000 (0.037 percent) | About $3,100 (0.038 percent) |
| By the vendor, with a yearly cap on what the insurer pays | About $2,000 (0.025 percent) | About $2,700 (0.034 percent) |
| Through a broker | About $4,000 (0.050 percent) | About $3,100 (0.038 percent) |

- **Thin margin on the insurer's own capital;** about a third more worth than cost with a yearly cap or a fairly priced reinsurer.
- **Not worth buying** through a broker, or for a firm that can carry twice the risk (until its bot misses by about 7 percent).
- **A band:** on the insurer's own capital, below a typical miss of 4.0 to 4.5 percent (depending on the run) the cover costs more than it is worth (mostly capital for the shared bad year), so the 4.5 percent target sits at the edge of the band; above about 8 percent the bot no longer beats estimating by hand.
- **Most of the gain is cheaper estimating,** about 1.6 percent of the work won, not the cover.
- **Most useful is not the same as first to buy.** The system is designed for public buyers and for small firms reaching for capacity, but the likeliest early adopters are large firms that trade risk for profit: they need slack least, treat a bot as a capacity tool, and want the risk side of it handled for them ([stakeholders: bidders](bp-stakeholder-bidders.md)).

These are the project's own model figures, on assumptions that a real bidder's books would replace. The 4.5 percent miss is a target, measured against the bidder's own cost, not a measured result: about two of the bot's prices in three would land within 4.5 percent of that cost.

## Where the tools stand today

The project's own estimator is not at the target. Its typical miss is about 18 percent, leaning about 8 percent high, measured against winning bids, the only prices made public. As the tools stand, about one bid in ten would go back to be priced by hand, and the cover on a checked bid would cost about 2.3 percent of the contract, about $188,000 on an $8 million job. If the Model could price every contract, about one bid in four would go back and the cover would cost about 0.32 percent, about $26,000. The estimator should not be bid from yet, with or without cover ([the estimator](bp-estimator.md)).

## What economists already know about buying insurance

Insurance against a bad price is new. The economics of buying insurance is not, and the book carries four old results over.

- **Keep the small losses.** A policy always costs more than the losses it expects to pay, because the insurer has staff, brokers and capital to pay for. In the 1960s Kenneth Arrow and Jan Mossin showed that a sensible buyer therefore keeps the small losses and insures only the large ones. For a bidder, that means a policy that pays only once a miss is large.
- **Large firms need it less.** In 1982 David Mayers and Clifford Smith found that large, diversified companies gain less from insurance, because they can absorb a loss that would sink a smaller firm. The cover is most useful to small bidders, and to whoever has the most jobs to spread it over, which is the software vendor.
- **Prevention is often worth more.** In 1972 Isaac Ehrlich and Gary Becker separated insurance, which moves a loss to someone else, from self-protection, which makes the loss less likely. Checking a bot's price against the lowest prices paid in recent years, and against the reference price, before the bid goes in, is self-protection. In the project's insurance business analysis those checks do more for a bidder than any policy, and leave a remainder small enough to insure cheaply.
- **The winner's curse.** In 1971 Ed Capen and two colleagues at Atlantic Richfield worked out why the oil leases their company won kept disappointing: the winning bid tended to be the one whose estimate was most wrong. Douglas Dyer and John Kagel later showed how construction firms learn to live with it. A bot that errs the same way for every client brings the curse back, because its mistakes no longer cancel out across the bidders.

## "Right nine times in ten is good enough"

A common view in the software market is that nobody needs this cover: a tool that is right nine times in ten is good enough, as long as a person checks the tenth. The book calls that a fair description of the market today and names two costs it leaves in place. The person's check is the estimating cost the bot was meant to cut, so the hours saved are spent again on checking. And checkers miss things too, more so when every firm runs similar models and the misses line up across bids. Those two costs are what insurance prices. Paying for them is what lets the person stop checking every line.

## The draft term sheet (Appendix E, placeholders in brackets)

| Term | Draft |
|---|---|
| Insured | The software vendor whose bot prepares the bids; each bidder an additional insured, with recovery from a bidder who breaks a condition. Alternative: each bidder holds its own policy, bought through the vendor as the insurer's licensed agent |
| Insured event | A shortfall in margin on a contract won with a bid the bot prepared, as far as the bot's price caused it |
| Trigger | The bid sits more than [x] percent of the contract price below the reference price on award day, and the contract goes on to lose money. Alternative: the average margin across the vendor's covered contracts falls more than [x] points below target |
| Measurement | The gap is fixed on award day; contracts are followed to completion, up to [number] months after the policy period |
| Payment | [y] percent of the gap beyond the first [x] percent of the contract price, never more than the contract finally lost; the bidder carries the rest |
| Premium | [p] percent of the contract price on each contract won, paid at award |
| Limits | [$] per contract; total no more than [number] times the premiums paid in the policy period |
| Key conditions | Bid and estimate file fixed and time-stamped before close; the bot's price within the range set by the reference standard, the range in force on bid day governing; a bid the bidder could see was outside the range on bid day is not covered |

Suggested starting values, from the project's pricing model: trigger 5 percent of the contract price; payment 80 percent of the gap beyond that; range edge a bid 15 percent below the reference price; limit per contract about 10 percent of the contract price ($810,000 on an $8 million contract); a yearly cap for each version of the bot of about twice the payouts expected in a year; premium about 0.037 percent sold by the vendor, 0.025 percent with the yearly cap and 0.050 percent through a broker.

The project does not sell insurance and has no stake in the terms an insurer chooses.

## Four open questions for underwriters

1. Where does a probabilistic product's normal error end and a defect begin? Bringing error to zero would destroy the averaging that makes the tool useful.
2. Could insurance speed up adoption by replacing long trial periods? (Munich Re's public material makes this argument for AI cover generally.)
3. How should the tails be covered: capped, leaving vendor and client exposed, or priced in, making deals harder to close?
4. Would a shared reference standard lower premiums, by giving every product the same baseline to be measured against?

## Aside: why a market-tracking score is not enough

In a reverse auction the winning bid is often the one that most underestimated the cost. A bot that is right on average still wins disproportionately the jobs it got wrong. Unlike poker, the loss can exceed the stake. This is why a bidder's market-tracking score alone does not tell an insurer what it needs.

## Aside: why a bid below the range is not covered

The standard is public, so a bidder can run it on its own bid before the tender closes and see a claim coming. Each firm does so privately, and nobody else sees the result before the bids are in. Without the rule, a bidder could bid below that range on purpose to win the job and leave the insurer to pay for the gap. A bidder who prices below the range is free to do so, but that bid is not covered. The range in force on bid day governs, even if the standard changes later.

## Aside: the two other designs

The book keeps two other ways of measuring a shortfall. **An average across jobs** was the project's first design: the margin on each completed job is measured against a cost breakdown built from the costs declared on bid day, costs on site never enter the claim, and the software is deemed in default when its margins keep falling short across many tenders, not when one job loses money. The draft term sheet keeps it as the alternative trigger. **A guarantee across a vendor's clients** is the form insurers already sell for other AI products: the vendor promises its customers that the bot performs to an agreed level, an insurer stands behind the vendor, and the shortfall is measured across all of the vendor's clients ([stakeholders: insurers](bp-stakeholder-insurers.md)). The project's pricing model measures each job's miss on its own, so every figure in this module belongs to the per-job design. The book asks underwriters which of the three they would rather write.
