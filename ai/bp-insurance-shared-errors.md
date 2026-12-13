---
id: bp-insurance-shared-errors
title: "Why an AI's errors travel together, and what insurers do about it: shared error, drift and capital"
type: reference
status: draft
summary: >
  Pooling works only when losses arrive separately, and an AI product is the case where they do not: one model
  serves every customer, so a flaw in it is a loss for all of them on the same day, and different models make
  some of the same mistakes. A model can also change its error rate overnight. Insurers answer with a locked
  model version, monitoring and a cap on the total they will pay, and what shared risk remains has to be backed
  with capital, which is the expensive part of a premium. In the project's insurance analysis the shared bad year
  accounts for about a third of the premium.
updated: 2026-12-13
audience: [insurers, AI vendors, actuaries, researchers, buyers of AI tools]
questions:
  - Why is AI hard to insure?
  - What is accumulation, or correlated risk, in AI insurance?
  - Do different AI models make the same mistakes?
  - What do insurers do about model drift?
  - Why does capital make up so much of an AI insurance premium?
  - What is an aggregate limit?
related:
  - {id: bp-insurance-measuring-error, relation: depends-on}
  - {id: bp-insurance-how-it-prices, relation: depends-on}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: supports}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-insurance-crop-model, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
  - {id: bp-insurance-any-ai-product, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-margin-insurance-worth, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
  - {id: bp-insurance-how-much-record, relation: see-also}
sources:
  - {title: "Munich Re, published material on its aiSure policies, for the statement that an AI's error is systematic. The primer marks it read in part"}
  - {title: "Li, Sarna and Lin, 'Quantifying Correlations of Machine Learning Models', 2025, by Munich Re staff. The primer marks it read in part"}
  - {title: "Kim and others, 'Correlated Errors in Large Language Models', 2025. The primer marks it read in part"}
  - {title: "Chen, Zaharia and Zou, 'How is ChatGPT's behavior changing over time?', 2023. The primer marks it abstract only"}
  - {title: "This project's insurance analysis of 28 November 2026. A simulation under stated assumptions; its figures are not quotes from any insurer"}
  - {title: "Kleinberg, Sinanaj and Tardos, 'Price of Anarchy of Algorithmic Monoculture'. The primer marks it read in part"}
book: [ai-insurance-primer.md, insuring-an-ai-estimator.md]
terms: [Correlated risk, Accumulation, Capital, Reinsurer, Aggregate limit, Drift, Underwriter]
---

# Why an AI's errors travel together, and what insurers do about it: shared error, drift and capital

> The book's insurance primer, Parts 1 and 3. The simulations are made up to show the idea; the figures from the insurance analysis are the project's own.

## In short

- **Pooling needs separate losses.** A million houses scattered across a continent average out. A million houses on one coast do not, because one storm can hit a tenth of them in an afternoon.
- **One AI model is one coastline.** A thousand human experts make a thousand different mistakes. One AI serving a thousand customers makes the same mistake a thousand times.
- **Different models share mistakes too,** so buying from several vendors helps less than it seems, and many products sit on a handful of large foundation models.
- **A model can drift** in error rate overnight, because the world moves or because the vendor changes the model.
- **Insurers answer with three rules:** lock the model version, keep measuring after the sale, and cap the total paid across every customer.
- **What is left costs capital,** which is often the largest part of the loading. In the project's insurance analysis the shared bad year accounts for about a third of the premium, most of it through capital.

## Losses that arrive together

The law of large numbers has a weak spot. Put all the insured houses on one coast and a single storm can hit a tenth of them in an afternoon. In the primer's simulation, a pool of 10,000 houses with a fair cost of $1,000 a house has a year-by-year cost that clusters tightly around $1,000 when fires come one at a time. On one coastline the same pool shows 190 years in 200 with no loss at all and 10 years in 200 with a loss of $20,000 a house, which is $200 million for the pool. Insurers call this **correlated risk**, or systemic risk when it reaches a whole market. It is why an ordinary home policy leaves out floods and wars.

## Capital and reinsurance

Premiums are set to pay for the average year. Something else has to pay for the bad year, and that something is **capital**: money the insurer's owners put up and leave there in case. European rules ask an insurer to hold enough to survive a year so bad it should come round once in 200.

In the primer's made-up insurer, claims average $63 million a year and the one-in-200 year costs $134 million, so the owners hold the $71 million gap as capital. Capital is not free. If those owners want 15 percent a year, the premiums have to carry about $11 million a year for that alone. For a risk with a rare and very bad year, the cost of capital can be the largest part of the loading.

Insurers also buy insurance. A **reinsurer** takes a slice of an insurer's risk in return for a slice of its premium, usually the slice above some very bad level. Part of the bill for a Texas hurricane lands in Munich, Zurich or Bermuda, on companies that hold hurricanes, earthquakes and satellites in one very large pool. Munich Re, the company that has insured AI products the longest, is one of them.

## One model is one coastline

A thousand human experts make a thousand different mistakes, and across a pool those mistakes mostly cancel out. One AI serving a thousand customers makes the same mistake a thousand times. If the model has a blind spot, every customer has it on the same day. Munich Re makes the point in its own client material: an AI's error is systematic, because the model repeats it until someone finds it and fixes it.

The primer's simulation compares two pools of 1,000 insured outputs. Both have a typical miss of 4.5 percent and a policy that pays on misses of more than 5 percent low. In the first pool, 1,000 separate AIs each make their own mistakes, and every year's claims land close to the average. In the second pool one AI serves all 1,000 customers and leans 6 percent low for all of them one year in 15. Most years land near or below the average, but in the years the model leaned low, claims were 3 to 7 times the average. The first pool is the fire insurer's dream, where premiums pay the claims with a little to spare. The second has the same kind of customers and a very different worst case, and the primer calls it the hurricane coast built out of software.

## Different models share mistakes too

Buying from several vendors helps less than it seems. A 2025 study compared more than 350 language models on thousands of multiple-choice questions. When two models both got a question wrong, they picked the same wrong answer about 60 percent of the time on one set of tests, where chance alone would give 33 percent. Models from the same company agreed more often, and so did models that were more accurate: as models improve, the mistakes they still make look more alike.

Munich Re's own researchers found the same pattern in a simpler setting. They trained three different kinds of model on the same housing data, and the errors of the three moved together strongly. Many AI products are also built on top of a handful of large foundation models, and a product built that way inherits the weak spots of its foundation. Insurers call the result **accumulation**: many policies that can all claim at once for one underlying reason.

## Drift

A house does not change its fire risk overnight. An AI product can change its error rate overnight, in two ways: the world can move away from the data the model learned from, or the vendor can change the model. In 2023 three researchers checked the same commercial chatbot service in March and again in June. In March it told prime numbers from other numbers correctly 84 percent of the time. In June, on the same questions, it scored 51 percent, barely better than a coin toss. The service had the same name on both dates. The change is called **drift**.

## What insurers do about it

Three rules run through the underwriters' own publications.

1. **Version lock.** The policy covers one named version of the model, and a new version needs a new test. Munich Re describes policies that can pause the guarantee, move the threshold or change the fee when the underlying model degrades.
2. **Monitoring.** Measurement continues after the sale. Outputs are logged and checked against the truth as it arrives, so that a drift shows up in weeks and not in a pile of claims.
3. **A cap on the total.** An **aggregate limit** fixes the most the insurer will pay in a year across every customer of one model, and a shared bad year then cuts every claim in proportion. Some policies go further: Munich Re's standard tier leaves out what it calls systemic risks altogether.

Whatever shared risk is left after those rules has to be backed with capital, and capital is the expensive part of a premium. The primer's advice for any AI product is to ask what its customers' losses have in common. If the honest answer is "the model", an insurer will want the version locked, the outputs logged and its total exposure capped.

## In the project's insurance analysis

The primer asks what the customers' losses have in common, and for the estimator the answer is the bot. Thirty contractors using one version of the estimator would all be low on the same kinds of job at the same time. The project's insurance analysis of 28 November 2026 assumes a bad year one year in 15, in which every version of the estimator on the market runs 6 percent low, and it assumes the fault is caught after a quarter of the year's bids. Nothing stands behind those assumptions yet, because no estimator has a track record.

- **The shared year is about a third of the price.** With no shared bad year the same policy on an $8 million job would cost about $1,900 (0.024 percent) instead of about $3,000 (0.037 percent), and most of the difference is the capital the insurer holds.
- **How deep and how long matter more than how often.** Making the bad year twice as frequent or half as frequent keeps the premium between about $2,700 and $3,300. A bad year in which every version runs 3 percent low gives about $2,100 and 9 percent low about $4,800. If the fault is caught after half the year's bids the premium is about $4,200, and if it runs all year about $6,500, which is what monitoring is worth.
- **Who carries the year decides whether the policy is worth buying at the target.** On the insurer's own capital the premium is about $2,960 and the policy is worth about $3,060 to the mid-sized contractor. With a reinsurer taking the worst years at twice what it expects to pay, the premium falls to about $2,300 and the worth stays about $3,060. With a yearly cap on what the insurer pays, the premium is about $2,020 and the worth about $2,730, because the cap hands part of the bad year back to the contractor.
- **The reinsurer's price is an assumption.** The analysis has the reinsurer charging twice what it expects to pay out. No reinsurer has been asked, and nothing was read on what such a layer costs. At five times its expected payments the reinsurer does no better than the insurer's own capital.
- **A book spread over versions needs less capital.** With every customer on one version of the estimator instead of five, the insurer needs about 40 percent more capital and the premium is about 15 percent higher, so an insurer has a reason to want its book spread across versions, and across vendors.

[What margin insurance might cost and who would buy it](bp-margin-insurance-pricing.md) gives the same policy's premium table.
