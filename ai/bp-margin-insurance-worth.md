---
id: bp-margin-insurance-worth
title: "Is margin insurance worth buying? Twelve runs of the analysis, the reinsurer, the cap and the band"
type: proposal
status: draft
summary: >
  Margin insurance for construction bids is a proposal, and the project's insurance analysis asks what
  the policy would be worth to a mid-sized contractor beside what it would cost. At the 4.5 percent
  accuracy target the policy is worth about $3,060 on an $8 million job against a premium of about
  $2,960, a thin margin that held in eleven of twelve runs. Who carries the bad year shared by every
  customer of one bot decides the answer: with a yearly cap, or a reinsurer charging twice what it
  expects to pay, each dollar of premium was worth about $1.27 to $1.43. The policy earns its place in
  a band of accuracy, from a typical miss of about 4 percent to about 8 percent.
updated: 2026-12-13
audience: [bidders, insurers, reinsurers, actuaries, AI vendors, researchers]
questions:
  - Is margin insurance on a construction bid worth what it costs?
  - How much do the results of the margin insurance analysis change from one run to the next?
  - What would a reinsurer or a yearly cap do to the price of margin insurance?
  - At what accuracy is an AI estimator worth insuring?
  - How much would a contractor gain from an AI estimator at the 4.5 percent target?
  - Why does an insurer want its customers spread over several versions of a bot?
related:
  - {id: bp-margin-insurance-pricing, relation: part-of}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: next}
  - {id: bp-key-numbers, relation: see-also}
  - {id: bp-insurance-crop-details, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 4, section 'Is it worth buying?'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "This project's insurance analysis of 28 November 2026, run again for the primer. A simulation under stated assumptions; its figures are not quotes from any insurer. The primer names the scripts behind the figures (seed_check.py for the twelve runs, shared_year_carriers.py for who carries the shared bad year, reinsurance_price.py for the reinsurer's prices, carrier_edges.py for the edges of the band, accuracy_sweep.py for the twelve levels of accuracy); they are kept in the project's working files and are not published"}
  - {title: "The primer's note on the chart of worth by accuracy: only the 2.5 percent and 4.5 percent levels are cases of the 28 November run; the other ten levels join those two with a straight line and carry it on"}
book: [ai-insurance-primer.md, insuring-an-ai-estimator.md, insuring-the-bidders-margin.md]
terms: [Margin insurance, Risk tolerance, Premium, Capital, Reinsurer, Aggregate limit, Typical miss, Reference price]
---

# Is margin insurance worth buying? Twelve runs of the analysis, the reinsurer, the cap and the band

> The project's own insurance analysis of 28 November 2026, a simulation on stated assumptions. No insurer or reinsurer has been asked, and no price here is a quote.

## In short

- **The question:** how much more than its average loss would a firm pay to be rid of its worst years? The analysis sums the answer up in a risk tolerance of $1.4 million for its mid-sized contractor.
- **At the target:** the policy is worth about $3,060 on an $8 million job (0.038 percent) against a premium of about $2,960 (0.037 percent). The worth was above the premium in eleven runs of twelve, by about $170 on average.
- **Who carries the shared bad year decides it.** With a reinsurer at twice its expected payments, or a yearly cap, the policy was worth about a third more than it cost in every run. With every customer on one version of the estimator it was worth less than it cost in every run.
- **The band:** below a typical miss of about 4 percent the policy costs more than it is worth on the insurer's own capital, and above about 8 percent the bot no longer beats estimating by hand.
- **Most of the gain is not the insurance:** at the target, cheaper estimating raises the contractor's yearly profit by about $680,000, and the share of years that end in a loss falls from 21 in 100 to 9 in 100.

## What "worth" means

The analysis asks what the policy is worth to the contractor, which depends on how much risk the firm can carry. It sums that up in one figure, a risk tolerance of $1.4 million for its mid-sized contractor: roughly, a firm with that tolerance would just accept an even bet between winning $1.4 million and losing $700,000. The more risk a firm can carry, the less a policy is worth to it.

At the 4.5 percent target the policy is worth slightly more than it costs. The primer names three changes, any one of which removes the margin: an insurer that wants a return much above 16 percent, a sale through the ordinary commercial channel at about $4,000, or a contractor able to carry twice the risk.

## Twelve runs of the same case

The analysis is a simulation, and every run draws fresh random numbers. The figures used elsewhere come from one run, and for the primer the same case was run eleven more times. Over the twelve runs the premium came out between about $2,870 and $3,190 on an $8 million job (0.036 to 0.040 percent), and the policy's worth between about $2,860 and $3,600 (0.036 to 0.045 percent). So at the target a premium taken from one run is good to within about 5 percent, and a figure for the policy's worth to within about 10 percent.

| Run | Premium | Worth to the contractor | Worth less premium | What $1 of premium is worth |
|---|---|---|---|---|
| 1, the run used for the other figures | $2,963 (0.037 percent) | $3,055 (0.038 percent) | +$92 | $1.03 |
| 2 | $2,988 (0.037 percent) | $3,298 (0.041 percent) | +$310 | $1.10 |
| 3 | $3,021 (0.038 percent) | $3,117 (0.039 percent) | +$96 | $1.03 |
| 4 | $3,103 (0.039 percent) | $3,189 (0.040 percent) | +$86 | $1.03 |
| 5 | $3,050 (0.038 percent) | $3,078 (0.038 percent) | +$28 | $1.01 |
| 6 | $3,135 (0.039 percent) | $3,391 (0.042 percent) | +$257 | $1.08 |
| 7 | $3,187 (0.040 percent) | $3,604 (0.045 percent) | +$417 | $1.13 |
| 8 | $3,108 (0.039 percent) | $3,169 (0.040 percent) | +$61 | $1.02 |
| 9 | $2,993 (0.037 percent) | $3,150 (0.039 percent) | +$157 | $1.05 |
| 10 | $2,944 (0.037 percent) | $3,139 (0.039 percent) | +$195 | $1.07 |
| 11 | $2,868 (0.036 percent) | $2,862 (0.036 percent) | -$6 | $1.00 |
| 12 | $3,013 (0.038 percent) | $3,306 (0.041 percent) | +$292 | $1.10 |
| Average | $3,031 (0.038 percent) | $3,196 (0.040 percent) | +$165 | $1.05 |

Each run uses the same method and assumptions with its own random numbers.

## Who carries the shared bad year

The shared bad year is part of why the margin is thin. It adds about $1,000 to the price of the policy and only about $600 to what the policy is worth to the contractor. With no shared bad year the policy is worth about $2,430 on an $8 million job (0.030 percent) against a premium of about $1,940 (0.024 percent). The primer ran the analysis with three ways of carrying that year, and with every customer on one version of the estimator where the base case has five.

| Who carries the shared bad year | Premium on an $8 million job | Worth to the contractor | What $1 of premium is worth, over twelve runs |
|---|---|---|---|
| The insurer, on its own capital (the base case) | about $2,960 (0.037 percent) | about $3,060 (0.038 percent) | $1.00 to $1.13 |
| A reinsurer takes the worst years | about $2,300 (0.029 percent) | about $3,060 (0.038 percent) | $1.27 to $1.41 |
| The policy has a yearly cap | about $2,020 (0.025 percent) | about $2,730 (0.034 percent) | $1.28 to $1.43 |
| The insurer's own capital, with one version of the estimator and not five | about $3,410 (0.043 percent) | about $3,060 (0.038 percent) | 85 cents to 98 cents |

The primer's reading of the table: the thin margin belongs to one way of carrying the shared year, and it is not a verdict on the policy.

### The reinsurer

In the analysis the reinsurer starts to pay when a year's claims pass the level that one year in 10 reaches, and goes on paying up to the level that one year in 250 reaches. For a book of about 1,000 insured jobs of $8 million each, that is the slice of a year's claims between about $2.8 million and $8.9 million. The reinsurer charges twice what it expects to pay out, about $400,000 a year. The insurer then needs about a fifth of the capital it held before, the premium falls by about a fifth, and the contractor is still paid in full.

The reinsurer's price is an assumption, and the primer says much rides on it. About nine dollars in ten of what this reinsurer pays would be paid in the shared bad years, so it is being asked to carry the one risk in the policy that does not pool, and it may want more than twice its expected payments. No reinsurer has been asked, and nothing was read for the primer on what such a layer costs. So the primer tries other prices.

| The reinsurer charges | Premium on an $8 million job at the target | What $1 of premium is worth, over twelve runs | The policy is worth its cost above a typical miss of |
|---|---|---|---|
| Twice what it expects to pay | about $2,300 (0.029 percent) | $1.27 to $1.41 | below 3.5 percent |
| Three times | about $2,530 (0.032 percent) | $1.16 to $1.30 | about 3.3 percent |
| Four times | about $2,750 (0.034 percent) | $1.07 to $1.21 | about 4.0 percent |
| Five times | about $2,980 (0.037 percent) | 99 cents to $1.13 | about 4.3 percent |
| Six times | about $3,210 (0.040 percent) | 92 cents to $1.06 | about 4.6 percent |

The last column is the average of twelve runs; at three times, the runs put that edge anywhere from 2.0 to 4.1 percent. At three times its expected payments the reinsurer still leaves the policy worth about a fifth more than it costs at the target. At five times it does no better than the insurer's own capital. The primer concludes that the reinsurer earns its place only if it will carry a shared software failure for much less than that.

### The yearly cap

The policy itself can carry a limit. In the analysis the insurer pays out no more in any one year than twice the claims it expects, about $3.1 million on the same book, and in a year that passes the limit every claim is cut in the same proportion. The cut comes in about nine bad years in ten, and across the bad years the policy pays a little over 60 cents on each dollar claimed. The premium falls by about a third, because the insurer needs less than a third of the capital. Over the years the policy pays about a tenth less, and it is worth about a tenth less to the contractor. The cap needs no reinsurer and no guess at a reinsurer's price. Its cost is the part of the bad year that it hands back to the contractor, which is already counted in what the capped policy is worth.

### One version or five

The base case assumes the insurer's customers are spread over five versions of the estimator. In an ordinary year each version leans a little high or low on its own, and across five versions those small leans partly cancel. With every customer on one version they do not. The shared bad year hits every version alike in both cases. Even so, with one version the insurer needs about 40 percent more capital and the premium is about 15 percent higher, so an insurer has a reason to want its book spread across versions, and across vendors.

## The band: how the answer changes with accuracy

For the primer the analysis was run at twelve levels of accuracy, from a typical miss of 2 percent to one of 9 percent. The premium on an $8 million job runs from about $540 at 2 percent to $2,200 at 4 percent, $6,900 at 6 percent and $18,400 at 9 percent.

| Typical miss | On the insurer's own capital | With a reinsurer or a cap |
|---|---|---|
| 2 to 3 percent | $1 of premium is worth about 55 cents | Over twelve runs, 85 cents to $1.42 at a miss of 2 to 2.5 percent |
| 2.5 percent | Premium about $750 (0.009 percent); worth about $410 (0.005 percent); expected payments about $170 a job | With the reinsurer the premium falls to about $350 (0.004 percent). The capped policy would cost about $150 (0.002 percent) and be worth about $170 |
| 4 percent | $1 of premium is worth about $1.00, and 78 cents to $1.00 over twelve runs | Worth more than it costs in every run from 3.5 percent up |
| 4.5 percent, the target | $1 of premium is worth $1.03, and $1.00 to $1.13 over twelve runs | $1.33 with the reinsurer |
| 6 percent | Premium about $6,900 (0.086 percent); worth about $8,500 (0.106 percent) | |
| 9 percent | $1 of premium is worth about $1.55 | |

Below a typical miss of about 4 percent the policy costs more than it is worth on the insurer's own capital. A bot that good rarely needs the policy, and most of the premium pays for the capital held against the shared bad year, which in the analysis runs just as low for an accurate estimator as for a poor one. With the reinsurer, each dollar of premium is worth between about $1.10 and $1.55 across the chart, and a yearly cap gives nearly the same line from 3 percent up. Below 3 percent the payments are so rare that the runs disagree, and the primer says the analysis cannot say.

The insurance is not what ends the band at the top. The bot is. The contractor's yearly gain over estimating by hand falls from about $1.1 million at a typical miss of 2 percent to about $680,000 at the target and to nothing at about 8 percent. Past that point the contractor does better with a careful person. The project's prototype sits far beyond that edge, with a typical miss of about 18 percent against winning bids: at its measured accuracy the premium would be about $188,000 on an $8 million job (2.3 percent), and the contractor in the analysis would do worse than one who estimates by hand, by about 4.7 percent of the work it wins, before paying any premium.

The primer's summary: inside the band is a tool that is good enough to trust on most days and not yet good enough to trust alone. Over the twelve runs the bottom edge on the insurer's own capital fell between 4.0 and 4.5 percent, so the target sits at the edge of the band and not safely inside it. The table of edges, with one assumption changed in each row, is on the page about [what the policy might cost](bp-margin-insurance-pricing.md#what-changes-if-an-assumption-is-wrong).

## What the contractor's case for buying rests on

The primer draws three conditions from the edges. A cap, or a reinsurer at a price well under five times its expected payments, takes most of the shared bad year off the insurer's capital. The vendor sells the policy cheaply. And the contractor is a firm that one bad year can hurt. The three do not stand in for one another: with a reinsurer but an ordinary commercial channel, the policy at the target is worth only about what it costs.

## What the contractor gains

Most of the gain in the analysis comes from cheaper estimating and not from the insurance. With the bot at the 4.5 percent target, the contractor's average yearly profit is higher by about 1.6 percent of the work it wins, roughly $680,000 a year, and between about $640,000 and $750,000 across the twelve runs. The share of years that end in a loss falls from 21 in 100 to 9 in 100. The analysis gives hand estimates a typical miss of 5 percent, so the comparison is between a careful person and a slightly better machine at half the cost.

The policy's own part in those numbers is small. What it adds, the primer says, is harder to count: it puts an outside party's money behind the claim that the machine is that good.
