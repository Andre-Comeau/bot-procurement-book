# Appendix H. Insuring an AI estimator: the worked example in brief

*One $8 million bid, and the policy that could stand behind it*

This appendix goes with chapters 2 and 12, [insuring the bidder's margin](06e-the-underwriters-chapter.md) and [the insurers](06f-the-insurers.md). It sums up the worked example in a longer, illustrated primer on how insurance could cover any AI product, [AI insurance: a primer](companion-ai-insurance-primer.md), published beside the book. The primer's first three parts explain how insurance works, what crop insurance teaches, and who insures AI today. Its fourth part is the example in full, with its figures, the simulation behind the price, the repeated runs and the tables that change one assumption at a time.

**The short answer.** An AI product's mistakes can be insured when four things hold. Its error has been measured on a fair test. The policy pays on numbers that neither the customer nor the insurer can move. The customer keeps the first part of any loss. And the insurer has the money to survive the day the AI is wrong for all of its customers at once. Insurers already sell policies of this kind for some AI products. Nobody sells one for an estimator's bid price today, as far as this project has found. In the project's insurance business analysis the policy costs about $3,000 on an $8 million job, which is 0.037% of the contract, once the estimator reaches its accuracy target. Whether it is worth that to the contractor turns out to depend on how accurate the estimator is, and on who carries the bad day that all of its customers share. The project's own prototype, the estimator rebuilt in late November 2026 (chapter 15), is still far from that target.

A note on the numbers. The figures here come from that analysis, which is a simulation on stated assumptions, and from the prototype's test record. None is a quote from an insurer. Dollar amounts are US dollars.

## The policy

The project calls the policy **margin insurance for construction bids**, after the crop plan it borrows from, Margin Protection: insure a margin, measure it with published numbers that neither side controls, and leave the first slice of any loss with the customer. The published number here is a **reference price**, what the job should cost according to a published method fed with published, dated prices. On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The gap between the two is the bot's error, and it is fixed on that day. Whatever happens to prices afterwards is the contractor's risk, as it is now, and the policy never pays more than the job really lost.

The contractor keeps the first 5% of the contract, which is $400,000 on an $8 million job, and the policy pays 80% of the gap beyond that. If the bot's price comes out more than 15% below the reference price, the software stops and a person re-prices the job by hand. That bid is not insured, so the most the policy can pay on an $8 million contract is about $810,000, which is 10% of the contract. Chapter 2 shows one claim in a figure and these rules in a table.

## The price, and what it assumes

The premium is charged on each job won, as a share of the contract price, in the way a contractor's bond is priced. For an estimator with a typical miss of 4.5%, the analysis puts it at about $3,000 on an $8 million job, which is 0.037% of the contract. Four assumptions carry that price.

- **The software vendor sells it.** The vendor sells the policy inside the software as a licensed insurance agent, and the analysis allows 12.5% of the premium for selling and running costs. Through an ordinary commercial channel the allowance is 35%, and the same policy costs about $4,000 (0.050%).
- **The insurer earns 15% a year after tax on its capital.** At 22%, which is what Lloyd's earned in 2025, the premium rises to about $3,600 (0.045%).
- **The bad year comes one year in 15.** In that year every version of the estimator on the market runs 6% low, and the fault is caught after a quarter of the year's bids. Nothing stands behind this assumption yet, because no estimator has a track record. If the fault ran all year, the premium would be about $6,500 (0.081%). With no shared bad year at all it would be about $1,900 (0.024%).
- **The insurer carries the bad year itself.** It holds its own capital against the worst year in 200 and buys no reinsurance.

## Is it worth buying?

Chapter 2 gives the answer in full. At the 4.5% target the policy is worth about $3,060 on an $8 million job to the mid-sized contractor in the analysis, against a premium of about $2,960. That margin is too thin to rely on. With a yearly cap on what the insurer pays, or with a reinsurer that takes the worst years for twice what it expects to pay out, the policy at the target was worth about a third more than it cost, in every one of twelve runs of the analysis. Both have a catch. A cap hands part of a bad year back to the contractor, and the reinsurer's price is an assumption, because no reinsurer has been asked.

So insurance earns its place in a band. Above a typical miss of about 8% the bot no longer beats a careful person. Below 4.0% to 4.5%, on the insurer's own capital, the premium is mostly the cost of that capital, and the policy is not worth its price to the contractor. Inside the band is a tool that is good enough to trust on most days and not yet good enough to trust alone.

## Where it strains

Set against the four conditions in the short answer, the worked example stands like this.

| The condition | What the design calls for | Where the estimator stands today |
| --- | --- | --- |
| The error has been measured on a fair test | An independent test on about 540 bids, and about 4,300 to count the very large misses | A self-test on 224 contracts. Its typical miss against winning bids is about 18%. The target, against the contractor's own cost, is 4.5% |
| The policy pays on numbers that neither side can move | A published reference price that is accurate to within a few percent | Not built. The project's early attempt prices in full about 12 in 100 of the large contracts it was tried on |
| The customer keeps the first part of any loss | The first 5% of the contract price and 20% of the rest | Designed, and priced in the analysis |
| The insurer can survive the shared bad day | Capital of about $6,600 for each $8 million job (0.08% of the contract), or about a fifth of that with a reinsurer, and a fault that is caught within a quarter of the year | Priced in the analysis on an assumed bad year, one year in 15. No insurer or reinsurer has reviewed it |

None of these is a reason to stop. Each one is a piece of work with a name on it, and the first two come before all the others.

Five more weak points sit outside the table. The reference price is an estimate too. If it is 5% off, a claim can be off by 5% of the contract in either direction, which is the basis risk of chapter 2 and the main open question in the design. The contractors keenest to insure may be the ones who trust their bot least, which insurers call adverse selection, and a program that the vendor buys for every customer is one answer. The lowest bidder on a job is often the one whose estimate was most wrong on the low side. Oil companies learned this about lease auctions in the 1970s and called it the winner's curse, and an estimator that is fair on average will still look low on the jobs it wins. And selling insurance inside software takes a licence in each state or province, and an insurer willing to hand over that authority.

The fifth is the idea that a loss has one cause. The policy calls the gap between the bid and the reference price the bot's error. Richard Cook, a physician who studied how complex systems fail, called naming a root cause after a failure "fundamentally wrong", and his reason is plain once stated. Small faults are common in any complicated job, and nearly all are caught. A real failure needs several at once, each necessary and none enough alone, so afterwards any one of them can be called the cause. A losing job is like that: a low price, an unclear drawing, a decision to bid anyway, a price rise, a slow crew. The design does not look for the true cause. It pays on a number fixed on award day and calls that number the bot's error by agreement. That is why a claim is quick to settle, and why a payment can be too large or too small for the job.

## Sources

The companion primer lists the sources for every figure here, says how much of each was read, and names the script behind each number. The winner's curse in oil lease auctions is from Capen, Clapp and Campbell, "Competitive Bidding in High-Risk Situations", Journal of Petroleum Technology, 1971, which was not read for the primer. The point about causes is from Richard Cook's short treatise "How Complex Systems Fail", listed in Appendix D.
