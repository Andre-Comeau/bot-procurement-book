---
id: bp-insurance-crop-details
title: "Crop insurance in detail: how the government shares an insurer's year, where a policy's numbers come from, and Margin Protection's calendar and yearly record"
type: evidence
status: draft
summary: >
  Details of United States crop insurance that the book's insurance primer gives in its second part and that
  the main page on the crop model has no room for. The government shares each insurance company's year by
  bands: a company keeps $29 of a $30 gain and bears about $34 of a $100 loss. The prices in a crop policy are
  averages of futures prices over a set month, and only the first two kinds of policy use the farm's own
  harvest. A Margin Protection policy on the 2025 corn crop ran about 21 months from purchase to payment. From
  2018 to 2025 the plan paid between 13 cents and $1.50 in claims for each dollar of premium.
updated: 2026-12-13
audience: [insurers, actuaries, AI vendors, researchers]
questions:
  - How does the United States government share gains and losses with crop insurance companies?
  - What does the Standard Reinsurance Agreement leave with a crop insurance company in a good year and in a bad year?
  - Which prices does a crop insurance policy use, and when are they set?
  - How long does a Margin Protection policy take from purchase to payment?
  - How much did Margin Protection take in and pay out in each year?
  - What does basis risk look like across the farms of one county?
related:
  - {id: bp-insurance-crop-model, relation: part-of}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-margin-insurance-worth, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 2, 'Crop insurance'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "USDA Risk Management Agency: the Standard Reinsurance Agreement for the 2027 reinsurance year (the bands of its Commercial Fund in most states); the Summary of Business by insurance plan; the Margin Price Provisions for corn; the Margin Protection handbook (July 2024); and the Coarse Grains Crop Provisions, for the yield and revenue examples. The primer marks them read in full or in part by a research agent and says the tables were hard for a machine to read"}
  - {title: "Coble and others, 'A Comprehensive Review of the RMA APH and COMBO Rating Methodology', 2010. The primer marks it read in part"}
book: [ai-insurance-primer.md]
terms: [Basis risk, Index, Futures price, Reinsurer, Trigger, Margin Protection, Loss ratio, Deductible]
---

# Crop insurance in detail: how the government shares an insurer's year, where a policy's numbers come from, and Margin Protection's calendar and yearly record

> From the book's insurance primer, Part 2. This page holds the detail behind [the page on the crop model](bp-insurance-crop-model.md), which gives the program, the three kinds of policy, the worked example and the lessons. Every figure here is the primer's, taken from the sources it names. None was read again for this edition.

## In short

- **The government shares each company's year by bands.** In most states a company keeps $29 of a $30 gain, bears about $34 of a $100 loss, and loses $39 for each $100 of premium it kept in a year when claims run to two and a half times the premium.
- **The prices are published averages.** For corn in the main growing states, the price before planting is the average of a futures price over February and the harvest price is the average of the same futures price over October.
- **Only two of the three kinds of policy use the farm's own harvest.** Margin Protection asks the farm for its acres and nothing else.
- **Margin Protection is slow.** A policy on the 2025 corn crop was bought by 30 September 2024 and paid in July 2026.
- **Its record is uneven.** Four quiet years, two years of large premiums, one losing year in 2024 and a small year in 2025.
- **Basis risk runs both ways.** In the primer's made-up county, 33 of 70 farms lost more than they were paid in the bad year, and 21 of 70 ended below the trigger in a year when nobody was paid.

## Why the primer studies crops

The primer opens its second part by saying that a crop is a poor risk when measured against the six tests of insurability ([how an insurer prices a risk](bp-insurance-how-it-prices.md)). A drought hits every farm in a region in the same summer, the farmer knows the land better than any insurer does, and the size of the harvest depends partly on the farmer's own work. The United States insures crops and pasture on more than 540 million acres all the same. The primer says the program is worth a close look because an AI product raises the same three problems. It describes the program and then follows one policy in it, Margin Protection, which insures a profit margin and pays on published numbers.

## How the government shares a company's year

The government is the crop insurance companies' reinsurer. A company keeps part of the risk on its policies and passes the rest to the government, and the two share the year's result by a set of bands. The primer draws the bands in a chart whose source is the Risk Management Agency's Standard Reinsurance Agreement for the 2027 reinsurance year. The bands are those of the agreement's Commercial Fund in most states. The chart plots a company's gain or loss for each $100 of premium it keeps, as the year's claims run from zero to $250 for each $100 of premium.

| The year's claims for each $100 of premium kept | The whole result, with no reinsurer | What the company keeps under the agreement |
|---|---|---|
| $0 | A gain of $100 | A gain of about $43 |
| $70 | A gain of $30 | A gain of $29 |
| $100 | Nothing | Nothing |
| $200 | A loss of $100 | A loss of $34, about a third |
| $250 | A loss of $150 | A loss of $39 |

The gap between the two columns is the government's share. The chart marks the company's share of each extra dollar by band: 5 percent, 40 percent and 97.5 percent of gains, and 42.5 percent, 20 percent and 5 percent of losses. On this edition's reading of the chart and of the examples, the 97.5 percent applies to a modest gain, where the company keeps $29 of $30, and the smaller shares apply to larger gains. The 42.5 percent applies to the first part of a loss, and the smaller shares to the rest. The primer's own summary is that in most states a company keeps nearly all of a modest gain, that in a bad year the government takes more than half of the loss, and that beyond a certain point the government takes all of it.

The primer calls this "the reinsurance of Part 1 at its most generous" and says it is why private companies will take on a risk that arrives all at once. An AI policy has no such partner. The project's insurance analysis prices a private reinsurer in the government's place, and that layer has to be paid for out of the premium ([is margin insurance worth buying](bp-margin-insurance-worth.md)).

## Where a crop policy's numbers come from

The primer says that where the numbers come from matters more than the arithmetic. It describes three kinds of policy: yield, the oldest kind; revenue, the most popular kind; and margin, the newest.

| Kind of policy | What it protects | Numbers from the farm | Published numbers |
|---|---|---|---|
| Yield Protection | Bushels | Its harvest and its past yields | A price fixed before planting |
| Revenue Protection | Bushels multiplied by price | Its harvest and its past yields | Futures prices before planting and at harvest |
| Margin Protection | Revenue minus costs | Only its acres | The county's yield, and futures prices for the crop, fuel and fertilizer |

The prices are public. They are futures prices, the prices that traders agree on an exchange today for corn to be delivered later. For corn in the main growing states, the price before planting is the average of a futures price over February, and the harvest price is the average of the same futures price over October. No farmer can move either one.

The bushels are another matter. In the first two kinds they are the farm's own. The guarantee is built from four to ten years of the farm's records. After a loss the farmer must tell the agent within 72 hours, and an adjuster comes out to check the field. The last row of the table is the unusual one, because Margin Protection asks the farm for nothing but the number of acres.

For revenue policies the agency also needs a measure of how far the price of corn could move between February and October. The primer says the agency takes the options market's own estimate, reads it in the last week of February and feeds it into the premium.

## Margin Protection's calendar

The primer's timeline follows a policy on the 2025 corn crop. Its sources are the agency's Margin Price Provisions for corn and its Margin Protection handbook.

1. **Mid-August to mid-September 2024.** Prices for the crop, fuel and fertilizer are set from futures markets.
2. **30 September 2024.** The last day to buy, about seven months before planting.
3. **April 2025.** Fuel and fertilizer prices are read again.
4. **Spring to autumn 2025.** The crop is in the field.
5. **October 2025.** The harvest price of corn is set.
6. **June 2026.** County yields are published. The county's final yield is due by 16 June 2026.
7. **July 2026.** Any payment follows within 30 days.

That is about 21 months from the purchase to the payment.

## Margin Protection's record, year by year

The primer charts the plan's premiums and claims for the crop years 2018 to 2025, from the agency's Summary of Business by insurance plan. Premiums include the government's share.

| Crop year | Premiums | Claims paid | Claims for each dollar of premium |
|---|---|---|---|
| 2018 to 2021 | $66 million to $76 million a year | $9 million to $14 million a year | 14, 20, 13 and 15 cents |
| 2022 | $213 million | $124 million | 58 cents |
| 2023 | $312 million | $173 million | 55 cents |
| 2024 | $232 million | $347 million | $1.50 |
| 2025 | $97 million | $21 million | 22 cents |

Over its first ten years, 2016 to 2025, the plan took in $1,135 million of premium and paid $709 million in claims, which is 62 cents for each dollar of premium. The one losing year was 2024, when crop prices fell. What the primer draws from the record is on [the page on the crop model](bp-insurance-crop-model.md): the feared event, a jump in fertilizer prices, was not the costly one; buyers chased the last shock; and the subsidy counted for more than the design.

## Basis risk in a picture

Basis risk is the mismatch between what a policy pays on published numbers and what the policyholder actually lost. The primer shows it with two rows of 70 dots. Each dot is one farm, placed by how far its own margin ended below the policy's trigger. The farms are made up, and the payment is the $28.75 an acre of the government's worked example.

- **In the county's bad year** every insured acre is paid $28.75, and 33 of the 70 farms lost more than they were paid.
- **In the county's normal year** nobody is paid, and 21 of the 70 farms still ended below the trigger.

The mismatch runs both ways. In the county's bad year, the farms that did well were paid all the same.

## What the detail means for an AI policy

The primer reduces Margin Protection to five moves ([the crop model](bp-insurance-crop-model.md)) and adds where they apply: an AI policy can be built the same way wherever there is one published number for how the AI was expected to perform and another for how it did. In the book's worked example the county's expected margin becomes a published reference price for the job, and the deductible becomes the first 5 percent of the contract price ([the premium arithmetic](bp-margin-insurance-premium-arithmetic.md)).

Three details on this page bear on that design. The calendar shows that a policy that pays on published numbers has to wait for the numbers, which for corn means about 21 months. The record shows that eight years hold one losing year and that the losing year was not the one buyers feared. And the made-up county shows what a buyer accepts with a published trigger: a payment that can be too small in a bad year and absent in a year that was bad only for that buyer.
