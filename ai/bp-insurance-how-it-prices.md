---
id: bp-insurance-how-it-prices
title: "How an insurer prices an AI product's errors: the premium, the dials and the test record"
type: reference
status: draft
summary: >
  An insurer's premium for an AI product has three parts: the claims it expects, the cost of selling and
  settling the policy, and a return on the capital it holds against a bad year. For an AI product the
  expected claims come from a test record, so the record sets most of the price. In the project's insurance
  analysis of 28 November 2026, the same policy on the same $8 million bid costs about $750, about $3,000 or
  about $188,000, depending on whether the estimator's typical miss is 2.5 percent, 4.5 percent or about
  18 percent. Those are the analysis's figures, not quotes from any insurer.
updated: 2026-12-13
audience: [insurers, AI vendors, actuaries, researchers, buyers of AI tools]
questions:
  - How does an insurer price the errors of an AI product?
  - What are expected loss, loading, loss ratio and combined ratio?
  - Why does an insurer ask for a test record before it quotes a price for an AI product?
  - What makes a risk insurable, and which of the tests does an AI product fail?
  - What do a deductible, a share and a limit do in an insurance policy?
  - How much could insurance for an AI estimator cost?
related:
  - {id: bp-insurance-measuring-error, relation: next}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-insurance-crop-model, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: supports}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-insurance-any-ai-product, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
  - {id: bp-insurance-crop-details, relation: see-also}
  - {id: bp-insurance-how-much-record, relation: see-also}
sources:
  - {title: "National Association of Insurance Commissioners, 'U.S. Property & Casualty and Title Insurance Industries, 2025 Full Year Results'. The primer marks it read in full; the premium dollar, the ten-year record and the return on the owners' money come from it"}
  - {title: "Lloyd's of London, press release on its full year results for 2025, 19 March 2026. The primer marks it read in part; it gives a return on capital of 22.0 percent"}
  - {title: "Kenneth J. Arrow, 'Uncertainty and the Welfare Economics of Medical Care', American Economic Review 53, no. 5 (1963): 941-973. Not read for the primer, which gives the result as textbooks state it"}
  - {title: "Jan Mossin, 'Aspects of Rational Insurance Purchasing', Journal of Political Economy 76, no. 4 (1968): 553-568. Not read for the primer, which gives the result as textbooks state it"}
  - {title: "Munich Re, published material on its aiSure policies. The primer marks it read in part, from this project's earlier notes"}
  - {title: "This project's insurance analysis of 28 November 2026. A simulation under stated assumptions; its figures are not quotes from any insurer"}
  - {title: "Verisk and the American Property Casualty Insurance Association, news release of 25 March 2026 on the 2025 results. The primer marks it read in part"}
book: [ai-insurance-primer.md, insuring-an-ai-estimator.md]
terms: [Expected loss, Premium, Loading, Loss ratio, Combined ratio, Deductible, Share, Limit, Moral hazard, Adverse selection, Risk aversion, Underwriter, Capital, Typical miss, Failure rate]
---

# How an insurer prices an AI product's errors: the premium, the dials and the test record

> This module explains how insurance is priced, using the book's insurance primer. The prices for the AI estimator are the project's own analysis, not quotes from any insurer.

## In short

- **A policy is a swap.** The customer pays a small certain amount, the premium, to be rid of a large uncertain loss. The insurer's starting point is the expected loss: the size of the loss times its chance.
- **A premium has three jobs.** It pays the claims, it pays the cost of selling and settling the policy, and it leaves a return for the owners whose capital stands behind the policy. The part above the expected loss is the loading.
- **Three dials split a loss:** the deductible the customer pays first, the share of the rest that the insurer pays, and the limit on the most it will pay.
- **Six tests make a risk insurable.** An AI product strains three of them: its errors are hard to define and measure, one model serves every customer so the errors can arrive together, and there is a test record where a fire insurer has a claims history.
- **The test record sets the price.** Expected claims come from the failure rate and the size of the misses. The same policy on the same $8 million bid costs about $750 at a typical miss of 2.5 percent, about $3,000 at 4.5 percent and about $188,000 at about 18 percent, a factor of about 250.

## The swap: expected loss and premium

The primer starts from a house that would cost $200,000 to rebuild, where one house in 200 like it burns down each year. Averaged over a long time, fire costs the owner $1,000 a year, which is $200,000 divided by 200. That average is the **expected loss**. Nobody lives the average: in most years nothing happens, and in one year in 200 the owner loses the house.

An insurer offers about $1,500 a year, the **premium**, and pays for the house if it burns. The owner has agreed to pay $500 a year more than fire costs on average. People do this because losing the house hurts far more than 200 times as much as losing $1,000. Economists call the preference for a small certain cost over a small chance of a ruinous one **risk aversion**.

The insurer can offer the swap because it holds many houses. With a million houses and a one-in-200 chance each, it expects about 5,000 fires a year. Some years there are 4,900 and some 5,100, and there are essentially never 4,000 or 6,000. This is the law of large numbers: the bigger the pool, the closer each year's cost per house comes to the average. It works only if the losses are independent, meaning one house burning says nothing about the next. A million houses on one hillside in wildfire country do not pass that test ([why an AI's errors travel together](bp-insurance-shared-errors.md)).

## Where a premium goes

A premium pays the claims, the cost of running the insurer (the people who sell and settle policies, and their office), and a return to the owners who put up the company's money. The National Association of Insurance Commissioners publishes the accounts of United States property and casualty insurers, and the primer reads its 2025 report. In 2025, a good year, every $100 of premium went like this: $58 paid claims, $9 paid the cost of settling them, $26 paid for sales and running the company, and $7 was left over. In 2017, a year of three large hurricanes, claims and costs came to $104 for every $100 of premium.

Two ratios sum up an insurer's year. The **loss ratio** is claims, including the cost of settling them, as a share of premium: 67 percent in 2025. The **combined ratio** adds the running costs: 93 percent in 2025 and 104 percent in 2017. Under 100 percent the insurer made money on insurance itself; over 100 percent it did not. Over the ten years to 2025 the industry kept between minus $4 and plus $7 of every $100 of premium after claims and costs, and in four of the ten years it paid out more than it took in. The primer's chart of those years, from the National Association of Insurance Commissioners' report, shows the worst as minus $3.90 in 2017, the year of Hurricanes Harvey, Irma and Maria. Most other years are between plus $0.40 and plus $1.30, and the last two are the best: plus $3.10 in 2024 and plus $7.10 in 2025. Insurers stay in business because of timing: an insurer collects premiums first and pays claims later, sometimes years later, and invests the money in between. In 2025 the industry earned about $89 billion from its investments, more than the $69 billion it made from insurance itself.

The gap between the premium and the expected claims is the **loading**. In the house example it is $500 on top of $1,000 of expected claims. It pays the insurer's costs and its return, and a policy with no loading could not exist.

The return matters because new lines of business must promise more than established ones. Across the American industry the owners earned about 8 percent a year on their money over the ten years to 2025, in a range from 4 percent to 15 percent. A new line of business with no record has to promise more than the established ones, the primer says, or nobody would bother opening it. The primer uses 15 percent a year after tax as the least an insurer would accept for a new line, and treats it as a floor. Lloyd's of London, a market that specializes in unusual risks, reported a return on capital of 22.0 percent for 2025, up from 21.0 percent for 2024.

## The three dials

No insurer wants to pay for everything, and a customer would not want a policy that did. Three dials split a loss between them.

- The **deductible** is the first part of any loss, and the customer pays it.
- The **share**, which insurers call coinsurance, splits what is left. If the policy pays 80 percent, the customer pays the other 20 percent of everything above the deductible.
- The **limit** is the most the policy will pay.

On the primer's example policy, with a $5,000 deductible, an 80 percent share and a $32,000 limit, a $25,000 loss is split this way: the customer pays the first $5,000, the insurer pays 80 percent of the remaining $20,000, which is $16,000, and the customer pays the other $4,000. The customer carries $9,000 in all. The primer's chart follows the same policy as a loss grows from zero to $60,000. Below the $5,000 deductible the customer pays everything, and a $3,000 loss is the customer's alone. Above it the insurer pays 80 percent of each further dollar. At a loss of $45,000 the insurer's payment reaches its $32,000 limit and stays flat, and the customer pays the rest.

The dials do two jobs. They cut cost: small losses are frequent and expensive to process, so a deductible takes them off the insurer's desk and the premium falls. And they keep the customer careful. A person who is fully insured has less reason to take care, a problem called **moral hazard**. Kenneth Arrow showed in 1963 that when a premium carries a loading, the best policy for the customer is full coverage above a deductible, and Jan Mossin showed in 1968 that with a loading it is never rational to insure everything. Keeping some of the risk is the efficient design.

**Adverse selection** is a separate problem: the customers keenest to buy a policy are the ones most likely to claim, so an insurer that charges everyone the same price ends up with the worst risks. Its defence is to ask questions before it sells and to price each customer on the answers. For an AI product the questions are a test of the AI itself.

## What makes a risk insurable

An **underwriter** is the person at an insurer who decides which risks to take and at what price. The textbook checklist has six tests.

| The test | What it asks | A house fire |
|---|---|---|
| Many similar risks | Is there a pool for the law of large numbers to work on? | Yes, millions of houses |
| Accidental | Is the loss outside the customer's control? | Mostly; arson by the owner is not paid |
| Measurable | Can everyone agree that a loss happened, and how big it was? | Yes; a burned house is hard to argue with |
| Not all at once | Do the losses arrive separately? | Usually; wildfire is the exception |
| Calculable | Is there a record long enough to work out the odds? | Yes, centuries of fires |
| Affordable | Is the premium small next to the loss it protects against? | Yes, $1,500 a year against $200,000 |

Run down the list for an AI product and the hard rows show themselves. Measurable: what counts as an error, and who says so? Not all at once: one model serves every customer. Calculable: there is a test record where a fire insurer has a claims history.

No real risk passes every test cleanly, and insurance is mostly the craft of repairing the failures. A deductible repairs moral hazard. Questions before the sale repair adverse selection. Capital and reinsurance repair the bad year. An exclusion removes what would hit everyone at once. The rows where an AI product is weakest are measuring the error ([how an AI's error is measured for insurance](bp-insurance-measuring-error.md)) and the shared bad year ([why an AI's errors travel together](bp-insurance-shared-errors.md)).

## From a test record to a price

For an AI product each part of the premium comes from something measured.

- **Expected claims come from the test record.** A fire insurer has centuries of fires to count. An insurer of an AI product may have a few thousand test results and no claims history at all, which in the primer's words makes the test record the most valuable document in the room. The failure rate says how often an output lands outside the tolerance band. The size of the misses says what each failure costs. With the policy's dials, they give the average claim per output.
- **Costs come from how the policy is sold and settled.** A policy sold inside the product, with claims settled by running the software again, costs far less to operate than one sold by a broker and settled by lawyers.
- **The capital charge comes from the shared error.** The more the outputs can fail together, the worse the one-in-200 year, and the more capital the insurer must hold and be paid for.

The primer names six things to measure about an AI product, and each feeds a different part of the price.

| What is measured | The question it answers | Where it shows up |
|---|---|---|
| Lean | Does the AI miss to one side on average? | Corrected before pricing; what is left adds to expected claims |
| Typical miss | How far off is an everyday answer? | Expected claims |
| Rate of gross misses | How often is an answer wildly wrong? | Expected claims, and the limit of the policy |
| Repeatability | Does the same input give the same answer? | Whether the product can be insured at all |
| Shared error | Do the misses arrive together? | Capital |
| Drift | Does the error change after the check? | Monitoring, and how long a price can stand |

The head of Munich Re's AI insurance team has named three things that move its premiums: the width of the tolerance band, because a wider band is breached less often; how stable the model is; and how much is lost when an output does fall outside the band. Munich Re has also described how it charges: a minimum deposit, plus a variable rate that grows with use, for example a rate per output.

The project's worked example shows how much rides on the record. The same policy on the same $8 million job, for a mid-sized contractor, sold through the software vendor, from an insurer that wants 15 percent a year after tax on its capital, prices as follows in the project's insurance analysis of 28 November 2026.

| The estimator's typical miss | Premium on an $8 million job | Share of the contract |
|---|---|---|
| 2.5 percent, the best the project hopes for | about $750 | 0.009 percent |
| 4.5 percent, a realistic target | about $3,000 | 0.037 percent |
| About 18 percent, the project's prototype as measured | about $188,000 | 2.3 percent |

Between the first row and the last, the policy, the contractor and the insurer's required return are the same. Only the test record differs, and the premium moves by a factor of about 250. The last row needs one caution. The prototype was measured against winning bids, and the analysis reads each of those misses as a miss against the contractor's own cost, which is not the same thing ([key numbers](bp-key-numbers.md)). Measured the same way, a contractor who simply bid the owner's own engineering estimate would be quoted about $139,000 on an $8 million job, 1.7 percent. So the last row shows the order of size and is not a quote.

The practical lesson in the primer is that a vendor who wants its product insured should build the test record first, because every later number depends on it, and that a buyer choosing between two AI products could ask what each would cost to insure. It sums the section up in three questions that set the price: how often does the product miss by more than its users can absorb, how much does each such miss cost, and how many users miss together?
