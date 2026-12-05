---
id: bp-margin-insurance
title: "Margin insurance for construction bids: covering an AI pricing tool across many tenders"
type: proposal
status: draft
summary: >
  The project's proposal for insuring bidders who rely on an estimating bot: a policy that pays when the
  bot's bids keep falling short of a target margin across many completed contracts, measured against
  costs the bidder declared on bid day, not when one job loses money. It is a proposal; no insurer
  offers it, and a draft term sheet exists for an underwriter to mark up.
updated: 2026-11-28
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
book: [06e-the-underwriters-chapter.md, app-e-pilot-term-sheet.md]
terms: [Margin insurance]
---

# Margin insurance for construction bids: covering an AI pricing tool across many tenders

> A proposal to test with underwriters. One losing job is not a claim.

## In short

- **The model it follows:** crop margin insurance, such as the Margin Protection plan of the US Department of Agriculture. It pays when an area's average margin (revenue less set input costs) falls below a trigger, so one farmer's own costs cannot drive a claim. This design does the same for construction bids: an average across contracts, measured against costs declared on bid day.
- **Why not insure the low bid:** the bidder controls costs and could make every line pay out; a clever bot may bid low on purpose when the firm can still profit; and every winning low bid makes the bidder's finances worse before data arrives.
- **The insurable event:** a shortfall in margin, measured against a cost model built from costs the bidder declared in the estimate file on bid day (owned equipment, crew rates, a nearby yard).
- **The trigger:** the average margin across the covered, completed contracts falls more than a set number of points below the target. One losing job does not trigger anything.
- **The bidder keeps the small misses.** In the project's model the bidder carries the first 5 percent of any miss and the cover pays 80 percent of the rest.
- **What it might cost:** in the project's pricing model, for a bot that typically misses by 4.5 percent, about 0.037 percent of the contract when sold by the software vendor with its bot ($3,000 on an $8 million job) and about 0.050 percent through a broker ($4,000). These are the model's figures, not an insurer's quote.
- **Guards:** costs on site never enter the claim, so inflating them gains nothing; a false declaration voids cover; the insurer keeps a right to audit, as bonding companies do; a bid sent in below the reference standard's range is not covered.

## The model it follows: crop margin insurance

The US Department of Agriculture's Margin Protection plan insures a farm's operating margin, which is revenue less input costs, and it measures that margin across a county, not on the one farm. A farm can lose money and receive nothing, and the reverse. That is the feature this proposal borrows: the claim turns on an average that no single insured party controls.

{{cite: insurance-area-margin}}

The proposal is not crop insurance. It is called margin insurance for construction bids because it works the same way: a margin, an average, and costs fixed in advance.

## Who would buy it

The project's pricing model (28 November 2026) tries the cover on a medium Texas highway bidder: 31 bids a year on jobs of about $8 million, winning about one in six. It prices with a bot that typically misses by 4.5 percent, checks every price before it goes out (a price more than 15 percent below the standard is priced by hand; about 2 bids in 100), keeps the first 5 percent of any miss, and the cover pays 80 percent of the rest.

| How the cover is sold and carried | Premium on an $8 million job | Worth to the bidder |
|---|---|---|
| By the vendor; the insurer carries the shared bad year on its own capital | About $3,000 (0.037 percent) | About $3,100 (0.038 percent) |
| By the vendor, with a yearly cap on what the insurer pays | About $2,000 (0.025 percent) | About $2,700 (0.034 percent) |
| Through a broker | About $4,000 (0.050 percent) | About $3,100 (0.038 percent) |

- **Thin margin on the insurer's own capital;** about a third more worth than cost with a yearly cap or a fairly priced reinsurer.
- **Not worth buying** through a broker, or for a firm that can carry twice the risk (until its bot misses by about 7 percent).
- **A band:** below a typical miss of about 4 percent the cover costs more than it is worth (mostly capital for the shared bad year); above about 8 percent the bot no longer beats estimating by hand.
- **Most of the gain is cheaper estimating,** about 1.6 percent of the work won, not the cover.

These are the project's own model figures, on assumptions that a real bidder's books would replace. The 4.5 percent miss is a target, measured against the bidder's own cost, not a measured result.

## What economists already know about buying insurance

Insurance against a bad price is new. The economics of buying insurance is not, and the book carries four old results over.

- **Keep the small losses.** A policy always costs more than the losses it expects to pay, because the insurer has staff, brokers and capital to pay for. In the 1960s Kenneth Arrow and Jan Mossin showed that a sensible buyer therefore keeps the small losses and insures only the large ones. For a bidder, that means a policy that pays only once a miss is large.
- **Large firms need it less.** In 1982 David Mayers and Clifford Smith found that large, diversified companies gain less from insurance, because they can absorb a loss that would sink a smaller firm. The cover is most useful to small bidders, and to whoever has the most jobs to spread it over, which is the software vendor.
- **Prevention is often worth more.** In 1972 Isaac Ehrlich and Gary Becker separated insurance, which moves a loss to someone else, from self-protection, which makes the loss less likely. Checking a bot's price against the lowest prices paid in recent years, and against the standard, before the bid goes in, is self-protection. In the project's insurance business analysis those checks do more for a bidder than any policy, and leave a remainder small enough to insure cheaply.
- **The winner's curse.** In 1971 Ed Capen and two colleagues at Atlantic Richfield worked out why the oil leases their company won kept disappointing: the winning bid tended to be the one whose estimate was most wrong. Douglas Dyer and John Kagel later showed how construction firms learn to live with it. A bot that errs the same way for every client brings the curse back, because its mistakes no longer cancel out across the bidders.

## "Right nine times in ten is good enough"

A common view in the software market is that nobody needs this cover: a tool that is right nine times in ten is good enough, as long as a person checks the tenth. The book calls that a fair description of the market today and names two costs it leaves in place. The person's check is the estimating cost the bot was meant to cut, so the hours saved are spent again on checking. And checkers miss things too, more so when every firm runs similar models and the misses line up across bids. Those two costs are what insurance prices. Paying for them is what lets the person stop checking every line.

## The draft term sheet (Appendix E, placeholders in brackets)

| Term | Draft |
|---|---|
| Insured | The software vendor whose bot prepares the bids; each bidder an additional insured, with recovery from a bidder who breaks a condition |
| Insured event | Margin shortfall on contracts won with the bot's bids, against declared bid-day costs |
| Trigger | Average margin on completed covered contracts more than [x] points below target |
| Measurement | Contracts followed to completion, up to [n] months after the policy period |
| Payment | [y] percent of the shortfall below the trigger; the bidder carries the rest |
| Limits | [$] per contract; total no more than [n] times the premium |
| Key conditions | Bid and estimate file fixed and time-stamped before close; the bot's price within the range set by the reference standard, the range in force on bid day governing; a bid sent in below the range is not covered, because the bidder could run the public standard and see the gap before closing |

The project does not sell insurance and has no stake in the terms an insurer chooses.

## Four open questions for underwriters

1. Where does a probabilistic product's normal error end and a defect begin? Bringing error to zero would destroy the averaging that makes the tool useful.
2. Could insurance speed up adoption by replacing long trial periods? (Munich Re's public material makes this argument for AI cover generally.)
3. How should the tails be covered: capped, leaving vendor and client exposed, or priced in, making deals harder to close?
4. Would a shared reference standard lower premiums, by giving every product the same baseline to be measured against?

## Aside: why margin across many jobs is the unit

In a reverse auction the winning bid is often the one that most underestimated the cost. A bot that is right on average still wins disproportionately the jobs it got wrong. Unlike poker, the loss can exceed the stake. This is why margin, measured across many jobs, is the right unit, and why a bidder's market-tracking score alone does not tell an insurer what it needs.

## Aside: why a bid below the standard's range is not covered

The reference standard is public, so a bidder can run it before the tender closes and see a claim coming. Without the rule, a bidder could bid below the standard on purpose to win the job and leave the insurer to pay for the gap. A bidder who prices below the range is free to do so, but that bid is not covered. The range in force on bid day governs, even if the standard changes later.
