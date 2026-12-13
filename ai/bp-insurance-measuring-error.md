---
id: bp-insurance-measuring-error
title: "How an AI's error is measured for insurance: the test, lean, spread and repeatability"
type: reference
status: draft
summary: >
  An insurer cannot price what it cannot count, and for an AI product the count has to come from a test: a
  large set of cases with known answers, a tolerance band fixed in advance, and a failure rate with its
  margin of error. This module sets out what the book's insurance primer says about that: lean and spread,
  one real test record and whose scatter it shows, repeatability and confidence. How long a record has to be,
  and how a record becomes a range, are on a page of their own. The project's own record is one prototype's,
  checked by its builders.
updated: 2026-12-13
audience: [insurers, AI vendors, actuaries, researchers, buyers of AI tools]
questions:
  - How do you measure how wrong an AI is?
  - What is a tolerance band, and what is a failure rate?
  - What is the difference between bias and spread in an AI's errors?
  - Does an AI give the same answer every time it is asked?
  - How much of an AI's measured error belongs to the benchmark it was measured against?
  - How did the project's prototype estimator score against winning bids?
related:
  - {id: bp-insurance-how-it-prices, relation: depends-on}
  - {id: bp-insurance-how-much-record, relation: has-part}
  - {id: bp-insurance-shared-errors, relation: next}
  - {id: bp-estimator, relation: example-of}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-insurance-any-ai-product, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 3, section 'Measuring an AI's error'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "Atil and others, 'Non-Determinism of \"Deterministic\" LLM Settings', 2024. The primer marks it read in part"}
  - {title: "Sclar and others, on how the formatting of a prompt changes a model's score, 2023. The primer marks it abstract only"}
  - {title: "Guo and others, 'On Calibration of Modern Neural Networks', 2017. The primer marks it abstract only"}
  - {title: "Miller, 'Adding Error Bars to Evals', 2024. The primer marks it read in full"}
  - {title: "ISO 5725-1:1994, accuracy (trueness and precision) of measurement methods. The primer marks it read in part"}
  - {title: "This project's own test of its prototype estimator on 224 Texas highway contracts, a development self-test and not an independent audit"}
  - {title: "The three-way split of the record's scatter is this project's own arithmetic. The primer names the script (scatter_split.py), kept in the project's working files and not published, and says the project's run notes of 28 November 2026 describe the record as a walk-forward test"}
  - {title: "NIST, 'AI Risk Management Framework', 2023. The primer marks it read in part"}
book: [ai-insurance-primer.md]
terms: [Tolerance band, Failure rate, Lean, Spread, Typical miss, Gross miss, Calibrated, Credibility, Conformal prediction, Drift]
---

# How an AI's error is measured for insurance: the test, lean, spread and repeatability

> The book's insurance primer, Part 3. The test record described here is the project's own, on one prototype, checked by the people who built it.

## In short

- **An insurer needs a count.** For houses the count is fires per thousand homes. For an AI product it is the **failure rate**: the share of outputs that land outside a **tolerance band** fixed before the test runs.
- **A miss has two ingredients.** A **lean** is a miss in the same direction on average, and it is cheap to fix once measured. **Spread** is scatter, and it is not: it takes a better model, a wider band, or someone to carry the misses.
- **One number for spread** is the **typical miss**: an estimator with a typical miss of 4.5 percent lands within 4.5 percent of the right price about two times in three. Rare wild answers, **gross misses**, are counted apart.
- **A language model may not repeat itself.** Insurers measure repeatability, fix the model version and settings, and keep a log.
- **A short record flatters.** One hundred clean cases cannot rule out a failure every 34 tries, and a range built from the prototype's record is a very wide one ([how much record is enough](bp-insurance-how-much-record.md)).

## The test

Gather a large set of cases where the right answer is already known. Run the AI on every case with the answers hidden, then compare its answers with the right ones. Three things decide whether the result can be trusted.

- **The cases look like the real work.** A chatbot checked on easy questions says little about the hard ones its customers will ask.
- **The AI has not seen the answers.** A student who has seen the exam paper proves nothing by passing it.
- **"Wrong" is defined before the test runs.** Decide first what each answer is compared with, and how far off counts as a failure.

The third point matters most for insurance, because few AI outputs are simply right or wrong. A price that is 2 percent off does no harm, and a price that is 30 percent off can sink a job. So the test needs a **tolerance band**, a margin inside which a miss does not count. The share of outputs that land outside the band is the **failure rate**.

## Two ways to be wrong: lean and spread

A **lean** is a miss in the same direction on average, like a bathroom scale that always reads two pounds heavy. **Spread** is scatter: the AI may be right on average and still be far off on any single case. The international standard for measurement methods, ISO 5725-1, calls the two ideas trueness and precision, and uses accuracy for both together.

An AI that leans fails often, and so does one that scatters, for opposite reasons. A lean is cheap to fix once it has been measured: shift every answer by the size of the lean. Scatter cannot be shifted away. It takes a better model, a wider band, or someone to carry the misses that remain.

The primer shows the difference with made-up results for four AIs, 80 cases each, and a band of 10 percent either side of the truth. An AI that is on target and tight has no case outside the band. One that is on target but scattered has 24 of its 80 cases outside. One that is tight but leans 8 percent low has 30 outside. One that leans 8 percent low and is scattered as well has 27 outside. The share of cases outside the band is the failure rate.

The primer sums up an AI's scatter in one figure, its **typical miss**, which statisticians call the standard deviation. An estimator with a typical miss of 4.5 percent lands within 4.5 percent of the right price about two times in three, and within 9 percent about nineteen times in twenty. It describes everyday errors only. The rare answer that is wildly wrong, because the AI misread the task or skipped a page, is a **gross miss**, and a test has to count those separately. The project's insurance analysis gives its estimator both: a typical miss of 4.5 percent, and a gross miss on one bid in 100.

## One real test record

The project's prototype estimator priced 224 Texas highway contracts worth $5 million or more, let between March 2025 and April 2026, and each price was compared with the winning bid. The estimate that the owner's own engineers prepare before every tender was compared with the winning bid in the same way.

- The prototype landed within 10 percent of the winning bid on 34 contracts in 100, and the engineers on 33 in 100. Both lean high: the middle contract was 8 percent high for the prototype and 15 percent high for the engineers, and the prototype was more than 10 percent high on 46 contracts in 100 and the engineers on 62 in 100.
- For an insurer the two tails are not equal. A bid that is too high loses the job and costs the bidder nothing more. A bid that is too low wins the job and then loses money on it. The prototype was more than 10 percent low on 20 contracts in 100, and the engineers on 5 in 100. On the count that matters to an insurer, the primer says, the prototype is four times as risky.
- The prototype's typical miss around its lean is about 18 percent. On 14 of the 224 contracts it was more than 50 percent away from the winning bid, and a standard deviation worked out from the whole record, gross misses included, comes to about 31 percent. The primer says a gap that wide between the two figures is itself a sign of gross misses, and it is why they are counted on their own.

The primer gives three cautions. The benchmark is the winning bid, which is only the lowest of several prices and not the true cost of the work. The test was run by the people who built the tool. And although the project's notes describe a walk-forward test, in which each contract is priced using only records from before its own date, the builders could still adjust the tool after seeing how it scored on these same contracts, so the record meets the second condition of a fair test only in part. An insurer would want an independent test against a better benchmark, on contracts that neither the tool nor its builders have seen.

The first caution can be put to a rough test. The record holds three prices for each job: the prototype's, the engineers' and the winning bid. Three gaps between pairs are enough to work out the three scatters, if the prices miss separately, the way people who compare clocks do when none can be trusted to give the true time. The measured gaps on the 224 contracts are 18 percent between the prototype and the winning bid, 15 percent between the engineers and the winning bid, and 21 percent between the prototype and the engineers. On this record the split gives the prototype a scatter of its own of about 17 percent (plausibly between 14 and 19 percent), the engineers about 13 percent (between 10 and 15) and the winning bid about 7 percent (between 2 and 11). The ranges are wide because 224 contracts are few. The benchmark is noisy, but most of the scatter the prototype shows is its own: a perfect benchmark would take its typical miss from about 18 percent to about 17 percent. The primer notes the split is rough: if the prototype and the engineers draw on the same past prices they share mistakes, and the 17 percent is more likely to be low than high.

A second sample gives much the same answer. The record also holds 372 smaller contracts, of $1 million to $5 million, and the same sum there gives the prototype about 18 percent and the engineers and the winning bid about 10 percent each. The prototype's figure repeats, and the other two move by a few points, which shows how rough the split is. One outside check suggests the shared mistakes matter little: the analysis sets the spread between rival bids on one job at about 12 percent, from Texas lettings, and with five or six bidders on a typical job that spread alone makes the lowest bid move around by about 9 percent, close to the 7 to 10 percent the split gives the winning bid. People who compare clocks call the sum the three-cornered hat; the primer says it read no source on it and saw the name only in search results, among them pages of the United States National Institute of Standards and Technology. The same sum is open to any AI product whose benchmark is in doubt, wherever three independent readings of each case can be had.

The record also differs from the 4.5 percent target in what it measures. Its three prices are prices for the job, the going price, while a contractor needs a price that covers its own cost. The analysis takes the 12 percent spread between rival bids to be mostly real differences in cost, about 11 percent, and treats the rest as estimating error, a division the primer calls an assumption. If it is near the truth, a tool that knew the going price exactly would still miss one firm's cost by about 11 percent, and the prototype would miss it by about 20 percent. The primer says public bid prices alone are unlikely to reach the 4.5 percent target: it takes the firm's own cost records, and a check against what the firm's own jobs cost to build. The same difference explains how the owner's engineers can show a scatter of 13 percent here while the analysis gives a contractor's own estimate by hand a typical miss of 5 percent: the engineers predict the going price from outside, and the contractor prices its own crews and suppliers. The primer's lesson for any AI product is to test against the same benchmark the policy will pay on ([the numbers that look alike](bp-key-numbers.md)).

## Asking twice: repeatability

A calculator gives the same answer every time. Many AI systems do not, because a language model picks its words with a measure of chance, so the same question can produce different answers on different runs. A 2024 study took five language models, set each one to be as repeatable as its settings allow, and ran every model ten times on the same eight tasks. Accuracy varied by up to 15 percent across the runs. A second study changed only the formatting of the question, in ways a reader would hardly notice, and saw one model's score swing by as much as 76 points out of 100.

An insurer treats repeatability as something to measure and something to require. It runs each test case several times and reports how much the answers move, and it fixes the model version, the settings and the instructions and keeps a log, so that any output can be produced again later. A policy can only cover a product that stands still long enough to be measured.

Running each case several times shows that an AI's scatter has two layers. One is the AI against the truth, which changes from case to case. The other is the AI against itself, which changes from run to run on the same case. The second layer can be bought down with computing time: ask the same question several times and use the average of the answers, or the most common one. One guide to the statistics of AI tests, Miller's, recommends the same step for the test itself, so that the luck of a single run does not decide the score. The primer's made-up example has twelve cases, each asked ten times. A repeatable AI has a typical miss of 4.0 percent whether it is asked once or ten runs are averaged. An AI that is not repeatable has a typical miss of 5.7 percent when it is asked once and 4.2 percent when ten runs are averaged. The 4 percent that is left is the scatter from case to case, and no amount of asking again will move it.

## Does it know when it is guessing?

Many AI systems attach a confidence to each answer. An AI is **calibrated** when its stated confidence matches its record: of the answers it gives with 90 percent confidence, about 90 in 100 should turn out right. A much-cited 2017 study found that modern neural networks were poorly calibrated, and that a simple correction made a large difference. If confidence could be trusted, a product could flag its own shaky answers for a person to check, so confidence is one more thing to measure and not to take on trust.

## How much record is enough

A test is a sample, and a small sample can flatter. The primer goes on to the rule of three, which says how little a record with no failures proves; to credibility, the insurers' rule for weighing a short record; and to conformal prediction, which turns a record into a range that a stated share of new answers should fall inside. It ends with the five things an insurer asks for before it will talk about price. Those are on [how much test record is enough](bp-insurance-how-much-record.md).
