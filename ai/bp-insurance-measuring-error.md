---
id: bp-insurance-measuring-error
title: "How an AI's error is measured for insurance: the test, lean, spread and how much record is enough"
type: reference
status: draft
summary: >
  An insurer cannot price what it cannot count, and for an AI product the count has to come from a test: a
  large set of cases with known answers, a tolerance band fixed in advance, and a failure rate with its
  margin of error. This module sets out what the book's insurance primer says about that: lean and spread,
  repeatability, confidence, how many clean cases show a low failure rate, how a short record is weighed, and
  how a test record becomes a range. The project's own record is one prototype's, checked by its builders.
updated: 2026-12-11
audience: [insurers, AI vendors, actuaries, researchers, buyers of AI tools]
questions:
  - How do you measure how wrong an AI is?
  - What is a tolerance band, and what is a failure rate?
  - What is the difference between bias and spread in an AI's errors?
  - How many test cases does it take to show that an AI is reliable?
  - What is conformal prediction, and why do AI insurers use it?
  - Does an AI give the same answer every time it is asked?
related:
  - {id: bp-insurance-how-it-prices, relation: depends-on}
  - {id: bp-insurance-shared-errors, relation: next}
  - {id: bp-estimator, relation: example-of}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
sources:
  - {title: "Atil and others, 'Non-Determinism of \"Deterministic\" LLM Settings', 2024. The primer marks it read in part"}
  - {title: "Sclar and others, on how the formatting of a prompt changes a model's score, 2023. The primer marks it abstract only"}
  - {title: "Guo and others, 'On Calibration of Modern Neural Networks', 2017. The primer marks it abstract only"}
  - {title: "Newman, 'If Almost Nothing Goes Wrong, Is Almost Everything All Right?', JAMA, 1995. The primer read the first paragraph only; it restates the rule of three from Hanley and Lippman-Hand, 1983, which was not read"}
  - {title: "Miller, 'Adding Error Bars to Evals', 2024. The primer marks it read in full"}
  - {title: "Angelopoulos and Bates, on conformal prediction, 2021. The primer read the abstract only"}
  - {title: "Singh and others, 'Distribution-free risk assessment of regression-based machine learning algorithms', 2023, by Munich Re staff. The primer marks it read in part"}
  - {title: "ISO 5725-1:1994, accuracy (trueness and precision) of measurement methods. The primer marks it read in part"}
  - {title: "The credibility standard of 1,082 claims and the square-root rule, given in the primer as actuarial textbooks state them. No source was read for the primer"}
  - {title: "This project's own test of its prototype estimator on 224 Texas highway contracts, a development self-test and not an independent audit"}
book: [companion-ai-insurance-primer.md]
terms: [Tolerance band, Failure rate, Lean, Spread, Typical miss, Gross miss, Calibrated, Credibility, Conformal prediction, Drift]
---

# How an AI's error is measured for insurance: the test, lean, spread and how much record is enough

> The book's insurance primer, Part 3. The test record described here is the project's own, on one prototype, checked by the people who built it.

## In short

- **An insurer needs a count.** For houses the count is fires per thousand homes. For an AI product it is the **failure rate**: the share of outputs that land outside a **tolerance band** fixed before the test runs.
- **A miss has two ingredients.** A **lean** is a miss in the same direction on average, and it is cheap to fix once measured. **Spread** is scatter, and it is not: it takes a better model, a wider band, or someone to carry the misses.
- **One number for spread** is the **typical miss**: an estimator with a typical miss of 4.5 percent lands within 4.5 percent of the right price about two times in three. Rare wild answers, **gross misses**, are counted apart.
- **A language model may not repeat itself.** Insurers measure repeatability, fix the model version and settings, and keep a log.
- **A short record flatters.** One hundred clean cases cannot rule out a failure every 34 tries; showing a rate below one in 1,000 takes about 3,000 clean cases.
- **A range can be built from the record,** so that a stated share of new answers should fall inside it. The project's prototype earns a very wide one.

## The test

Gather a large set of cases where the right answer is already known. Run the AI on every case with the answers hidden, then compare its answers with the right ones. Three things decide whether the result can be trusted.

- **The cases look like the real work.** A chatbot checked on easy questions says little about the hard ones its customers will ask.
- **The AI has not seen the answers.** A student who has seen the exam paper proves nothing by passing it.
- **"Wrong" is defined before the test runs.** Decide first what each answer is compared with, and how far off counts as a failure.

The third point matters most for insurance, because few AI outputs are simply right or wrong. A price that is 2 percent off does no harm, and a price that is 30 percent off can sink a job. So the test needs a **tolerance band**, a margin inside which a miss does not count. The share of outputs that land outside the band is the **failure rate**.

## Two ways to be wrong: lean and spread

A **lean** is a miss in the same direction on average, like a bathroom scale that always reads two pounds heavy. **Spread** is scatter: the AI may be right on average and still be far off on any single case. The international standard for measurement methods, ISO 5725-1, calls the two ideas trueness and precision, and uses accuracy for both together.

An AI that leans fails often, and so does one that scatters, for opposite reasons. A lean is cheap to fix once it has been measured: shift every answer by the size of the lean. Scatter cannot be shifted away.

The primer sums up an AI's scatter in one figure, its **typical miss**, which statisticians call the standard deviation. An estimator with a typical miss of 4.5 percent lands within 4.5 percent of the right price about two times in three, and within 9 percent about nineteen times in twenty. It describes everyday errors only. The rare answer that is wildly wrong, because the AI misread the task or skipped a page, is a **gross miss**, and a test has to count those separately. The project's insurance analysis gives its estimator both: a typical miss of 4.5 percent, and a gross miss on one bid in 100.

## One real test record

The project's prototype estimator priced 224 Texas highway contracts worth $5 million or more, let between March 2025 and April 2026, and each price was compared with the winning bid. The estimate that the owner's own engineers prepare before every tender was compared with the winning bid in the same way.

- The prototype landed within 10 percent of the winning bid on 34 contracts in 100, and the engineers on 33 in 100. Both lean high: the middle contract was 8 percent high for the prototype and 15 percent high for the engineers.
- For an insurer the two tails are not equal. A bid that is too high loses the job and costs the bidder nothing more. A bid that is too low wins the job and then loses money on it. The prototype was more than 10 percent low on 20 contracts in 100, and the engineers on 5 in 100.
- The prototype's typical miss around its lean is about 18 percent. On 14 of the 224 contracts it was more than 50 percent away from the winning bid, and a standard deviation worked out from the whole record, gross misses included, comes to about 31 percent.

The primer gives three cautions. The benchmark is the winning bid, which is only the lowest of several prices and not the true cost of the work. The test was run by the people who built the tool. And although the project's notes describe a walk-forward test, in which each contract is priced using only records from before its own date, the builders could still adjust the tool after seeing how it scored on these same contracts. An insurer would want an independent test against a better benchmark, on contracts that neither the tool nor its builders have seen.

The first caution can be put to a rough test. The record holds three prices for each job: the prototype's, the engineers' and the winning bid. Three gaps between pairs are enough to work out the three scatters, if the prices miss separately, the way people who compare clocks do when none can be trusted to give the true time. On this record the split gives the prototype a scatter of its own of about 17 percent, the engineers about 13 percent and the winning bid about 7 percent, so a perfect benchmark would take the prototype's typical miss from about 18 percent to about 17 percent. The primer notes the split is rough: if the prototype and the engineers draw on the same past prices they share mistakes, and the 17 percent is more likely to be low than high.

## Asking twice: repeatability

A calculator gives the same answer every time. Many AI systems do not, because a language model picks its words with a measure of chance. A 2024 study took five language models, set each one to be as repeatable as its settings allow, and ran every model ten times on the same eight tasks. Accuracy varied by up to 15 percent across the runs. A second study changed only the formatting of the question, in ways a reader would hardly notice, and saw one model's score swing by as much as 76 points out of 100.

An insurer treats repeatability as something to measure and something to require. It runs each test case several times and reports how much the answers move, and it fixes the model version, the settings and the instructions and keeps a log, so that any output can be produced again later. A policy can only cover a product that stands still long enough to be measured.

Running each case several times shows that an AI's scatter has two layers. One is the AI against the truth, which changes from case to case. The other is the AI against itself, which changes from run to run on the same case. Averaging several runs buys the second layer down. In the primer's made-up example an AI has a typical miss of 5.7 percent when it is asked once and 4.2 percent when ten runs are averaged. The 4 percent that is left is the scatter from case to case, and no amount of asking again will move it.

## Does it know when it is guessing?

An AI is **calibrated** when its stated confidence matches its record: of the answers it gives with 90 percent confidence, about 90 in 100 should turn out right. A much-cited 2017 study found that modern neural networks were poorly calibrated, and that a simple correction made a large difference. If confidence could be trusted, a product could flag its own shaky answers for a person to check, so confidence is one more thing to measure and not to take on trust.

## How sure, from how many

A test is a sample, and a small sample can flatter. The rule of three says that after a number of clean cases the true failure rate could still be about 3 divided by that number.

| Clean cases in a row | A failure rate that is still plausible |
|---|---|
| 30 | about 1 in 11 |
| 100 | about 1 in 34 |
| 300 | about 1 in 100 |
| 1,000 | about 1 in 330 |
| 3,000 | about 1 in 1,000 |
| 10,000 | about 1 in 3,300 |

The rule assumes that real use looks like the test. Cases that come in related groups count for less than the same number of unrelated cases: thirty bids in one city in one year share the same local prices, so they are closer to one large case than to thirty. One guide to the statistics of AI tests suggests at least 1,000 questions for a new test.

For a record that is too short, insurers use **credibility**. A record is given full weight only when it is long enough to be trusted, and the textbook standard takes about 1,082 claims. A shorter record gets partial weight in proportion to the square root of its length, so 270 claims, a quarter of the standard, get half the weight. The rest comes from what the insurer knows about similar risks. The standard counts claims, so an AI that fails on 2 cases in 100 would need about 54,000 test cases to reach it. In practice an AI's own record gets partial weight, and the similar risks that fill the gap are earlier versions of the same model, or other products built on the same foundation. A vendor with a short record should expect to be priced partly as a member of its class, and to earn its own price over time.

## From a test record to a range

AI insurers have a favourite method for turning a test into a promise, called **conformal prediction**. Look at how far off the AI was on each test case. Then give every new answer a range wide enough to have caught the truth in, say, 90 of every 100 test cases. The range comes from the AI's actual misses and not from its own opinion of itself, and the method assumes nothing about how the AI works inside. It only requires that new cases resemble the test cases. Researchers at Munich Re and the University of Oxford have used it to price AI insurance, and the failure rate it reports is built to err on the high side, which is the direction an insurer wants.

The prototype's record shows the method at work. Split its 224 contracts at random into two halves. The first half sets the range: leave out its four lowest and four highest misses, and the rest run from 39 percent below the winning bid to 58 percent above. Of the second half's 112 contracts, 107 fell inside that range. The promise held, and it is a very wide one, which is the method being honest about a tool that scatters as much as the prototype does. An estimator at the 4.5 percent target would earn a range of about 7 percent either side of the right price for that contractor. One split is only one draw: over 20,000 random splits of the same record the range held 91 contracts in 100 on average, and in about one split in three it held fewer than nine in ten.

The project's rough count is that about 540 past bids with known outcomes would pin down the estimator's typical miss to within 0.3 of a percentage point, and that pinning down how often it makes a very large miss would take about 4,300.
