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
updated: 2026-12-13
audience: [insurers, AI vendors, bidders, sureties, researchers]
questions:
  - What would insurance against AI bid pricing errors cost a contractor?
  - Which contractors would buy insurance against AI pricing errors?
  - Is margin insurance for an AI estimator worth buying?
  - How accurate does an AI estimator have to be before margin insurance pays?
  - What do economists say about how much insurance a business should buy?
  - What happens to the price of margin insurance if the analysis's assumptions are wrong?
  - What does an insurer want to see in an AI estimator's record before pricing a policy?
  - What steps separate today's estimator from an insurable one?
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
  - {id: bp-margin-insurance-open-questions, relation: see-also}
  - {id: bp-one-bid-walkthrough, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-pilot-term-sheet, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: has-part}
  - {id: bp-margin-insurance-worth, relation: has-part}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
sources:
  - {title: "Kenneth J. Arrow, 'Uncertainty and the Welfare Economics of Medical Care', American Economic Review 53, no. 5 (1963): 941-973"}
  - {title: "Jan Mossin, 'Aspects of Rational Insurance Purchasing', Journal of Political Economy 76, no. 4 (1968): 553-568"}
  - {title: "David Mayers and Clifford W. Smith, Jr., 'On the Corporate Demand for Insurance', Journal of Business 55, no. 2 (1982): 281-296"}
  - {title: "Isaac Ehrlich and Gary S. Becker, 'Market Insurance, Self-Insurance, and Self-Protection', Journal of Political Economy 80, no. 4 (1972): 623-648"}
  - {title: "E. C. Capen, R. V. Clapp and W. M. Campbell, 'Competitive Bidding in High-Risk Situations', Journal of Petroleum Technology 23, no. 6 (1971): 641-653"}
  - {title: "Douglas Dyer and John H. Kagel, 'Bidding in Common Value Auctions: How the Commercial Construction Industry Corrects for the Winner's Curse', Management Science 42, no. 10 (1996): 1463-1475", url: "https://doi.org/10.1287/mnsc.42.10.1463"}
book: [insuring-the-bidders-margin.md, insuring-an-ai-estimator.md, ai-insurance-primer.md]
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

**How the premium is paid.** It is paid on each job won, as a share of the contract, the way a bond premium is. The $3,000 is the lowest price at which an insurer still earns 15 percent a year on its capital, and selling with the software saves about a quarter against an ordinary broker. In that arrangement the bidder holds the policy and the vendor acts as the insurer's licensed agent. The draft term sheet in Appendix E sets up the pilot the other way round, with the vendor as the insured and each bidder added to its policy.

**What the price is made of.** About a third of it pays for the capital the insurer holds against a bad year. The share is large because the bad year is shared: when one bot is wrong, it is wrong for every customer at once.

**What "worth" means in the table.** It is the most a firm of this size should be willing to pay: the payments it can expect, plus what being rid of its worst years is worth to it. Whether the policy is worth buying depends on how much a bad year would hurt the firm, and on who carries the shared bad year. The book notes that Arrow, Mossin, Mayers and Smith would have predicted all three rows of the table.

**What the policy adds beyond the arithmetic.** The book calls its own answer modest, and says what the policy adds is harder to count: it puts an outside party's money behind the claim that the bot is as good as its record on the test says.

**The check matters as much as the policy.** Sending the lowest prices back to a person caps what the insurer can pay on any one contract at about 10 percent of the contract price, $810,000 on the $8 million job. It also catches the bot's wildest misses before they become bids, which the book says protects the bidder better than any payment would. The check assumes what the design intends: a bidder can run the public standard on its own bid before the tender closes, privately, with nobody else seeing the result before the bids are in.

These are figures from the project's own analysis, on assumptions that a real bidder's books would replace. The 4.5 percent miss is a target, measured against the bidder's own cost, not a measured result: about two of the bot's prices in three would land within 4.5 percent of that cost. No public record of bids can show that, so it can only be checked on firms' own books, in a pilot.

## What changes if an assumption is wrong

The book's insurance primer runs the analysis again with one assumption changed at a time. With nothing changed, the policy is worth its cost above a typical miss of 4.0 to 4.5 percent, and the bot beats estimating by hand up to a typical miss of 7.6 to 8.3 percent. Each range is the spread of twelve runs.

| The analysis assumes | If it is wrong |
|---|---|
| The insurer earns 15 percent a year after tax on its capital | At 22 percent, which Lloyd's of London earned in 2025, the premium on an $8 million job is about $3,600 (0.045 percent), and the policy is worth its cost only above a typical miss of 5.0 to 5.4 percent |
| The vendor sells the policy, and 12.5 percent of the premium goes to selling and running costs | Through an ordinary commercial channel, at 35 percent, the premium is about $4,000 (0.050 percent), and the policy is worth its cost only above 5.8 to 7.5 percent |
| The bidder has a risk tolerance of $1.4 million: roughly, it would just accept an even bet between winning $1.4 million and losing $700,000 | For a firm that can carry twice the risk, the policy is worth its cost only above 7.0 to 7.7 percent |
| A careful estimate by hand costs 0.5 percent of the bid, $40,000 on an $8 million job | At half that cost, the bot beats estimating by hand only up to a typical miss of 6.2 to 7.0 percent |
| Firms' costs differ from one another by about 11 percent, and the reference price is set against the bidding firm's own cost | A reference that knew nothing about the bidding firm would sit about 11 percent from its cost. Run that way, 10 bids in 100 go back to be priced by hand, not 2; the premium falls by a quarter to a third; the policy pays on about 5 won jobs in 1,000 where it paid on 9; and the bidder's yearly gain over estimating by hand falls by about $80,000 |
| The insurer carries the shared bad year on its own capital | With a yearly cap, or a reinsurer that charges twice what it expects to pay, the policy was worth its cost in every run from a typical miss of 3.5 percent up. A reinsurer that charges five times does no better than the insurer's own capital |

How deep the shared bad year runs, and how long it lasts before it is caught, move the premium more than how often it comes ([shared error, drift and capital](bp-insurance-shared-errors.md)). The primer adds a caution about its own arithmetic. The analysis is a simulation, and over twelve runs of the same case the premium came out between about $2,870 and $3,190 on an $8 million job, so a premium taken from one run is good to within about 5 percent.

## Where the tools stand today

The project's own estimator is not at the target. Its typical miss is about 18 percent, leaning about 8 percent high, measured against winning bids, the only prices made public. As the tools stand, about one bid in ten would go back to be priced by hand, and the insurance on a checked bid would cost about 2.3 percent of the contract, about $188,000 on an $8 million job. If the Model could price every contract, about one bid in four would go back and the insurance would cost about 0.32 percent, about $26,000. The estimator should not be bid from yet, with or without insurance. The book names four steps from today's tools to the target, each of which can prove the analysis wrong ([the estimator](bp-estimator.md)).

The book warns that the columns of its comparison are measured against different things. Today's miss is against the winning bids, the only prices made public. The target is against the bidder's own cost, which only a firm's records of finished jobs can show. A typical miss of 18 percent means that two prices in three land within 18 percent of the middle of the bot's prices, which today sits 8 percent above the winning bid, and one price in five would still come in more than 10 percent below the winner.

## What an insurer wants from a record

An insurer prices a record of results, not a promise. The book lists five things it wants from the record: which way the bot leans, how far it misses on an ordinary job, how often it misses by a lot, whether the same tender gives the same price, and a version that stays put, so that the bot that was measured is the bot that is insured. A short record gets only partial weight. A hundred clean runs cannot rule out a failure one time in 34, so the rare, large misses take thousands of bids to count ([measuring an AI's error](bp-insurance-measuring-error.md)).

## What economists already know about buying insurance

Insurance against a bad price is new. The economics of buying insurance is not, and the book carries four old results over.

- **Keep the small losses.** A policy always costs more than the losses it expects to pay, because the insurer has staff, brokers and capital to pay for. In the 1960s Kenneth Arrow and Jan Mossin showed that a sensible buyer therefore keeps the small losses and insures only the large ones. A buyer with deep pockets keeps more, and may buy nothing at all. For a bidder, that means a policy that pays only once a miss is large, with the bidder carrying the first part.
- **Large firms need it less.** In 1982 David Mayers and Clifford Smith found that large, diversified companies gain less from insurance, because they can absorb a loss that would sink a smaller firm. When they buy it, they buy it for other reasons: a lender asks for it, or the insurer handles claims better than they could. A contractor with thirty bids a year can carry most of its own misses, and a firm with a handful cannot. The policy is most useful to small bidders, and to whoever has the most jobs to spread it over, which is the software vendor.
- **Prevention is often worth more.** In 1972 Isaac Ehrlich and Gary Becker separated insurance, which moves a loss to someone else, from self-protection, which makes the loss less likely. Checking a bot's price against the lowest prices paid in recent years, and against the reference price, before the bid goes in, is self-protection. In the project's insurance business analysis those checks do more for a bidder than any policy, and leave a remainder small enough to insure cheaply. An insurer that charges less for checked bids pays the bidder to check.
- **The winner's curse.** In 1971 Ed Capen and two colleagues at Atlantic Richfield worked out why the oil leases their company won kept disappointing: the winning bid tended to be the one whose estimate was most wrong. Douglas Dyer and John Kagel later showed how construction firms learn to live with it. A bot that errs the same way for every client brings the curse back, because its mistakes no longer cancel out across the bidders.
