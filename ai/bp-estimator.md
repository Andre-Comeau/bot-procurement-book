---
id: bp-estimator
title: "The estimator: a pricing bot in development, and its early numbers"
type: tool
status: draft
summary: >
  The project is building an estimator that will price each line of a tender from past public bids. On
  the project's own checks in October 2026, an early version missed the average of the three lowest bids
  by a median of 21 percent line by line (the state's engineer's estimate: 29 percent) and came within
  about 10 percent on whole contracts. The version rebuilt in November, scored against winning bids,
  typically misses by about 18 percent and leans about 8 percent high; the two were scored in different
  ways and cannot be set side by side. Nobody outside the project has rerun these figures, the check on
  newer contracts has not been run, and the estimator should not be bid from yet. It is not public
  yet, and a public version is expected in spring 2027.
updated: 2026-12-13
audience: [researchers, estimators, buyers, AI vendors, insurers]
questions:
  - How accurate is an AI estimator on highway bids?
  - What data was the project's estimator built on?
  - Why did the project build an estimator before an evaluator?
  - Why use an offline open-weight model?
  - Can a bidder bid from the project's estimator today?
  - What steps lie between today's estimator and the 4.5 percent target?
related:
  - {id: bp-evaluator, relation: supports}
  - {id: bp-model, relation: depends-on}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-ai-strengths, relation: see-also}
  - {id: bp-cases, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-insurance-measuring-error, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-one-bid-walkthrough, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price'", url: "https://books.andrecomeau.xyz/bot-procurement/the-estimator-and-the-evaluator/"}
  - {title: "Texas Department of Transportation, 'Bid Tabulations', open dataset de7b-7dna, Texas Open Data Portal; full export downloaded 3 October 2026 (lettings September 2024 to October 2026)", url: "https://data.texas.gov/"}
book: [the-estimator-and-the-evaluator.md, insuring-the-bidders-margin.md]
terms: [Estimator (the project's), Engineer's estimate, Second opinion]
---

# The estimator: a pricing bot in development, and its early numbers

> In development. Its figures below are the project's own, made while choosing between versions. Do not quote the 21 percent without that sentence.

## In short

- **What it will do:** estimate the price of each line of a tender from what bidders actually charged on past public contracts, and state how far prices like it usually miss.
- **Data:** Texas Department of Transportation bid tabulations: about a million line prices over two years, every bidder's price for every line of every highway contract, alongside the state engineers' own estimate.
- **Early numbers (project's own checks, October 2026):** learned on contracts let before May 2026; checked on contracts let from May 2026. Line by line, a median miss of 21 percent against the average of the three lowest bids, versus 29 percent for the engineer's estimate. Whole contracts: typically within plus or minus 10 percent, level with the engineer's estimate.
- **For scale:** on the same lines, the three lowest bidders disagreed with each other by a median of 50 percent.
- **Its lean has changed sides:** the version checked in October leaned low, as expected of a version that started from a floor: on whole contracts its total came in under the average of the three lowest bids on 64 percent of the checked contracts, against 41 percent for the engineer's estimate. The estimator rebuilt in late November leans high: its median estimate sits about 8 percent above the winning bid on Texas construction contracts of $5 million or more (about 10 percent on smaller ones), against about 15 percent for the engineer's estimate.
- **How the rebuild was checked:** against the winning bid on 224 Texas construction contracts of $5 million or more, let from March 2025 to April 2026, in a walk-forward test that prices each contract using only records from before its own date. Two contracts in three land within about 18 percent of the middle one, which is its typical miss. The two versions were scored in different ways, so their numbers cannot be set side by side.
- **Not yet a price to bid from:** as the tools stand, a check would send about one bid in ten back to be priced by hand, and insurance on a checked bid would cost about 2.3 percent of the contract, about $188,000 on an $8 million job, against about 0.037 percent for a bot at the 4.5 percent target ([margin insurance](bp-margin-insurance.md)).
- **Not public yet:** the estimator and the Model behind it are private while they are being built, and a public version is expected in spring 2027. Until then nobody outside the project can run the estimator or rerun the figures on this page.
- **Aim:** not to match the winning bid to within two or three percent, which no estimate can, because bidders pricing the same drawings differ by 5 to 8 percent. The aim is to pass the proposed [tool test](bp-tool-test.md). Until then its price is a [second opinion](bp-glossary.md#second-opinion), not a decision.
- **The goal, in the author's terms:** an estimator that lands within 4.5 percent of bidders' costs, on the low side. That stands for the largest bidders' cost plus their net profit. Some items may come out lower, to reflect the larger margins, or the owner's or manager's salary, on work usually done by lower-cost contractors. It is the same 4.5 percent the insurance is priced at ([margin insurance pricing](bp-margin-insurance-pricing.md)).

## How to read the numbers

The checks used contracts the estimator had not learned from, so they show how far it misses on contracts outside its training data. But each version was chosen knowing how the previous one scored, so the figures probably flatter it a little, by an amount nobody has measured. A check on newer bid results that the project has left alone will come once there is a product and someone who wants the answer. The figures do not show that someone outside the project can rerun them, or that a court would accept the number.

Three data sets, in plain words, for the version checked in October:

| Set | Contracts | Use |
|---|---|---|
| Learn | Texas lettings before May 2026 | The estimator learns prices from them (researchers: training data) |
| Check while building | Texas lettings from May 2026 | Each version is checked, improved and checked again (validation data) |
| Final check, not yet run | Newer bid results, left alone | The only figures fit to quote as accuracy (test data) |

## Which way it leans

The October version started from a floor: the bottom of the market, not its middle. Part of its low lean had a plainer cause. Prices rose during the months it was checked on, and its price history stopped in April 2026. More than a quarter under the three lowest bids happened on 11 percent of the checked contracts, against 6 percent for the engineer's estimate.

The rebuilt estimator leans high, about 8 percent above the winning bid at the median. That is the safer side for a check, because a reference that sits low makes a dangerously low bid look normal, but it is the wrong place to bid from. Trimming the lean does not fix it: the misses are wide (two contracts in three land within about 18 percent of the middle one), and one bid in five already lands more than 10 percent below the winner, so moving the middle down pushes those further into a loss. Later versions will have to narrow the spread and say plainly where they sit.

## Four steps from today's tools to the target

The book says closing the gap between today's estimator and the target takes four steps, and that each can prove the analysis wrong.

1. A fixed version of the bot prices tenders it has never seen, before the bids open, and the prices are stored where nobody can change them.
2. The reference price is built, published with its method, version and date, and measured the same way, including how far it sits from a given firm's own costs.
3. A firm's books from finished jobs, set beside the costs it declared on bid day, show whether the bot's prices really sit within 4.5 percent of its cost.
4. Those books are private, so the last step is a pilot: a small policy on a few bidders that reports its claims and its near misses and feeds the results into the open standard ([the draft term sheet](bp-margin-insurance.md), [insurers](bp-stakeholder-insurers.md), [margin insurance pricing](bp-margin-insurance-pricing.md)).

## Why the estimator came before the evaluator

On paper the [evaluator](bp-evaluator.md) should have come first. The whole process is new and the best practices for this kind of system are still being written, so a simpler owner-side bot would have been a training ground for building bots and the systems around them. In the book's analogy from engineering, the evaluator only needs to analyse, where an estimator must design a price. Texas's open bid data, deep enough to go straight to the estimator, changed the order. Since the estimator is the more complex of the two, the reviewer could be based on its work. The evaluator was folded into the estimator's plan in early October 2026 as a second use of the same engine: the estimator's price for a line is the evaluator's reference, and the estimator's error is the evaluator's tolerance.

## Why offline, pinned models

A reading has to be rerunnable next year for a dispute to be settled, and hosted models change without notice. The estimator's pricing step is an ordinary statistical model, which gives the same answer every time on the same code, data and settings. A step that reads with a language model can vary slightly between runs even with pinned weights, so the record of the run that was used is the evidence, and a rerun is a check against a published range ([the standard bot](bp-reference-bot.md)). The first version is a proof of concept that starts the flywheel, and scales to other AI only if demand justifies it.

## The flywheel

The book tells how the plan changed. The standards were always going to be the hardest fight, the end-boss in the book's game image. Early on it was too soon to know whether that fight would be worth it, so the plan treated it as a side quest. If the doors opened easily, early work with the standards organizations could give the project a lot of energy. If it was hard, or the project fizzled, there would still be something to show: the estimator, as a souvenir. The book says the souvenir has become the flywheel, and that the evaluator is what gives it its first push. Each turn feeds the next: a working tool on public data tries out the method, a published and versioned test lets others check it, and owners who adopt it produce standard records.

The project is still working toward the estimator's first public version, expected in spring 2027. That version is meant to build momentum by being usable, and to be the working tool from which a first standard can be reverse-engineered. The evaluator's job is to show benefits a buyer can count (claims never started, reviews not paid for). Owners who adopt it produce standard records, which make the next tool cheaper and more accurate. Earlier drafts of the book numbered three stages, versions 1.0 to 3.0; the book no longer does.

## Aside: what the estimator costs bidders

None of this is free for the builder. The estimator narrows the cushion a bidder carries into a tender, and the evaluator narrows what a builder could once make up on changes after award. Whether margins shrink depends on the market; the builder also gains changes approved in days instead of weeks, paid sooner and carrying less overhead.
