---
id: bp-insuring-an-ai-estimator
title: "Can an AI product's mistakes be insured? The insurance primer in brief, its worked example and where it strains"
type: risk
status: draft
summary: >
  The book's companion primer on AI insurance gives a short answer: an AI product's mistakes can be
  insured when its error has been measured on a fair test, the policy pays on numbers neither side can
  move, the customer keeps the first part of any loss, and the insurer can survive the day the AI is
  wrong for all its customers at once. This page gives the primer's plan, the worked example of an
  AI estimator in brief, the eight weak points the primer names in its own design, and how the primer
  marks which sources were read. The policy is a proposal that no insurer has reviewed.
updated: 2026-12-13
audience: [insurers, AI vendors, bidders, lawyers, researchers, AI assistants]
questions:
  - Can the mistakes of an AI product be insured?
  - What are the four conditions for insuring an AI product?
  - What is the book's insurance primer, and how is it organised?
  - Where does the design for margin insurance on construction bids strain?
  - How does the insurance primer mark which of its sources were read?
related:
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-margin-insurance-worth, relation: see-also}
  - {id: bp-insurance-how-it-prices, relation: has-part}
  - {id: bp-insurance-crop-model, relation: has-part}
  - {id: bp-insurance-who-insures-ai, relation: has-part}
  - {id: bp-insurance-measuring-error, relation: has-part}
  - {id: bp-insurance-shared-errors, relation: has-part}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
  - {id: bp-about-the-book, relation: see-also}
  - {id: bp-insurance-any-ai-product, relation: has-part}
sources:
  - {title: "Bot Procurement, Appendix H, 'Insuring an AI estimator: the worked example in brief'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-an-ai-estimator/"}
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "This project's insurance analysis of 28 November 2026. A simulation under stated assumptions; its figures are not quotes from any insurer. The primer names the script behind the run with a less accurate reference price (reference_sweep.py), kept in the project's working files and not published"}
  - {title: "E. C. Capen, R. V. Clapp and W. M. Campbell, 'Competitive Bidding in High-Risk Situations', Journal of Petroleum Technology, 1971, for the winner's curse in oil lease auctions. Not read for the primer"}
  - {title: "Richard I. Cook, 'How Complex Systems Fail', Cognitive Technologies Laboratory, University of Chicago, 1998, revised 2000. The primer read it through a tool that gave the headings word for word and the rest in summary, and checked the heading and first sentence of point 7 against a second copy"}
book: [insuring-an-ai-estimator.md, ai-insurance-primer.md]
terms: [Margin insurance, Reference price, Deductible, Capital, Reinsurer, Basis risk, Adverse selection, Typical miss, Gross miss, Tolerance band, Aggregate limit]
---

# Can an AI product's mistakes be insured? The insurance primer in brief, its worked example and where it strains

> The worked example is a design the project has been trying in an analysis of its own. No insurer sells the policy, and none has reviewed it. Every figure is from a simulation on stated assumptions or from the prototype's own record, and none is a quote.

## In short

- **The short answer:** an AI product's mistakes can be insured when four things hold. Its error has been measured on a fair test. The policy pays on numbers that neither the customer nor the insurer can move. The customer keeps the first part of any loss. And the insurer has the money to survive the day the AI is wrong for all of its customers at once.
- **What exists:** insurers already sell policies of this kind for some AI products. Nobody sells one for an estimator's bid price today, as far as the project has found.
- **The worked example:** one $8 million bid and the policy that could stand behind it. Once the estimator reaches a typical miss of 4.5 percent, the policy costs about $3,000, which is 0.037 percent of the contract.
- **Whether it is worth that** depends on how accurate the estimator is, and on who carries the bad day that all of its customers share.
- **Where the project stands:** its prototype estimator is still far from the target, and the published reference price and the independent test record that the design needs do not exist yet.

## The primer and its plan

"AI insurance: a primer" is published beside the book as a companion. It describes itself as an illustrated primer whose worked example is an AI estimator that prices construction bids, and it is marked version 0.7, 29 November 2026. It is written for readers who have never thought about insurance beyond renewing a policy, and it says underwriters will find it elementary. Appendix H of the book sums up its worked example, and chapters 2 and 12 make the book's argument from it.

The primer opens with a remark on how far insurance has been stretched: Lloyd's of London was insuring ships more than three hundred years ago, and the idea has since been stretched over houses, crops, satellites and the legs of footballers. The newest stretch is software that makes decisions. An AI product can now read an X-ray, approve a loan, answer a customer or price a construction bid, and when it gets one of those wrong, somebody loses money.

| Part of the primer | What it covers | Pages of this edition |
|---|---|---|
| 1. How insurance works | The handful of ideas every policy is built from, seen from the insurer's side of the table | [How an insurer prices an AI product's errors](bp-insurance-how-it-prices.md) |
| 2. Crop insurance | A working example of a policy that insures a business result the customer partly controls, and that pays on published numbers | [Crop insurance as the model](bp-insurance-crop-model.md), [crop insurance in detail](bp-insurance-crop-details.md) |
| 3. Insuring an AI product | Who insures AI today, how an AI's errors are measured, why they travel together, and how a test record becomes a price | [Who insures AI today](bp-insurance-who-insures-ai.md), [measuring an AI's error](bp-insurance-measuring-error.md), [how much test record is enough](bp-insurance-how-much-record.md), [shared error, drift and capital](bp-insurance-shared-errors.md) |
| 4. One example from start to finish | An AI estimator prices an $8 million construction bid, and the primer builds the policy that would stand behind it | [How the policy would work](bp-margin-insurance.md), [how the premium was worked out](bp-margin-insurance-premium-arithmetic.md), [whether it is worth buying](bp-margin-insurance-worth.md) |

The primer says the estimator makes a good example for two reasons: its mistakes are counted in dollars, and a contractor who bids too low still has to build the job. Every figure in it is one of three things: a published number with its source listed, a figure from the project's own analysis or test record, or an illustration, and each says which. Dollar amounts are US dollars.

## The worked example in brief

The project calls the policy margin insurance for construction bids, after the crop plan it borrows from, Margin Protection. On the day a contract is awarded, the bid is compared with a published reference price for the same job on the same dates. The contractor keeps the first 5 percent of the contract, $400,000 on an $8 million job, and the policy pays 80 percent of the gap beyond that. A bid more than 15 percent below the reference price goes back to a person and is not insured, so the most the policy can pay on an $8 million contract is about $810,000 ([how the policy would work](bp-margin-insurance.md)).

For an estimator with a typical miss of 4.5 percent the analysis puts the premium at about $3,000 on an $8 million job ([how the premium was worked out](bp-margin-insurance-premium-arithmetic.md)). At that target the policy is worth about $3,060 to the mid-sized contractor in the analysis against a premium of about $2,960, a margin Appendix H calls too thin to rely on. With a yearly cap, or a reinsurer that takes the worst years for twice what it expects to pay out, it was worth about a third more than it cost in every one of twelve runs. Both have a catch: a cap hands part of a bad year back to the contractor, and the reinsurer's price is an assumption, because no reinsurer has been asked ([whether it is worth buying](bp-margin-insurance-worth.md)).

## Where it strains: eight weak points

The primer says an honest account of a design says where it could fail, and names eight weak points in this one.

1. **The benchmark does not exist yet.** The design rests on a published reference price accurate to within a few percent. Nobody has built one. The project's own early attempt can price in full only about 12 in 100 of the large Texas contracts it was tried on.
2. **The test record does not exist either.** The need is about 540 bids for the typical miss and about 4,300 for the rate of very large misses. The prototype has 224, from a test run by its own builders, against winning bids. On that record its typical miss is about 18 percent, or about 17 percent once the benchmark's own scatter is taken out. The target is 4.5 percent against the contractor's own cost, which no record of winning bids can show.
3. **The reference price is an estimate too.** If it is 5 percent off, a claim can be off by 5 percent of the contract in either direction. The deductible is there to absorb that, and it may not be enough. Costs also differ from one firm to the next, by about 11 percent in the analysis. Run with a reference that knew nothing about the bidding firm, the insurer is protected and the premium falls by a quarter to a third, but the contractor bears the error: ten bids in 100 go back to a person where the base case has two, the policy pays on about 5 won jobs in 1,000 where it paid on 9, and the contractor's yearly gain over estimating by hand falls by about $80,000, averaged over twelve runs.
4. **The shared error.** One version of the estimator, many contractors, one bad year. Munich Re's standard policy leaves systemic risks out, and nothing public says how it would treat an error shared by all the customers of one vendor. No reinsurer has been asked to carry that year or to price it, and a cap hands part of it back to the contractor.
5. **Who buys.** The contractors keenest to insure may be the ones who trust their bot least, which insurers call adverse selection. A program that the vendor buys for every customer is one answer.
6. **The winner's curse.** The lowest bidder on a job is often the one whose estimate was most wrong on the low side. Oil companies learned this about lease auctions in the 1970s. An estimator that is fair on average will still look low on the jobs it wins. The analysis allows for this, and a real test record would have to as well.
7. **Nobody has asked an insurer.** No insurer has reviewed the design. Selling insurance inside software also takes a licence in each state or province, and an insurer willing to hand over that authority.
8. **A loss has no single cause.** The trigger splits a loss into the bot's share and everything else, as if each dollar had one cause. The design does not look for the true cause. It pays on a number fixed on award day and calls that number the bot's error by agreement ([why one cause is the wrong picture](bp-margin-insurance.md)).

Set against the four conditions of the short answer, the worked example stands like this.

| The condition | What the design calls for | Where the estimator stands today |
|---|---|---|
| The error has been measured on a fair test | An independent test on about 540 bids, and about 4,300 to count the very large misses | A self-test on 224 contracts. Its typical miss against winning bids is about 18 percent. The target, against the contractor's own cost, is 4.5 percent |
| The policy pays on numbers that neither side can move | A published reference price that is accurate to within a few percent | Not built. The project's early attempt prices in full about 12 in 100 of the large contracts it was tried on |
| The customer keeps the first part of any loss | The first 5 percent of the contract price and 20 percent of the rest | Designed, and priced in the analysis |
| The insurer can survive the shared bad day | Capital of about $6,600 for each $8 million job (0.08 percent of the contract), or about a fifth of that with a reinsurer, and a fault that is caught within a quarter of the year | Priced in the analysis on an assumed bad year, one year in 15. No insurer or reinsurer has reviewed it |

The primer's comment on the table: none of these is a reason to stop. Each one is a piece of work with a name on it, and the first two come before all the others.

## For any AI product

The estimator is one case. The primer's seven questions for any AI product whose mistakes cost money, its argument in ten lines and its closing picture of insurance as a helmet are on a page of their own ([insuring any AI product](bp-insurance-any-ai-product.md)).

## How the primer marks its sources

Each source in the primer carries a mark. Read in full means the whole text was read. Read in part means an abstract, a section or an extract. Not read means the source is known only through another source named beside it. The primer says most of the reading was done by research agents and then checked, that the tables of the crop agency were hard for a machine to read, and that the fire example and every figure marked as made up are illustrations and not data. The project's research notes, with a link for every source, and the code that draws the figures are kept in the project's working files and are not published with the book. The pages of this edition that draw on the primer repeat its marks in their source lists.
