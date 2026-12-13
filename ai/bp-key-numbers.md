---
id: bp-key-numbers
title: "The key numbers in Bot Procurement: what each one measures, against what, and how far to trust it"
type: reference
status: draft
summary: >
  The book's figures for how far a pricing bot misses and what insuring it might cost, each with what it
  measures, what it is measured against, and whether it is a measured result, a target, an assumption of the
  insurance analysis or one of its outputs. The numbers that look alike and are not: the prototype's miss of about 18 percent is against
  winning bids, the target of 4.5 percent is against a bidder's own cost, and the premium of 0.037 percent of
  the contract is an output of the analysis for a bot that has reached the target. Every figure from the project's own
  estimator, Model and insurance analysis is the project's own, not checked by anyone outside.
updated: 2026-12-13
audience: [researchers, insurers, AI vendors, buyers, journalists, everyone]
questions:
  - How accurate is the project's estimator?
  - What is the 4.5 percent target, and what is it measured against?
  - Why is the prototype's 18 percent miss not comparable with the 4.5 percent target?
  - What is the typical miss, and how does it differ from the median miss?
  - What does margin insurance for an AI estimator cost, in one table?
  - Which of the book's numbers are measured and which are assumptions?
related:
  - {id: bp-estimator, relation: supports}
  - {id: bp-estimate-accuracy, relation: supports}
  - {id: bp-margin-insurance-pricing, relation: supports}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-measuring-error, relation: see-also}
  - {id: bp-model, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-margin-insurance-worth, relation: see-also}
sources:
  - {title: "This project's insurance analysis of 28 November 2026. A simulation under stated assumptions; its figures are not quotes from any insurer"}
  - {title: "This project's own test of its prototype estimator on 224 Texas highway contracts, a development self-test and not an independent audit"}
book: [insuring-the-bidders-margin.md, the-estimator-and-the-evaluator.md, insuring-an-ai-estimator.md, ai-insurance-primer.md]
terms: [Typical miss, Lean, Spread, Gross miss, Deductible, Range, Reference price, Bid spread, Engineer's estimate]
---

# The key numbers in Bot Procurement: what each one measures, against what, and how far to trust it

> Every figure from the project's estimator, Model and insurance analysis is the project's own, and nobody outside has rerun it. The status column says whether a number is measured, a target, an assumption or an output of the analysis.

## In short

- **18 percent is a measured miss; 4.5 percent is a target.** The rebuilt estimator's typical miss is about 18 percent against winning bids. The target of 4.5 percent is against a bidder's own cost, which no record of winning bids can show. They are not the same measure and cannot be set side by side.
- **0.037 percent of the contract** (about $3,000 on an $8 million job) is the analysis's premium for a bot that has reached the 4.5 percent target and is sold by the software vendor. At the prototype's measured miss the same analysis gives about 2.3 percent, about $188,000.
- **Four design values** set the policy: the bidder keeps the first 5 percent, the policy pays 80 percent of the gap beyond that, a bid more than 15 percent below the reference price is outside the range, and the most it pays is about 10 percent of the contract.
- **The typical miss** is the book's one number for scatter: about two prices in three land within it. The median miss is a different measure: half the misses are smaller than it.

## How far the project's tools miss

| Number | What it measures | Measured against | Status |
|---|---|---|---|
| About 18 percent | The rebuilt estimator's typical miss on 224 Texas highway contracts of $5 million or more, let March 2025 to April 2026; two contracts in three land within it | Winning bids | Measured, by the people who built it, walking forward through time; not independently rerun |
| About 17 percent | The same typical miss once the winning bid's own scatter is taken out by a three-way split of the record | The estimator's own scatter | The project's arithmetic on that record; rough, and more likely low than high |
| About 8 percent high | The rebuilt estimator's lean: its median estimate against the winning bid on contracts of $5 million or more (about 10 percent on smaller ones) | Winning bids | Measured, same record |
| About 15 percent high | The state engineers' estimate's median lean on the same contracts | Winning bids | Measured, same record |
| 34 in 100 and 33 in 100 | Contracts within 10 percent of the winning bid: the estimator and the engineers | Winning bids | Measured, same record |
| 20 in 100 and 5 in 100 | Contracts more than 10 percent below the winning bid, the costly side for a bidder: the estimator and the engineers | Winning bids | Measured, same record |
| 14 of 224 | Contracts where the estimator was more than 50 percent away from the winning bid, its gross misses | Winning bids | Measured, same record |
| 21 percent and 29 percent | The October 2026 version's median line-by-line miss, and the engineer's estimate's | The average of the three lowest bids | Measured on contracts let from May 2026; scored differently from the 18 percent, so the two are not comparable |
| 50 percent | The median disagreement between the three lowest bidders, line by line | The same lines | Measured |
| About 1 contract in 8 | The share of large Texas contracts the Model can price in full today | The contracts it was tried on | Measured; the Model is in development |
| About 1 bid in 10, and about 1 in 4 | The share of bids a check would send back to be priced by hand, with the tools as they stand and if the Model could price every contract | The reference price: a bid more than 15 percent below it goes back | Output of the analysis |

## Targets, and the assumptions of the insurance analysis

| Number | What it is | Status |
|---|---|---|
| 4.5 percent | The realistic typical miss for a bot, against the bidder's own cost: about two of its prices in three land within 4.5 percent of that cost | Target, not a measured result |
| 2.5 percent | The best accuracy the project hopes for, against the bidder's own cost | Target |
| 5 percent | The typical miss the analysis gives a careful estimate by hand, against the bidder's own cost | Assumption of the analysis |
| About 12 percent | The spread of rival bids on one job: the median coefficient of variation in Texas and California highway lettings | Measured from public bid tabulations; South African building tenders show about 5.65 percent |
| About 11 percent | The part of that spread the analysis takes to be real differences in firms' costs | Assumption of the analysis |
| 1 bid in 100 | The rate of gross misses the analysis gives the estimator at the target | Assumption of the analysis |
| 0.5 percent of the bid | The cost of a careful estimate by hand, $40,000 on an $8 million job; the analysis assumes a bot halves it | Assumption of the analysis |
| 31 bids a year, one won in six | The medium Texas highway bidder the analysis uses, on jobs of about $8 million | Assumption of the analysis |
| One year in 15, 6 percent low | A bad year in which every version of the estimator on the market runs low together, caught after a quarter of the year's bids | Assumption of the analysis; no estimator has a track record |
| 15 percent a year after tax | The least an insurer would accept on its capital, treated as a floor; Lloyd's of London reported 22.0 percent for 2025 | Assumption of the analysis, with the Lloyd's figure from outside |

## The design values of margin insurance

| Number | What it is on an $8 million job |
|---|---|
| 5 percent | The bidder keeps the first 5 percent of the contract price: $400,000 (the deductible, which is also where the trigger starts) |
| 80 percent | The policy pays 80 percent of the gap beyond that |
| 15 percent | A bid more than 15 percent below the reference price is outside the range and goes back to a person; it is not covered |
| About 10 percent | The most the policy pays on one contract: about $810,000 |

These are starting values from the project's insurance analysis, not terms any insurer has offered ([margin insurance](bp-margin-insurance.md)).

## What the analysis says it would cost

| Case | Premium on an $8 million job | Share of the contract |
|---|---|---|
| Typical miss 2.5 percent, sold by the vendor | About $750 | 0.009 percent |
| Typical miss 4.5 percent, sold by the vendor, insurer on its own capital | About $3,000 | 0.037 percent |
| Typical miss 4.5 percent, sold by the vendor with a yearly cap | About $2,000 | 0.025 percent |
| Typical miss 4.5 percent, through a broker | About $4,000 | 0.050 percent |
| Typical miss about 18 percent, the prototype as measured | About $188,000 | 2.3 percent |
| If the Model could price every contract | About $26,000 | 0.32 percent |

All are outputs of the analysis, not quotes. At the 4.5 percent target about a third of the premium is there because one bot serves every customer, and the policy is worth about what it costs to the medium bidder when the insurer carries the shared bad year on its own capital. The policy earns its place in a band: below a typical miss of 4.0 to 4.5 percent it costs more than it is worth on the insurer's own capital, and above about 8 percent the bot no longer beats estimating by hand. Most of the contractor's gain in the analysis is cheaper estimating, about 1.6 percent of the work won ([what it might cost and who would buy it](bp-margin-insurance-pricing.md)).

## How much record a test needs

| Number | What it is |
|---|---|
| About 540 | Past bids with known outcomes that would pin the typical miss to within 0.3 of a percentage point |
| About 4,300 | Past bids that would pin down how often the estimator makes a very large miss |
| About 3,000 | Clean cases in a row needed to show a failure rate below 1 in 1,000 (the rule of three) |
| 224 and 372 | The project's own record: contracts of $5 million or more, and of $1 million to $5 million |

## Human benchmarks

The figures for people come from public records and surveys, and the module on human estimates sets them out with their sources ([how accurate are construction estimates](bp-estimate-accuracy.md)). In short: highway engineers' estimates put the low bid within 10 percent on about a third to a half of jobs; on Texas highway contracts from 2017 to 2024 the winning bid came in more than 10 percent under the state engineers' estimate on about a third and more than 20 percent under on one in eight; and the second-lowest bid was more than 10 percent above the winner's on about a third.

## Numbers that look alike

- **18 percent and 4.5 percent.** One is measured against winning bids, the other against a bidder's own cost. If the analysis's division of the 12 percent spread is right, a tool that knew the going price exactly would still miss one firm's cost by about 11 percent, and the prototype by about 20 percent.
- **18 percent and 21 percent.** The 21 percent is the October version's line-by-line miss against the average of the three lowest bids. The 18 percent is the rebuilt version's miss on whole contracts against the winning bid.
- **Typical miss and median miss.** The typical miss counts from the middle of a bot's prices and describes scatter; the median miss is the middle of the absolute misses.
- **Spread, bid spread and the spread of rival bids.** The spread of a bot's prices is its scatter. The bid spread is the gap between the lowest bid and the next. The spread of rival bids on one job is the scatter of everyone's prices.
- **Model and analysis.** The Model, with a capital M, is the project's four prices for a job, its first attempt at a reference price. The insurance simulation is a separate thing, and these pages call it the insurance analysis.
