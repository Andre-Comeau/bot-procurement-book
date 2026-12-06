# Appendix H. Insuring an AI estimator: a worked example

*One $8 million bid, and the policy that could stand behind it*

This appendix goes with chapters 3 and 13, [insuring the bidder's margin](06e-the-underwriters-chapter.md) and [the insurers](06f-the-insurers.md). It is the worked example from a longer, illustrated primer on how insurance could cover any AI product, [AI insurance: a primer](companion-ai-insurance-primer.md), published beside the book. The primer's first three parts explain how insurance works, what crop insurance teaches, and who insures AI today; this appendix points to them where it leans on them.

**The short answer.** An AI product's mistakes can be insured when four things hold. Its error has been measured on a fair test. The policy pays on numbers that neither the customer nor the insurer can move. The customer keeps the first part of any loss. And the insurer has the money to survive the day the AI is wrong for all of its customers at once. Insurers already sell policies of this kind for some AI products. Nobody sells one for an estimator's bid price today, as far as this project has found. The worked example below shows what it would take. In this project's model the policy costs about $3,000 on an $8 million job, which is 0.037% of the contract, once the estimator reaches its accuracy target. Whether it is worth that to the contractor turns out to depend on how accurate the estimator is, and on who carries the bad day that all of its customers share. The project's own prototype, the estimator rebuilt in late November 2026 (chapter 16), is still far from that target.

A note on the numbers. Every figure here is one of three things. It is a published number, with its source listed at the end. Or it comes from this project's own pricing model or test record, and says so. Or it is an illustration, and says so. Dollar amounts are US dollars.

## The worked example

This appendix runs one case through the ideas of chapter 3: an AI estimator, one $8 million bid, and the policy that would stand behind it. The policy is not on sale anywhere. It is a design that this project has been testing with a pricing model. Every number below comes from that model, and the assumptions behind it are named where they matter.

### The risk

A contractor wins public work by bidding a fixed price. If the price turns out to be too low, the contractor still has to build the job and absorbs the difference. A bid that is 10% low on an $8 million job costs $800,000, which for a mid-sized firm is much of a year's profit.

Guarding against that mistake is expensive. The model assumes that a careful estimate by hand costs about half a percent of the bid, which is $40,000 on an $8 million job. Its mid-sized contractor bids on 31 such jobs a year and wins about one in six. So it spends about $1.2 million a year on estimates, most of them for jobs it does not win.

An AI estimator could cut that cost sharply, and the model assumes it halves it. The catch is trust. Nobody should stake $8 million on a machine's number without knowing how often the machine is wrong and who pays when it is. The full primer's Part 3 showed that getting insured forces an answer to the first question. The policy in this part is an answer to the second.

The project calls the policy **margin insurance for construction bids**, after the crop plan in the full primer's Part 2 that it borrows from.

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

A job can overrun for many reasons. The bot priced it wrong. Steel went up after the bid. The ground was worse than the drawings showed. The crew was slow. An insurer will take only the first of these. The others are either the contractor's own business, which is the moral hazard of the full primer's Part 1, or the whole market's business, which is the hurricane.

The answer borrowed from crop insurance is a **reference price**. It is what the job should cost according to a published method fed with published, dated prices. This part assumes that such a reference exists as an open standard, which today it does not. On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The gap between the two is the bot's error, and it is fixed on that day. Whatever happens to prices afterwards is the contractor's risk, as it is now.

![A horizontal bar showing one job in three prices. The bid was $8.0 million. The reference price on award day was $8.8 million. The job cost $9.3 million to build. The $1.3 million shortfall splits into the bot's error of $800,000 and price rises of $500,000. A second bar shows who pays: the contractor keeps the first $400,000, the policy pays $320,000, the contractor's 20% share is $80,000, and the contractor carries the $500,000 of price rises as it does today.](../images/ai-insurance/trigger-split.png)

*A made-up claim on an $8 million contract.*

In the figure the bid was $8.0 million and the reference price on award day was $8.8 million. The job finally cost $9.3 million to build. The shortfall is $1.3 million, and the policy looks only at the $800,000 of it that the bot caused. The contractor keeps the first $400,000 of that. The policy pays 80% of the other $400,000, which is $320,000. The $500,000 of price rises stays with the contractor, as it would today.

Two rules keep the trigger honest. The policy never pays more than the job really lost, so a low bid on a job that turned out well pays nothing. And neither side can move the number. The contractor does not control the reference price, and the insurer cannot argue with a published one.

A trigger of this kind is not this project's invention. The mortgage policy in the full primer's Part 3 was described in the same terms: it pays for "excess errors" in the AI, and not for what interest rates or the housing market did. Another case is the warranty that Barker, a company that values hard assets, gives on loans secured by GPU servers. Its lending partner USD.AI says the warranty is suspended during a market-wide shock. What is new here is the benchmark. Those policies measure the AI against something that happened, such as a loan that defaulted. This one measures it against another estimate. If the reference price is itself wrong, the claim is wrong by the same amount. The full primer's Part 2 called that basis risk, and it is the main open question in the design.

### The dials

![A chart of who pays as the gap between the bid and the reference price grows on an $8 million contract. Up to $400,000, which is 5% of the contract, the contractor pays everything. Beyond that the policy pays 80 cents of each further dollar. The range ends at a gap of $1.41 million, where the bid is 15% below the reference price and the policy's payment reaches its maximum of $810,000. Beyond that point a person re-prices the bid by hand and it is not insured.](../images/ai-insurance/bid-policy.png)

*The policy this project has been testing. It is a proposal used for modelling and not a product on sale.*

The policy uses the three dials from the full primer's Part 1.

- **The contractor keeps the first 5%.** On an $8 million contract that is $400,000. A deductible of this size keeps small misses out of the policy. It is also set at about the reference price's own margin of error, so that a claim needs a gap bigger than the noise in the benchmark.
- **The policy pays 80% of the rest.** The contractor pays the other 20%, and so still has a reason to check the bot's work.
- **The policy has a range.** If the bot's price comes out more than 15% below the reference price, the software stops and a person re-prices the job by hand. That bid is not insured. So the most the policy can pay on an $8 million contract is about $810,000, which is 10% of the contract.

The range does two jobs. It caps the insurer's worst case on any one contract. And it catches the bot's wildest misses before they become bids, which protects the contractor better than any payment would. With an estimator at the realistic accuracy target, the model sends about 2 bids in 100 back to a person.

### The price

The premium is charged on each job won, as a share of the contract price, in the way a contractor's bond is priced. For an estimator with a typical miss of 4.5%, the model puts it at about $3,000 on an $8 million job, which is 0.037% of the contract.

Of each $100 of that premium, $52 pays expected claims, $3 settles them, $12 covers selling and running the policy, and $33 pays the owners of the insurer's capital. Chapter 3 sets it beside the industry's in a figure. This policy spends less on selling and far more on capital, because its bad year is a shared one.

**How the model gets there.** The pricing model is a simulation. It reaches the price in four moves.

1. **It plays out 60,000 tenders.** In each one the bot and its rivals price the same job, each with its own costs and its own errors, and the lowest price wins. The bot wins about one tender in six.
2. **It works out what the policy would pay on every job the bot wins.** With the estimator running true, about 9 won jobs in 1,000 draw a payment, and the average payment is about $110,000.
3. **It plays out 40,000 years for an insurer with about 1,000 insured jobs a year.** In every year each version of the estimator leans a little high or low. One year in 15 is a bad one, in which every version runs 6% low. In the model the fault is caught after a quarter of the year's bids. Of the jobs won at those low prices, about 7 in 100 draw a payment, and the average payment is about $148,000.
4. **It reads the price off those years.** Claims average about $1,530 for each $8 million job. The worst year in 200 brings $8.5 million of claims, about $6.7 million more than the claims money collected in such a year. That gap is the capital the insurer has to hold.

![A histogram of the model insurer's 40,000 simulated years, by the claims paid in the year. Most years fall between zero and $3 million, with the peak near $1 million and the average at $1.6 million. Ordinary years make up that hump. Bad years, when every version of the estimator runs 6% low, form a long thin tail from about $3 million to past $9 million. They are one year in 15 and account for 24% of all the claims. A dashed line marks the 1-in-200 year at $8.5 million. A bracket from $1.8 million to $8.5 million marks the capital of $6.7 million, the gap between the claims money collected in that year and the 1-in-200 year.](../images/ai-insurance/insurer-years.png)

*This project's pricing model of 28 November 2026, at the 4.5% target. The insurer's premiums come to $3.0 million a year, and claims alone pass that figure about one year in 12.*

The premium follows by arithmetic. Claims of $1,534 a job plus 5% to settle them come to $1,611. The capital is $6,555 for each job. Its owners want 15% a year after tax, which is 19% before tax, and the capital earns about 4% a year by being invested safely. The premium has to supply the other 15%, about $982 a job. That makes $2,593. The seller keeps 12.5% of the premium, so the price is $2,593 divided by 0.875. The answer is $2,963 on an $8 million job, or 0.037% of the contract.

Four assumptions carry that price.

- **The software vendor sells it.** The estimator's vendor sells the policy inside the software as a licensed insurance agent, the way a car maker or a payroll company can sell insurance inside its own product. The model allows 12.5% of the premium for selling and running costs on that route. Through an ordinary commercial channel the allowance is 35%, and the same policy costs about $4,000 on an $8 million job (0.050%). No insurer has published an arrangement in which a software vendor acts as its agent for a policy like this one. In the published arrangements the vendor gives its customers a guarantee and the insurer stands behind the vendor.
- **The insurer earns 15% a year after tax on its capital.** The full primer's Part 1 called that a floor. At 22%, which is what Lloyd's earned in 2025, the premium rises to about $3,600 on an $8 million job (0.045%).
- **The bad year comes one year in 15.** In that year every version of the estimator on the market runs 6% low. Nothing stands behind this assumption yet, because no estimator has a track record.
- **The insurer carries the bad year itself.** It holds its own capital against the worst year in 200 and buys no reinsurance. The next section tries two other ways of carrying that year.

Nothing stands behind the third assumption, so it is worth seeing how much rides on it. For this primer the model was run again with one part of the bad year changed at a time: how often it comes, how low the estimator runs in it, and how long the fault lasts before it is caught.

![Nine horizontal bars in three groups, each showing the premium on an $8 million job at the 4.5% target. How often the bad year comes: one year in 30, about $2,700, which is 0.033% of the contract; one year in 15, about $3,000 (0.037%); one year in 8, about $3,300 (0.042%). How low every version runs in the bad year: 3% low, about $2,100 (0.026%); 6% low, about $3,000; 9% low, about $4,800 (0.060%). How much of the year's bidding passes before the fault is caught: a quarter, about $3,000; half, about $4,200 (0.052%); all of it, about $6,500 (0.081%). A dashed line marks the premium with no shared bad year at all, about $1,900 (0.024%).](../images/ai-insurance/bad-year-cost.png)

*This project's pricing model of 28 November 2026, run again for this primer. One assumption changes in each bar. The grey bars are the case priced above.*

How often the bad year comes moves the price least. Make it about twice as frequent, or half as frequent, and the premium stays between about $2,700 and $3,300 on an $8 million job (0.033% to 0.042%). How deep the bad year runs and how long it lasts move the price far more. They set the size of the worst year, and the worst year sets the capital. If the fault ran all year, the premium would be about $6,500 (0.081%), more than twice the price of the case above. That difference is what monitoring is worth. With no shared bad year at all, the same policy would cost about $1,900 (0.024%). About a third of the price is there because one model serves every customer.

A premium of $3,000 is too small to sell one job at a time. Munich Re's published approach is a minimum deposit plus a rate that grows with use. So the natural shape is a yearly program that the vendor buys for all of its customers, with the rate per job used to share out the cost. For 30 contractors who each win five $8 million jobs a year, such a program would cost about $444,000 a year at the 4.5% target.

### Is it worth buying?

The model can also ask what the policy is worth to the contractor. This is the question that opens the full primer. How much more than its average loss would this firm pay to be rid of its worst years? The answer depends on how much risk the firm can carry. The model sums that up in one figure, a **risk tolerance** of $1.4 million for its mid-sized contractor. Roughly, a firm with that tolerance would just accept an even bet between winning $1.4 million and losing $700,000. The more risk a firm can carry, the less a policy is worth to it.

At the 4.5% target the policy is worth about $3,060 on an $8 million job (0.038%), against a premium of about $2,960 (0.037%). It is worth slightly more than it costs, and the margin is thin. Change any one of three things and it is gone. The first is an insurer that wants a return much above 16%. The second is a sale through the ordinary commercial channel, at about $4,000. The third is a contractor able to carry twice the risk.

The margin is also thin beside the model's own luck. The model is a simulation, and every run draws fresh random numbers. The figures in this part come from one run. For this primer the same case was run eleven more times. Over the twelve runs the premium came out between about $2,870 and $3,190 on an $8 million job (0.036% to 0.040%), and the policy's worth between about $2,860 and $3,600 (0.036% to 0.045%). The worth was above the premium in eleven runs of the twelve, by about $170 on average. So the policy is probably worth a little more than it costs. And at the target, a premium taken from one run is good to within about 5%, and a figure for what the policy is worth to within about 10%.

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

*The twelve runs at the 4.5% target, on an $8 million job. Each run uses the same model and assumptions with its own random numbers. The first is the run behind every other figure in this part.*

The shared bad year is part of why the margin is thin. It adds about $1,000 to the price of the policy and only about $600 to what the policy is worth to the contractor. In the model's case with no shared bad year, the policy is worth about $2,430 on an $8 million job (0.030%) against a premium of about $1,940 (0.024%).

So it matters who carries that year. In the case priced above, the insurer carries it on its own capital. The full primer's Part 1 described a second way, reinsurance. The full primer's Part 3 described a third, a cap on the total. For this primer the model was run with each. It was also run with every customer on one version of the estimator, where the case above has five.

| Who carries the shared bad year | Premium on an $8 million job | Worth to the contractor | What $1 of premium is worth, over twelve runs |
| --- | --- | --- | --- |
| The insurer, on its own capital. This is the case priced above. | about $2,960 (0.037%) | about $3,060 (0.038%) | $1.00 to $1.13 |
| A reinsurer takes the worst years | about $2,300 (0.029%) | about $3,060 (0.038%) | $1.27 to $1.41 |
| The policy has a yearly cap | about $2,020 (0.025%) | about $2,730 (0.034%) | $1.28 to $1.43 |
| The insurer's own capital, with one version of the estimator and not five | about $3,410 (0.043%) | about $3,060 (0.038%) | 85 cents to 98 cents |

*This project's pricing model of 28 November 2026, at the 4.5% target, run again for this primer. One thing changes in each row. The dollar figures come from the same run as the rest of this part, and the last column is the range of twelve runs.*

**The reinsurer.** The insurer buys cover for its own worst years. In the model the reinsurer starts to pay when a year's claims pass the level that one year in 10 reaches, and it goes on paying up to the level that one year in 250 reaches. For a book of about 1,000 insured jobs of $8 million each, that is the slice of a year's claims between about $2.8 million and $8.9 million. The reinsurer charges twice what it expects to pay out, about $400,000 a year. The insurer then needs about a fifth of the capital it held before, and the premium falls by about a fifth. The contractor is still paid in full. A reinsurer can carry the year for less because it holds the risk in one very large pool, beside hurricanes and earthquakes that have nothing to do with estimating software. The reinsurer's price is an assumption, and much rides on it. About nine dollars in ten of what this reinsurer pays would be paid in the shared bad years. It is being asked to carry the one risk in the policy that does not pool, and it may want more than twice its expected payments for that. No reinsurer has been asked, and nothing was read for this primer on what such a layer costs. So the next table tries other prices.

| The reinsurer charges | Premium on an $8 million job at the 4.5% target | What $1 of premium is worth at the target, over twelve runs | The policy is worth its cost above a typical miss of |
| --- | --- | --- | --- |
| Twice what it expects to pay. This is the case in the first table. | about $2,300 (0.029%) | $1.27 to $1.41 | below 3.5% |
| Three times | about $2,530 (0.032%) | $1.16 to $1.30 | about 3.3% |
| Four times | about $2,750 (0.034%) | $1.07 to $1.21 | about 4.0% |
| Five times | about $2,980 (0.037%) | 99 cents to $1.13 | about 4.3% |
| Six times | about $3,210 (0.040%) | 92 cents to $1.06 | about 4.6% |

*The same model and the same slice of the year's claims, at five prices for the reinsurance. The dollar figures come from the same run as the rest of this part. The last two columns come from twelve runs, and the last one is their average. At three times, the runs put that edge anywhere from 2.0% to 4.1%.*

At three times its expected payments the reinsurer still leaves the policy worth about a fifth more than it costs at the target. At five times it does no better than the insurer's own capital, and the bottom edge of the band is back where it started. So the reinsurer earns its place only if it will carry a shared software failure for much less than that.

**The cap.** The policy itself can carry a limit. Here the insurer pays out no more in any one year than twice the claims it expects, about $3.1 million on the same book. In a year that passes the limit, every claim is cut in the same proportion. This is the aggregate limit of the full primer's Part 3. In the model the cut comes in about nine bad years in ten, and across the bad years the policy pays a little over 60 cents on each dollar claimed. The premium falls by about a third, because the insurer needs less than a third of the capital. Over the years the policy pays about a tenth less, and it is worth about a tenth less to the contractor. The cap needs no reinsurer and no guess at a reinsurer's price. Its cost is the part of the bad year that it hands back to the contractor, and that is already counted in what the capped policy is worth.

**Many versions.** The last row is not a contract. The case priced above assumes that the insurer's customers are spread over five versions of the estimator. In an ordinary year each version leans a little high or low on its own, and across five versions those small leans partly cancel. With every customer on one version they do not. The shared bad year hits every version alike in both cases. Even so, with one version the insurer needs about 40% more capital, and the premium is about 15% higher. So an insurer has a reason to want its book spread across versions, and across vendors.

Go back to the first table and its last column. With a cap, or with a reinsurer at twice its expected payments, the policy at the target was worth about a third more than it cost, and it was worth more than it cost in every one of the twelve runs. With one version it was worth less than it cost in every run. So the thin margin above belongs to one way of carrying the shared year. It is not a verdict on the policy.

The answer changes with the estimator's accuracy. For this primer the model was run again at twelve levels, from a typical miss of 2% to one of 9%.

![Two line charts over the estimator's typical miss, from 2% to 9%, for the same policy on an $8 million job. The top chart shows what each $1 of premium is worth to the contractor. A solid line is the policy when the insurer carries the shared bad year on its own capital. It is about 55 cents at a miss of 2% to 3%, reaches $1.00 at 4%, is $1.03 at the 4.5% target and about $1.55 at 9%. A dashed line is the same policy when a reinsurer carries the worst years. It stays above $1.00 across the chart, between about $1.10 and $1.55, and is $1.33 at the target. The bottom chart shows the contractor's yearly gain over estimating by hand. It falls from about $1.1 million at 2% to about $680,000 at the 4.5% target and to zero at 8%. A shaded band from 4% to 8% marks where the policy on the insurer's own capital is worth more than it costs and the bot still beats estimating by hand. A lighter shading around each line shows the range of twelve runs of the model. For the solid line that range is 78 cents to $1.00 at a miss of 4%, and $1.00 to $1.13 at the 4.5% target. For the dashed line it is 85 cents to $1.42 at a miss of 2% to 2.5%, and above $1.00 in every run from 3.5% up. The premium on an $8 million job runs from $540 at 2% to $2,200 at 4%, $6,900 at 6% and $18,400 at 9%.](../images/ai-insurance/accuracy-window.png)

*The pricing model of 28 November 2026, run again for this primer. The model has two published cases, at 2.5% and 4.5%. The other ten points join them with a straight line and carry it on. Each line is one run of the model, and the shading around it is the range of twelve runs. The dashed line is the reinsurer's row of the table above.*

Take the solid line first. It is the policy as priced above, with the insurer carrying the shared bad year on its own capital. Below a typical miss of about 4%, the policy costs more than it is worth to the contractor. At 2.5%, the most hopeful accuracy, the premium is about $750 on an $8 million job (0.009%), and the policy is worth only about $410 (0.005%). A bot that good rarely needs the policy. The payments it can expect come to about $170 a job. Most of the premium pays for the capital that the insurer holds against the shared bad year, and in the model that year runs just as low for an accurate estimator as for a poor one. Above 4% the policy is worth more than it costs, and the gap widens. At a typical miss of 6% the premium is about $6,900 (0.086%) and the policy is worth about $8,500 (0.106%).

The dashed line is the same policy when a reinsurer carries the worst years. The premium is lower at every level of accuracy. In proportion it falls most where the estimator is most accurate, because that is where the bad year makes up most of the price. At a typical miss of 2.5% the premium falls from about $750 to about $350 on an $8 million job (0.004%). With the reinsurance priced at twice its expected payments, the policy was worth more than it cost in every one of the twelve runs from a typical miss of 3.5% up. Below 3% the payments are so rare that the runs disagree, and the model cannot say. A yearly cap gives nearly the same line from 3% up. It also shrinks the policy. At a miss of 2.5% the capped policy would cost about $150 on an $8 million job (0.002%) and be worth about $170.

The insurance is not what ends the band at the top. The bot is. The contractor's gain over estimating by hand shrinks as the bot gets less accurate, and at a typical miss of about 8% it is gone. Past that point the contractor does better with a careful person. The prototype sits far beyond the right-hand edge of the figure, with a typical miss of about 18% against winning bids. At its measured accuracy the premium would be about $188,000 on an $8 million job (2.3%). The model's contractor would also do worse than one who estimates by hand, by about 4.7% of the work it wins, before paying any premium.

So insurance earns its place in a band. Above the band the bot is not worth using. Below it the premium is mostly the cost of the insurer's capital for the shared bad year, and the policy is not worth that price to the contractor. A reinsurer or a cap takes most of that bottom edge away. Inside the band is a tool that is good enough to trust on most days and not yet good enough to trust alone.

The edges are this model's own, and they move a little from run to run. The shading in the figure shows by how much. Over the twelve runs the bottom edge of the solid line fell between a typical miss of 4.0% and 4.5%, and the run drawn in the figure is the lowest of them. So on the insurer's own capital the 4.5% target sits at the edge of the band and not safely inside it. The table below gives each edge as the range of the twelve runs, and moves it by changing one assumption at a time.

| What changes | The policy is worth its cost above a typical miss of | The bot beats estimating by hand up to a typical miss of |
| --- | --- | --- |
| Nothing. This is the solid line in the figure. | 4.0% to 4.5% | 7.6% to 8.3% |
| The insurer wants 22% a year, where the figure has 15% | 5.0% to 5.4% | 7.6% to 8.3% |
| The policy is sold through an ordinary commercial channel | 5.8% to 7.5% | 7.6% to 8.3% |
| The contractor can carry twice the risk, a tolerance of $2.8 million | 7.0% to 7.7% | 7.6% to 8.3% |
| Estimating by hand costs half as much, $20,000 on an $8 million job | 4.0% to 4.5% | 6.2% to 7.0% |
| A reinsurer carries the worst years at twice its expected payments. This is the dashed line. | below 3.5% | 7.6% to 8.3% |
| The policy has a yearly cap | below 3.5% | 7.6% to 8.3% |

*The same model, with one assumption changed in each row. Each cell is the range of twelve runs of the model. The edges are read between the twelve levels of accuracy that were run. With a reinsurer or a cap the policy was worth its cost in every run from a typical miss of 3.5% up, and below that the runs disagree.*

The top edge moves only with the cost of estimating. The bottom edge moves a long way, and in both directions. Under the second, third or fourth row the policy costs more than it is worth at the 4.5% target, and the band shrinks toward its top. Under the last two rows the bottom edge drops out of sight, and from a typical miss of 3.5% up to the top edge the policy was worth its price in every run. So the contractor's own case for buying rests on three things. A cap, or a reinsurer at a price well under five times its expected payments, takes most of the shared bad year off the insurer's capital. The vendor sells the policy cheaply. And the contractor is a firm that one bad year can hurt. The three do not stand in for one another. With a reinsurer but an ordinary commercial channel, the policy at the target is worth only about what it costs.

**What the contractor gains.** Most of the gain in the model does not come from the insurance. It comes from cheaper estimating. With the bot at the 4.5% target, the contractor's average yearly profit is higher by about 1.6% of the work it wins, which is roughly $680,000 a year, and between about $640,000 and $750,000 across the twelve runs. The share of years that end in a loss falls from 21 in 100 to 9 in 100. The model gives hand estimates a typical miss of 5%, so the comparison is between a careful person and a slightly better machine at half the cost.

The policy's own part in those numbers is small. What it adds is harder to count. It puts an outside party's money behind the claim that the machine is that good.

### Where it strains

An honest account of a design says where it could fail. This one has seven weak points.

1. **The benchmark does not exist yet.** The design rests on a published reference price that is accurate to within a few percent. Nobody has built one. This project's own early attempt at a reference can price in full only about 12 in 100 of the large Texas contracts it was tried on.
2. **The test record does not exist either.** The full primer's Part 3 put the need at about 540 bids for the typical miss and about 4,300 for the rate of very large misses. The prototype has 224, from a test run by its own builders, against winning bids. On that record its typical miss is about 18%, or about 17% once the benchmark's own scatter is taken out. The target is 4.5% against the contractor's own cost, which no record of winning bids can show.
3. **The reference price is an estimate too.** If it is 5% off, a claim can be off by 5% of the contract in either direction. The deductible is there to absorb that, and it may not be enough. Costs also differ from one firm to the next, by about 11% in the model, and a reference that knew nothing about the bidding firm would sit about that far from its cost. The model was run that way for this primer. The insurer is protected, because a claim is never more than the bid's distance below the reference, and the premium falls by a quarter to a third. The contractor bears the error. Ten bids in 100 go back to a person to be priced by hand, where the case priced above has two. The policy pays on about 5 won jobs in 1,000, where it paid on 9. And the contractor's yearly gain over estimating by hand falls by about $80,000, averaged over twelve runs of the model.
4. **The shared error.** One version of the estimator, many contractors, one bad year. Munich Re's standard policy leaves systemic risks out, and nothing public says how it would treat an error shared by all the customers of one vendor. In the model, who carries that year decides whether the policy is worth buying at the target. No reinsurer has been asked to carry it or to price it, and a cap hands part of it back to the contractor.
5. **Who buys.** The contractors keenest to insure may be the ones who trust their bot least, which is the adverse selection of the full primer's Part 1. A program that the vendor buys for every customer is one answer.
6. **The winner's curse.** The lowest bidder on a job is often the one whose estimate was most wrong on the low side. Oil companies learned this about lease auctions in the 1970s. An estimator that is fair on average will still look low on the jobs it wins. The pricing model allows for this, and a real test record would have to as well.
7. **Nobody has asked an insurer.** No insurer has reviewed this design. Selling insurance inside software also takes a licence in each state or province, and an insurer willing to hand over that authority.

Set against the four conditions in the short answer, the worked example stands like this.

| The condition | What the design calls for | Where the estimator stands today |
| --- | --- | --- |
| The error has been measured on a fair test | An independent test on about 540 bids, and about 4,300 to count the very large misses | A self-test on 224 contracts. Its typical miss against winning bids is about 18%. The target, against the contractor's own cost, is 4.5% |
| The policy pays on numbers that neither side can move | A published reference price that is accurate to within a few percent | Not built. The project's early attempt prices in full about 12 in 100 of the large contracts it was tried on |
| The customer keeps the first part of any loss | The first 5% of the contract price and 20% of the rest | Designed, and priced in the model |
| The insurer can survive the shared bad day | Capital of about $6,600 for each $8 million job (0.08% of the contract), or about a fifth of that with a reinsurer, and a fault that is caught within a quarter of the year | Priced in the model on an assumed bad year, one year in 15. No insurer or reinsurer has reviewed it |

None of these is a reason to stop. Each one is a piece of work with a name on it, and the first two come before all the others.

### The helmet

Steve Jobs called the computer a bicycle for the mind, and the writer Venkatesh Rao has carried the image over to AI. It suits this subject. A person who checks every answer the machine gives is riding with training wheels. That is the right way to start, and it is also slow, and it is not what a bicycle is for.

Insurance is the helmet. A helmet does not prevent a fall. It makes the fall survivable, and it makes a careful rider willing to set off. The places where cycling is safest did not get there with helmets alone. They built lanes, wrote rules, and grew a habit of watching for riders. For AI products the lanes are standards and test records, and the full primer's Part 3 showed that insurers will not sell the helmet until the lanes are there.

That may be the most useful thing the insurance view offers. An insurer is a party with money at stake and no reason to be polite about the machine. Before it will sell a policy, the product's error has to be measured on a fair test, its versions locked, its outputs logged, and its worst day given a size. A product that can be insured is one whose risks somebody has taken the trouble to count.

## Sources

Each source carries a mark. **Read in full** means the whole text was read. **Read in part** means an abstract, a section or an extract. **Not read** means the source is known only through another source named beside it. Most of the reading was done by research agents and then checked.

**The worked example**

The sources for Parts 1 to 3 of the full primer are listed there.


- Every premium, payout and comparison with hand estimating comes from this project's pricing engine of 28 November 2026. The numbers are the output of a simulation under stated assumptions. They are not quotes from any insurer.
- The chart of the policy's worth by accuracy comes from the same engine, run again for this primer at twelve levels of accuracy. Only the 2.5% and 4.5% levels are cases of the 28 November run. The other ten join those two with a straight line and carry it on. The script is accuracy\_sweep.py, in the project's working files. The chart of the insurer's 40,000 years and the four moves described with it come from insurer\_years.py in the same folder. The chart of what the shared bad year costs comes from shared\_error\_sweep.py, which changes one bad-year assumption at a time. The twelve runs with fresh random draws come from seed\_check.py. The table of who carries the shared bad year comes from shared\_year\_carriers.py, and the dashed line and the last two rows of the table of edges from carrier\_edges.py. The run with a less accurate reference price is reference\_sweep.py. The table of prices for the reinsurance comes from reinsurance\_price.py. No source on what reinsurers charge for a layer of this kind was read for this primer. The two average payments in the four moves are averages over the twelve runs, because one run holds only about 100 such payments.
- Capen, Clapp and Campbell, "Competitive Bidding in High-Risk Situations", Journal of Petroleum Technology, 1971, for the winner's curse in oil lease auctions. Not read for this primer.
- Travelers, published material on its project loss insurance, as recorded in this project's note of 28 November 2026.
- USD.AI, "USD.AI and Barkr Add Residual Value Protection to GPU Loans", 6 February 2026, for the statement that Barker's warranty on GPU-backed loans is suspended during a market-wide shock. Read in part. The warranty's own wording is not public.
- Venkatesh Rao, "On Learning to Ride Your Brain". Not read for this primer. The bicycle image is used as chapter 19 of Bot Procurement uses it.

**Where the long lists are.** The project's research notes, with a link for every source, and the code that draws the figures are kept in the project's working files. They are not published with the book.
