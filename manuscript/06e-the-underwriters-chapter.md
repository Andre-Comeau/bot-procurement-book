# Insuring the bidder's margin

This chapter proposes an insurance policy on the margin of a job won at a bot's price. On the day the contract is awarded, the bid is set beside a published reference price for the same job, and the gap between them is treated as the bot's error. The bidder keeps the first 5% of the contract, which is $400,000 on an $8 million job, and the policy pays 80% of the gap beyond that. A bid more than 15% below the reference price goes back to a person before it is sent, and is not covered. In the project's pricing model the premium is about $3,000 on that job, 0.037% of the contract, once the bot reaches its accuracy target. No insurer sells this today, and the project's own estimator is still far from the target. The chapter also sets out a base case that needs no insurer, in which the buyer stands behind the reference price itself.

When a bot causes financial harm, someone carries the loss. Lawyers will answer who is liable later in this book, with the legal department and the witness box. Underwriters put a price on harm before it happens, and this turned out to be more useful for the project. To underwrite a risk, an insurer needs to measure a risk. Insurers already measure AI products one at a time, but each evaluation needs its own custom validation, which makes it hard for a vendor to shop around for the best price. A reference standard would provide a baseline for measuring the deviation of AI-powered estimating products. The project thinks the insurable event is a shortfall in margin, and that a policy should pay only the part of it the bot caused. This is a proposal to test with underwriters, and the rest of this opening explains why.

There are issues involving perverse incentives since the bidder ultimately controls costs and could make every line pay out. A clever bot may also suggest a low bid on purpose when the company's particular situation still allows a profit. A low bid is then a strategy and not an error, so it cannot be judged on bid day. Insuring the low bid itself would not work either. Every low bid that wins makes the bidder's finances worse, and tenders come too slowly for the data to arrive before several losses.

It may be possible to insure against insufficient margins instead. Lost margin is where an estimating bot's failure would hurt a bidder most, so it is the risk a bidder would want covered before relying on an outside AI. Anyone can bid low to get the job; the trick is still making money afterwards. The bot would be instructed to design a bid that meets a target margin while understanding the bidder's internal costs. The bidder declares those costs in the estimate file on bid day, such as owned equipment, crew rates or a nearby yard. The estimate file is the record of the estimate and what went into it, fixed and time-stamped before the tender closes. A false declaration voids the policy, and the insurer keeps a right to audit the books as bonding companies already do. The file stays the bidder's own. An insurer, or a vendor settling claims for it, would read the declared costs only to audit them or to settle a claim, and would never show them to another bidder. The bidder also carries a share of any shortfall. Character can still play a role, as it does with bid bonds, in the size of the coverage the insurer is willing to provide. It is not a finished product, and no insurer offers it today as far as the project has found.

A shortfall in margin can be measured in three ways. The project has looked at each, and the first is the one this chapter prices.

**For each job, against a reference price.** A reference price is what the job should cost by a published method fed with published, dated prices. On the day the contract is awarded, the bid is compared with the reference price for the same job on the same dates. The gap between the two is treated as the bot's error, and it is fixed that day. Whatever happens to prices afterwards stays with the bidder, as it does now. The job's real cost enters the claim in one way only, as a ceiling: the policy never pays more than the job really lost, so a low bid on a job that turned out well pays nothing. That ceiling is where the bidder's books come in, and it is why the insurer keeps its right to audit them. Appendix H works this design through on one $8 million bid.

**As an average across jobs.** This was the project's first design. The margin on each completed job is measured against a cost breakdown built from the costs declared on bid day. Costs on site never enter the claim, so inflating them gains nothing. The software would be deemed in default when its margins keep falling short across a broad spectrum of tenders, not when one job loses money. The figure below shows this design, and Appendix E keeps it as the alternative trigger.

**As a guarantee across a vendor's clients.** This is the form insurers already sell for other AI products. The vendor promises its customers that the bot performs to an agreed level, an insurer stands behind the vendor, and the shortfall is measured across all of the vendor's clients. Chapter 13 describes the insurers who sell it.

The project's pricing model measures each job's miss on its own, so every figure in this chapter belongs to the first design. An underwriter may prefer one of the others, and chapter 13 asks.

![Schematic, not data, titled "One losing job is not a claim". Each mug is a completed job, filled to the margin it made against the costs declared on bid day. Two lines run across the mugs: the target margin and, a little lower, the trigger. Top row, a normal year: eight mugs, six full and steaming and two short. Poured together into one large mug, the average sits above the trigger, so there is no payment, and the losses on single jobs stay with the bidder. Bottom row, a bad year: seven of the eight mugs fall short and only one is full. The average sinks below the trigger, and the policy pays: in the large mug, the gap below the trigger is filled in blue for the insurer's share, with a thin grey band for the bidder's own share. The policy only looks at the average across a broad spectrum of tenders.](../images/one-losing-job.png)

*The second design, an average across jobs. Under the first, each job is measured on its own against a published reference price, and Appendix H works it through.*

## The buyer stands behind its number

Margin insurance is the bidder's cover, and it needs an insurer that does not exist yet. The base case needs no insurer at all. The buyer has the standard bot read its tender and the Model price it, publishes that number as the reference price, and stands behind it. If the number was wrong, the buyer carries the loss, not the bidder. The Model is the project's published estimate of what a job should cost, and chapter 17 describes it.

That sounds generous, but it is arithmetic. A buyer who lets many tenders a year sees what a reverse auction, where sellers compete the price down, does to a reliable reference. The bids gather closer to the number, and the cheaper bids across the year outweigh the occasional payout when the bot missed. The buyer already controls its own cost through the auction, so it is the party best placed to carry the error of the tool it chose. Buyers already carry this kind of risk on their own quantities: when the real quantity strays far enough from the estimate, many contracts reset the price, and differing site condition clauses do the same for the ground. Standing behind a price is a step further, and it is the step this book proposes.

The promise starts a new argument. After every loss, someone has to decide whether the number was wrong or the work was done badly, and each side has a reason to tell it differently. The bidder will be tempted to bid low on the strength of the number and claim high when the job goes wrong. Only the record can settle it, which is why the standard keeps one, and why the rule for deciding is something to fix before the bids open, not after. The witness box in chapter 17 is where that argument ends up. Chapter 7 lists what a buyer's lawyer would ask before making the promise.

Self-insurance only works for a buyer with enough tenders to average out a bad year. A small town that lets two jobs a year cannot carry the promise alone, so it insures it. Third-party cover also matters for marginal bidders, the thin firms a self-insuring buyer would rather not sponsor but cannot shut out of an open competition. The insurer sits beside the buyer for them, and above the buyer for the rare year when every bot misses together. The rest of this chapter is about what that insurer would need to measure.

Who answers for a bot's reading of the tender, the bidder who ran it or the buyer who wrote the documents, is a liability question before it is an insurance one. Chapter 12 takes it up.

## How often a price runs low

An underwriter's first question about any price is which way it leans, and how far. For human prices the public records give a fair answer: low prices are common, and losses, as far as anyone can see, are rarer.

Start with the buyer's own number. On Texas highway contracts let from 2017 to 2024, the winning bid came in more than 10% under the state engineers' estimate on about a third of contracts, and more than 20% under on one in eight. In California from 2000 to 2008 the same happened on half of contracts and on nearly a third. Nationally, the Federal Highway Administration found the low bid within 10% of the estimate on just under half of projects. Which way the miss runs depends on the market. When work is scarce and many firms bid, the bids fall below the estimate; when bidders are busy, they climb above it.

Then the bidders against each other. In Texas the second-lowest bid was more than 10% above the winner's on a third of contracts, and more than 20% above on one in eight. Against the middle of the other bids, the winner was more than a fifth lower on more than a quarter of contracts. Ten percent is the spread at which one large bonding company asks its contractor to explain the bid, so on this work the letter would go out on one job in three.

None of this says the low bid lost money. A low price can be a real advantage: a yard nearby, owned equipment, a crew that would otherwise sit idle. Whether it was an error only shows on the contractor's books, and those are rarely public. What is public is softer. In a 2019 survey of 666 American construction firms, 29% said they usually make less profit than they estimated. In a smaller Australian survey, almost two in five quantity surveyors (the profession that measures and prices building work) and contractors said their last completed project had been underpriced. In laboratory auctions, experienced construction executives fell into the winner's curse, with two winning bids in three below the price at which they would break even. In the field the industry survives the curse anyway, through habits learned on the job and ways back from a bid that went too low.

So the base rate an insurer would start from is not zero, and it is not one number. Human prices run well below the market often, and lose money less often. A bot's error has to be measured against both, which is why every version of the bot will report its lean beside its middle. The estimator's own lean, low in the October version and high since the rebuild, is in chapter 16.

## What economists already know

Insurance against a bad price is new. The economics of buying insurance is not, and four old results carry over.

The first is about deductibles. An insurer pays for its staff, its brokers and the capital it holds for a bad year, so a policy always costs more than the losses it expects to pay. In the 1960s the economists Kenneth Arrow and Jan Mossin showed what a sensible buyer does about that: it keeps the small losses and insures only the large ones. A buyer with deep pockets keeps more, and may buy nothing at all. For a bidder, that means a policy that pays only once a miss is large, with the bidder carrying the first part.

The second is about size. In 1982 David Mayers and Clifford Smith found that large, diversified companies gain less from insurance, because they can absorb a loss that would sink a smaller firm. When they buy it, they buy it for other reasons: a lender asks for it, or the insurer handles claims better than they could. A contractor with thirty bids a year can carry most of its own misses, and a firm with a handful cannot. The cover is most useful to small bidders, and to whoever has the most jobs to spread it over, which is the software vendor. Most useful is not the same as first to buy. The system is designed for public buyers and for small firms reaching for capacity, but the likeliest early adopters are large firms that trade risk for profit: they need slack least, treat a bot as a capacity tool, and want the risk side of it handled for them. Chapter 8 sets the kinds of firm side by side.

The third is about prevention. In 1972 Isaac Ehrlich and Gary Becker separated insurance, which moves a loss to someone else, from self-protection, which makes the loss less likely. Self-protection is often worth more. Checking a bot's price against the lowest prices paid in recent years, and against the reference price, before the bid goes in, is self-protection. In the project's insurance business analysis, those checks do more for a bidder than any policy, and they leave a remainder small enough to insure cheaply. An insurer that charges less for checked bids pays the bidder to check.

The fourth is the oldest warning in bidding. In 1971 Ed Capen and two colleagues at Atlantic Richfield worked out why the oil leases their company won kept disappointing. The winning bid tended to be the one whose estimate was most wrong. They called it the winner's curse. Douglas Dyer and John Kagel later showed how construction firms learn to live with it. A bot that errs the same way for every client brings the curse back in a new form, because its mistakes no longer cancel out across the bidders.

One working program already does most of what this proposal needs. Crop insurance in the United States insures a business result that the farmer partly controls, a farm's revenue or its margin, and it works by three habits. It fixes what is expected before planting. It pays on published numbers, such as county yields and market prices, that neither side can move. And it leaves the first part of any loss with the farmer, so it still pays to farm well. From 2014 to 2023 farmers paid about $46 billion in premiums and were paid about $99 billion in claims, with the government paying part of the premium. The price of paying on published numbers is basis risk: a farm can lose money in a year when its county does not, and get nothing. Farmers seem to accept that for the top slice of a loss and not for the bulk of it. The cover in this chapter borrows all three habits, and the basis risk comes with them.

None of this is news to an underwriter. It may be news to an estimator.

## Who would buy it

The project's pricing model gives a modest answer. Once a bot reaches its accuracy target, the cover is worth about what it costs, or about a third more if a yearly cap or a reinsurer takes the worst years. A firm with deep pockets should not buy it, and nor should anyone at a broker's price. Most of what a bidder gains comes from cheaper estimating, not from the policy. What the cover adds is harder to count: it puts an outside party's money behind the claim that the bot is as good as its test record says. The numbers follow.

The pricing model puts these ideas to work on a Texas highway bidder of middling size. It sends 31 bids a year on jobs of about $8 million and wins about one in six. It prices with a bot that typically misses by 4.5%, the realistic target, and it checks every price before it goes out: a price more than 15% below the reference price goes back to be priced by hand, and about 2 bids in 100 do. The bidder keeps the first 5% of any miss, $400,000 on a typical job, and the cover pays 80% of the rest.

Two things in that paragraph need saying early. The 4.5% is a target, and it is measured against the bidder's own cost: about two of the bot's prices in three would land within 4.5% of it. No public record of bids can show it, so it can only be tested on firms' own books, in a pilot. Today's estimator has only been measured against other firms' bids, and the next section gives that record. The check, for its part, assumes what the design intends: a bidder can run the public standard on its own bid before the tender closes. Each firm does so privately, and nobody else sees the result before the bids are in.

On one $8 million bid, the rules work out as follows.

| The reference price on award day | Where the bid sits | What the cover does |
|---|---|---|
| $8.4 million or less | Above it, or no more than $400,000 below | Pays nothing; a gap that small is the bidder's own |
| $8.8 million | $800,000 below | The bidder keeps the first $400,000, and the cover pays 80% of the other $400,000, which is $320,000 |
| $9.41 million | 15% below, at the edge of the range | Pays the most it can, about $810,000 |
| More than $9.41 million | More than 15% below, outside the range | Pays nothing: the bot's price went back to a person before the bid, and a bid sent in anyway is not covered |

Whatever the gap, the cover never pays more than the job really lost.

The premium is paid on each job won, as a share of the contract, the way a bond premium is. Sold by the software vendor with its bot, the lowest price at which an insurer still earns 15% a year on its capital is about $3,000 on an $8 million job, 0.037% of the contract. Sold through an ordinary broker, it is about $4,000 (0.050%). Selling with the software saves about a quarter. In that arrangement the bidder holds the policy and the vendor acts as the insurer's licensed agent. Appendix E drafts the pilot the other way round, with the vendor as the insured and each bidder added to its policy.

![Two bars showing where each $100 of premium goes. For United States property and casualty insurers in 2025: $58 claims, $9 settling claims, $26 sales and running costs, $7 left over. For the bid policy in the worked example: $52 expected claims, $3 settling claims, $12 sales and running costs, and $33 for the owners' capital. The whole premium for the bid policy is about $3,000 on an $8 million job.](../images/ai-insurance/bid-premium.png)

*The project's pricing model of 28 November 2026, beside the figures for United States property and casualty insurers in 2025.*

Of each $100 of the vendor's premium, about $52 pays expected claims, $3 settles them, $12 sells and runs the policy, and $33 pays for the capital the insurer holds against a bad year. That last share is large because the bad year is shared: when one bot is wrong, it is wrong for every customer at once. About a third of the price is there for that reason alone.

Whether the cover is worth buying depends on how much a bad year would hurt the firm, and on who carries the shared bad year.

| How the cover is sold and carried | Premium on an $8 million job | Worth to the bidder |
|---|---|---|
| By the vendor; the insurer carries the bad year on its own capital | about $3,000 (0.037%) | about $3,100 (0.038%) |
| By the vendor, with a yearly cap on what the insurer pays | about $2,000 (0.025%) | about $2,700 (0.034%) |
| Through a broker | about $4,000 (0.050%) | about $3,100 (0.038%) |

On the insurer's own capital the cover is worth only a little more than it costs, and the margin is thin. Appendix H ran the model twelve times, and the gap is no larger than the difference between one run and the next. With a yearly cap, or a reinsurer that carries the worst years at a fair price, it is worth about a third more than it costs. Through a broker it is not worth buying, and nor is it for a firm with deep pockets: a firm that can carry twice the risk gains nothing from the cover until its bot misses by about 7%. Arrow, Mossin, Mayers and Smith would have predicted all three results.

The answer also changes with the bot's accuracy. On the insurer's own capital the cover costs more than it is worth below a typical miss of 4.0% to 4.5%, depending on the run, because most of its price is then the capital held for the shared bad year. So on its own capital the 4.5% target sits at the edge of the band, not safely inside it. Above about 8% the bot no longer beats a careful estimator working by hand, with cover or without. Insurance earns its place in the band between.

The check matters as much as the cover. The range caps what the insurer can pay on any one contract at about 10% of the contract price, $810,000 on the $8 million job, and it catches the bot's wildest misses before they become bids, which protects the bidder better than any payment would. Most of the bidder's gain does not come from the insurance at all. It comes from cheaper estimating: about 1.6% of the work it wins, against pricing everything by hand.

The results rest on inputs that nobody has measured yet. The table lists the main ones, and what changes if each is wrong.

| The pricing model assumes | Its value | If it is wrong (premiums are for an $8 million job) |
|---|---|---|
| The cost of a careful estimate by hand | Half a percent of the bid, $40,000 on an $8 million job | At half that cost, the bot stops beating a person at a typical miss of 6% to 7%, not 8% |
| What the bot saves | Half of that cost | Most of the gain of 1.6% of work won is this saving, so a smaller saving means a smaller gain |
| The typical miss of an estimate made by hand | 5% | The bot at 4.5% is being compared with a careful person, not a careless one |
| How far firms' costs differ from one another | About 11% | A reference price that knew nothing about the bidder sends back 10 bids in 100, not 2 |
| The shared bad year | One year in 15, with every version 6% low, caught after a quarter of the year's bids | At 9% low the premium is about $4,800; if the fault ran all year, about $6,500 |
| The insurer's return on its capital | 15% a year after tax | At 22% the premium is about $3,600 |
| How much risk the bidder can carry | A risk tolerance of $1.4 million | A firm that can carry twice the risk gains nothing from the cover until its bot misses by about 7% |
| A reinsurer's price | Twice what it expects to pay | At five times, it does no better than the insurer's own capital. No reinsurer has been asked |

These are the model's figures, on assumptions that a real bidder's books would replace. Appendix H works them through in full.

## How the numbers would be checked

An insurer prices a test record, not a promise. It wants five things from the record: which way the bot leans, how far it misses on an ordinary job, how often it misses by a lot, whether the same tender gives the same price, and a version that stays put, so the bot tested is the bot insured. A short record gets only partial weight. A hundred clean tests cannot rule out a failure one time in 34, so the rare, large misses take thousands of bids to count.

Every figure above assumes a bot that typically misses by about 4.5%. The project's own estimator is not there yet, and the analysis says so plainly. The same pricing was run on the rebuilt estimator's measured misses on Texas lettings (contracts of $5 million or more, let from March 2025 to April 2026). Two checks stand between such a bot and a bid. One compares its price with the lowest prices paid in recent years, and it works on every contract. The other compares it with the Model, and today the Model can price the whole job on only about one large contract in eight. As the tools stand, about one bid in ten would go back to be priced by hand, and the cover on a checked bid would cost about 2.3% of the contract, about $188,000 on an $8 million job. If the Model could price every contract, about one bid in four would go back and the cover would cost about 0.32%, about $26,000. The estimator should not be bid from yet, with or without cover.

| | The estimator today | Today, if the Model priced every contract | A realistic target | The limit |
|---|---|---|---|---|
| Typical miss | about 18%, leaning 8% high | the same | about 4.5% | about 2.5% |
| Bids sent back to be priced by hand | about 1 in 10 | about 1 in 4 | about 2 in 100 | about 1 in 100 |
| Cover on a checked bid, $8 million job | 2.3%, about $188,000 | 0.32%, about $26,000 | 0.037%, about $3,000 | 0.009%, about $750 |

*Every column prices the same cover on the same terms: sold by the vendor, and paying only the bot's own error.*

A typical miss of 18% means that two prices in three land within 18% of the middle of the bot's prices, which today sits 8% above the winning bid. One bid in five would still come in more than 10% below the winner. Chapter 16 also quotes a miss of about 10% on whole contracts. That figure belongs to the October version of the estimator, scored against the three lowest bids, so the two cannot be set side by side. The columns here are measured against different things as well. Today's miss is against the winning bids, the only prices made public; the target is against the bidder's own cost, which only a firm's records of finished jobs can show. The gap between the columns is the work still to do, and checking it takes four steps, each of which can prove the analysis wrong.

1. **A record.** The frozen bot prices tenders it has never seen, before the bids open, and the prices are stored where nobody can change them. Compared with the bids, they show how far the bot misses and which way it leans.
2. **The benchmark.** The reference price that settles claims is built, published with its method, version and date, and measured the same way. The test also measures how far the reference sits from a given firm's own costs. In the pricing model, firms' costs differ by about 11%; a reference that knew nothing about the bidder would send about 10 bids in 100 back to be priced by hand instead of 2, and the bidder, not the insurer, would carry that error.
3. **The books.** Whether a bot's prices really sit within 4.5% of a firm's own cost can only be checked against that firm's books from finished jobs, set beside the costs it declared on bid day. Those books are private, and a pilot is the way to see them.
4. **The pilot.** A small policy on a few bidders, as chapter 13 proposes and Appendix E drafts, reports its claims, its near misses and the spread of margins against the target, and the results go into the open standard.

## Four open questions

Four questions direct this effort, and the project cannot answer them alone:

### 1. Where does the product's normal error end and a defect begin?

As a probabilistic technology, bringing an AI-powered pricing bot's error to zero would lose the probabilistic prediction that drives its usefulness. Its strength lies in discovering averages and reaching solutions at superhuman speeds. The tails will always be there with a technology built on probabilities. Insurance can pick up the tails left over after the bot is tuned. Where would an underwriter draw the line between error that comes with the product and a defect?

### 2. Could insurance speed up adoption?

By picking up the tail risk, insurers will allow for faster iterations. Software developers and their clients could forgo a lengthy trial period and begin using productivity-enhancing tools much earlier in the lifecycle. This is great for the software client receiving the productivity gains, and great for the software developer receiving cash flow to develop the next iteration of the product. What would an insurer need to see before covering a tool that has not finished its trials?

A common view in the software market is that nobody needs this. A tool that is right nine times in ten is good enough, the argument goes, as long as a person checks the tenth. That is a fair description of the market today, and it leaves two costs in place. The person's check is the estimating cost the bot was meant to cut, so the hours saved are spent again on checking. And checkers miss things too, more so when every firm runs similar bots and the misses line up across bids. Those two costs are what insurance prices. Paying for them is what lets the person stop checking every line.

### 3. How should the tails be covered?

With careful measurements and validation, it should be possible to insure a product based on its own characteristics, but the coverage of the tails would be tricky. The model's answer is earlier in this chapter: a yearly cap, or a reinsurer that carries the worst years, makes the cover worth buying, where carrying the shared bad year on the insurer's own capital only just does. A cap hands part of a major failure back to the vendor and its clients. A reinsurer earns its place only if it charges well under five times what it expects to pay, and no reinsurer has yet been asked. Which of the two would an underwriter choose, and at what price?

### 4. Would a shared standard lower insurance premiums?

Both of the questions about the tails are ameliorated through a reference standard. In our case of AI enhanced procurement, a standard AI-powered estimating system would provide a baseline insurers could use to limit payout risks. Since the reference standard would be able to generate estimates with error ranges, commercial products could be measured against this standard. Premiums could be capped by making the deviation a condition of each insurance policy. A bidder who prices below the standard's range is free to do so, but that bid is not covered. The rule carries more weight than it seems to. The standard is public, so a bidder can run it before the tender closes and see a claim coming. Without the rule, a bidder could bid below that range on purpose to win the job and leave the insurer to pay for the gap. How much would a shared standard need to tell an insurer before it changes the price of a policy?

There is also the issue of bid inflation. By limiting coverage of bids that may be too low based on the standard, insurers will create incentives for keeping bids closer to the expected outcomes. There will be systematic risk to buyers from this approach. The carrot to counterbalance this risk would be the growth of custom bids: alternatives that a standard estimator can price the same way for every bidder, which chapter 15 takes up.

How large the effect could be is not known, and the nearest evidence is about a published number, not an insured one. Until late 1999 Oklahoma kept its engineer's estimate from bidders until the bids were opened. It then began releasing the estimate beforehand, as Texas already did. Measured against Texas, the average bid in Oklahoma fell by about 5% and the bids on each job drew closer together, while the winning bids did not change by an amount the study could tell from chance. A public number drew the field together without clearly moving the price the buyer paid. Insurance adds a reason not to bid below the range, which Oklahoma did not have. In the pricing model that reason touches about 2 bids in 100 at the accuracy target, the ones the check sends back, and a pilot would have to watch what those bidders do next.

Any rule that pays money will be gamed, and four games are easy to foresee.

| The game | What answers it |
|---|---|
| A bidder aims every bid just above the edge of the range, the lowest price that is still covered | The record would show bids bunching at the edge, and an insurer can price that bunching or narrow the range |
| A vendor tunes its bot to the public test instead of to the market | Each round of the test uses tenders the bot has never seen, chosen after the bot is frozen |
| Someone feeds fake or rigged bid results into the price history the standard learns from, the poisoned data that catalogues of attacks on AI warn about | The history is drawn only from bids opened in public |
| A bidder buys cover only for its riskiest jobs | Cover is sold with the bot, for every bid the bot prices, which leaves no jobs to pick |

With these in mind, the aim is to make a probabilistic price insurable inside a bidding system that pretends every price is certain. The courts would not need to move for this to happen. Underwriters would.

The project does not need to invent a framework for AI. Several already exist, and an underwriter or a lawyer will look for them first. [Chapter 17](09-the-protocol-that-follows.md) lists the ones the project follows, and what its own test adds to them.

Who is already insuring AI, and what the project would ask of an insurer, belongs to the insurers themselves. Their pitch is [chapter 13](06f-the-insurers.md), with the other parties who stand to gain.
