---
id: bp-margin-insurance-premium-arithmetic
title: "How the premium for margin insurance was worked out: the simulation and the arithmetic, step by step"
type: proposal
status: draft
summary: >
  The premium quoted for margin insurance, a proposal, is about $3,000 on an $8 million construction
  job, 0.037 percent of the contract, for an AI estimator with a typical miss of 4.5 percent. This page
  shows where that figure comes from in the project's insurance analysis of 28 November 2026: the risk
  being priced, the trigger, the three dials, the four moves of the simulation, the arithmetic from
  claims and capital to a price, and the four assumptions the price rests on. It is a simulation on
  stated assumptions and not a quote from any insurer.
updated: 2026-12-13
audience: [insurers, actuaries, reinsurers, bidders, AI vendors, researchers]
questions:
  - How was the premium for margin insurance on a construction bid calculated?
  - Where does each dollar of a margin insurance premium go?
  - How much capital would an insurer hold against an AI estimator's shared bad year?
  - What assumptions does the $3,000 premium on an $8 million job rest on?
  - What would a yearly margin insurance program cost a software vendor?
  - How does the margin insurance trigger separate the bot's error from price rises after the bid?
related:
  - {id: bp-margin-insurance-pricing, relation: part-of}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-crop-model, relation: see-also}
  - {id: bp-margin-insurance-worth, relation: next}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-insurance-crop-details, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 4, sections 'The risk' to 'The price'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "This project's insurance analysis of 28 November 2026, run again for the primer. A simulation under stated assumptions; its figures are not quotes from any insurer. The primer names the scripts behind the figures (insurer_years.py for the four moves and the insurer's 40,000 years, shared_error_sweep.py for the cost of the shared bad year); they are kept in the project's working files and are not published"}
  - {title: "National Association of Insurance Commissioners, 'U.S. Property & Casualty and Title Insurance Industries, 2025 Full Year Results', for the industry's premium dollar. The primer marks it read in full"}
  - {title: "USD.AI, 'USD.AI and Barkr Add Residual Value Protection to GPU Loans', 6 February 2026, for the statement that Barker's warranty on loans secured by GPU servers is suspended during a market-wide shock. The primer marks it read in part and notes that the warranty's own wording is not public"}
  - {title: "Financial Times, 22 December 2025, for the phrase 'excess errors'. The primer takes it from this project's note of 24 November 2026"}
  - {title: "Munich Re, published material on its aiSure policies, for the minimum deposit plus a rate that grows with use. The primer marks it read in part"}
book: [ai-insurance-primer.md, insuring-an-ai-estimator.md]
terms: [Margin insurance, Reference price, Trigger, Deductible, Share, Range, Premium, Capital, Reinsurer, Typical miss, Basis risk, Moral hazard]
---

# How the premium for margin insurance was worked out: the simulation and the arithmetic, step by step

> The project's own insurance analysis of 28 November 2026: a simulation on stated assumptions. The policy is not on sale anywhere, and no insurer has quoted a price or reviewed the design.

## In short

- **The figure:** about $3,000 on an $8 million job, 0.037 percent of the contract, for an estimator with a typical miss of 4.5 percent. The premium is charged on each job won, as a share of the contract price, the way a contractor's bond is priced.
- **Where each $100 of it goes:** $52 pays expected claims, $3 settles them, $12 covers selling and running the policy, and $33 pays the owners of the insurer's capital.
- **How it was reached:** the analysis plays out 60,000 tenders, works out what the policy would pay on every job the bot wins, plays out 40,000 years for an insurer with about 1,000 insured jobs a year, and reads the price off those years.
- **The capital:** the worst year in 200 brings $8.5 million of claims, about $6.7 million more than the claims money collected in such a year. That gap is what the insurer holds, about $6,555 for each job.
- **Four assumptions carry the price:** the vendor sells the policy, the insurer earns 15 percent a year after tax, the shared bad year comes one year in 15, and the insurer carries that year itself.

## The risk being priced

A contractor wins public work by bidding a fixed price. If the price turns out to be too low, the contractor still has to build the job and absorbs the difference. A bid that is 10 percent low on an $8 million job costs $800,000, which for a mid-sized firm is much of a year's profit.

Guarding against that mistake is expensive. The analysis assumes a careful estimate by hand costs about half a percent of the bid, $40,000 on an $8 million job. Its mid-sized contractor bids on 31 such jobs a year and wins about one in six, so it spends about $1.2 million a year on estimates, most of them for jobs it does not win. The analysis assumes an AI estimator halves that cost. The catch, in the primer's words, is trust: nobody should stake $8 million on a machine's number without knowing how often the machine is wrong and who pays when it is.

## From the cornfield to the bid

The design takes its logic from crop Margin Protection ([crop insurance as the model](bp-insurance-crop-model.md)): insure a margin, measure it with published numbers that neither side controls, and leave the first slice of any loss with the customer. The primer sets the crop plan, an AI product in general and the estimator side by side.

| | Crop Margin Protection | Any AI product | The estimator |
|---|---|---|---|
| What is protected | A farmer's margin per acre | The loss from acting on a wrong output | A contractor's margin on a job won at the bot's price |
| What sets off a payment | The county's margin falls below a trigger | An output lands outside the tolerance band | The bid is more than 5 percent below a reference price, and the job loses money |
| Who does the measuring | The government, from county yields and futures prices | A test or a reference agreed in advance | A published reference price, worked out from dated prices |
| What the customer keeps | The first 5 to 30 percent of expected revenue | The tolerance band, and often a share of the rest | The first 5 percent of the contract and 20 percent of the rest |
| What is left out | The farm's own yield and its own costs | Use outside the agreed task | Price rises after the bid, and bids far below the reference |
| The shared bad year | A drought, with the government as reinsurer | One model wrong for every customer | One version low on every bid, until the fault is caught |

## The trigger: how much of a loss is the bot's

The primer calls this the hardest question in the design. A job can overrun for many reasons: the bot priced it wrong, steel went up after the bid, the ground was worse than the drawings showed, or the crew was slow. An insurer will take only the first. The others are either the contractor's own business, which is moral hazard, or the whole market's business, which is the hurricane of the insurance textbooks.

The answer borrowed from crop insurance is a reference price ([how the policy would work](bp-margin-insurance.md)). The primer assumes such a reference exists as an open standard, which today it does not. The gap between the bid and the reference price on award day is the bot's error, and it is fixed on that day. Whatever happens to prices afterwards is the contractor's risk, as it is now.

The primer's made-up claim: the bid was $8.0 million, the reference price on award day was $8.8 million, and the job finally cost $9.3 million to build. The shortfall is $1.3 million, and the policy looks only at the $800,000 of it that the bot caused. The contractor keeps the first $400,000 of that. The policy pays 80 percent of the other $400,000, which is $320,000, and the contractor's 20 percent share is $80,000. The $500,000 of price rises stays with the contractor, as it would today.

Two rules keep the trigger honest: the policy never pays more than the job really lost, and neither side can move the number.

The primer says a trigger of this kind is not the project's invention. A mortgage-screening policy was described in the same terms, as paying for "excess errors" in the AI and not for what interest rates or the housing market did. Barker's warranty on loans secured by GPU servers is another case: its lending partner USD.AI says the warranty is suspended during a market-wide shock ([who insures AI today](bp-insurance-who-insures-ai.md)). What is new here is the benchmark. Those policies measure the AI against something that happened, such as a loan that defaulted. This one measures it against another estimate, so if the reference price is itself wrong, the claim is wrong by the same amount. That is basis risk, and the primer calls it the main open question in the design.

## The three dials

- **The contractor keeps the first 5 percent.** On an $8 million contract that is $400,000. A deductible of this size keeps small misses out of the policy. It is also set at about the reference price's own margin of error, so that a claim needs a gap bigger than the noise in the benchmark.
- **The policy pays 80 percent of the rest.** The contractor pays the other 20 percent, and so still has a reason to check the bot's work.
- **The policy has a range.** If the bot's price comes out more than 15 percent below the reference price, the software stops and a person re-prices the job by hand. That bid is not insured. The range ends at a gap of $1.41 million on an $8 million contract, where the payment reaches its maximum of about $810,000, which is 10 percent of the contract.

The range caps the insurer's worst case on any one contract and catches the bot's wildest misses before they become bids. With an estimator at the 4.5 percent target, the analysis sends about 2 bids in 100 back to a person.

## Where each $100 of the premium goes

| | Claims | Settling claims | Sales and running costs | Left over, or the owners' capital |
|---|---|---|---|---|
| United States property and casualty insurers, 2025 | $58 | $9 | $26 | $7 left over |
| The bid policy in the worked example | $52 | $3 | $12 | $33 for the owners' capital |

The primer's comparison: the bid policy spends less on selling and far more on capital, because its bad year is a shared one ([shared error, drift and capital](bp-insurance-shared-errors.md)).

## The four moves of the simulation

1. **It plays out 60,000 tenders.** In each one the bot and its rivals price the same job, each with its own costs and its own errors, and the lowest price wins. The bot wins about one tender in six.
2. **It works out what the policy would pay on every job the bot wins.** With the estimator running true, about 9 won jobs in 1,000 draw a payment, and the average payment is about $110,000.
3. **It plays out 40,000 years for an insurer with about 1,000 insured jobs a year.** In every year each version of the estimator leans a little high or low. One year in 15 is a bad one, in which every version runs 6 percent low, and the fault is caught after a quarter of the year's bids. Of the jobs won at those low prices, about 7 in 100 draw a payment, and the average payment is about $148,000.
4. **It reads the price off those years.** Claims average about $1,530 for each $8 million job. The worst year in 200 brings $8.5 million of claims, about $6.7 million more than the claims money collected in such a year. That gap is the capital the insurer has to hold.

The primer notes that the two average payments are averages over twelve runs, because one run holds only about 100 such payments.

Its chart of the 40,000 years shows what the capital is for. Most years fall between zero and $3 million of claims, with the peak near $1 million and the average at $1.6 million. The bad years form a long thin tail from about $3 million to past $9 million. They are one year in 15 and account for 24 percent of all the claims. A bracket on the chart marks the capital: from $1.8 million, the claims money collected in that year, to the $8.5 million of the worst year in 200. The insurer's premiums come to $3.0 million a year, and claims alone pass that figure about one year in 12.

## The arithmetic from claims to a price

The premium follows by arithmetic, and the primer gives every step for the run it uses.

| Step | Amount for each $8 million job |
|---|---|
| Expected claims | $1,534 |
| Claims plus 5 percent to settle them | $1,611 |
| Capital held | $6,555 |
| The owners' return the premium must supply: they want 15 percent a year after tax, which is 19 percent before tax; the capital earns about 4 percent a year by being invested safely; the premium supplies the other 15 percent | about $982 |
| Claims, settling and the owners' return together | $2,593 |
| The seller keeps 12.5 percent of the premium, so the price is $2,593 divided by 0.875 | $2,963, or 0.037 percent of the contract |

## The four assumptions that carry the price

- **The software vendor sells it.** The estimator's vendor sells the policy inside the software as a licensed insurance agent, the way a car maker or a payroll company can sell insurance inside its own product. The analysis allows 12.5 percent of the premium for selling and running costs on that route. Through an ordinary commercial channel the allowance is 35 percent, and the same policy costs about $4,000 on an $8 million job, 0.050 percent. The primer adds that no insurer has published an arrangement in which a software vendor acts as its agent for a policy like this one. In the published arrangements the vendor gives its customers a guarantee and the insurer stands behind the vendor.
- **The insurer earns 15 percent a year after tax on its capital.** The primer treats that as a floor. At 22 percent, which is what Lloyd's earned in 2025, the premium rises to about $3,600 on an $8 million job, 0.045 percent.
- **The bad year comes one year in 15.** In that year every version of the estimator on the market runs 6 percent low. Nothing stands behind this assumption yet, because no estimator has a track record.
- **The insurer carries the bad year itself.** It holds its own capital against the worst year in 200 and buys no reinsurance. Two other ways of carrying that year are on the page about [whether the policy is worth buying](bp-margin-insurance-worth.md).

## How much rides on the bad year

Because nothing stands behind the third assumption, the primer ran the analysis again with one part of the bad year changed at a time. Each figure is the premium on an $8 million job at the 4.5 percent target.

| What changes | Premium | Share of the contract |
|---|---|---|
| The bad year comes one year in 30 | about $2,700 | 0.033 percent |
| One year in 15, the case priced above | about $3,000 | 0.037 percent |
| One year in 8 | about $3,300 | 0.042 percent |
| Every version runs 3 percent low in the bad year | about $2,100 | 0.026 percent |
| Every version runs 9 percent low | about $4,800 | 0.060 percent |
| The fault is caught after half of the year's bidding | about $4,200 | 0.052 percent |
| The fault runs all year | about $6,500 | 0.081 percent |
| No shared bad year at all | about $1,900 | 0.024 percent |

How often the bad year comes moves the price least. How deep it runs and how long it lasts move the price far more, because they set the size of the worst year, and the worst year sets the capital. If the fault ran all year the premium would be more than twice the price of the case above, and the primer calls that difference what monitoring is worth. About a third of the price is there because one model serves every customer.

## A yearly program, not a policy for each job

The primer says a premium of $3,000 is too small to sell one job at a time. Munich Re's published approach is a minimum deposit plus a rate that grows with use. So the natural shape is a yearly program that the vendor buys for all of its customers, with the rate per job used to share out the cost. For 30 contractors who each win five $8 million jobs a year, such a program would cost about $444,000 a year at the 4.5 percent target.
