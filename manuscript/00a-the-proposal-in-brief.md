# The proposal in brief

*For a reader who wants the whole proposal before the argument. Each part names the chapter that makes the case.*

## The problem

AI can already read a construction tender, the package of documents an owner sends out to call for bids, and draft a price. It may not do either well yet, but it keeps improving, and the hard part is no longer the arithmetic. It is who carries the loss when a bot's price is wrong and someone relied on it. Until that is settled, a person has to check everything the bot did, and the saving never arrives.

The book meets that problem in three places and proposes a remedy for each.

| Where | What goes wrong | The remedy |
|---|---|---|
| At the buyer's door | A bid has become nearly free to write, so more bids arrive than a buyer can read. The flood has reached the written parts of bids first, and nobody has measured whether it has reached the prices | A published check, applied the same way to every bid ([chapter 1](02-the-tender-is-the-api.md)) |
| In the documents | A tender goes out as PDFs that a machine reads unreliably, and on a building in North America every bidder measures the same drawings for itself | The tender issued as data beside the PDF ([chapter 5](08b-the-zombie-lost-to-a-file-format.md) and [chapter 17](09-the-protocol-that-follows.md)) |
| In the price | A bidder that relies on a bot's price carries the whole loss when the price is too low | A public test of the bot, and insurance for its misses ([chapter 3](06e-the-underwriters-chapter.md) and [chapter 17](09-the-protocol-that-follows.md)) |

## Three standards

1. **The documents.** A tender's items, units and quantities issued as plain data beside the PDF, with a rule for which copy governs when they disagree.
2. **The tool test.** A public set of tenders a pricing bot has never seen, one fixed way of scoring its prices against what bidders bid, and a published miss rate with a tolerance.
3. **The sign-off.** Before relying on a bot's reading of a tender, a named person confirms that the bot passed the test for that kind of work, that it read the version of the documents that governs, and that someone able to overrule it looked at what it found. Then they sign.

A record of every reading is a clause in the test and the sign-off. Beside the three sits the standard bot: a published bot that reads a tender the way the standard says it should be read, so that anyone can rerun it and a court can measure other bots against it. [Chapter 17](09-the-protocol-that-follows.md) sets the standards out and names the existing standards that could carry each one.

These three are a first list, and more will probably be needed, among them the requirements an insurer would set. The project's own work for now is on the estimator and the insurance, and it will come back to the rest once AI procurement has seen some adoption.

## The insurance, on one $8 million job

Margin insurance would pay for the part of a low bid that was the bot's error. On the day the contract is awarded, the bid is set beside a published reference price for the same job, and the gap between them is treated as the bot's error. The bidder keeps the first 5% of the contract price, which is $400,000 here, and the policy pays 80% of the gap beyond that. If the reference price is $8.8 million, the bid sits $800,000 below it and the policy pays $320,000. A bid more than 15% below the reference price goes back to a person before it is sent, and it is not covered. The policy never pays more than the job really lost.

In the project's insurance business analysis the premium, the price of the policy, is about $3,000 on that job, 0.037% of the contract, once a bot reaches its accuracy target. No insurer sells this policy today. The base case needs no insurer at all: the buyer publishes the reference price and stands behind it ([chapter 3](06e-the-underwriters-chapter.md), [chapter 7](02b-the-buyers.md) and [Appendix H](app-h-ai-insurance-primer.md)).

## The road to a bot that bids on its own

The long-term goal is a bot that prices a tender and sends the bid with nobody checking each line. Today a person signs every bid a bot drafts, and that signature is a step on the way. Each rung below trusts the bot a little further.

| Rung | Who signs | Who carries a miss | The rung is reached when |
|---|---|---|---|
| Version 1.0, momentum | A person signs every line | The bidder carries every miss | The template is published for one trade, and every reading is signed |
| Version 2.0, proof of work | A named person signs each reading | A pilot policy covers a few bidders | An owner uses the evaluator, and a first tender goes out with the template beside the PDF |
| Version 3.0, the working model | A person looks at what the test flags | Margin insurance covers checked bids | The tool test is built from the signed readings, and its range is published |
| The goal, autonomous bidding | Signing is a choice, not a rule | The insurance is sold with the bot | The tender meets the documents standard, the bot has passed the test, a reference price is published for it, and the insurance is in force |

The version numbers count the stages of the project, not the editions of this book, and the project is working toward the first rung now. For the third rung, Appendix H puts the test record the insurance would need at about 540 bids to measure a bot's typical miss, and about 4,300 to count its very large misses.

A bot that bids on its own is a means. The end is more autonomy for the people who build ([chapter 19](10-the-meta-goal.md)).

The forecast can fail, and the book says how. If by 2035 no public owner anywhere runs a tender whose questions, addenda, bids and evaluation pass through agents on a published data format, it failed ([chapter 17](09-the-protocol-that-follows.md)).

## What exists today

| The piece | Where it stands |
|---|---|
| The estimator | Built, and checked by the project itself on 224 Texas contracts of $5 million or more. Its typical miss is about 18% against winning bids, and the target is 4.5% against a bidder's own cost ([chapter 16](07-building-an-estimator-in-public.md)). It is not public yet, and a public version is expected in spring 2027 |
| The evaluator | Designed, as a second use of the estimator's engine. Not built yet ([chapter 16](07-building-an-estimator-in-public.md)) |
| The insurance business analysis that prices the policy | Built ([Appendix H](app-h-ai-insurance-primer.md)) |
| The three standards | Drafted. The book describes them, and the project's working draft is not public yet ([chapter 17](09-the-protocol-that-follows.md)) |
| A term sheet for a pilot policy | Drafted ([Appendix E](app-e-pilot-term-sheet.md)) |
| The tool test | Not built yet, and its tolerance is not set |
| The reference price | Not built yet. The project's first attempt prices in full about one large contract in eight |
| A check of the written parts of a bid | Not worked out in this edition |
| Insurers, buyers and standards bodies | None has been approached, and none endorses the proposal ([Appendix F](app-f-who-to-talk-to-first.md)) |

The first version is for one kind of work, probably civil work, where each line is bid at a unit price and the bid prices are public.

## What each party is asked to do

Each party has a chapter of its own in Part IV and a page of its own in [Appendix G](app-g-one-pagers.md). In one line each:

- **Bidders:** declare your own costs in the estimate file, the dated record of your estimate, on bid day, and keep your books ([chapter 8](02c-the-bidders.md)).
- **Public buyers and owners:** publish your bid tabulations, the tables of every price in every bid, under an open licence, issue the template beside the PDF, and answer any bot's question to every bidder ([chapter 7](02b-the-buyers.md)).
- **Trades:** say whether a second protocol would suit the people who built the first one, the bid depository, where trade prices are sealed and time-stamped ([chapter 9](09a-the-trades-who-holds-the-jig.md)).
- **Designers and consultants:** share which questions on your last project a check would have caught ([chapter 10](02e-the-designers.md)).
- **Software vendors:** sit the test in public, with a fixed, identified version and a stated scope ([chapter 11](02d-the-vendors.md)).
- **Legal departments:** say what you would need to see before relying on a bot's reading ([chapter 12](06c-the-blessing-of-the-legal-department.md)).
- **Insurers, bonding companies and brokers:** mark up the draft term sheet in [Appendix E](app-e-pilot-term-sheet.md) ([chapter 13](06f-the-insurers.md)).

To answer any of these, open an issue in the book's [repository on GitHub](https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose). Issues there are public.
