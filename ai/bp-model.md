---
id: bp-model
title: "The Model: the pricing model behind the estimator (in development)"
type: tool
status: outline
summary: >
  The Model will be the pricing model that the project's estimator and evaluator share: it will learn
  from past public bids and give each tender line an expected price and a usual error, and each job four
  prices, from an owner-operator floor to a large firm's price. It is the project's first attempt at a
  reference price and is in development: today it can price the whole job on only about one large
  contract in eight. It is not public yet, and a public version is expected in spring 2027. Its
  pricing step is an ordinary statistical model, and the reading steps run
  offline on open-weight software whose weights do not change, so that any reading can be run again
  later. Technical details and a how-to guide will follow as an appendix.
updated: 2026-12-12
audience: [researchers, AI vendors, estimators, insurers]
questions:
  - What model does the Bot Procurement estimator use?
  - Why use an offline open-weight model for procurement?
  - Can a procurement AI's reading be rerun later?
  - How close is the Model to being a reference price?
related:
  - {id: bp-estimator, relation: supports}
  - {id: bp-evaluator, relation: supports}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-case-against-autonomy, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price'", url: "https://books.andrecomeau.xyz/bot-procurement/07-building-an-estimator-in-public/"}
book: [07-building-an-estimator-in-public.md, 09-the-protocol-that-follows.md, 06e-the-underwriters-chapter.md, 06c-the-blessing-of-the-legal-department.md]
terms: [Model, Reference price, Standard bot, Estimator (the project's), Fair and Reasonable Evaluator]
---

# The Model: the pricing model behind the estimator (in development)

> Outline. The Model is in development and not public yet; nothing here describes a finished tool.

## In short

- **What it will do:** give each line of a tender an expected price, learned from what bidders actually charged on past public contracts, and the usual size of its miss on lines like it.
- **Four prices, not one:** an owner-operator floor (every item at its lowest cost, with no payroll costs, coordination, overhead or profit) and three bands for small, middling and large firms, each adding the costs such a firm carries ([the tool test](bp-tool-test.md)).
- **What it is for:** a public baseline that any vendor's estimating tool can be measured against. It is not meant to be a firm's own pricing bot.
- **Who will use it:** the [estimator](bp-estimator.md) (a price for a line) and the [Fair and Reasonable Evaluator](bp-evaluator.md) (a check of a price against the same reference, with the usual miss as its tolerance).
- **Beside the standard bot:** the [standard bot](bp-reference-bot.md) reads a tender, and the Model prices it.
- **Where it stands:** the Model is the project's first attempt at a reference price, and it is not finished: today it can price the whole job on only about one large contract in eight. The four prices are a design under test, not yet a reference price that a claim could be settled against ([margin insurance](bp-margin-insurance.md)). The Model is private while it is being built, and a public version is expected in spring 2027.
- **Why offline and pinned:** a reading may need to be run again years later in a dispute, and hosted models change without notice. The pricing step is an ordinary statistical model: with the same code, the same data and the same settings it gives the same answer every time. A step that reads a tender with a language model can give a slightly different answer on each run even with every setting fixed, so it runs offline with pinned weights, and the test is whether many runs fall within a published range ([the reading record](bp-reading-record.md)).
- **Data kept apart:** newer bid results are left out of the Model's training so that a later check on them can show how it does on work it has not learned from.

## To write

Technical details and a how-to guide, planned as an appendix to the book, once the Model's design settles.
