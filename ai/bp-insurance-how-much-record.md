---
id: bp-insurance-how-much-record
title: "How much test record is enough to insure an AI: the rule of three, credibility and a range built from the record"
type: reference
status: draft
summary: >
  A test is a sample, and a small sample can flatter. This page sets out what the book's insurance primer says
  about the size of a test record: the rule of three for a record with no failures, why related cases count
  for less, how insurers weigh a short record by credibility, and how conformal prediction turns a record into
  a range. On the project's own prototype the method gives a range from 39 percent below the winning bid to 58
  percent above. The project's rough count is that about 540 past bids would pin down an estimator's typical
  miss, and about 4,300 its rate of very large misses.
updated: 2026-12-13
audience: [insurers, AI vendors, actuaries, researchers, buyers of AI tools]
questions:
  - How many test cases does it take to show that an AI is reliable?
  - What is the rule of three in statistics?
  - What is credibility in insurance, and how is a short record weighed?
  - What is conformal prediction, and why do AI insurers use it?
  - What does an insurer ask for before it will price an AI product?
  - How many past bids would it take to measure an AI estimator's error?
related:
  - {id: bp-insurance-measuring-error, relation: part-of}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 3, section 'Measuring an AI's error'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "Newman, 'If Almost Nothing Goes Wrong, Is Almost Everything All Right?', JAMA, 1995. The primer read the first paragraph only; it restates the rule of three from Hanley and Lippman-Hand, 1983, which was not read"}
  - {title: "Miller, 'Adding Error Bars to Evals', 2024. The primer marks it read in full"}
  - {title: "Angelopoulos and Bates, on conformal prediction, 2021. The primer read the abstract only, and gives the rule for how many test cases to leave outside the range from general knowledge"}
  - {title: "Singh and others, 'Distribution-free risk assessment of regression-based machine learning algorithms', 2023, by Munich Re staff. The primer marks it read in part"}
  - {title: "The credibility standard of 1,082 claims and the square-root rule, given in the primer as actuarial textbooks state them. No source was read for the primer"}
  - {title: "Teaching notes of the Casualty Actuarial Society on credibility, which the primer saw in search results only"}
  - {title: "This project's own test of its prototype estimator on 224 Texas highway contracts, a development self-test and not an independent audit. The range set on half the record is this project's own arithmetic; the primer names the script (conformal_check.py), kept in the project's working files and not published"}
book: [ai-insurance-primer.md]
terms: [Failure rate, Tolerance band, Credibility, Conformal prediction, Typical miss, Gross miss]
---

# How much test record is enough to insure an AI: the rule of three, credibility and a range built from the record

> The book's insurance primer, Part 3. This page continues [how an AI's error is measured](bp-insurance-measuring-error.md). The record used as the example is the project's own, on one prototype, checked by the people who built it.

## In short

- **A clean record proves less than it seems.** After a number of cases with no failure, the true failure rate could still be about 3 divided by that number. One hundred clean cases cannot rule out a failure every 34 tries, and showing a rate below one in 1,000 takes about 3,000 clean cases.
- **Related cases count for less.** Thirty bids in one city in one year are closer to one large case than to thirty.
- **A short record gets partial weight.** Insurers call the rule **credibility**: full weight takes about 1,082 claims, and 270 claims get half.
- **A record can be turned into a range** by **conformal prediction**. On the prototype's 224 contracts the range runs from 39 percent below the winning bid to 58 percent above.
- **An insurer will ask for five things** before it talks about price, and the project's rough count is that an estimator needs about 540 past bids for its typical miss and about 4,300 for its very large misses.

## How sure, from how many

A test is a sample, and a small sample can flatter. Suppose an AI passes 100 cases without one failure. It is tempting to call it perfect. The primer says statisticians have a rule of thumb for exactly this case, called the rule of three: after a number of clean cases, the true failure rate could still be about 3 divided by that number.

| Clean cases in a row | A failure rate that is still plausible |
|---|---|
| 30 | about 1 in 11 |
| 100 | about 1 in 34 |
| 300 | about 1 in 100 |
| 1,000 | about 1 in 330 |
| 3,000 | about 1 in 1,000 |
| 10,000 | about 1 in 3,300 |

So 100 clean cases cannot rule out a failure every 34 tries. To show that failures are rarer than 1 in 1,000, the AI must pass about 3,000 cases in a row. The rule assumes that real use looks like the test.

Size is not the only question. Cases that come in related groups count for less than the same number of unrelated cases: thirty bids in one city in one year share the same local prices, so they are closer to one large case than to thirty. One guide to the statistics of AI tests, Miller's, shows the honest margin of error on a well-known test coming out three times wider once such groups are counted properly. The same guide works through an example and suggests at least 1,000 questions for a new test.

## How much to believe a short record

Insurers met thin records long before AI. A new kind of car and a small employer both arrive with too few claims to be priced on their own. The actuaries' answer is called **credibility**. A record is given full weight only when it is long enough to be trusted. The textbook standard asks that the number of claims land within 5 percent of its true average nine times in ten, and that takes about 1,082 claims. A shorter record gets partial weight in proportion to the square root of its length, so a record with 270 claims, a quarter of the standard, gets half the weight. The other half comes from what the insurer knows about similar risks.

The standard counts claims and not customers. An AI that fails on 2 cases in 100 would need about 54,000 test cases to reach it, so in practice an AI's own record gets partial weight. The similar risks that fill the gap are earlier versions of the same model, or other products built on the same foundation. The weights also move. As monitoring adds cases, the price leans more on the product's own results and less on those of its neighbours. A vendor with a short record should expect to be priced partly as a member of its class, and to earn its own price over time.

## Turning a test into a promise

AI insurers have a favourite method for turning a test into a promise, called **conformal prediction**, and the primer says the idea is simpler than the name. Look at how far off the AI was on each test case. Then give every new answer a range wide enough to have caught the truth in, say, 90 of every 100 test cases. The range comes from the AI's actual misses and not from its own opinion of itself, and the method assumes nothing about how the AI works inside. It only requires that new cases resemble the test cases.

The prototype's record shows the method at work. Split its 224 contracts at random into two halves. The first half sets the range: leave out its four lowest and its four highest misses, and the rest run from 39 percent below the winning bid to 58 percent above. The range holds 104 of the 112 contracts that set it, which is a little wider than a plain nine in ten, and that is how the method leans to the safe side. The second half checks the promise. Of its 112 contracts, 107 fell inside that range.

The promise held, and it is a very wide one, which is the method being honest about a tool that scatters as much as the prototype does. An estimator at the 4.5 percent target would earn a range of about 7 percent either side of the right price for that contractor. The two are not like for like, because the prototype's range is measured against winning bids, and the primer adds that against one contractor's own cost the prototype's range would be no narrower.

One split is also only one draw. Over 20,000 random splits of the same record, the range held 91 contracts in 100 on average, and in about one split in three it held fewer than nine in ten. The promise is about the average and not about every sample.

Researchers at Munich Re and the University of Oxford have used the method to price AI insurance. The failure rate it reports is built to err on the high side, which is the direction an insurer wants, and the primer says their paper calls the result a conservative probability.

## What an insurer asks for

Before an insurer will talk about price, the primer says, expect it to ask for five things: a test set that looks like real use, a tolerance band fixed in advance, a failure rate with its margin of error, proof that the same input gives the same output, and a log of every answer the product gives in service.

For the estimator, the project's rough count is that about 540 past bids with known outcomes would pin down its typical miss to within 0.3 of a percentage point, and that pinning down how often it makes a very large miss would take about 4,300.
