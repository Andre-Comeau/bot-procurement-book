# AI insurance: a primer

*How insurance works, and how it could cover an AI product*

A companion to *Bot Procurement*. It is a standalone primer and can be read on its own. Its Part 4, the worked example, is summed up in the book's [Appendix H](app-h-ai-insurance-primer.md), and chapters 2 and 12, [insuring the bidder's margin](06e-the-underwriters-chapter.md) and [the insurers](06f-the-insurers.md), make the book's argument from it.

An illustrated primer. The worked example is an AI estimator that prices construction bids. Version 0.7, 29 November 2026.

## Start here

Insurance is older than most of the things it protects. Lloyd's of London was insuring ships more than three hundred years ago, and the idea has since been stretched over houses, crops, satellites and the legs of footballers. The newest stretch is software that makes decisions. An AI product can now read an X-ray, approve a loan, answer a customer or price a construction bid. When it gets one of those wrong, somebody loses money. This primer asks whether that loss can be insured, and how an insurer would go about it.

It is written for readers who have never thought about insurance beyond renewing a policy. Underwriters will find it elementary. It has four parts.

1. **How insurance works.** The handful of ideas every policy is built from, seen from the insurer's side of the table.
2. **Crop insurance.** A working example of a policy that insures a business result the customer partly controls, and that pays on published numbers.
3. **Insuring an AI product.** Who insures AI today, how an AI's errors are measured, why they travel together, and how a test record becomes a price.
4. **One example from start to finish.** An AI estimator prices an $8 million construction bid, and we build the insurance policy that would stand behind it.

The ideas apply to any AI product. One example runs through the whole primer so the ideas have something to stand on. It is an AI estimator, a program that reads the drawings for a construction job and works out the price a contractor should bid. The primer also calls it the bot. It makes a good example for two reasons. Its mistakes are counted in dollars. And a contractor who bids too low still has to build the job.

**The short answer.** An AI product's mistakes can be insured when four things hold. Its error has been measured on a fair test. The policy pays on numbers that neither the customer nor the insurer can move. The customer keeps the first part of any loss. And the insurer has the money to survive the day the AI is wrong for all of its customers at once. Insurers already sell policies of this kind for some AI products. Nobody sells one for an estimator's bid price today, as far as this project has found. Part 4 shows what it would take. In this project's analysis the policy costs about $3,000 on an $8 million job, which is 0.037% of the contract, once the estimator reaches its accuracy target. Whether it is worth that to the contractor turns out to depend on how accurate the estimator is, and on who carries the bad day that all of its customers share. The project's own prototype is still far from that target.

Readers in a hurry will find the whole argument in ten lines at the end of Part 4.

A note on the numbers. Every figure here is one of three things. It is a published number, with its source listed at the end. Or it comes from this project's own analysis or test record, and says so. Or it is an illustration, and says so. Dollar amounts are US dollars.

## Part 1: How insurance works

### A small certain cost for a large uncertain one

Say your house would cost $200,000 to rebuild, and that in any year one house in 200 like it burns down. These are round numbers chosen to make the arithmetic easy. Most years nothing happens. One year in 200 you lose $200,000, which for most households is everything.

Averaged over a very long time, fire costs you $1,000 a year, which is $200,000 divided by 200. That average is called the **expected loss**. Nobody lives the average. You either lose nothing or you lose the house.

An insurer offers a swap. You pay about $1,500 every year, called a **premium**, and the insurer pays for the house if it burns. You have agreed to pay $500 a year more than the fire costs you on average, on purpose, every year.

Why would a sensible person do that? Because losing the house hurts far more than 200 times as much as losing $1,000. A family can absorb a $1,500 bill. It cannot absorb a $200,000 one. Economists call this **risk aversion**, and it is why insurance exists. People will pay more than a risk costs on average to be rid of its worst case.

So an insurance policy is a trade. You swap a small certain cost for protection from a large uncertain one. The rest of this primer is detail about how that swap is priced, and how the insurer survives making it thousands of times.

> **For an AI product.** The same trade is on offer to any business that relies on an AI's output. Most days the output is fine. Now and then it is wrong in a way that costs real money, and the business would sooner pay a small known amount than carry that day alone.
>
> **In the worked example.** A contractor lets an AI estimator price an $8 million job. Most bids come out close to the right number. One that comes out $800,000 too low, which is 10% of the contract, can cost a mid-sized contractor much of a year's profit, and the contractor still has to build the job.

### Why a pool is predictable when one house is not

The insurer is not braver than you are. It has a different problem. You own one house. It insures a million of them.

With a million houses and a one-in-200 chance each, the insurer expects about 5,000 fires a year. Some years there will be 4,900 and some years 5,100. There will essentially never be 4,000 or 6,000. What is a gamble for each owner is close to a budget line for the insurer.

![Four rows of dots. Each dot is one simulated year, placed by the cost of fires per house in that year. For a single house, 199 dots sit at zero and one sits far to the right at $200,000. For a pool of 100 houses the dots are scattered widely. For 10,000 houses they bunch around $1,000. For a million houses they collapse into a tight cluster at $1,000.](../images/ai-insurance/pooling.png)

*Each dot is one simulated year. The chance of fire and the cost of a house are the round numbers used above.*

This is the **law of large numbers**, and it is the engine of all insurance. The bigger the pool, the closer each year's cost per house comes to the $1,000 average. The insurer has not removed the risk. It has collected so many small risks that their ups and downs cancel.

It works on one condition. The fires have to be **independent**, meaning that one house burning tells you nothing about whether the next one burns. A million houses scattered across a continent pass that test. A million houses on one hillside in wildfire country do not.

> **For an AI product.** Keep the hillside in mind. A million customers who all use the same AI model are not a million independent risks. When the model has a flaw, every customer has it on the same day. This is the condition AI products strain the most, and Part 3 comes back to it.

### Where the premium goes

You paid $1,500 for a risk that costs $1,000 on average. Where did the other $500 go?

A premium has three jobs. It pays the claims. It pays the cost of running an insurance company, which means the people who sell policies, the people who settle claims and the office they sit in. And it leaves something for the owners who put up the company's money.

American insurers publish their accounts in enough detail to see the split. In 2025, a good year, every $100 of premium for property and casualty insurance went like this. $58 paid claims and $9 paid the cost of settling them. $26 paid for sales and running the company, and $7 was left over. In 2017, a year of three large hurricanes, claims and costs came to $104 for every $100 of premium.

![Two horizontal bars, each showing where $100 of premium went. In 2025: $58 claims, $9 settling claims, $26 sales and running costs, and $7 left over. In 2017 the bar runs past the $100 line: $76 claims paid and settled and $28 costs, so $4 more was paid out than came in.](../images/ai-insurance/premium-dollar.png)

*United States property and casualty insurers, all companies together. Source: National Association of Insurance Commissioners, 2025 annual industry report.*

Two ratios sum up an insurer's year. The **loss ratio** is the share of premium paid out in claims, including the cost of settling them. It was 67% in 2025. The **combined ratio** adds the running costs. It was 93% in 2025 and 104% in 2017. A combined ratio under 100% means the insurer made money on insurance itself. Over 100% means it did not.

The gap between the premium and the expected claims is called the **loading**. In the house example the loading is $500 on top of $1,000 of expected claims. It is not a rip-off. It is the price of the service, and a policy with no loading could not exist.

> **For an AI product.** The premium for an AI product has the same three jobs. What changes is how hard it is to know the first number. A fire insurer has centuries of fires to count. An insurer of an AI product may have a few thousand test results and no claims history at all, which makes the test record the most valuable document in the room.

### Sharing the loss

No insurer wants to pay for everything, and you would not want to pay for a policy that did. Three dials split a loss between you and the insurer.

- The **deductible** is the first part of any loss, and you pay it yourself. With a $5,000 deductible, a $3,000 loss is yours alone.
- The **share**, which insurers call coinsurance, splits what is left. If the policy pays 80%, you pay the other 20% of everything above the deductible.
- The **limit** is the most the policy will ever pay.

![A chart of who pays as a loss grows from zero to $60,000. Below the $5,000 deductible the customer pays everything. Above it the insurer pays 80% of each further dollar. At a loss of $45,000 the insurer's payment reaches its $32,000 limit and stays flat, and the customer pays the rest.](../images/ai-insurance/policy-dials.png)

*A made-up policy with a $5,000 deductible, an 80% share and a $32,000 limit.*

Take a $25,000 loss on the policy in the figure. You pay the first $5,000. The remaining $20,000 is split, so the insurer pays $16,000 and you pay $4,000. You carry $9,000 in all.

The dials are there for two reasons. The first is cost. Small losses are frequent and expensive to process, so a deductible takes them off the insurer's desk and the premium falls. The second is behaviour. A person who is fully insured has less reason to be careful, a problem insurers call **moral hazard**. The dials keep the customer's own money in the game, so the customer still locks the door.

There is a tidy piece of theory behind this. Kenneth Arrow showed in 1963 that when a premium carries a loading, the best policy for the customer is full coverage above a deductible. Jan Mossin showed in 1968 that with a loading it is never rational to insure everything. Keeping some of the risk is not a flaw in a policy. It is the efficient design.

A second problem has a similar name and is quite different. **Adverse selection** means the people keenest to buy a policy are the ones most likely to claim. An insurer that charges everyone the same price ends up with the worst risks. Its defence is to ask questions before it sells, and to price each customer on the answers.

> **For an AI product.** The policies described in Part 3 use the same three dials. The deductible is usually an error rate the customer agrees to live with, and the insurer pays only when the AI does worse than that. The questions asked before the sale are a test of the AI itself.
>
> **In the worked example.** The design this project has been testing leaves the first 5% of the contract price with the contractor and pays 80% of any shortfall beyond that. It stops when a bid is more than 15% below a published reference price, because a bid that far out goes to a person and is not insured. On an $8 million job the contractor keeps the first $400,000, and the most the policy can pay is about $810,000.

### The insurer's side of the table

From the customer's chair, insurance can look like a machine for collecting premiums. From the insurer's chair it looks more like a narrow ledge.

**A thin business.** Over the ten years to 2025, American property and casualty insurers kept between minus $4 and plus $7 of every $100 of premium once claims and costs were paid. In four of those ten years they paid out more than they took in.

![A bar chart of what United States property and casualty insurers had left from each $100 of premium after claims and costs, 2016 to 2025. Four years are below zero, the worst being minus $3.90 in 2017, the year of Hurricanes Harvey, Irma and Maria. Most other years are between plus $0.40 and plus $1.30. The last two years are the best, plus $3.10 in 2024 and plus $7.10 in 2025.](../images/ai-insurance/ten-years.png)

*Source: National Association of Insurance Commissioners, 2025 annual industry report.*

They stay in business because of timing. An insurer collects premiums first and pays claims later, sometimes years later, and it invests the money in between. In 2025 the industry earned about $89 billion from its investments, more than the $69 billion it made from insurance itself.

**Losses that arrive together.** The law of large numbers has a weak spot. Put all your insured houses on one coast and a single storm can hit a tenth of them in an afternoon. The pool no longer averages anything out.

![Two rows of dots, each dot one simulated year for a pool of 10,000 houses with the same fair cost of $1,000 a house. Scattered houses, where fires come one at a time, cluster tightly around $1,000. Houses on one coastline show 190 years in 200 with no loss at all and 10 years in 200 with a loss of $20,000 a house, which is $200 million for the pool.](../images/ai-insurance/together.png)

*A simulation with made-up numbers.*

Insurers call this **correlated risk**, or systemic risk when it reaches a whole market. It is why an ordinary home policy leaves out floods and wars. It is also why an insurer cares where its customers are, and not only how many of them it has.

**Capital.** Premiums are set to pay for the average year. Something else has to pay for the bad year, and that something is **capital**: money the insurer's owners put up and leave there in case. European rules ask an insurer to hold enough to survive a year so bad it should come round once in 200.

![A curve showing how likely each level of yearly claims is at a made-up insurer. Most years land near the average of $63 million, which the premiums are set to pay. A long thin tail runs to the right. The one-in-200 year is marked at $134 million. The gap between the two, $71 million, is labelled as capital: the owners' money, held so the bad year can still be paid.](../images/ai-insurance/capital.png)

*A made-up insurer. One year in 15, a shared problem adds to its claims.*

Capital is not free. Its owners could have put the money somewhere else, so they expect a return for leaving it at risk, and that return is paid out of the premium. If the owners in the figure want 15% a year on their $71 million, the premiums have to carry about $11 million a year for that alone. For a risk with a rare and very bad year, the cost of capital can be the largest part of the loading.

**Reinsurance.** Insurers buy insurance too. A **reinsurer** takes a slice of an insurer's risk in return for a slice of its premium, usually the slice above some very bad level. It is how a small insurer in Texas survives a hurricane. Part of the bill lands in Munich, Zurich or Bermuda, on companies that hold hurricanes, earthquakes and satellites in one very large pool. Reinsurers matter to this story because the company that has insured AI products the longest, Munich Re, is one of them. Part 4 tries a reinsurer on the worked example.

**The return an insurer needs.** Across the American industry the owners earned about 8% a year on their money over those ten years, in a range from 4% to 15%. A new and untested line of business has to promise more than the established ones, or nobody would bother opening it. This primer uses 15% a year after tax as the least an insurer would accept, and treats that as a floor. The markets that specialize in unusual risks report more. Lloyd's of London earned 22% on its capital in 2025.

> **For an AI product.** An AI product is the coastline in the figure. One model serves every customer, so a flaw in the model is a loss for all of them on the same day. That shared bad day decides how much capital the insurer has to hold, and so it decides a large part of the price. Part 3 shows how the shared error is measured. Part 4 shows what it costs in the worked example.

### What makes a risk insurable

An **underwriter** is the person at an insurer who decides which risks to take and at what price. Underwriters carry a checklist in their heads. The textbook version has six tests.

| The test | What it asks | A house fire |
| --- | --- | --- |
| Many similar risks | Is there a pool for the law of large numbers to work on? | Yes. Millions of houses. |
| Accidental | Is the loss outside the customer's control? | Mostly. Arson by the owner is not paid. |
| Measurable | Can everyone agree that a loss happened, and how big it was? | Yes. A burned house is hard to argue with. |
| Not all at once | Do the losses arrive separately? | Usually. Wildfire is the exception. |
| Calculable | Is there a record long enough to work out the odds? | Yes. Centuries of fires. |
| Affordable | Is the premium small next to the loss it protects against? | Yes. About $1,500 a year against $200,000. |

No real risk passes every test cleanly, and insurance is mostly the craft of repairing the failures. A deductible repairs moral hazard. Questions before the sale repair adverse selection. Capital and reinsurance repair the bad year. An exclusion removes the thing that would hit everyone at once.

The rest of this primer watches that craft applied twice. Part 2 applies it to a farmer's crop, a risk that fails several of the six tests and is insured anyway. Parts 3 and 4 apply it to an AI product.

> **For an AI product.** Run down the list for an AI and the hard rows show themselves. Measurable: what counts as an error, and who says so? Not all at once: one model serves every customer. Calculable: there is a test record where a fire insurer has a claims history. Each of these has a repair, and the repairs are the subject of Parts 3 and 4.

## Part 2: Crop insurance

A farmer's crop is hard to insure. A drought hits every farm in a region in the same summer, so the losses arrive together. The farmer knows the land better than any insurer does. And the size of the harvest depends partly on the farmer's own work. Measured against the six tests at the end of Part 1, a crop is a poor risk.

The United States insures crops and pasture on more than 540 million acres all the same. How it manages is worth a close look, because an AI product raises the same three problems. This part describes the program, then follows one policy in it that insures a profit margin and pays on published numbers.

### The program in one page

Federal crop insurance is a partnership of four.

- The **farmer** buys a policy for each crop and pays part of the premium.
- A private **agent** sells the policy.
- A private **insurance company** issues it and pays the claims. Fourteen companies were approved to do so in 2023.
- The **government** writes the policies and sets every price, through an office of the Department of Agriculture called the Risk Management Agency. It also pays most of the bill.

The companies cannot compete on price. In the words of the research service of the United States Congress, they "cannot compete by offering different premium pricing". They compete on service.

In 2024 the program insured $192 billion of crops and pasture on 542 million acres. Premiums came to $17.3 billion. Taxpayers paid $10.4 billion of that, which is 60 cents of each premium dollar.

![Three rows of bars for United States federal crop insurance over the crop years 2014 to 2023, in billions of dollars. Premiums paid in, $123 billion: farmers $46 billion and taxpayers $76 billion. Where the premiums went: $99 billion in claims paid to farmers, $19 billion kept by the insurance companies as their gain, and $4 billion back to the government. Paid by taxpayers on top of the premiums: $17 billion to the companies and their agents for selling and servicing the policies.](../images/ai-insurance/crop-money.png)

*Source: USDA Risk Management Agency. Ten-year totals for the crop years 2014 to 2023.*

The figure adds up ten years. Farmers paid in $46 billion and were paid $99 billion in claims. As a group they got back a little more than $2 for each $1 they put in. That is the program working as intended. Congress wants farms insured. The law tells the agency to set premiums that are expected to cover the claims, and taxpayers then pay most of each premium. Since 1997, claims have averaged 85 cents for each dollar of premium.

Set this beside the premium dollar in Part 1. A crop premium carries no loading for the cost of selling and servicing the policy. Taxpayers pay that cost separately, and over the ten years it came to $17 billion.

The government is also the companies' reinsurer. A company keeps part of the risk on its policies and passes the rest to the government. The two then share the year's result by a set of bands. In most states a company keeps nearly all of a modest gain. In a bad year the government takes more than half of the loss, and beyond a certain point it takes all of it.

![A line chart of a crop insurer's gain or loss for each $100 of premium it keeps, as the year's claims run from zero to $250 for each $100 of premium. A dashed line shows the whole result with no reinsurer, falling from a gain of $100 to a loss of $150. A solid line shows what the company keeps under the agreement. It is far flatter: a gain of about $43 when there are no claims, $29 of a $30 gain when claims are $70, nothing when claims equal premium, a loss of $34 of a $100 loss when claims are $200, and a loss of $39 when claims are $250. The shaded gap between the two lines is the government's share. The company's share of each extra dollar is marked by band: 5%, 40% and 97.5% of gains, and 42.5%, 20% and 5% of losses.](../images/ai-insurance/reinsurance-bands.png)

*Source: USDA Risk Management Agency, Standard Reinsurance Agreement for the 2027 reinsurance year. The bands are those of the agreement's Commercial Fund in most states.*

Take a company in one of those states. In a year when claims come to $70 for each $100 of premium it kept, the gain is $30 and the company keeps $29 of it. In a year when claims come to $200, the loss is $100 and the company bears about a third of it, $34. The government takes the rest. This is the reinsurance of Part 1 at its most generous. It is why private companies will take on a risk that arrives all at once.

The companies do well from the arrangement. The government's target is that they earn 14.5% on the premiums they keep. From 2011 to 2022 they averaged 16.8%, and they lost money in one year of the twelve, the drought year of 2012. The Government Accountability Office, which audits federal programs for Congress, puts a market rate of return at 10.2%.

> **For an AI product.** Crop insurance fails the "not all at once" test and exists anyway, because a government acts as its reinsurer and pays most of the premium. This project found nobody playing that part for AI. An AI policy has to cover its claims, its costs and its owners' return out of what the customer pays. That is why Parts 3 and 4 keep asking whether a premium is smaller than what the policy is worth to the buyer.

### Three things a crop policy can insure

Crop policies come in three main kinds. Each kind insures more of the farmer's result than the one before it.

**Yield.** The oldest kind insures bushels. In the government's own example a farmer has 50 acres of corn and a guarantee of 115 bushels an acre, which is 5,750 bushels. The price is fixed before planting at $4.58 a bushel. The farm harvests 5,000 bushels. The policy pays for the missing 750 bushels at $4.58 each, which comes to $3,435.

**Revenue.** The most popular kind insures bushels multiplied by price. The same farm has the same guarantee, worth $26,335 at the price fixed before planting. By harvest the price has slipped to $4.53, so the 5,000 bushels are worth $22,650. The policy pays the gap of $3,685. In 2025 Revenue Protection covered about 215 million acres, and Yield Protection about 16 million.

**Margin.** The newest kind insures revenue minus costs. A farm can bring in a full crop at a fair price and still lose money in a year when fertilizer doubles. Margin Protection has been sold since 2016, and it pays when the gap between revenue and costs shrinks too far. The next section follows it step by step.

Where the numbers come from matters more than the arithmetic. The prices are public. They are **futures prices**, the prices that traders agree on an exchange today for corn to be delivered later. For corn in the main growing states, the price before planting is the average of a futures price over February. The harvest price is the average of the same futures price over October. No farmer can move either one.

The bushels are another matter. In the first two kinds they are the farm's own. The guarantee is built from four to ten years of the farm's records. After a loss the farmer must tell the agent within 72 hours, and an adjuster comes out to check the field.

| Kind of policy | What it protects | Numbers from the farm | Published numbers |
| --- | --- | --- | --- |
| Yield Protection | Bushels | Its harvest and its past yields | A price fixed before planting |
| Revenue Protection | Bushels multiplied by price | Its harvest and its past yields | Futures prices before planting and at harvest |
| Margin Protection | Revenue minus costs | Only its acres | The county's yield, and futures prices for the crop, fuel and fertilizer |

The last row is the unusual one. Margin Protection asks the farm for nothing but the number of acres.

> **For an AI product.** The same ladder exists for AI. A policy can insure the output itself, such as the share of answers that are wrong. It can insure the money lost when an answer is wrong. Or it can insure a business result, such as the profit on work the AI priced. Each step up is closer to what the customer cares about. Each step also mixes in more causes that are not the AI's doing.
>
> **In the worked example.** A contractor's risk is a margin: the contract price minus the cost of doing the work. That is why this project borrowed from the third kind of crop policy.

### Margin Protection, step by step

The government publishes a worked example for one acre of corn, and every number in the five steps below comes from it. The yield in it is the average for the whole county, not the yield of the insured farm.

![Two horizontal bars on a scale of dollars of margin per acre. The first bar, expected in September before planting, is a margin of $123.75, split into a trigger margin of $63.75 and a deductible of $60.00. The second bar, after harvest, is a margin of $35.00 followed by a policy payment of $28.75, which fills the gap up to the trigger at $63.75.](../images/ai-insurance/margin-steps.png)

*Source: USDA Risk Management Agency, Margin Protection handbook, 2024.*

1. **Before the sale, the government publishes the county's numbers.** The county is expected to yield 150 bushels an acre and the futures price of corn is $4.00, so expected revenue is $600.00. The cost allowance is 7.5 gallons of diesel at $3.50, 150 pounds of nitrogen fertilizer at $1.00 and a fixed $300.00 for everything else. That makes $476.25, and it leaves an expected margin of $123.75.
2. **The farmer picks a coverage level.** At 90%, the deductible is 10% of expected revenue, which is $60.00. Take it from the expected margin and what is left is the **trigger margin**, $63.75.
3. **The farmer pays the premium.** It is $30.00 an acre. The government pays 44% of it, and the farmer pays $16.80.
4. **After harvest the sum is done again with the final numbers.** The county yielded 130 bushels and corn finished at $4.25, so revenue was $552.50. Diesel had risen to $4.00 and nitrogen to $1.25, so the cost was $517.50. The margin was $35.00.
5. **The policy pays the gap below the trigger.** That is $63.75 less $35.00, or $28.75 an acre. On 500 acres it comes to $14,375, against a premium of $15,000 of which the farmer paid $8,400.

The thing to notice is what the five steps leave out: the farm. Nobody asks what this farmer harvested or what this farmer paid for fuel. The yield is the county's. The prices come from futures markets. Even the amounts of fuel and fertilizer are set by a formula from the county's expected yield. One of the firms behind the plan puts it directly: the plan "does not measure any individual grower's actual costs". Every insured acre in the county is paid the same $28.75.

Only some of the costs can move. Fuel, fertilizer and interest are priced again in the spring. Seed, machinery and chemicals are a fixed allowance, so they can never cause a payment.

The plan is also slow.

![A timeline from August 2024 to July 2026 for a policy on the 2025 corn crop. Prices for the crop, fuel and fertilizer are set from futures markets between mid-August and mid-September 2024. The last day to buy is 30 September 2024. Fuel and fertilizer prices are read again in April 2025. The crop is in the field from spring to autumn 2025. The harvest price is set in October 2025. County yields are published in June 2026 and payment follows in July 2026.](../images/ai-insurance/mp-calendar.png)

*Source: USDA Risk Management Agency, Margin Price Provisions for corn and the Margin Protection handbook.*

A farmer insuring the 2025 corn crop had to buy by 30 September 2024, about seven months before planting. Fuel and fertilizer prices were read again in April 2025, and the price of corn in October 2025. The county's final yield is due by 16 June 2026, and any payment follows within 30 days. That is about 21 months from the purchase to the payment.

**A real case.** In Mercer County, Illinois, the policy's cost figure for the 2021 corn crop rose by $46.03 an acre between the autumn of 2020 and April 2021. The county's yield came in at 207.0 bushels against 210.8 expected. Corn rose from $3.82 to $5.37 a bushel. Most farmers buy a version of the policy that resets the expected revenue when the price rises, so the price change cancelled out. What remained was the higher cost and the slightly lower yield, and after the deductible the policy paid $9.84 an acre. Economists at the University of Illinois looked at the four years from 2018 to 2021. The premium for that policy averaged $48.08 an acre, and the payment averaged $7.45.

> **For an AI product.** Take away the corn and five moves are left. Fix what is expected in advance, from numbers anyone can check. Set a trigger a fixed distance below it. When the period ends, work the result out again from published numbers. Pay the gap below the trigger, up to a limit. Never open the customer's own books. An AI policy can be built the same way wherever there is one published number for how the AI was expected to perform and another for how it did.
>
> **In the worked example.** Part 4 sets the two side by side. The county's expected margin becomes a published reference price for the job, and the deductible becomes the first 5% of the contract price.

### Why the county and not the farm

Paying on the county's numbers looks like a blunt instrument, and it is. It is also a cure for three old problems.

- **Moral hazard.** One farmer cannot change a county's yield or a futures price. Being insured changes nothing about how the farm is run.
- **Adverse selection.** Everyone in the county is offered the same deal. Knowing your own land better than the insurer does buys no advantage.
- **Cost.** Nobody visits the farm. There is no loss to inspect and no adjuster to send.

The idea is old. In 1949 the economist Harold Halcrow proposed insuring the yield of an area in place of the yield of a farm. The United States first sold such a policy in 1993.

The price of the cure has a name, **basis risk**. A guide from two United Nations agencies defines it as "the potential mismatch between the index-triggered payouts and the actual losses suffered by the policy holder". An **index** is the published number that sets off the payment. In plain words, the county can have a normal year while your own farm has a terrible one, and then the policy pays you nothing.

![Two rows of 70 dots. Each dot is one farm, placed by how far its own margin ended below the policy's trigger. In the county's bad year every insured acre is paid $28.75, and 33 of the 70 farms lost more than they were paid. In the county's normal year nobody is paid, and 21 of the 70 farms still ended below the trigger.](../images/ai-insurance/basis-risk.png)

*Made-up farms, using the payment from the worked example above.*

The mismatch runs both ways. In the county's bad year, the farms on the left of the figure did well and were paid all the same.

Farmers have shown what they think of that trade. In 2025 the policies that pay on county numbers alone, Margin Protection among them, covered fewer than 3 million acres. Revenue Protection, which pays on the farm's own harvest, covered about 215 million. County numbers are far more popular as a top-up. Add-on policies that use them to cover only the top slice of a loss were bought for more than 60 million acres in the same year. One reading is that farmers will accept a blunt trigger for the top slice of their risk and want their own numbers for the bulk of it.

> **For an AI product.** Every AI policy has to pick a place on this line. It can pay on the customer's actual loss. That fits the loss closely, but somebody must inspect each claim, and the customer's own conduct affects the result. Or it can pay on a measurement the customer cannot move, such as the AI's error rate on an agreed test. That is cheap to run and hard to game, and it leaves basis risk with the customer. The performance guarantees described in Part 3 sit near the second end.
>
> **In the worked example.** The design in Part 4 measures the bot's error against a published reference price, which no contractor controls. A contractor whose costs run high for reasons of its own is not paid for that. This is basis risk, and the design accepts it on purpose.

### How it is priced, and what the record shows

Prices in crop insurance are set by the government from long records. For the farm-level policies the starting point is each county's history of claims, which goes back to 1975 for most crops. A review written for the agency in 2010 describes two rules that stop one bad year from setting the price. A county's worst years are capped, and the excess is spread across its state. And a farmer's rate cannot rise by more than 20% from one year to the next.

The risk in the price of the crop is read from the market. For revenue policies the agency takes the options market's own estimate of how far the price of corn could move between February and October. It reads that estimate in the last week of February and feeds it into the premium.

The target is that premiums match expected claims, with nothing added for the cost of selling and servicing.

How has Margin Protection done against that target?

![A bar chart of Margin Protection premiums and claims paid in each crop year from 2018 to 2025, in millions of dollars. From 2018 to 2021 premiums were between $66 million and $76 million a year and claims between $9 million and $14 million. Premiums rose to $213 million in 2022 and $312 million in 2023, with claims of $124 million and $173 million. In 2024 claims of $347 million were larger than premiums of $232 million. In 2025 premiums were $97 million and claims $21 million. Claims paid for each dollar of premium were 14, 20, 13 and 15 cents, then 58 and 55 cents, then $1.50, then 22 cents.](../images/ai-insurance/mp-record.png)

*Source: USDA Risk Management Agency, Summary of Business by insurance plan. Premiums include the government's share.*

Over its first ten years, from 2016 to 2025, the plan took in $1,135 million of premium and paid $709 million in claims. That is 62 cents paid for each dollar of premium. Farmers paid about 56 cents of each premium dollar themselves, so as a group they got back about $1.12 for each dollar of their own.

The record holds three lessons.

- **The feared event was not the costly one.** Fertilizer prices jumped before the 2022 crop. The plan still paid only 58 cents for each dollar of premium that year, in part because the price of corn rose as well. The one losing year was 2024, when crop prices fell.
- **Buyers chased the last shock.** The number of policies nearly doubled for 2022, from about 5,300 to about 9,700, after fertilizer prices had already jumped.
- **The subsidy counted for more than the design.** Policies fell by half for 2025. They fell by three quarters again for 2026, when a rival add-on arrived with 80% of its premium paid by the government. Margin Protection's share was still about 44%. The timing fits, though no source this project read says that one caused the other.

> **For an AI product.** Three lessons carry over. A price needs a record. Crop insurers have fifty years of claims where an AI insurer has a test set, which is why Part 3 spends so long on what a test can prove. A policy that pays on published numbers is cheap to run, because there is no claim to inspect. And a policy with no subsidy has to pay its own way, so its premium must cover the claims, the costs and a return on the insurer's capital.
>
> **In the worked example.** The insurer in Part 4 has no government partner and is asked to earn at least 15% a year on its capital. The crop companies' 14.5% is measured against premiums, a different benchmark, so the two figures should not be set side by side.

## Part 3: Insuring an AI product

Parts 1 and 2 dealt with risks that insurers have priced for generations. This part is about a new one. An AI product makes thousands of decisions, and some of them will be wrong. Can an insurer take that risk the way it takes fire and hail?

For some AI products the answer today is yes, on conditions. This part covers what such a policy insures, who sells one, how an AI's error is measured, why AI errors arrive in herds, and how a test record becomes a price.

### What is being insured

An AI product produces outputs: an answer, a label, a forecast, a price. The risk is that someone acts on an output that was wrong. Three different parties can end up holding the loss, and each calls for its own kind of insurance.

- **Someone else is harmed.** In 2022 the chatbot on Air Canada's website told a customer that a bereavement fare could be claimed after the trip. The airline's real policy said otherwise. A British Columbia tribunal ordered the airline to pay the customer 812 Canadian dollars. The airline had argued that the chatbot was responsible for its own words, which the tribunal called "a remarkable submission". Harm to an outsider is **liability**, and liability insurance pays the claim and the lawyers.
- **The user is harmed.** A business acts on its own AI's output and loses money, with no outsider involved. A lender's model approves loans that go bad. An estimator prices a bid too low. Insurers call this the insured's **own loss**. Software vendors usually cap what they owe for a wrong output at a few months of fees, so the loss stays with the user.
- **The seller made a promise.** A vendor promises its customers that the product will reach a stated accuracy, and pays them if it does not. An insurer stands behind the promise. This is a **performance guarantee**.

The first kind turns on courts and on what a claimant can prove. The other two turn on measurement: was the output wrong, by how much, and what did it cost? This primer is mostly about those two, because a measured error is something an insurer can price in the way Part 1 described.

> **In the worked example.** A low bid is the second kind of loss. The contractor acted on its own tool's price, signed a fixed-price contract and carries the shortfall alone. One construction law firm expects contractors to be held responsible for the errors of their AI tools, as they are for any other bid mistake.

### Who insures AI today

AI insurance exists. It is young and small, and no insurer publishes its prices, its policy wordings or the claims it has paid. What follows is the market as of November 2026, drawn from the insurers' own pages and the trade press. It comes in four kinds, and they pay for very different things.

| Kind | What sets off a payment | Sellers |
| --- | --- | --- |
| Performance guarantee | The AI's measured error passes a limit agreed in advance. No lawsuit is needed. | Munich Re, Armilla |
| AI liability policy | An outsider is harmed by what the AI said or did, and makes a claim. | Armilla, Testudo, Relm, HSB |
| AI clause added to an ordinary policy | An AI event that the clause names, most often inside a cyber policy. | Coalition, AXA XL, Hiscox, CFC, Beazley |
| Exclusion | Nothing. The clause takes AI out of an ordinary policy. | The standard American liability forms |

**Guarantees.** Munich Re, one of the world's largest reinsurers, has insured the performance of machine-learning models since 2018 under the name aiSure. A vendor promises its customers a measured level of accuracy, and Munich Re stands behind the promise. Its published examples include a battery-analytics firm and a satellite service that checks land for deforestation. Another is a mortgage-screening model, whose lenders are insured against what the arranger's chief executive called "excess errors" in the AI. Munich Re publishes limits of $5 million for a standard policy and up to $50 million per model for a tailored one. By its own account the checks take three to four weeks, and about nine applicants in ten are offered a policy.

Armilla, a Toronto company, is the second seller, and the arranger of that mortgage policy. It spent its first years testing AI systems and was approved in 2024 to write policies on behalf of Lloyd's insurers. It now sells both a guarantee and a liability policy, with limits up to $25 million per customer.

**Liability policies.** Armilla launched its standalone AI liability policy in April 2025. Testudo sells one through Lloyd's that pays the defence and the settlement when a company is sued over something its generative AI produced. Relm, a Bermuda insurer, launched three AI policies in January 2025. HSB, a Munich Re company, added AI liability insurance for small businesses in March 2026. Cowbell has announced a policy for January 2027 that is meant to pay a small business's own losses as well, for example when an AI payments agent pays the same bill twice.

**A standard first.** The Artificial Intelligence Underwriting Company, a start-up known as AIUC, works in a different order. It publishes a standard for AI agents called AIUC-1, tests products against it every quarter, and arranges insurance for those that pass. Its first policy went to the voice company ElevenLabs in February 2026, after 5,835 tests. Standard, then audit, then insurance is also the order that the design in Part 4 depends on.

**Clauses added to ordinary policies.** Since 2024 several cyber and technology insurers have added short clauses saying that certain AI events are covered. Most of them confirm what the policy already did. One exception is Beazley, which in September 2026 began to pay a business for the earnings it loses when it switches off its own malfunctioning AI.

**Exclusions.** The traffic also runs the other way. The office that writes standard policy forms for American insurers has published optional exclusions for generative AI, dated January 2026, and insurers have taken them up quickly. One review of public state filings counted 4,078 adoptions of those forms across 49 states and Washington, D.C. by the end of July 2026, of which 2,369 had taken effect. A large broker's note for construction firms lists AI-assisted estimating and quantity takeoff among the uses the exclusion could touch. Coverage that existed only because nobody had thought to mention AI is being replaced by an explicit yes or an explicit no.

**What the makers of AI models promise.** The large AI companies promise their business customers a defence against copyright claims over what the models produce. Those promises are contract terms and not insurance, and they do not reach a wrong answer.

Set in date order, the events in this section show how new the market is.

![A timeline of dated events in the AI insurance market. 2018: Munich Re begins insuring how well machine-learning models perform. Six years later, in 2024, Armilla is approved to write policies for insurers at Lloyd's. January 2025: Relm, a Bermuda insurer, launches three AI policies. April 2025: Armilla launches a liability policy written for AI alone. January 2026: the standard American exclusion forms for generative AI carry this date. February 2026: AIUC arranges its first policy, for ElevenLabs, after 5,835 tests. March 2026: HSB adds AI liability insurance for small businesses. July 2026: a review counts 4,078 adoptions of the exclusion forms in state filings. September 2026: Beazley pays for earnings lost when a business switches off its own AI. January 2027: Cowbell's announced policy for a small business's own AI losses is due. Eight of the ten events fall after the start of 2025.](../images/ai-insurance/market-timeline.png)

*Dated events from the sources for this part. Clauses added to ordinary cyber policies since 2024 are not shown, and sellers may be missing.*

**What nobody sells.** Outside the two guarantee sellers, this project found no insurer that pays for a user's own loss from a wrong number, with the AI's measured error as the trigger. The law does not fill the gap either. Europe's new product liability rules treat software as a product but leave out losses that are purely financial.

The market is small. The only published forecast this project found is Deloitte's from 2024: around $4.7 billion of yearly premium worldwide by 2032. That is about half of one percent of what American property and casualty insurers alone collected in 2025.

**What the guarantee sellers ask for.** Munich Re publishes a process and not a pass mark. Four conditions run through its material.

1. **One named task.** The policy covers a specific job, not "the AI" in general.
2. **A threshold set in advance.** The error that counts as a failure is fixed before the policy starts.
3. **A test on representative data.** The insurer wants a record of the AI's misses on cases like the ones it will meet.
4. **Monitoring.** The measuring continues after the sale, and a change to the model means a new test.

The rest of this part is about how those four conditions are met.

> **For an AI product.** Three things are worth checking now. Have your ordinary policies begun to exclude AI? What does your vendor's contract promise about wrong outputs? And could your product pass the four conditions above?
>
> **In the worked example.** No insurer sells a policy for an estimator's bid price. The closest ordinary product is the project loss insurance that Travelers sells to contractors, which lists bad estimates among the causes it covers. It is triggered by an accounting loss on the contractor's own books, carries large deductibles, and is meant for catastrophic losses.

### Measuring an AI's error

An insurer cannot price what it cannot count. For houses the count is fires per thousand homes. For an AI product the count has to come from a test.

**The test.** Gather a large set of cases where the right answer is already known. Run the AI on every case with the answers hidden, then compare its answers with the right ones. Three things decide whether the result can be trusted.

- **The cases look like the real work.** A chatbot tested on easy questions says little about the hard ones its customers will ask.
- **The AI has not seen the answers.** A student who has seen the exam paper proves nothing by passing it.
- **"Wrong" is defined before the test runs.** Decide first what each answer is compared with, and how far off counts as a failure.

The third point matters most for insurance. Few AI outputs are simply right or wrong. A price that is 2% off does no harm, and a price that is 30% off can sink a job. So the test needs a **tolerance band**, a margin inside which a miss does not count. The share of outputs that land outside the band is the **failure rate**. It is the AI's version of fires per thousand homes.

**Two ways to be wrong.** A miss has two ingredients, and they call for different cures.

![Four rows of 80 dots. Each dot is one test case, placed by how far the AI's answer was from the truth, from 30% low to 30% high. A shaded band marks answers within 10% of the truth. Row one, on target and tight: no dots outside the band. Row two, on target but scattered: 24 of 80 outside. Row three, tight but leaning 8% low: 30 of 80 outside. Row four, leaning 8% low and scattered: 27 of 80 outside.](../images/ai-insurance/bias-spread.png)

*Made-up test results for four AIs, 80 cases each. The share of dots outside the band is the failure rate.*

**Bias** is a lean. The AI misses in the same direction on average, like a bathroom scale that always reads two pounds heavy. **Spread** is scatter. The AI may be right on average and still be far off on any single case. The international standard for measurement methods calls the two ideas trueness and precision, and uses accuracy for both together.

The two middle rows of the figure both fail often, for opposite reasons. A lean is cheap to fix once it has been measured: shift every answer by the size of the lean. Scatter cannot be shifted away. It takes a better model, a wider band, or someone to carry the misses that remain.

**One number for scatter.** From here on the primer sums up an AI's scatter in a single figure, its **typical miss**. An estimator with a typical miss of 4.5% lands within 4.5% of the right price about two times in three, and within 9% about nineteen times in twenty. Statisticians call this figure the standard deviation. It describes everyday errors only. The rare answer that is wildly wrong, because the AI misread the task or skipped a page, is a **gross miss**, and a test has to count those separately. The analysis in Part 4 gives its estimator both: a typical miss of 4.5%, and a gross miss on one bid in 100.

**A real test record.** The next figure comes from the worked example.

![Two histograms of the same 224 Texas highway contracts of $5 million or more, each showing how far an estimate was from the winning bid. Top, a prototype estimating program: 20 in 100 contracts more than 10% low, 34 in 100 within 10%, 46 in 100 more than 10% high, and the middle contract 8% high. Bottom, the owner's own engineers: 5 in 100 more than 10% low, 33 in 100 within 10%, 62 in 100 more than 10% high, and the middle contract 15% high.](../images/ai-insurance/measured-misses.png)

*Texas Department of Transportation construction contracts let from March 2025 to April 2026. The estimating program is this project's own early prototype.*

The project's prototype estimator priced 224 Texas highway contracts worth $5 million or more, let between March 2025 and April 2026. Each price was compared with the winning bid. So was the estimate that the owner's own engineers prepare before every tender.

The prototype landed within 10% of the winning bid on 34 contracts in 100, and the engineers on 33 in 100. Both lean high. The middle contract was 8% high for the prototype and 15% high for the engineers.

For an insurer the two tails are not equal. A bid that is too high loses the job and costs the bidder nothing more. A bid that is too low wins the job and then loses money on it. The prototype was more than 10% low on 20 contracts in 100, and the engineers on 5 in 100. On the count that matters to an insurer, the prototype is four times as risky.

**The record in two numbers.** In the terms used above, the prototype leans about 8% high against the winning bid. Its typical miss around that lean is about 18%, which means that two contracts in three landed within 18% of the middle one. The record also has gross misses. On 14 of the 224 contracts the prototype was more than 50% away from the winning bid. A standard deviation worked out from the whole record, gross misses included, comes to about 31%. A gap that wide between the two figures is itself a sign of gross misses, and it is why they are counted on their own.

Three cautions belong with this record. The benchmark is the winning bid, which is only the lowest of several prices and not the true cost of the work. The test was run by the people who built the tool. And the test meets the second condition of a fair test only in part. The project's notes describe it as a walk-forward test, in which each contract is priced using only records from before its own date. But the builders could still adjust the tool after seeing how it scored on these same contracts. An insurer would want an independent test against a better benchmark, on contracts that neither the tool nor its builders have seen. Part 4 comes back to this.

**Whose scatter is it?** The first caution can be put to a rough test. A miss measured against a noisy benchmark belongs partly to the benchmark, and this record offers a way to see how much. It holds three prices for every job: the prototype's, the engineers' and the winning bid. Three prices make three pairs, and each pair has a gap that can be measured. Suppose the three prices make their misses separately. Then the scatter in each gap is built from the scatter of the two prices it joins, and three gaps are enough to work out the three scatters. People who compare clocks use the same sum when no clock in the room can be trusted to give the true time.

![Two groups of three bars on a scale from zero to 25%. The first group shows the measured gap between each pair of prices on the 224 contracts: the prototype against the winning bid 18%, the engineers against the winning bid 15%, and the prototype against the engineers 21%. The second group shows each price's own scatter, worked out from the three gaps, with its plausible range: the prototype about 17%, between 14% and 19%; the owner's engineers about 13%, between 10% and 15%; and the winning bid about 7%, between 2% and 11%. A dashed line marks the target of 4.5% used in Part 4, which is a miss against a firm's own cost.](../images/ai-insurance/scatter-split.png)

*This project's own arithmetic on its test record. The ranges are wide because 224 contracts are few.*

On this record the split gives the prototype a scatter of its own of about 17%, the engineers about 13% and the winning bid about 7%. The benchmark is noisy, but most of the scatter the prototype shows is its own. A perfect benchmark would take its typical miss from about 18% to about 17%. The target in Part 4 is 4.5%. The end of this section comes back to what that target is measured against.

A second sample gives much the same answer. The record also holds 372 smaller contracts, of $1 million to $5 million. The same sum there gives the prototype about 18%, and the engineers and the winning bid about 10% each. The prototype's figure repeats. The other two move by a few points, which shows how rough the split is.

The split leans on the three prices missing separately, and that may not hold. If the prototype and the engineers draw on the same past prices, they share some of their mistakes. The sum then hands the winning bid too much of the scatter and the prototype too little, so the 17% is more likely to be low than high. One outside check suggests the effect is small. The analysis in Part 4 sets the spread between rival bids on one job from Texas lettings, at about 12%. With five or six bidders on a typical job, that spread alone makes the lowest bid move around by about 9%, close to the 7% to 10% that the split gives the winning bid. The same sum is open to any AI product whose benchmark is in doubt, wherever three independent readings of each case can be had.

**The going price and one firm's cost.** One more thing separates this record from the 4.5% target. All three prices in the record are prices for the job, and what they share is the going price. A contractor needs something narrower: a price that covers its own cost of doing the work. Rival firms' costs differ. The analysis in Part 4 takes the 12% spread between rival bids to be mostly real differences in cost, about 11%, and treats the rest as estimating error. That division is an assumption. If it is near the truth, a tool that knew the going price exactly would still miss one firm's cost by about 11%, and the prototype would miss it by about 20%. The 4.5% target is a miss against the contractor's own cost. Public bid prices alone are unlikely to get there. It takes the firm's own cost records, and a test against what the firm's own jobs cost to build. The same difference explains how the owner's engineers can show a scatter of 13% here while the analysis gives a contractor's own estimate by hand a typical miss of 5%. The engineers predict the going price from outside. The contractor prices its own crews and suppliers. For any AI product the lesson is to test against the same benchmark the policy will pay on.

**Asking twice.** A calculator gives the same answer every time. Many AI systems do not. A language model picks its words with a measure of chance, so the same question can produce different answers on different runs.

A 2024 study took five language models and set each one to be as repeatable as its settings allow. It then ran every model ten times on the same eight tasks. Accuracy varied by up to 15% across the runs. A second study changed only the formatting of the question, in ways a reader would hardly notice, and saw one model's score swing by as much as 76 points out of 100.

An insurer's answer is to treat repeatability as something to measure and something to require. Run each test case several times and report how much the answers move. Fix the model version, the settings and the instructions, and keep a log, so that any output can be produced again later. A policy can only cover a product that stands still long enough to be measured.

Running each case several times shows something else. An AI's scatter has two layers. One is the AI against the truth, which changes from case to case. The other is the AI against itself, which changes from run to run on the same case. The second layer can be bought down with computing time. Ask the same question several times and use the average of the answers, or the most common one. One guide to the statistics of AI tests recommends the same step for the test itself, so that the luck of a single run does not decide the score. The first layer stays the same however many times the question is asked.

![Two panels of dots. Each panel shows twelve test cases, each asked ten times, with a dot for every run placed by how far its answer was from the truth and a bar at the average of the ten runs. In the left panel, a repeatable AI, the ten dots for each case sit almost on top of one another, and the cases differ from one another. Its typical miss is 4.0% for a single run and 4.0% for the average of ten runs. In the right panel, an AI that is not repeatable, the ten dots for each case are spread widely around the same case averages. Its typical miss is 5.7% for a single run and 4.2% for the average of ten runs.](../images/ai-insurance/two-layers.png)

*Made-up test results. Both panels use the same twelve cases. Only the scatter between runs differs.*

In the figure the AI on the right has a typical miss of 5.7% when it is asked once. Averaged over ten runs, that falls to 4.2%. The 4% that is left is the scatter from case to case, and no amount of asking again will move it.

**Does it know when it is guessing?** Many AI systems attach a confidence to each answer. If that confidence could be trusted, a product could flag its own shaky answers for a person to check. An AI is **calibrated** when its confidence matches its record: of the answers it gives with 90% confidence, about 90 in 100 should turn out right. A much-cited 2017 study found that modern neural networks were poorly calibrated, and that a simple correction made a large difference. So confidence is one more thing to test, not something to take on trust.

**How sure, from how many.** A test is a sample, and a small sample can flatter.

![Six bars, one for each size of test that an AI passes without a single failure, showing the failure rate that is still plausible in real use. After 30 clean cases it could still fail 1 time in 11. After 100, 1 time in 34. After 300, 1 time in 100. After 1,000, 1 time in 330. After 3,000, 1 time in 1,000. After 10,000, 1 time in 3,300.](../images/ai-insurance/rule-of-three.png)

*The rule of three. It assumes that real use looks like the test.*

Suppose an AI passes 100 test cases without one failure. It is tempting to call it perfect. Statisticians have a rule of thumb for exactly this case, called the rule of three. After a number of clean cases, the true failure rate could still be about 3 divided by that number. So 100 clean cases cannot rule out a failure every 34 tries. To show that failures are rarer than 1 in 1,000, the AI must pass about 3,000 cases in a row.

Size is not the only question. Cases that come in related groups count for less than the same number of unrelated cases. Thirty bids in one city in one year share the same local prices, so they are closer to one large case than to thirty. One guide to the statistics of AI tests shows the honest margin of error on a well-known test coming out three times wider once such groups are counted properly. The same guide works through an example and suggests at least 1,000 questions for a new test.

**How much to believe a short record.** Insurers met thin records long before AI. A new kind of car and a small employer both arrive with too few claims to be priced on their own. The actuaries' answer is called **credibility**. A record is given full weight only when it is long enough to be trusted. The textbook standard asks that the number of claims land within 5% of its true average nine times in ten, and that takes about 1,082 claims. A shorter record gets partial weight, in proportion to the square root of its length. A record with 270 claims, a quarter of the standard, gets half the weight. The other half comes from what the insurer knows about similar risks.

The standard counts claims and not customers. An AI that fails on 2 cases in 100 would need about 54,000 test cases to reach it, so in practice an AI's own record gets partial weight. The similar risks that fill the gap are earlier versions of the same model, or other products built on the same foundation. The weights also move. As monitoring adds cases, the price leans more on the product's own results and less on its neighbours'. A vendor with a short record should expect to be priced partly as a member of its class, and to earn its own price over time.

**Turning a test into a promise.** AI insurers have a favourite method for the next step. It is called **conformal prediction**, and the idea is simpler than the name. Look at how far off the AI was on each test case. Then give every new answer a range wide enough to have caught the truth in, say, 90 of every 100 test cases. The range comes from the AI's actual misses and not from its own opinion of itself. The method assumes nothing about how the AI works inside. It only requires that new cases resemble the test cases.

The prototype's record shows the method at work. Split its 224 contracts at random into two halves. The first half sets the range. Leave out its four lowest and its four highest misses, and the rest run from 39% below the winning bid to 58% above. That is a little wider than a plain nine in ten, which is how the method leans to the safe side. The second half tests the promise. Of its 112 contracts, 107 fell inside that range.

![Three rows on one scale, from 60% below the winning bid to 100% above. In the first row, 112 contracts picked at random set a range from 39% low to 58% high, which holds 104 of them. In the second row, 107 of the other 112 contracts fall inside the same range. The third row shows the same promise for an estimator at the 4.5% target, measured against the right price: a short bar of about 7% either side.](../images/ai-insurance/conformal.png)

*This project's own arithmetic on its test record. One random split is shown.*

The promise held, and it is a very wide one. That is the method being honest about a tool that scatters as much as the prototype does. An estimator at the 4.5% target would earn a range of about 7% either side of the right price for that contractor. The prototype's range is measured against winning bids, so the two are not like for like. Against one contractor's own cost the prototype's range would be no narrower. One split is also only one draw. Over 20,000 random splits of the same record, the range held 91 contracts in 100 on average. In about one split in three it held fewer than nine in ten. The promise is about the average and not about every sample.

Researchers at Munich Re and the University of Oxford have used this method to price AI insurance. The failure rate it reports is built to err on the high side, which is the direction an insurer wants. Their paper calls the result a conservative probability.

> **For an AI product.** Before an insurer will talk about price, expect it to ask for five things. It will want a test set that looks like real use, and a tolerance band fixed in advance. It will want a failure rate with its margin of error. And it will want proof that the same input gives the same output, with a log of every answer the product gives in service.
>
> **In the worked example.** The project's rough count is that about 540 past bids with known outcomes would pin down the estimator's typical miss to within 0.3 of a percentage point. Pinning down how often it makes a very large miss would take about 4,300.

### Errors that travel together, and errors that drift

Part 1 ended its pooling story with a warning: pooling works only when losses arrive separately. This is where an AI product is hardest to insure, and the reason is built into what makes it valuable.

**One model is one coastline.** A thousand human experts make a thousand different mistakes, and across a pool those mistakes mostly cancel out. One AI serving a thousand customers makes the same mistake a thousand times. If the model has a blind spot, every customer has it on the same day. Munich Re makes the point in its own client material: an AI's error is systematic, because the model repeats it until someone finds it and fixes it.

![Two rows of dots. Each dot is one year of claims from 1,000 insured outputs, shown as a multiple of the average year. In the top row, 1,000 separate AIs each make their own mistakes, and every year lands close to the average. In the bottom row, one AI serves all 1,000 customers. Most years land near or below the average, but in the years when the model leaned 6% low for everyone, claims were 3 to 7 times the average.](../images/ai-insurance/shared-error.png)

*A simulation with made-up numbers. Both rows have a typical miss of 4.5% and a policy that pays on misses of more than 5% low. In the second row the model leans 6% low for all of its customers one year in 15.*

The first row is the fire insurer's dream. Every year lands close to the average, so premiums pay the claims with a little to spare. The second row has the same kind of customers and a very different worst case. It is the hurricane coast from Part 1, built out of software.

**Different models share mistakes too.** Buying from several vendors helps less than you might hope. A 2025 study compared more than 350 language models on thousands of multiple-choice questions. When two models both got a question wrong, they picked the same wrong answer about 60% of the time on one set of tests, where chance alone would give 33%. Models from the same company agreed more often. So did models that were more accurate, which is the uncomfortable part: as models improve, the mistakes they still make look more alike.

Munich Re's own researchers found the same pattern in a simpler setting. They trained three different kinds of model on the same housing data, and the errors of the three moved together strongly. Many AI products are also built on top of a handful of large foundation models, and a product built that way inherits the weak spots of its foundation. Insurers call the result **accumulation**: many policies that can all claim at once for one underlying reason.

**Drift.** A house does not change its fire risk overnight. An AI product can change its error rate overnight, in two ways. The world can move away from the data the model learned from. Or the vendor can change the model.

In 2023 three researchers tested the same commercial chatbot service in March and again in June. In March it told prime numbers from other numbers correctly 84% of the time. In June, on the same questions, it scored 51%, barely better than a coin toss. The service had the same name on both dates.

**What insurers do about it.** Three rules run through the underwriters' own publications.

1. **Version lock.** The policy covers one named version of the model, and a new version needs a new test. Munich Re describes policies that can pause the guarantee, move the threshold or change the fee when the underlying model degrades.
2. **Monitoring.** Measurement continues after the sale. Outputs are logged and checked against the truth as it arrives, so that a drift shows up in weeks and not in a pile of claims. Part 4 puts a price on that speed.
3. **A cap on the total.** An **aggregate limit** fixes the most the insurer will pay in a year across every customer of one model. Some policies go further. Munich Re's standard tier leaves out what it calls systemic risks altogether. Part 4 tries a cap of this kind on the worked example, with a reinsurer beside it.

Whatever shared risk is left after those rules has to be backed with capital, as Part 1 described. Capital is the expensive part of a premium.

> **For an AI product.** Ask what your customers' losses have in common. If the honest answer is "the model", an insurer will want the version locked, the outputs logged and its total exposure capped.
>
> **In the worked example.** Thirty contractors using one version of the estimator would all be low on the same kinds of job at the same time. The pricing in Part 4 assumes a bad year one year in 15, when every version of the estimator on the market runs 6% low at once. That shared year accounts for about a third of the premium, most of it through the capital the insurer has to hold.

### From a test record to a price

Now the pieces of Part 1 can be put to work. A premium there had three parts: expected claims, the insurer's costs, and a charge for the capital held against a bad year. For an AI product each part comes from something measured.

- **Expected claims come from the test record.** The failure rate says how often an output lands outside the tolerance band. The size of the misses says what each failure costs. Put the two together with the policy's dials and the result is the average claim per output.
- **Costs come from how the policy is sold and settled.** A policy sold inside the product, with claims settled by running the software again, costs far less to operate than one sold by a broker and settled by lawyers.
- **The capital charge comes from the shared error.** The more the outputs can fail together, the worse the 1-in-200 year, and the more capital the insurer must hold and be paid for.

The last two sections named six things to measure about an AI. Each one feeds a different part of the price.

| What is measured | The question it answers | Where it shows up |
| --- | --- | --- |
| Lean | Does the AI miss to one side on average? | It is corrected before pricing. What is left adds to expected claims. |
| Typical miss | How far off is an everyday answer? | Expected claims |
| Rate of gross misses | How often is an answer wildly wrong? | Expected claims, and the limit of the policy |
| Repeatability | Does the same input give the same answer? | Whether the product can be tested and insured at all |
| Shared error | Do the misses arrive together? | Capital |
| Drift | Does the error change after the test? | Monitoring, and how long a price can stand |

The head of Munich Re's AI insurance team has named three things that move its premiums. The first is the width of the tolerance band, since a wider band is breached less often. The second is how stable the model is. The third is how much is lost when an output does fall outside the band. Munich Re has also described how it charges: a minimum deposit, plus a variable rate that grows with use, for example a rate per output. More use means more exposure and more premium.

The worked example shows how much rides on the test record. The table prices the same policy on the same $8 million job at three levels of accuracy.

| The estimator's typical miss | Premium on an $8 million job | Share of the contract |
| --- | --- | --- |
| 2.5%, the best the project hopes for | about $750 | 0.009% |
| 4.5%, a realistic target | about $3,000 | 0.037% |
| About 18%, the prototype as measured today | about $188,000 | 2.3% |

*From this project's analysis of 28 November 2026. A mid-sized contractor, a policy sold through the software vendor, and an insurer earning 15% a year after tax on its capital. Part 4 describes the policy.*

Between the first row and the last, the policy is the same, the contractor is the same and the insurer wants the same return. Only the test record differs, and the premium moves by a factor of about 250.

The last row is priced from the prototype's measured misses as they stand, lean and gross misses included. It needs one caution. The prototype was measured against winning bids, and the analysis reads each of those misses as a miss against the contractor's own cost. The two are not the same thing, as the section on measuring an AI's error explained. Measured the same way, a contractor who simply bid the owner's own engineering estimate would be quoted about $139,000 on an $8 million job (1.7%). So the last row shows the order of size, and it is not a quote.

So a premium is a price tag on measured error. A vendor who wants its product insured should build the test record first, because every later number depends on it. And a buyer choosing between two AI products could do worse than ask what each one would cost to insure.

> **For an AI product.** Three questions set the price. How often does the product miss by more than its users can absorb? How much does each such miss cost? And how many users miss together?

## Part 4: One example from start to finish

This part runs one case through everything above: an AI estimator, one $8 million bid, and the policy that would stand behind it. The policy is not on sale anywhere. It is a design that this project has been testing in an analysis of its own, a simulation on stated assumptions. Every number below comes from that analysis, and the assumptions behind it are named where they matter.

### The risk

A contractor wins public work by bidding a fixed price. If the price turns out to be too low, the contractor still has to build the job and absorbs the difference. A bid that is 10% low on an $8 million job costs $800,000, which for a mid-sized firm is much of a year's profit.

Guarding against that mistake is expensive. The analysis assumes that a careful estimate by hand costs about half a percent of the bid, which is $40,000 on an $8 million job. Its mid-sized contractor bids on 31 such jobs a year and wins about one in six. So it spends about $1.2 million a year on estimates, most of them for jobs it does not win.

An AI estimator could cut that cost sharply, and the analysis assumes it halves it. The catch is trust. Nobody should stake $8 million on a machine's number without knowing how often the machine is wrong and who pays when it is. Part 3 showed that getting insured forces an answer to the first question. The policy in this part is an answer to the second.

The project calls the policy **margin insurance for construction bids**, after the crop plan in Part 2 that it borrows from.

### From the cornfield to the bid

The design takes its logic from crop Margin Protection. Insure a margin. Measure it with published numbers that neither side controls. Leave the first slice of any loss with the customer.

|  | Crop Margin Protection | Any AI product | The estimator |
| --- | --- | --- | --- |
| What is protected | A farmer's margin per acre | The loss from acting on a wrong output | A contractor's margin on a job won at the bot's price |
| What sets off a payment | The county's margin falls below a trigger | An output lands outside the tolerance band | The bid is more than 5% below a reference price, and the job loses money |
| Who does the measuring | The government, from county yields and futures prices | A test or a reference agreed in advance | A published reference price, worked out from dated prices |
| What the customer keeps | The first 5% to 30% of expected revenue | The tolerance band, and often a share of the rest | The first 5% of the contract and 20% of the rest |
| What is left out | The farm's own yield and its own costs | Use outside the agreed task | Price rises after the bid, and bids far below the reference |
| The shared bad year | A drought, with the government as reinsurer | One model wrong for every customer | One version low on every bid, until the fault is caught |

### The trigger

The hardest question in the design is this one. When a job loses money, how much of the loss is the bot's fault?

A job can overrun for many reasons. The bot priced it wrong. Steel went up after the bid. The ground was worse than the drawings showed. The crew was slow. An insurer will take only the first of these. The others are either the contractor's own business, which is the moral hazard of Part 1, or the whole market's business, which is the hurricane.

The answer borrowed from crop insurance is a **reference price**. It is what the job should cost according to a published method fed with published, dated prices. This part assumes that such a reference exists as an open standard, which today it does not. On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The gap between the two is the bot's error, and it is fixed on that day. Whatever happens to prices afterwards is the contractor's risk, as it is now.

![A horizontal bar showing one job in three prices. The bid was $8.0 million. The reference price on award day was $8.8 million. The job cost $9.3 million to build. The $1.3 million shortfall splits into the bot's error of $800,000 and price rises of $500,000. A second bar shows who pays: the contractor keeps the first $400,000, the policy pays $320,000, the contractor's 20% share is $80,000, and the contractor carries the $500,000 of price rises as it does today.](../images/ai-insurance/trigger-split.png)

*A made-up claim on an $8 million contract.*

In the figure the bid was $8.0 million and the reference price on award day was $8.8 million. The job finally cost $9.3 million to build. The shortfall is $1.3 million, and the policy looks only at the $800,000 of it that the bot caused. The contractor keeps the first $400,000 of that. The policy pays 80% of the other $400,000, which is $320,000. The $500,000 of price rises stays with the contractor, as it would today.

Two rules keep the trigger honest. The policy never pays more than the job really lost, so a low bid on a job that turned out well pays nothing. And neither side can move the number. The contractor does not control the reference price, and the insurer cannot argue with a published one.

A trigger of this kind is not this project's invention. The mortgage policy in Part 3 was described in the same terms: it pays for "excess errors" in the AI, and not for what interest rates or the housing market did. Another case is the warranty that Barker, a company that values hard assets, gives on loans secured by GPU servers. Its lending partner USD.AI says the warranty is suspended during a market-wide shock. What is new here is the benchmark. Those policies measure the AI against something that happened, such as a loan that defaulted. This one measures it against another estimate. If the reference price is itself wrong, the claim is wrong by the same amount. Part 2 called that basis risk, and it is the main open question in the design.

### The dials

![A chart of who pays as the gap between the bid and the reference price grows on an $8 million contract. Up to $400,000, which is 5% of the contract, the contractor pays everything. Beyond that the policy pays 80 cents of each further dollar. The range ends at a gap of $1.41 million, where the bid is 15% below the reference price and the policy's payment reaches its maximum of $810,000. Beyond that point a person re-prices the bid by hand and it is not insured.](../images/ai-insurance/bid-policy.png)

*The policy this project has been testing. It is a proposal used in the analysis and not a product on sale.*

The policy uses the three dials from Part 1.

- **The contractor keeps the first 5%.** On an $8 million contract that is $400,000. A deductible of this size keeps small misses out of the policy. It is also set at about the reference price's own margin of error, so that a claim needs a gap bigger than the noise in the benchmark.
- **The policy pays 80% of the rest.** The contractor pays the other 20%, and so still has a reason to check the bot's work.
- **The policy has a range.** If the bot's price comes out more than 15% below the reference price, the software stops and a person re-prices the job by hand. That bid is not insured. So the most the policy can pay on an $8 million contract is about $810,000, which is 10% of the contract.

The range does two jobs. It caps the insurer's worst case on any one contract. And it catches the bot's wildest misses before they become bids, which protects the contractor better than any payment would. With an estimator at the realistic accuracy target, the analysis sends about 2 bids in 100 back to a person.

### The price

The premium is charged on each job won, as a share of the contract price, in the way a contractor's bond is priced. For an estimator with a typical miss of 4.5%, the analysis puts it at about $3,000 on an $8 million job, which is 0.037% of the contract.

![Two bars showing where each $100 of premium goes. For United States property and casualty insurers in 2025: $58 claims, $9 settling claims, $26 sales and running costs, $7 left over. For the bid policy in the worked example: $52 expected claims, $3 settling claims, $12 sales and running costs, and $33 for the owners' capital. The whole premium for the bid policy is about $3,000 on an $8 million job.](../images/ai-insurance/bid-premium.png)

*This project's analysis of 28 November 2026, beside the industry figures from Part 1.*

Of each $100 of that premium, $52 pays expected claims, $3 settles them, $12 covers selling and running the policy, and $33 pays the owners of the insurer's capital. Compare the industry bar above it. This policy spends less on selling and far more on capital, because its bad year is a shared one.

**How the analysis gets there.** The analysis is a simulation. It reaches the price in four moves.

1. **It plays out 60,000 tenders.** In each one the bot and its rivals price the same job, each with its own costs and its own errors, and the lowest price wins. The bot wins about one tender in six.
2. **It works out what the policy would pay on every job the bot wins.** With the estimator running true, about 9 won jobs in 1,000 draw a payment, and the average payment is about $110,000.
3. **It plays out 40,000 years for an insurer with about 1,000 insured jobs a year.** In every year each version of the estimator leans a little high or low. One year in 15 is a bad one, in which every version runs 6% low. In the analysis the fault is caught after a quarter of the year's bids. Of the jobs won at those low prices, about 7 in 100 draw a payment, and the average payment is about $148,000.
4. **It reads the price off those years.** Claims average about $1,530 for each $8 million job. The worst year in 200 brings $8.5 million of claims, about $6.7 million more than the claims money collected in such a year. That gap is the capital the insurer has to hold.

![A histogram of the simulated insurer's 40,000 years, by the claims paid in the year. Most years fall between zero and $3 million, with the peak near $1 million and the average at $1.6 million. Ordinary years make up that hump. Bad years, when every version of the estimator runs 6% low, form a long thin tail from about $3 million to past $9 million. They are one year in 15 and account for 24% of all the claims. A dashed line marks the 1-in-200 year at $8.5 million. A bracket from $1.8 million to $8.5 million marks the capital of $6.7 million, the gap between the claims money collected in that year and the 1-in-200 year.](../images/ai-insurance/insurer-years.png)

*This project's analysis of 28 November 2026, at the 4.5% target. The insurer's premiums come to $3.0 million a year, and claims alone pass that figure about one year in 12.*

The premium follows by arithmetic. Claims of $1,534 a job plus 5% to settle them come to $1,611. The capital is $6,555 for each job. Its owners want 15% a year after tax, which is 19% before tax, and the capital earns about 4% a year by being invested safely. The premium has to supply the other 15%, about $982 a job. That makes $2,593. The seller keeps 12.5% of the premium, so the price is $2,593 divided by 0.875. The answer is $2,963 on an $8 million job, or 0.037% of the contract.

Four assumptions carry that price.

- **The software vendor sells it.** The estimator's vendor sells the policy inside the software as a licensed insurance agent, the way a car maker or a payroll company can sell insurance inside its own product. The analysis allows 12.5% of the premium for selling and running costs on that route. Through an ordinary commercial channel the allowance is 35%, and the same policy costs about $4,000 on an $8 million job (0.050%). No insurer has published an arrangement in which a software vendor acts as its agent for a policy like this one. In the published arrangements the vendor gives its customers a guarantee and the insurer stands behind the vendor.
- **The insurer earns 15% a year after tax on its capital.** Part 1 called that a floor. At 22%, which is what Lloyd's earned in 2025, the premium rises to about $3,600 on an $8 million job (0.045%).
- **The bad year comes one year in 15.** In that year every version of the estimator on the market runs 6% low. Nothing stands behind this assumption yet, because no estimator has a track record.
- **The insurer carries the bad year itself.** It holds its own capital against the worst year in 200 and buys no reinsurance. The next section tries two other ways of carrying that year.

Nothing stands behind the third assumption, so it is worth seeing how much rides on it. For this primer the analysis was run again with one part of the bad year changed at a time: how often it comes, how low the estimator runs in it, and how long the fault lasts before it is caught.

![Nine horizontal bars in three groups, each showing the premium on an $8 million job at the 4.5% target. How often the bad year comes: one year in 30, about $2,700, which is 0.033% of the contract; one year in 15, about $3,000 (0.037%); one year in 8, about $3,300 (0.042%). How low every version runs in the bad year: 3% low, about $2,100 (0.026%); 6% low, about $3,000; 9% low, about $4,800 (0.060%). How much of the year's bidding passes before the fault is caught: a quarter, about $3,000; half, about $4,200 (0.052%); all of it, about $6,500 (0.081%). A dashed line marks the premium with no shared bad year at all, about $1,900 (0.024%).](../images/ai-insurance/bad-year-cost.png)

*This project's analysis of 28 November 2026, run again for this primer. One assumption changes in each bar. The grey bars are the case priced above.*

How often the bad year comes moves the price least. Make it about twice as frequent, or half as frequent, and the premium stays between about $2,700 and $3,300 on an $8 million job (0.033% to 0.042%). How deep the bad year runs and how long it lasts move the price far more. They set the size of the worst year, and the worst year sets the capital. If the fault ran all year, the premium would be about $6,500 (0.081%), more than twice the price of the case above. That difference is what monitoring is worth. With no shared bad year at all, the same policy would cost about $1,900 (0.024%). About a third of the price is there because one model serves every customer.

A premium of $3,000 is too small to sell one job at a time. Munich Re's published approach is a minimum deposit plus a rate that grows with use. So the natural shape is a yearly program that the vendor buys for all of its customers, with the rate per job used to share out the cost. For 30 contractors who each win five $8 million jobs a year, such a program would cost about $444,000 a year at the 4.5% target.

### Is it worth buying?

The analysis can also ask what the policy is worth to the contractor. This is the question that opened Part 1. How much more than its average loss would this firm pay to be rid of its worst years? The answer depends on how much risk the firm can carry. The analysis sums that up in one figure, a **risk tolerance** of $1.4 million for its mid-sized contractor. Roughly, a firm with that tolerance would just accept an even bet between winning $1.4 million and losing $700,000. The more risk a firm can carry, the less a policy is worth to it.

At the 4.5% target the policy is worth about $3,060 on an $8 million job (0.038%), against a premium of about $2,960 (0.037%). It is worth slightly more than it costs, and the margin is thin. Change any one of three things and it is gone. The first is an insurer that wants a return much above 16%. The second is a sale through the ordinary commercial channel, at about $4,000. The third is a contractor able to carry twice the risk.

The margin is also thin beside the luck of one run. The analysis is a simulation, and every run draws fresh random numbers. The figures in this part come from one run. For this primer the same case was run eleven more times. Over the twelve runs the premium came out between about $2,870 and $3,190 on an $8 million job (0.036% to 0.040%), and the policy's worth between about $2,860 and $3,600 (0.036% to 0.045%). The worth was above the premium in eleven runs of the twelve, by about $170 on average. So the policy is probably worth a little more than it costs. And at the target, a premium taken from one run is good to within about 5%, and a figure for what the policy is worth to within about 10%.

| Run | Premium | Worth to the contractor | Worth less premium | What $1 of premium is worth |
|---|---|---|---|---|
| 1 (the run used in this part) | $2,963 (0.037%) | $3,055 (0.038%) | +$92 | $1.03 |
| 2 | $2,988 (0.037%) | $3,298 (0.041%) | +$310 | $1.10 |
| 3 | $3,021 (0.038%) | $3,117 (0.039%) | +$96 | $1.03 |
| 4 | $3,103 (0.039%) | $3,189 (0.040%) | +$86 | $1.03 |
| 5 | $3,050 (0.038%) | $3,078 (0.038%) | +$28 | $1.01 |
| 6 | $3,135 (0.039%) | $3,391 (0.042%) | +$257 | $1.08 |
| 7 | $3,187 (0.040%) | $3,604 (0.045%) | +$417 | $1.13 |
| 8 | $3,108 (0.039%) | $3,169 (0.040%) | +$61 | $1.02 |
| 9 | $2,993 (0.037%) | $3,150 (0.039%) | +$157 | $1.05 |
| 10 | $2,944 (0.037%) | $3,139 (0.039%) | +$195 | $1.07 |
| 11 | $2,868 (0.036%) | $2,862 (0.036%) | -$6 | $1.00 |
| 12 | $3,013 (0.038%) | $3,306 (0.041%) | +$292 | $1.10 |
| Average | $3,031 (0.038%) | $3,196 (0.040%) | +$165 | $1.05 |

*The twelve runs at the 4.5% target, on an $8 million job. Each run uses the same method and assumptions with its own random numbers. The first is the run behind every other figure in this part.*

The shared bad year is part of why the margin is thin. It adds about $1,000 to the price of the policy and only about $600 to what the policy is worth to the contractor. In the case with no shared bad year, the policy is worth about $2,430 on an $8 million job (0.030%) against a premium of about $1,940 (0.024%).

So it matters who carries that year. In the case priced above, the insurer carries it on its own capital. Part 1 described a second way, reinsurance. Part 3 described a third, a cap on the total. For this primer the analysis was run with each. It was also run with every customer on one version of the estimator, where the case above has five.

| Who carries the shared bad year | Premium on an $8 million job | Worth to the contractor | What $1 of premium is worth, over twelve runs |
| --- | --- | --- | --- |
| The insurer, on its own capital. This is the case priced above. | about $2,960 (0.037%) | about $3,060 (0.038%) | $1.00 to $1.13 |
| A reinsurer takes the worst years | about $2,300 (0.029%) | about $3,060 (0.038%) | $1.27 to $1.41 |
| The policy has a yearly cap | about $2,020 (0.025%) | about $2,730 (0.034%) | $1.28 to $1.43 |
| The insurer's own capital, with one version of the estimator and not five | about $3,410 (0.043%) | about $3,060 (0.038%) | 85 cents to 98 cents |

*This project's analysis of 28 November 2026, at the 4.5% target, run again for this primer. One thing changes in each row. The dollar figures come from the same run as the rest of this part, and the last column is the range of twelve runs.*

**The reinsurer.** The insurer buys cover for its own worst years. In the analysis the reinsurer starts to pay when a year's claims pass the level that one year in 10 reaches, and it goes on paying up to the level that one year in 250 reaches. For a book of about 1,000 insured jobs of $8 million each, that is the slice of a year's claims between about $2.8 million and $8.9 million. The reinsurer charges twice what it expects to pay out, about $400,000 a year. The insurer then needs about a fifth of the capital it held before, and the premium falls by about a fifth. The contractor is still paid in full. A reinsurer can carry the year for less because it holds the risk in one very large pool, beside hurricanes and earthquakes that have nothing to do with estimating software. The reinsurer's price is an assumption, and much rides on it. About nine dollars in ten of what this reinsurer pays would be paid in the shared bad years. It is being asked to carry the one risk in the policy that does not pool, and it may want more than twice its expected payments for that. No reinsurer has been asked, and nothing was read for this primer on what such a layer costs. So the next table tries other prices.

| The reinsurer charges | Premium on an $8 million job at the 4.5% target | What $1 of premium is worth at the target, over twelve runs | The policy is worth its cost above a typical miss of |
| --- | --- | --- | --- |
| Twice what it expects to pay. This is the case in the first table. | about $2,300 (0.029%) | $1.27 to $1.41 | below 3.5% |
| Three times | about $2,530 (0.032%) | $1.16 to $1.30 | about 3.3% |
| Four times | about $2,750 (0.034%) | $1.07 to $1.21 | about 4.0% |
| Five times | about $2,980 (0.037%) | 99 cents to $1.13 | about 4.3% |
| Six times | about $3,210 (0.040%) | 92 cents to $1.06 | about 4.6% |

*The same analysis and the same slice of the year's claims, at five prices for the reinsurance. The dollar figures come from the same run as the rest of this part. The last two columns come from twelve runs, and the last one is their average. At three times, the runs put that edge anywhere from 2.0% to 4.1%.*

At three times its expected payments the reinsurer still leaves the policy worth about a fifth more than it costs at the target. At five times it does no better than the insurer's own capital, and the bottom edge of the band is back where it started. So the reinsurer earns its place only if it will carry a shared software failure for much less than that.

**The cap.** The policy itself can carry a limit. Here the insurer pays out no more in any one year than twice the claims it expects, about $3.1 million on the same book. In a year that passes the limit, every claim is cut in the same proportion. This is the aggregate limit of Part 3. In the analysis the cut comes in about nine bad years in ten, and across the bad years the policy pays a little over 60 cents on each dollar claimed. The premium falls by about a third, because the insurer needs less than a third of the capital. Over the years the policy pays about a tenth less, and it is worth about a tenth less to the contractor. The cap needs no reinsurer and no guess at a reinsurer's price. Its cost is the part of the bad year that it hands back to the contractor, and that is already counted in what the capped policy is worth.

**Many versions.** The last row is not a contract. The case priced above assumes that the insurer's customers are spread over five versions of the estimator. In an ordinary year each version leans a little high or low on its own, and across five versions those small leans partly cancel. With every customer on one version they do not. The shared bad year hits every version alike in both cases. Even so, with one version the insurer needs about 40% more capital, and the premium is about 15% higher. So an insurer has a reason to want its book spread across versions, and across vendors.

Go back to the first table and its last column. With a cap, or with a reinsurer at twice its expected payments, the policy at the target was worth about a third more than it cost, and it was worth more than it cost in every one of the twelve runs. With one version it was worth less than it cost in every run. So the thin margin above belongs to one way of carrying the shared year. It is not a verdict on the policy.

The answer changes with the estimator's accuracy. For this primer the analysis was run again at twelve levels, from a typical miss of 2% to one of 9%.

![Two line charts over the estimator's typical miss, from 2% to 9%, for the same policy on an $8 million job. The top chart shows what each $1 of premium is worth to the contractor. A solid line is the policy when the insurer carries the shared bad year on its own capital. It is about 55 cents at a miss of 2% to 3%, reaches $1.00 at 4%, is $1.03 at the 4.5% target and about $1.55 at 9%. A dashed line is the same policy when a reinsurer carries the worst years. It stays above $1.00 across the chart, between about $1.10 and $1.55, and is $1.33 at the target. The bottom chart shows the contractor's yearly gain over estimating by hand. It falls from about $1.1 million at 2% to about $680,000 at the 4.5% target and to zero at 8%. A shaded band from 4% to 8% marks where the policy on the insurer's own capital is worth more than it costs and the bot still beats estimating by hand. A lighter shading around each line shows the range of twelve runs of the analysis. For the solid line that range is 78 cents to $1.00 at a miss of 4%, and $1.00 to $1.13 at the 4.5% target. For the dashed line it is 85 cents to $1.42 at a miss of 2% to 2.5%, and above $1.00 in every run from 3.5% up. The premium on an $8 million job runs from $540 at 2% to $2,200 at 4%, $6,900 at 6% and $18,400 at 9%.](../images/ai-insurance/accuracy-window.png)

*The analysis of 28 November 2026, run again for this primer. It has two published cases, at 2.5% and 4.5%. The other ten points join them with a straight line and carry it on. Each line is one run, and the shading around it is the range of twelve runs. The dashed line is the reinsurer's row of the table above.*

Take the solid line first. It is the policy as priced above, with the insurer carrying the shared bad year on its own capital. Below a typical miss of about 4%, the policy costs more than it is worth to the contractor. At 2.5%, the most hopeful accuracy, the premium is about $750 on an $8 million job (0.009%), and the policy is worth only about $410 (0.005%). A bot that good rarely needs the policy. The payments it can expect come to about $170 a job. Most of the premium pays for the capital that the insurer holds against the shared bad year, and in the analysis that year runs just as low for an accurate estimator as for a poor one. Above 4% the policy is worth more than it costs, and the gap widens. At a typical miss of 6% the premium is about $6,900 (0.086%) and the policy is worth about $8,500 (0.106%).

The dashed line is the same policy when a reinsurer carries the worst years. The premium is lower at every level of accuracy. In proportion it falls most where the estimator is most accurate, because that is where the bad year makes up most of the price. At a typical miss of 2.5% the premium falls from about $750 to about $350 on an $8 million job (0.004%). With the reinsurance priced at twice its expected payments, the policy was worth more than it cost in every one of the twelve runs from a typical miss of 3.5% up. Below 3% the payments are so rare that the runs disagree, and the analysis cannot say. A yearly cap gives nearly the same line from 3% up. It also shrinks the policy. At a miss of 2.5% the capped policy would cost about $150 on an $8 million job (0.002%) and be worth about $170.

The insurance is not what ends the band at the top. The bot is. The contractor's gain over estimating by hand shrinks as the bot gets less accurate, and at a typical miss of about 8% it is gone. Past that point the contractor does better with a careful person. The prototype sits far beyond the right-hand edge of the figure, with a typical miss of about 18% against winning bids. At its measured accuracy the premium would be about $188,000 on an $8 million job (2.3%). The contractor in the analysis would also do worse than one who estimates by hand, by about 4.7% of the work it wins, before paying any premium.

So insurance earns its place in a band. Above the band the bot is not worth using. Below it the premium is mostly the cost of the insurer's capital for the shared bad year, and the policy is not worth that price to the contractor. A reinsurer or a cap takes most of that bottom edge away. Inside the band is a tool that is good enough to trust on most days and not yet good enough to trust alone.

The edges belong to this analysis, and they move a little from run to run. The shading in the figure shows by how much. Over the twelve runs the bottom edge of the solid line fell between a typical miss of 4.0% and 4.5%, and the run drawn in the figure is the lowest of them. So on the insurer's own capital the 4.5% target sits at the edge of the band and not safely inside it. The table below gives each edge as the range of the twelve runs, and moves it by changing one assumption at a time.

| What changes | The policy is worth its cost above a typical miss of | The bot beats estimating by hand up to a typical miss of |
| --- | --- | --- |
| Nothing. This is the solid line in the figure. | 4.0% to 4.5% | 7.6% to 8.3% |
| The insurer wants 22% a year, where the figure has 15% | 5.0% to 5.4% | 7.6% to 8.3% |
| The policy is sold through an ordinary commercial channel | 5.8% to 7.5% | 7.6% to 8.3% |
| The contractor can carry twice the risk, a tolerance of $2.8 million | 7.0% to 7.7% | 7.6% to 8.3% |
| Estimating by hand costs half as much, $20,000 on an $8 million job | 4.0% to 4.5% | 6.2% to 7.0% |
| A reinsurer carries the worst years at twice its expected payments. This is the dashed line. | below 3.5% | 7.6% to 8.3% |
| The policy has a yearly cap | below 3.5% | 7.6% to 8.3% |

*The same analysis, with one assumption changed in each row. Each cell is the range of twelve runs. The edges are read between the twelve levels of accuracy that were run. With a reinsurer or a cap the policy was worth its cost in every run from a typical miss of 3.5% up, and below that the runs disagree.*

The top edge moves only with the cost of estimating. The bottom edge moves a long way, and in both directions. Under the second, third or fourth row the policy costs more than it is worth at the 4.5% target, and the band shrinks toward its top. Under the last two rows the bottom edge drops out of sight, and from a typical miss of 3.5% up to the top edge the policy was worth its price in every run. So the contractor's own case for buying rests on three things. A cap, or a reinsurer at a price well under five times its expected payments, takes most of the shared bad year off the insurer's capital. The vendor sells the policy cheaply. And the contractor is a firm that one bad year can hurt. The three do not stand in for one another. With a reinsurer but an ordinary commercial channel, the policy at the target is worth only about what it costs.

**What the contractor gains.** Most of the gain in the analysis does not come from the insurance. It comes from cheaper estimating. With the bot at the 4.5% target, the contractor's average yearly profit is higher by about 1.6% of the work it wins, which is roughly $680,000 a year, and between about $640,000 and $750,000 across the twelve runs. The share of years that end in a loss falls from 21 in 100 to 9 in 100. The analysis gives hand estimates a typical miss of 5%, so the comparison is between a careful person and a slightly better machine at half the cost.

The policy's own part in those numbers is small. What it adds is harder to count. It puts an outside party's money behind the claim that the machine is that good.

### Where it strains

An honest account of a design says where it could fail. This one has eight weak points.

1. **The benchmark does not exist yet.** The design rests on a published reference price that is accurate to within a few percent. Nobody has built one. This project's own early attempt at a reference can price in full only about 12 in 100 of the large Texas contracts it was tried on.
2. **The test record does not exist either.** Part 3 put the need at about 540 bids for the typical miss and about 4,300 for the rate of very large misses. The prototype has 224, from a test run by its own builders, against winning bids. On that record its typical miss is about 18%, or about 17% once the benchmark's own scatter is taken out. The target is 4.5% against the contractor's own cost, which no record of winning bids can show.
3. **The reference price is an estimate too.** If it is 5% off, a claim can be off by 5% of the contract in either direction. The deductible is there to absorb that, and it may not be enough. Costs also differ from one firm to the next, by about 11% in the analysis, and a reference that knew nothing about the bidding firm would sit about that far from its cost. The analysis was run that way for this primer. The insurer is protected, because a claim is never more than the bid's distance below the reference, and the premium falls by a quarter to a third. The contractor bears the error. Ten bids in 100 go back to a person to be priced by hand, where the case priced above has two. The policy pays on about 5 won jobs in 1,000, where it paid on 9. And the contractor's yearly gain over estimating by hand falls by about $80,000, averaged over twelve runs.
4. **The shared error.** One version of the estimator, many contractors, one bad year. Munich Re's standard policy leaves systemic risks out, and nothing public says how it would treat an error shared by all the customers of one vendor. In the analysis, who carries that year decides whether the policy is worth buying at the target. No reinsurer has been asked to carry it or to price it, and a cap hands part of it back to the contractor.
5. **Who buys.** The contractors keenest to insure may be the ones who trust their bot least, which is the adverse selection of Part 1. A program that the vendor buys for every customer is one answer.
6. **The winner's curse.** The lowest bidder on a job is often the one whose estimate was most wrong on the low side. Oil companies learned this about lease auctions in the 1970s. An estimator that is fair on average will still look low on the jobs it wins. The analysis allows for this, and a real test record would have to as well.
7. **Nobody has asked an insurer.** No insurer has reviewed this design. Selling insurance inside software also takes a licence in each state or province, and an insurer willing to hand over that authority.
8. **A loss has no single cause.** The trigger splits a loss into the bot's share and everything else, as if each dollar had one cause. Richard Cook, a physician who studied how complex systems fail, argued that this is the wrong picture. Naming a root cause after a failure is, in his words, "fundamentally wrong". His reason is plain once stated. Small faults are common in any complicated job, and nearly all of them are caught. A real failure needs several of them at once, each one necessary and none of them enough alone. Take any one away and nothing fails, so afterwards any one of them can be called the cause, and hindsight makes the one that was picked look obvious. A losing job is like that: a low price, an unclear drawing, a decision to bid anyway, a price rise, a slow crew. The design does not answer Cook by finding the true cause. It stops looking for one. The policy pays on a number fixed on award day, and the gap to the reference price is called the bot's error by agreement, in the way a crop policy treats the county's result as the farm's. That is why a claim is quick to settle. The cost of the agreement is the basis risk of point 3: for any one job, the payment can be too large or too small.

Set against the four conditions in the short answer, the worked example stands like this.

| The condition | What the design calls for | Where the estimator stands today |
| --- | --- | --- |
| The error has been measured on a fair test | An independent test on about 540 bids, and about 4,300 to count the very large misses | A self-test on 224 contracts. Its typical miss against winning bids is about 18%. The target, against the contractor's own cost, is 4.5% |
| The policy pays on numbers that neither side can move | A published reference price that is accurate to within a few percent | Not built. The project's early attempt prices in full about 12 in 100 of the large contracts it was tried on |
| The customer keeps the first part of any loss | The first 5% of the contract price and 20% of the rest | Designed, and priced in the analysis |
| The insurer can survive the shared bad day | Capital of about $6,600 for each $8 million job (0.08% of the contract), or about a fifth of that with a reinsurer, and a fault that is caught within a quarter of the year | Priced in the analysis on an assumed bad year, one year in 15. No insurer or reinsurer has reviewed it |

None of these is a reason to stop. Each one is a piece of work with a name on it, and the first two come before all the others.

### A recipe for any AI product

The estimator is one case. The same seven questions apply to any AI product whose mistakes cost money.

1. **What is the task?** Name one job the AI does, as narrowly as you can.
2. **What does a miss cost, and who pays today?** If nobody loses money, there is nothing to insure.
3. **What is the benchmark?** Either the truth arrives later, or both sides accept a reference in its place.
4. **What is the test record?** How many cases, how close to real use, measured against what, and who ran the test.
5. **Where is the tolerance band?** The size of miss that users can live with becomes the deductible.
6. **What do the customers' losses have in common?** The answer sets the cap, the capital and the case for a reinsurer.
7. **Who sells the policy, and what does selling it cost?** The cheapest seller is usually whoever already has the customer.

The table runs three products through the first few questions.

|  | A customer-service chatbot | A loan-approval model | The estimator |
| --- | --- | --- | --- |
| The task | Answer questions about one company's rules | Approve or decline one kind of loan | Price one kind of construction job |
| A miss | A wrong promise to a customer | A loan that is not repaid | A bid that is too low |
| The benchmark | The company's written rules | Whether the loan defaults | A published reference price |
| When the truth arrives | At once | Years later | On award day |
| What customers share | The model, and the company's own documents | The model, and the economy | The model, and its price data |

### The whole argument in ten lines

1. Insurance swaps a small certain cost for protection from a large uncertain one. People pay more than the average loss because the worst case hurts more than the average says.
2. A pool is predictable only when its losses arrive separately. One AI model serving every customer is one coastline. In the worked example that shared risk is about a third of the price.
3. A premium pays the claims, the costs and a return on the capital held against the worst year. Where the bad year is shared, capital can be the largest part of what is added to the claims.
4. Crop insurance shows how to insure a business result that the customer partly controls. Fix what is expected in advance, pay on published numbers, and leave the first slice of a loss with the customer.
5. The price of paying on published numbers is basis risk. Farmers seem to accept it for the top slice of a loss and not for the bulk of it.
6. AI insurance exists, and most of it is less than two years old. It pays when a measured error rate is passed, or when an outsider makes a claim. Ordinary policies are starting to exclude AI.
7. An insurer prices a test record. It wants the lean, the typical miss, the rate of gross misses, proof that the same input gives the same answer, and a version that stays put.
8. A short record gets partial weight. A hundred clean test cases cannot rule out a failure every 34 tries.
9. In the worked example the policy costs about $3,000 on an $8 million job (0.037% of the contract) once the estimator reaches a typical miss of 4.5%. On the insurer's own capital the policy is only just worth that price to the contractor, and below a typical miss of about 4% it is not. With a yearly cap, or a reinsurer at the price assumed here, it costs a fifth to a third less and is worth buying. Above about 8% the estimator no longer beats estimating by hand.
10. The project's prototype is at about 17% on its own account, and about 18% as measured against winning bids. The published reference price and the independent test record that the design needs do not exist yet, and they come first.

### The helmet

Steve Jobs called the computer a bicycle for the mind, and the writer Venkatesh Rao has carried the image over to AI. It suits this subject. A person who checks every answer the machine gives is riding with training wheels. That is the right way to start, and it is also slow, and it is not what a bicycle is for.

Insurance is the helmet. A helmet does not prevent a fall. It makes the fall survivable, and it makes a careful rider willing to set off. The places where cycling is safest did not get there with helmets alone. They built lanes, wrote rules, and grew a habit of watching for riders. For AI products the lanes are standards and test records, and Part 3 showed that insurers will not sell the helmet until the lanes are there.

That may be the most useful thing the insurance view offers. An insurer is a party with money at stake and no reason to be polite about the machine. Before it will sell a policy, the product's error has to be measured on a fair test, its versions locked, its outputs logged, and its worst day given a size. A product that can be insured is one whose risks somebody has taken the trouble to count.

## Glossary

The terms in bold through the primer, in alphabetical order.

- **Accumulation.** Many policies that can all claim at once because they share one cause, such as one AI model serving every customer.
- **Adverse selection.** The people keenest to buy a policy tend to be the ones most likely to claim.
- **Aggregate limit.** The most an insurer will pay in a year across every customer of one AI model.
- **Basis risk.** The gap between what an index policy pays and what the customer actually lost.
- **Bias.** A lean to one side. The AI's answers are too low on average, or too high.
- **Calibrated.** An AI is calibrated when its stated confidence matches how often it is right.
- **Capital.** The owners' money that an insurer holds so that it can still pay claims in a very bad year.
- **Combined ratio.** Claims plus costs as a share of premium. Below 100% the insurer made money on its policies.
- **Conformal prediction.** A way to turn a test record into a range around each answer, with a stated chance that the truth lies inside it.
- **Correlated risk.** Losses that tend to arrive together, such as houses on one coast in a hurricane.
- **Credibility.** The weight an insurer gives to a risk's own record when it sets a price. A short record gets less weight, and the rest comes from similar risks.
- **Deductible.** The first part of a loss, which the customer pays.
- **Drift.** A change in how an AI performs after it was tested, because the model or the world around it has changed.
- **Expected loss.** The average loss over a very long run: the size of the loss multiplied by its chance.
- **Failure rate.** The share of an AI's answers that fall outside the tolerance band.
- **Futures price.** A price agreed on an exchange today for goods to be delivered later.
- **Gross miss.** A rare answer that is wildly wrong, as opposed to everyday scatter. A test has to count gross misses separately.
- **Independent.** Two losses are independent when one happening says nothing about whether the other will.
- **Index.** A published number that decides whether a policy pays, and that no customer can move.
- **Law of large numbers.** The more separate risks in a pool, the closer the pool's average loss comes to the expected loss.
- **Liability.** Responsibility in law for harm done to someone else. Liability insurance pays the claim and the cost of defending it.
- **Limit.** The most a policy will pay.
- **Loading.** The part of a premium above the expected loss. It pays the insurer's costs and its return.
- **Loss ratio.** Claims as a share of premium.
- **Margin.** Revenue minus costs.
- **Margin insurance for construction bids.** This project's name for a policy that pays when an AI estimator's low bid costs a contractor its margin.
- **Moral hazard.** People take less care once someone else will pay for the loss.
- **Own loss.** Money that the insured business itself loses, with no outsider involved.
- **Performance guarantee.** A policy that pays when an AI does worse than a promised level, such as an agreed error rate.
- **Premium.** The price of a policy.
- **Reference price.** What a job should cost according to a published method fed with published, dated prices.
- **Reinsurer.** An insurer of insurers. It takes a slice of an insurer's risk in return for a slice of its premium.
- **Risk aversion.** Preferring a small certain cost to a small chance of a ruinous one.
- **Risk tolerance.** One figure for how much risk a firm can carry. A firm with a risk tolerance of $1.4 million would just accept an even bet between winning $1.4 million and losing half as much.
- **Share.** The split of a loss above the deductible between the insurer and the customer. Insurers call it coinsurance.
- **Spread.** How widely an AI's answers scatter around their own middle.
- **Tolerance band.** The margin of error the customer agrees to live with. A miss inside it does not count as a failure.
- **Trigger.** The point at which a policy starts to pay.
- **Typical miss.** This primer's one-figure summary of spread, which statisticians call the standard deviation. An AI lands within its typical miss about two times in three.
- **Underwriter.** The person at an insurer who decides which risks to take and at what price.

## Sources

Each source carries a mark. **Read in full** means the whole text was read. **Read in part** means an abstract, a section or an extract. **Not read** means the source is known only through another source named beside it. Most of the reading was done by research agents and then checked. The project's research notes hold the long lists, with a link for every source; they are not published with the book.

**Part 1: How insurance works**

- National Association of Insurance Commissioners, "U.S. Property & Casualty and Title Insurance Industries, 2025 Full Year Results". Read in full. The premium dollar, the ten-year record and the return on the owners' money come from it.
- Verisk and the American Property Casualty Insurance Association, news release of 25 March 2026 on the 2025 results. Read in part.
- Kenneth Arrow, "Uncertainty and the Welfare Economics of Medical Care", American Economic Review, 1963. Jan Mossin, "Aspects of Rational Insurance Purchasing", Journal of Political Economy, 1968. Not read for this primer. The two results are given as textbooks state them.
- Lloyd's of London, press release on its full year results for 2025, 19 March 2026. Read in part. It gives a return on capital of 22.0%, up from 21.0% for 2024.
- The fire example and every figure marked as made up are illustrations, not data.

**Part 2: Crop insurance**

- USDA Risk Management Agency: the Margin Protection policy, handbook (July 2024), fact sheet and questions and answers; the Margin Price Provisions for corn; the Coarse Grains Crop Provisions, for the yield and revenue examples; the Standard Reinsurance Agreement for 2027; the Summary of Business reports; and the table "Crop Year Government Cost of Federal Crop Insurance Program" of March 2024. Read in full or in part by a research agent. The tables were hard for a machine to read. The column labels of the cost table were worked out by arithmetic and checked row by row.
- Congressional Research Service, "Federal Crop Insurance: A Primer", report R46686, 2021. Read in full.
- U.S. Government Accountability Office, "Crop Insurance: Update on Opportunities to Reduce Program Costs", GAO-24-106086, 2023. Read in part.
- USDA Economic Research Service, "Crop Insurance at a Glance", 2025. Read in full.
- Swanson and others, "Margin Protection: Description and a Review of Experience", farmdoc daily, University of Illinois, 30 August 2022. Read in full. The Mercer County case comes from it.
- Watts and Associates, "Margin Protection Overview, 2025 Crop Year". Read in full.
- Skees, Black and Barnett, "Designing and Rating an Area Yield Crop Insurance Contract", American Journal of Agricultural Economics, 1997. Read in full. Halcrow's paper of 1949 is known through it and was not read.
- Hazell and others, "The Potential for Scale and Sustainability in Weather Index Insurance", IFAD and the World Food Programme, 2010. Read in part. The definition of basis risk comes from it.
- Coble and others, "A Comprehensive Review of the RMA APH and COMBO Rating Methodology", 2010. Read in part.

**Part 3: Insuring an AI product**

- Moffatt v. Air Canada, 2024 BCCRT 149, British Columbia Civil Resolution Tribunal. Read in full.
- Munich Re, published material on its aiSure policies, and two papers by its staff: Singh and others, "Distribution-free risk assessment of regression-based machine learning algorithms", 2023, and Li, Sarna and Lin, "Quantifying Correlations of Machine Learning Models", 2025. Read in this project's earlier notes and in part for this primer.
- Financial Times, 22 December 2025, for the phrase "excess errors". Taken from this project's note of 24 November 2026.
- Pages and news reports on Armilla, the Artificial Intelligence Underwriting Company and its AIUC-1 standard, ElevenLabs, Testudo, Relm, HSB, Cowbell and Beazley; Trades Coverage data on exclusions as reported by PHCP Pros; Gallagher on the exclusion form for contractors; Deloitte, "Risk insurance for AI", 29 May 2024. Read in part by a research agent. Six of these were opened a second time to check the numbers used here.
- Duane Morris, "AI bidding errors: who bears the risk?", 30 September 2025, for the law firm's view of who carries a bid error. Only the opening of the article was open to read.
- Miller, "Adding Error Bars to Evals", 2024. Read in full.
- Atil and others, "Non-Determinism of 'Deterministic' LLM Settings", 2024. Kim and others, "Correlated Errors in Large Language Models", 2025. Kleinberg, Sinanaj and Tardos, "Price of Anarchy of Algorithmic Monoculture". ISO 5725-1:1994. NIST, "AI Risk Management Framework", 2023. Read in part.
- Chen, Zaharia and Zou, "How is ChatGPT's behavior changing over time?", 2023. Sclar and others on prompt formatting, 2023. Guo and others, "On Calibration of Modern Neural Networks", 2017. Angelopoulos and Bates on conformal prediction, 2021. Abstracts only.
- Newman, "If Almost Nothing Goes Wrong, Is Almost Everything All Right?", JAMA, 1995. First paragraph only. It restates the rule of three from Hanley and Lippman-Hand, 1983, which was not read.
- The credibility standard of 1,082 claims and the square-root rule are given as actuarial textbooks state them. The standard is arithmetic, like the rule of three. No source was read for this primer. Teaching notes of the Casualty Actuarial Society were seen in search results only.
- The record of 224 Texas highway contracts is this project's own test of its prototype estimator against published bid results. It is a development self-test, not an independent audit. The project's run notes of 28 November 2026 describe it as a walk-forward test. The estimator's own files were not opened for this primer.
- The three-way split of that record's scatter is this project's own arithmetic, in scatter\_split.py in the project's working files. It is repeated there on 372 smaller contracts from the same test. The same script checks the winning bid's share against the spread between rival bids that the analysis uses for Texas. People who compare clocks call the sum the three-cornered hat. No source on it was read for this primer. The name was seen only in search results, among them pages of the United States National Institute of Standards and Technology.
- The range set on half of that record and checked on the other half is this project's own arithmetic too, in conformal\_check.py in the project's working files. The rule for how many test cases to leave outside the range is the method's usual one. It is given from general knowledge, since only the abstract of Angelopoulos and Bates was read.

**Part 4: The worked example**

- Every premium, payout and comparison with hand estimating comes from this project's analysis of 28 November 2026. The numbers are the output of a simulation under stated assumptions. They are not quotes from any insurer.
- The chart of the policy's worth by accuracy comes from the same analysis, run again for this primer at twelve levels of accuracy. Only the 2.5% and 4.5% levels are cases of the 28 November run. The other ten join those two with a straight line and carry it on. The script is accuracy\_sweep.py, in the project's working files. The chart of the insurer's 40,000 years and the four moves described with it come from insurer\_years.py in the same folder. The chart of what the shared bad year costs comes from shared\_error\_sweep.py, which changes one bad-year assumption at a time. The twelve runs with fresh random draws come from seed\_check.py. The table of who carries the shared bad year comes from shared\_year\_carriers.py, and the dashed line and the last two rows of the table of edges from carrier\_edges.py. The run with a less accurate reference price is reference\_sweep.py. The table of prices for the reinsurance comes from reinsurance\_price.py. No source on what reinsurers charge for a layer of this kind was read for this primer. The two average payments in the four moves are averages over the twelve runs, because one run holds only about 100 such payments.
- Capen, Clapp and Campbell, "Competitive Bidding in High-Risk Situations", Journal of Petroleum Technology, 1971, for the winner's curse in oil lease auctions. Not read for this primer.
- Richard I. Cook, "How Complex Systems Fail", Cognitive Technologies Laboratory, University of Chicago, 1998, revised 2000. Read through a tool that gave the headings word for word and the rest in summary. The heading and first sentence of its point 7, on root causes, were checked against a second copy.
- Travelers, published material on its project loss insurance, as recorded in this project's note of 28 November 2026.
- USD.AI, "USD.AI and Barkr Add Residual Value Protection to GPU Loans", 6 February 2026, for the statement that Barker's warranty on GPU-backed loans is suspended during a market-wide shock. Read in part. The warranty's own wording is not public.
- Venkatesh Rao, "On Learning to Ride Your Brain". Not read for this primer. The bicycle image is used as chapter 18 of Bot Procurement uses it.

**Where the long lists are.** The project's research notes, with a link for every source, and the code that draws the figures are kept in the project's working files. They are not published with the book.
