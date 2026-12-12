---
id: bp-margin-insurance-pricing
title: "Margin insurance for construction bids: what it might cost and who would buy it"
type: proposal
status: draft
summary: >
  What the project's insurance analysis of 28 November 2026 says about its proposal for margin insurance on
  construction bids. For a bot that typically misses by 4.5 percent, the premium is about 0.037 percent
  of the contract when the software vendor sells the policy, and the policy is worth a medium Texas highway
  bidder only a little more than it costs. The figures are the project's own, on assumptions that a real
  bidder's books would replace, and no insurer has quoted a price.
updated: 2026-12-11
audience: [insurers, AI vendors, bidders, sureties, researchers]
questions:
  - What would insurance against AI bid pricing errors cost a contractor?
  - Which contractors would buy insurance against AI pricing errors?
  - Is margin insurance for an AI estimator worth buying?
  - How accurate does an AI estimator have to be before margin insurance pays?
  - What do economists say about how much insurance a business should buy?
related:
  - {id: bp-margin-insurance, relation: depends-on}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
sources:
  - {title: "Kenneth J. Arrow, 'Uncertainty and the Welfare Economics of Medical Care', American Economic Review 53, no. 5 (1963): 941-973"}
  - {title: "Jan Mossin, 'Aspects of Rational Insurance Purchasing', Journal of Political Economy 76, no. 4 (1968): 553-568"}
  - {title: "David Mayers and Clifford W. Smith, Jr., 'On the Corporate Demand for Insurance', Journal of Business 55, no. 2 (1982): 281-296"}
  - {title: "Isaac Ehrlich and Gary S. Becker, 'Market Insurance, Self-Insurance, and Self-Protection', Journal of Political Economy 80, no. 4 (1972): 623-648"}
  - {title: "E. C. Capen, R. V. Clapp and W. M. Campbell, 'Competitive Bidding in High-Risk Situations', Journal of Petroleum Technology 23, no. 6 (1971): 641-653"}
  - {title: "Douglas Dyer and John H. Kagel, 'Bidding in Common Value Auctions: How the Commercial Construction Industry Corrects for the Winner's Curse', Management Science 42, no. 10 (1996): 1463-1475", url: "https://doi.org/10.1287/mnsc.42.10.1463"}
book: [06e-the-underwriters-chapter.md, app-h-ai-insurance-primer.md]
terms: [Margin insurance, Reference price, Typical miss, Deductible]
---

# Margin insurance for construction bids: what it might cost and who would buy it

> The project's own insurance analysis, on assumptions that nobody has measured yet. No insurer has quoted a price.

## In short

- **What is priced:** a proposal. On the day a contract is awarded, the bid is set beside a published reference price for the same job. The bidder keeps the first 5 percent of the contract price, the policy pays 80 percent of the gap beyond that, and it never pays more than the job really lost. [Margin insurance: how the policy would work](bp-margin-insurance.md) gives the design.
- **The premium:** for a bot that typically misses by 4.5 percent, about 0.037 percent of the contract when the software vendor sells the policy with its bot ($3,000 on an $8 million job). With a yearly cap on what the insurer pays it falls to about 0.025 percent, and through a broker it rises to about 0.050 percent.
- **The buyer the analysis tries:** a medium Texas highway bidder, 31 bids a year on jobs of about $8 million, winning about one in six. The policy is worth about what it costs from the vendor, about a third more than it costs with a yearly cap, and less than it costs through a broker.
- **A band:** on the insurer's own capital, below a typical miss of 4.0 to 4.5 percent, depending on the run, the policy costs more than it is worth, so the 4.5 percent target sits at the edge of the band, not safely inside it. Above about 8 percent the bot no longer beats estimating by hand.
- **Where the gain is:** most of it is cheaper estimating, about 1.6 percent of the work won, and not the insurance.
- **Where the project's own estimator stands:** its typical miss is about 18 percent, measured against winning bids, so it should not be bid from yet, with or without insurance.
- **Four old results from the economics of insurance** carry over: keep the small losses, large firms need insurance less, prevention is often worth more than insurance, and the winner's curse returns when every bidder shares a bot's errors.

## Who would buy it

The project's insurance analysis (28 November 2026) tries the policy on a medium Texas highway bidder: 31 bids a year on jobs of about $8 million, winning about one in six, with a bot that typically misses by 4.5 percent. Every price is checked before it goes out, and about 2 bids in 100 go back to be priced by hand.

| How the policy is sold and carried | Premium on an $8 million job | Worth to the bidder |
|---|---|---|
| By the vendor; the insurer carries the shared bad year on its own capital | About $3,000 (0.037 percent) | About $3,100 (0.038 percent) |
| By the vendor, with a yearly cap on what the insurer pays | About $2,000 (0.025 percent) | About $2,700 (0.034 percent) |
| Through a broker | About $4,000 (0.050 percent) | About $3,100 (0.038 percent) |

- **Thin margin on the insurer's own capital;** about a third more worth than cost with a yearly cap or a fairly priced reinsurer.
- **Not worth buying** through a broker, or for a firm that can carry twice the risk (until its bot misses by about 7 percent).
- **A band:** on the insurer's own capital, below a typical miss of 4.0 to 4.5 percent the policy costs more than it is worth (mostly capital for the shared bad year), which puts the 4.5 percent target at the edge of the band; above about 8 percent the bot no longer beats estimating by hand.
- **Most of the gain is cheaper estimating,** about 1.6 percent of the work won, not the insurance.
- **Most useful is not the same as first to buy.** The system is designed for public buyers and for small firms reaching for capacity, but the likeliest early adopters are large firms that trade risk for profit: they need slack least, treat a bot as a capacity tool, and want the risk side of it handled for them ([stakeholders: bidders](bp-stakeholder-bidders.md)).

These are figures from the project's own analysis, on assumptions that a real bidder's books would replace. The 4.5 percent miss is a target, measured against the bidder's own cost, not a measured result: about two of the bot's prices in three would land within 4.5 percent of that cost.

## Where the tools stand today

The project's own estimator is not at the target. Its typical miss is about 18 percent, leaning about 8 percent high, measured against winning bids, the only prices made public. As the tools stand, about one bid in ten would go back to be priced by hand, and the insurance on a checked bid would cost about 2.3 percent of the contract, about $188,000 on an $8 million job. If the Model could price every contract, about one bid in four would go back and the insurance would cost about 0.32 percent, about $26,000. The estimator should not be bid from yet, with or without insurance ([the estimator](bp-estimator.md)).

## What economists already know about buying insurance

Insurance against a bad price is new. The economics of buying insurance is not, and the book carries four old results over.

- **Keep the small losses.** A policy always costs more than the losses it expects to pay, because the insurer has staff, brokers and capital to pay for. In the 1960s Kenneth Arrow and Jan Mossin showed that a sensible buyer therefore keeps the small losses and insures only the large ones. For a bidder, that means a policy that pays only once a miss is large.
- **Large firms need it less.** In 1982 David Mayers and Clifford Smith found that large, diversified companies gain less from insurance, because they can absorb a loss that would sink a smaller firm. The policy is most useful to small bidders, and to whoever has the most jobs to spread it over, which is the software vendor.
- **Prevention is often worth more.** In 1972 Isaac Ehrlich and Gary Becker separated insurance, which moves a loss to someone else, from self-protection, which makes the loss less likely. Checking a bot's price against the lowest prices paid in recent years, and against the reference price, before the bid goes in, is self-protection. In the project's insurance business analysis those checks do more for a bidder than any policy, and leave a remainder small enough to insure cheaply.
- **The winner's curse.** In 1971 Ed Capen and two colleagues at Atlantic Richfield worked out why the oil leases their company won kept disappointing: the winning bid tended to be the one whose estimate was most wrong. Douglas Dyer and John Kagel later showed how construction firms learn to live with it. A bot that errs the same way for every client brings the curse back, because its mistakes no longer cancel out across the bidders.
