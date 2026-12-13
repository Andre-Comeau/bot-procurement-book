---
id: bp-glossary-insurance
title: "Glossary of insurance and risk terms used with AI construction pricing (Bot Procurement), one meaning each"
type: reference
status: draft
summary: >
  The insurance and risk terms used across the Bot Procurement modules on margin insurance and on insuring
  AI products, each with one meaning: the premium and its parts, the dials that split a loss, shared risk and
  capital, and the measures of an AI's error. Margin insurance is a proposal; no insurer offers it.
updated: 2026-12-13
audience: [insurers, AI vendors, actuaries, researchers, everyone]
questions:
  - What do deductible, basis risk and aggregate limit mean for AI insurance?
  - What is the difference between expected loss, premium and loading?
  - What is a loss ratio, and what is a combined ratio?
  - What are moral hazard and adverse selection?
  - What is a tolerance band, and what is a failure rate?
  - What is accumulation in AI insurance?
  - What is pooling, and which AI risks do not pool?
related:
  - {id: bp-glossary, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-insurance-crop-model, relation: see-also}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-measuring-error, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-glossary-construction, relation: see-also}
  - {id: bp-insurance-crop-details, relation: see-also}
  - {id: bp-insurance-how-much-record, relation: see-also}
sources:
  - {title: "Bot Procurement, companion 'AI insurance: a primer', glossary", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
book: [glossary.md, ai-insurance-primer.md]
---

# Glossary of insurance and risk terms used with AI construction pricing (Bot Procurement), one meaning each

> Every Bot Procurement module that uses these terms means what is written below. Margin insurance is a proposal, and no insurer offers it.

Each heading carries an anchor, so a term can be cited as `bp-glossary-insurance.md#<anchor>`. The terms for tenders, bids and the project's tools are in the [main glossary](bp-glossary.md).

### Buyer as its own insurer {#buyer-as-insurer}
The book's base case for who carries the risk of relying on a bot's price: the buyer has the standard bot read its tender and the Model price it, publishes that number as the reference price and stands behind it, with third-party insurance for the smaller buyers and bidders it would not cover. The rule that would govern the promise is not written yet. A proposal.

### Margin insurance {#margin-insurance}
A proposed insurance product for bidders who rely on an estimating bot. In the book's main design, on the day of award the bid is compared with a published reference price for the same job; the bidder keeps the first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond that, never more than the job really lost. A bid more than 15 percent below the reference price is not covered. The book keeps two other designs: an average across a bidder's completed contracts, which was the project's first design, and a guarantee across all of a vendor's clients. In full, margin insurance for construction bids. No insurer offers it.

### Reference price {#reference-price}
A published price for a job, worked out by a published method from dated public prices, that a claim is settled against. The Model is the project's first attempt at one.

### Range {#range}
The published band around the standard's answer inside which another answer counts as reasonable. A tool whose answers land inside it on the test set can be deemed reasonable, and a policy covers only a price inside it. In the book's insurance design the range ends at a bid 15 percent below the reference price.

### Trigger {#trigger}
What sets off a payment under a policy. In the book's design it is a bid more than 5 percent of the contract price below the reference price on the day of award, on a job that goes on to lose money.

### Estimate file {#estimate-file}
The record of an estimate and what went into it, with the costs the bidder declared, fixed and time-stamped before the tender closes. It stays the bidder's own.

### Pure economic loss {#pure-economic-loss}
A loss of money with no injury to anyone and no damage to property, which is what a low price causes. Products liability does not cover it and negligence rarely reaches it, which is why the book carries it with margin insurance instead.

### Insurance business analysis {#insurance-business-analysis}
The project's working-out of what margin insurance would cost and when it is worth buying, done by simulation on stated assumptions. These modules also call it the insurance analysis, or the analysis. It is not the [Model](bp-model.md), the project's four prices for a job.

### Expected loss {#expected-loss}
The average loss over a very long run: the size of the loss multiplied by its chance. A house worth $200,000 with a one-in-200 chance of burning each year has an expected loss of $1,000 a year.

### Premium {#premium}
The price of a policy. In the book's design for margin insurance it is paid on each job won, as a share of the contract, the way a bond premium is, and it covers the expected payments, the cost of running the policy and a return on the insurer's capital.

### Loading {#loading}
The part of a premium above the expected loss. It pays the insurer's costs and its return, including the return on the capital it holds.

### Loss ratio {#loss-ratio}
Claims, with the cost of settling them, as a share of premium.

### Combined ratio {#combined-ratio}
Claims plus all running costs as a share of premium. Below 100% the insurer made money on its policies; above 100% it did not.

### Deductible {#deductible}
The first part of a loss, which the customer pays. In the book's design, the first 5% of the contract price.

### Share {#share}
How a loss above the deductible is split between the insurer and the customer. Insurers call it coinsurance. In the book's design the policy pays 80% of the gap beyond the deductible.

### Limit {#limit}
The most a policy will pay, on one claim or in total.

### Aggregate limit {#aggregate-limit}
The most an insurer will pay in a year across every customer of one bot, which the book calls a yearly cap. With it, a shared bad year cuts every claim in proportion.

### Moral hazard {#moral-hazard}
Being insured can make a customer less careful. A deductible, and a share of the rest kept by the customer, are the usual repair.

### Adverse selection {#adverse-selection}
The firms keenest to buy a policy tend to be the ones most likely to claim. Insurance sold with the bot, for every bid it prices, leaves none to pick.

### Risk aversion {#risk-aversion}
Preferring a small certain cost to a small chance of a ruinous one. It is why people buy insurance at a price above the expected loss.

### Risk tolerance {#risk-tolerance}
How large a swing in profit a firm can carry without real harm. The less it can carry, the more a policy is worth to it.

### Underwriter {#underwriter}
The person at an insurer who decides which risks to take and at what price.

### Pooling {#pooling}
Many customers each paying a small premium into one fund that pays the few who have a loss. It works because their losses do not all come at once; one bot wrong for every customer in the same year is the risk that does not pool.

### Correlated risk {#correlated-risk}
Losses that tend to arrive together, such as houses on one coast in a hurricane, or customers of one AI model on the day the model is wrong. The pool then stops averaging out.

### Accumulation {#accumulation}
Many policies that can all claim at once because they share one cause, such as one AI model serving every customer.

### Capital {#capital}
The owners' money that an insurer holds so that it can still pay claims in a very bad year. Its owners expect a return for leaving it at risk, and that return is paid out of the premium.

### Reinsurer {#reinsurer}
An insurer's insurer, which takes on the worst years in return for part of the premium.

### Liability {#liability}
Responsibility in law for harm done to someone else. Liability insurance pays the claim and the cost of defending it.

### Own loss {#own-loss}
Money that the insured business itself loses, with no outsider involved, such as a bid priced too low by the business's own tool.

### Performance guarantee {#performance-guarantee}
A promise by a vendor that its AI will reach a stated level, such as an agreed error rate, with an insurer standing behind the promise. The policy pays when the AI does worse than the promised level, and no lawsuit is needed.

### Index {#index}
A published number that decides whether a policy pays, and that no customer can move, such as a county's crop yield or a published reference price.

### Futures price {#futures-price}
A price agreed on an exchange today for goods to be delivered later. Crop policies use futures prices because no farmer can move them.

### Margin {#margin}
Revenue minus costs. For a contractor, the contract price minus the cost of doing the work.

### Independent {#independent}
Two losses are independent when one happening says nothing about whether the other will. Pooling relies on it.

### Law of large numbers {#law-of-large-numbers}
The more separate risks in a pool, the closer the pool's average loss comes to the expected loss.

### Basis risk {#basis-risk}
The gap between what a policy that pays on published numbers pays and what the customer actually lost.

### Margin Protection {#margin-protection}
A US crop insurance plan that pays a farmer when the expected margin per acre in the county, worked out from published yields and futures prices, falls below a trigger. The farm's own results do not set the payment. Margin insurance for construction bids borrows its shape ([the crop model](bp-insurance-crop-model.md)).

### Title insurance {#title-insurance}
Insurance that pays a buyer of land if the title turns out to be defective. Carol Rose's essay on crystals and mud credits it with making land purchases crisp again after courts had muddied the land records; the book reads margin insurance as the same move for a bot's bid ([crystals and mud](bp-crystals-and-mud.md)).

### Tolerance band {#tolerance-band}
The margin of error the customer agrees to live with. A miss inside the band does not count as a failure.

### Failure rate {#failure-rate}
The share of an AI's answers that fall outside the tolerance band. It is the AI's version of fires per thousand homes.

### Lean {#lean}
Whether the middle of a bot's prices sits above or below the price it is checked against, and by how much. Statisticians call it bias. The estimator rebuilt in November 2026 leans about 8% high against winning bids; the version checked in October leaned low.

### Spread {#spread}
How widely a bot's prices scatter around their own middle. The typical miss is the book's number for it. The bid spread, the gap between the two lowest bids, is a different thing.

### Typical miss {#typical-miss}
The book's one number for how widely a bot's prices scatter, which statisticians call the standard deviation: about two prices in three land within it, counted from the middle of the bot's prices. The realistic target is 4.5%, against the bidder's own cost.

The median miss that the estimator's line-by-line results report is a different measure: half the misses are smaller than it.

### Gross miss {#gross-miss}
A rare answer that is wildly wrong, as opposed to everyday scatter: for a pricing bot, a price that is wrong because the bot misread the task or skipped a page, not because the work is hard to price. A test has to count gross misses separately from the typical miss, because a few of them can cost more than all the rest together.

### Calibrated {#calibrated}
An AI is calibrated when its stated confidence matches how often it is right: of the answers it gives with 90% confidence, about 90 in 100 turn out right.

### Credibility {#credibility}
The weight an insurer gives to a risk's own record when it sets a price. A short record gets less weight, and the rest comes from similar risks.

### Conformal prediction {#conformal-prediction}
A way to turn a test record into a range around each answer, with a stated chance that the truth lies inside it. The range comes from the AI's actual misses, not from its own opinion of itself.

### Drift {#drift}
A change in how an AI performs after it was checked, because the model or the world around it has changed.
