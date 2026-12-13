---
id: bp-insurance-crop-model
title: "Crop insurance as the model for insuring a business result: Margin Protection and basis risk"
type: evidence
status: draft
summary: >
  United States crop insurance is the working program that the project's margin insurance borrows from. It
  insures a result the farmer partly controls, by fixing what is expected in advance, paying on published
  numbers that neither side can move, and leaving the first slice of any loss with the farmer. The price of
  paying on published numbers is basis risk: a farm can lose and be paid nothing, and a farm that did well can
  be paid. Its Margin Protection plan, which pays on a county's yield and on futures prices, paid 62 cents
  in claims for each dollar of premium over its first ten years, and few farmers buy a policy that pays on
  county numbers alone.
updated: 2026-12-13
audience: [insurers, actuaries, AI vendors, researchers, bidders]
questions:
  - How does United States crop insurance work?
  - What is basis risk?
  - What is an index insurance policy, and why do insurers use one?
  - What does Margin Protection crop insurance pay on?
  - What can AI insurance learn from crop insurance?
related:
  - {id: bp-margin-insurance, relation: supports}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-glossary-insurance, relation: see-also}
  - {id: bp-margin-insurance-premium-arithmetic, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
  - {id: bp-insurance-crop-details, relation: has-part}
sources:
  - {title: "USDA Risk Management Agency: the Margin Protection policy handbook (July 2024), fact sheet and questions and answers; the Margin Price Provisions for corn; the Coarse Grains Crop Provisions; the Standard Reinsurance Agreement for 2027; the Summary of Business reports; and the table 'Crop Year Government Cost of Federal Crop Insurance Program' of March 2024. The primer marks them read in full or in part by a research agent; the columns of the cost table were worked out by arithmetic and checked row by row"}
  - {title: "Congressional Research Service, 'Federal Crop Insurance: A Primer', report R46686, 2021. The primer marks it read in full"}
  - {title: "U.S. Government Accountability Office, 'Crop Insurance: Update on Opportunities to Reduce Program Costs', GAO-24-106086, 2023. The primer marks it read in part"}
  - {title: "USDA Economic Research Service, 'Crop Insurance at a Glance', 2025. The primer marks it read in full"}
  - {title: "Swanson and others, 'Margin Protection: Description and a Review of Experience', farmdoc daily, University of Illinois, 30 August 2022. The primer marks it read in full; the Mercer County case comes from it"}
  - {title: "Watts and Associates, 'Margin Protection Overview, 2025 Crop Year'. The primer marks it read in full"}
  - {title: "Skees, Black and Barnett, 'Designing and Rating an Area Yield Crop Insurance Contract', American Journal of Agricultural Economics, 1997. The primer marks it read in full; Halcrow's paper of 1949 is known through it and was not read"}
  - {title: "Hazell and others, 'The Potential for Scale and Sustainability in Weather Index Insurance', IFAD and the World Food Programme, 2010. The primer marks it read in part; the definition of basis risk comes from it"}
  - {title: "Coble and others, 'A Comprehensive Review of the RMA APH and COMBO Rating Methodology', 2010. The primer marks it read in part"}
book: [ai-insurance-primer.md, insuring-the-bidders-margin.md, insuring-an-ai-estimator.md]
terms: [Basis risk, Index, Moral hazard, Adverse selection, Deductible, Reinsurer, Trigger]
---

# Crop insurance as the model for insuring a business result: Margin Protection and basis risk

> The book's insurance primer, Part 2. The United States insures crops on more than 540 million acres, and the program fails the "not all at once" test of insurability and exists anyway. The reinsurance bands, the plan's calendar and its record year by year are on [a page of detail](bp-insurance-crop-details.md).

## In short

- **A crop is a hard risk.** A drought hits every farm in a region in the same summer, so losses arrive together; the farmer knows the land better than the insurer; and the size of the harvest depends partly on the farmer's own work.
- **The program works because a government stands behind it.** It writes the policies, sets every price, pays most of each premium, and acts as the insurers' reinsurer.
- **Three kinds of policy insure more of the farmer's result each step:** yield (bushels), revenue (bushels times price) and margin (revenue minus costs).
- **Margin Protection pays on published numbers.** It asks the farm for its acres and nothing else: the county's yield and futures prices for the crop, fuel and fertilizer decide the payment, and every insured acre in the county is paid the same.
- **The price of that is basis risk:** a farm can lose with no payment and be paid without losing. Farmers buy county-number policies mostly as a top-up.
- **Five moves carry over to an AI product:** fix what is expected in advance from numbers anyone can check; set a trigger a fixed distance below it; work the result out again from published numbers when the period ends; pay the gap below the trigger up to a limit; and never open the customer's own books.

## The program

Federal crop insurance is a partnership of four. The **farmer** buys a policy for each crop and pays part of the premium. A private **agent** sells it. A private **insurance company** issues it and pays the claims; fourteen companies were approved to do so in 2023. The **government** writes the policies and sets every price, through the Risk Management Agency of the Department of Agriculture, and pays most of the bill. The companies cannot compete on price. In the words of the Congressional Research Service they "cannot compete by offering different premium pricing", so they compete on service.

In 2024 the program insured $192 billion of crops and pasture on 542 million acres. Premiums came to $17.3 billion, and taxpayers paid $10.4 billion of that, which is 60 cents of each premium dollar. Over the ten crop years 2014 to 2023, premiums came to $123 billion, of which farmers paid $46 billion and taxpayers $76 billion. Claims paid to farmers were $99 billion, so as a group farmers got back a little more than $2 for each $1 they put in. The insurance companies kept $19 billion as their gain, $4 billion went back to the government, and taxpayers paid $17 billion on top of the premiums for the companies and their agents to sell and service the policies. Since 1997 claims have averaged 85 cents for each dollar of premium, because the law tells the agency to set premiums that are expected to cover the claims.

The government is also the companies' reinsurer. A company keeps part of the risk on its policies and passes the rest to the government, and the two share the year's result by a set of bands. In most states a company keeps nearly all of a modest gain, in a bad year the government takes more than half of the loss, and beyond a certain point it takes all of it. The government's target is that companies earn 14.5 percent on the premiums they keep. From 2011 to 2022 they averaged 16.8 percent and lost money in one year of twelve, the drought year of 2012. The Government Accountability Office puts a market rate of return at 10.2 percent.

The lesson for AI insurance is that crop insurance fails the "not all at once" test and exists anyway, because a government acts as reinsurer and pays most of the premium. The primer found nobody playing that part for AI, so an AI policy has to cover its claims, its costs and its owners' return out of what the customer pays ([how an insurer prices an AI's errors](bp-insurance-how-it-prices.md)).

## Three things a crop policy can insure

- **Yield** insures bushels. In the government's example a farmer has 50 acres of corn and a guarantee of 115 bushels an acre, 5,750 bushels, at a price fixed before planting of $4.58. The farm harvests 5,000 bushels, and the policy pays for the missing 750 at $4.58, which is $3,435.
- **Revenue** insures bushels multiplied by price. The same farm's guarantee is worth $26,335 at the price fixed before planting. By harvest the price has slipped to $4.53, so the 5,000 bushels are worth $22,650, and the policy pays the gap of $3,685. In 2025 Revenue Protection covered about 215 million acres and Yield Protection about 16 million.
- **Margin** insures revenue minus costs. A farm can bring in a full crop at a fair price and still lose money in a year when fertilizer doubles. Margin Protection has been sold since 2016.

The prices are public futures prices, agreed on an exchange today for goods to be delivered later, and no farmer can move them. The bushels in the first two kinds are the farm's own, built from four to ten years of its records, and after a loss an adjuster checks the field. Margin Protection asks the farm for nothing but its acres.

The same ladder exists for AI. A policy can insure the output itself, such as the share of answers that are wrong. It can insure the money lost when an answer is wrong. Or it can insure a business result, such as the profit on work the AI priced. Each step up is closer to what the customer cares about, and each step mixes in more causes that are not the AI's doing. A contractor's risk is a margin, the contract price minus the cost of doing the work, which is why the project borrowed from the third kind.

## Margin Protection, step by step

The government publishes a worked example for one acre of corn, and the numbers below come from it. The yield in it is the average for the whole county, not the yield of the insured farm.

1. **Before the sale, the government publishes the county's numbers.** The county is expected to yield 150 bushels an acre and the futures price of corn is $4.00, so expected revenue is $600.00. The cost allowance is 7.5 gallons of diesel at $3.50, 150 pounds of nitrogen fertilizer at $1.00 and a fixed $300.00 for everything else. That makes $476.25 and leaves an expected margin of $123.75.
2. **The farmer picks a coverage level.** At 90 percent the deductible is 10 percent of expected revenue, $60.00. Taking it from the expected margin leaves the trigger margin, $63.75.
3. **The farmer pays the premium:** $30.00 an acre, of which the government pays 44 percent and the farmer $16.80.
4. **After harvest the sum is done again with the final numbers.** The county yielded 130 bushels and corn finished at $4.25, so revenue was $552.50. Diesel had risen to $4.00 and nitrogen to $1.25, so the cost was $517.50 and the margin $35.00.
5. **The policy pays the gap below the trigger:** $63.75 less $35.00, or $28.75 an acre. On 500 acres that is $14,375, against a premium of $15,000 of which the farmer paid $8,400.

The five steps leave out the farm. Nobody asks what this farmer harvested or paid for fuel; even the amounts of fuel and fertilizer are set by a formula from the county's expected yield. One of the firms behind the plan puts it directly, as the primer quotes it: the plan "does not measure any individual grower's actual costs". Every insured acre in the county is paid the same $28.75. Only some of the costs can move: fuel, fertilizer and interest are priced again in the spring, while seed, machinery and chemicals are a fixed allowance and can never cause a payment.

The plan is also slow. A farmer insuring the 2025 corn crop had to buy by 30 September 2024, about seven months before planting, and the county's final yield is due by 16 June 2026, with any payment within 30 days of that. That is about 21 months from the purchase to the payment.

In Mercer County, Illinois, the policy's cost figure for the 2021 corn crop rose by $46.03 an acre between the autumn of 2020 and April 2021, and the county's yield came in at 207.0 bushels against 210.8 expected. Corn rose from $3.82 to $5.37 a bushel, which most farmers' policies absorbed by resetting expected revenue. After the deductible the policy paid $9.84 an acre. Economists at the University of Illinois looked at the four years from 2018 to 2021: the premium for that policy averaged $48.08 an acre and the payment averaged $7.45.

## Why the county and not the farm

Paying on the county's numbers is a blunt instrument, and it cures three old problems. One farmer cannot change a county's yield or a futures price, so being insured changes nothing about how the farm is run: no **moral hazard**. Everyone in the county is offered the same deal, so knowing your own land better than the insurer buys no advantage: no **adverse selection**. And nobody visits the farm, so there is no loss to inspect and no adjuster to send. The idea is old: in 1949 the economist Harold Halcrow proposed insuring the yield of an area in place of the yield of a farm, and the United States first sold such a policy in 1993.

The price of the cure is **basis risk**, which a guide from two United Nations agencies defines as "the potential mismatch between the index-triggered payouts and the actual losses suffered by the policy holder". An **index** is the published number that sets off the payment. The county can have a normal year while your own farm has a terrible one, and then the policy pays you nothing; in the county's bad year, a farm that did well is paid all the same. The Risk Management Agency's own answer on Margin Protection says the same.

{{cite: insurance-area-margin}}

Farmers have shown what they think of the trade. In 2025 the policies that pay on county numbers alone, Margin Protection among them, covered fewer than 3 million acres, while Revenue Protection, which pays on the farm's own harvest, covered about 215 million. County numbers are far more popular as a top-up: add-on policies that use them to cover only the top slice of a loss were bought for more than 60 million acres in the same year. One reading in the primer is that farmers will accept a blunt trigger for the top slice of their risk and want their own numbers for the bulk of it.

Every AI policy has to pick a place on this line. It can pay on the customer's actual loss, which fits the loss closely but needs somebody to inspect each claim and lets the customer's conduct affect the result. Or it can pay on a measurement the customer cannot move, such as the AI's error rate on an agreed test, which is cheap to run and hard to game and leaves basis risk with the customer. Performance guarantees sit near the second end ([who insures AI today](bp-insurance-who-insures-ai.md)). The project's margin insurance measures the bot's error against a published reference price that no contractor controls, so a contractor whose costs run high for its own reasons is not paid for that; it accepts basis risk on purpose ([margin insurance](bp-margin-insurance.md)).

## How the plan is priced, and what its record shows

Crop prices are set by the government from long records. For the farm-level policies the starting point is each county's history of claims, which goes back to 1975 for most crops. A review written for the agency in 2010 describes two rules that stop one bad year from setting the price: a county's worst years are capped and the excess is spread across its state, and a farmer's rate cannot rise by more than 20 percent from one year to the next. The risk in the price of the crop is read from the market: for revenue policies the agency takes the options market's own estimate of how far the price of corn could move between February and October. The target is that premiums match expected claims, with nothing added for the cost of selling and servicing.

Over its first ten years, 2016 to 2025, Margin Protection took in $1,135 million of premium and paid $709 million in claims, 62 cents for each dollar of premium. Farmers paid about 56 cents of each premium dollar themselves, so as a group they got back about $1.12 for each dollar of their own. The record holds three lessons.

- **The feared event was not the costly one.** Fertilizer prices jumped before the 2022 crop, and the plan still paid only 58 cents for each dollar of premium that year, in part because the price of corn rose as well. The one losing year was 2024, when crop prices fell and claims of $347 million passed premiums of $232 million.
- **Buyers chased the last shock.** The number of policies nearly doubled for 2022, from about 5,300 to about 9,700, after fertilizer prices had already jumped.
- **The subsidy counted for more than the design.** Policies fell by half for 2025 and by three quarters again for 2026, when a rival add-on arrived with 80 percent of its premium paid by the government. Margin Protection's share was still about 44 percent. The timing fits, though no source the primer read says that one caused the other.

Three lessons carry over to AI. A price needs a record: crop insurers have fifty years of claims where an AI insurer has a test set ([how an AI's error is measured](bp-insurance-measuring-error.md)). A policy that pays on published numbers is cheap to run, because there is no claim to inspect. And a policy with no subsidy has to pay its own way, so its premium must cover the claims, the costs and a return on the insurer's capital. The insurer in the project's insurance analysis has no government partner and is asked to earn at least 15 percent a year on its capital; the crop companies' 14.5 percent is measured against premiums, a different benchmark, so the two figures should not be set side by side.
