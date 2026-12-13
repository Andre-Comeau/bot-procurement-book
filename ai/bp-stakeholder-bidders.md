---
id: bp-stakeholder-bidders
title: "Stakeholders: what bidders stand to gain"
type: stakeholder
status: draft
summary: >
  Most bids lose, and the gap between the lowest two bids on a public highway job is about the size of
  a contractor's profit, so an estimating error the size of the winner's lead wipes out the job's
  margin. Bidders would gain a check before the bid goes in, a way for managers to trust bids they did
  not build, and a fair hearing; they fear a record that proves what they knew and everyone leaning on
  the same bot.
updated: 2026-12-13
audience: [bidders, contractors, estimators, sureties]
questions:
  - What does Bot Procurement offer construction bidders?
  - Which contractors would use an AI bid check?
  - What do contractors fear about AI records?
  - What does a bid evaluation by AI look like to the bidder?
  - How would margin insurance work on one $8 million bid?
  - Which contractors gain and which lose from a published check on bids?
  - What is a surgical team in construction bidding?
related:
  - {id: bp-tender-as-interface, relation: part-of}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-sureties, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-bid-flood-evidence, relation: see-also}
  - {id: bp-slack-and-capacity, relation: see-also}
  - {id: bp-one-bid-walkthrough, relation: has-part}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 7, 'The bidders: what a check and insurance change'", url: "https://books.andrecomeau.xyz/bot-procurement/the-bidders/"}
  - {title: "Nadia Asparouhova, 'Dangerous Protocols', in The Protocol Reader (2025)"}
  - {title: "Angela Walch, 'The Protocol System Experience', in The Protocol Reader (2025)"}
  - {title: "Leslie Guajardo, 'Bid-Hit Ratios Provide Valuable Road Map', Engineering News-Record, 1 January 2010", url: "https://www.enr.com/articles/23952-bid-hit-ratios-provide-valuable-road-map"}
  - {title: "Federal Highway Administration, Performance-Based Contractor Prequalification as an Alternative to Performance Bonds, FHWA-HRT-14-034, August 2014, chapter 4, 'Benefit-Cost Analysis of Performance Bonds'", url: "https://www.fhwa.dot.gov/publications/research/infrastructure/14034/005.cfm"}
  - {title: "Construction Financial Management Association and Industry Insights, 'CFMA's 2024 Construction Financial Benchmarker Executive Summary'", url: "https://beta.cfma.org/articles/cfma-s-2-24-construction-financial-benchmarker-executive-summary"}
  - {title: "Frederick P. Brooks Jr., The Mythical Man-Month: Essays on Software Engineering, Addison-Wesley, 1975, chapter 3, 'The Surgical Team'"}
  - {title: "Tony Corrigan, opinion piece on AI transforming how tenders are written but not how they are evaluated, Silicon Republic, 26 May 2026", url: "https://www.siliconrepublic.com/business/opinion-ai-transforming-how-tenders-are-written-but-not-how-theyre-evaluated"}
book: [the-bidders.md]
---
# Stakeholders: what bidders stand to gain

> The money is in the gap between the lowest two bids. Bot Procurement is a proposal; its test has not been run.

## In short

- Public work runs at about one win in six to ten bids, and estimating is overhead paid from the jobs won.
- On a typical public highway job the gap between the lowest and second-lowest bid is about 5 to 8 percent, and an American contractor's profit after all costs averages about 5 to 6 percent, in the same range. An estimating error the size of the winner's lead is the size of the whole profit on that job. Bid 5 percent high and the job goes elsewhere, and the cost of bidding is lost; bid 5 percent low and the firm wins a job that pays nothing.
- **The bidder's question is not the buyer's.** The buyer asks what the work should cost. The bidder asks what it will cost them, and what it will take to win.
- **The pitch:** a check before the bid goes in; trust between offices; fewer wasted bids; a fair, predictable hearing; and room to set the price their own way, since a check flags a line for the firm's review and never sets it.
- **The long-term goal:** a bot that prices a tender and sends in the bid without a person checking every line, with a test, a reference price and insurance behind it ([autonomous bidding](bp-autonomous-bidding.md)). Today a named person signs every bid.
- **Who would buy insurance for a bot's misses:** the policy is most useful to the smaller firm reaching for a bigger job, since a firm with a handful of bids a year cannot carry its own misses. For a mid-sized firm, in the project's insurance analysis, it is worth about what it costs, and about a third more if a yearly cap or a reinsurer takes the worst years. The large private firm that trades risk for profit can carry its own misses, but may still buy, to have the risk side handled for it ([margin insurance](bp-margin-insurance.md)).
- **Before the bid goes in:** the bidder runs the public standard on its own bid, privately, and nobody else sees the result before the bids are in. A price more than 15 percent below the reference price goes back to be priced by hand, and a bid sent in at that price anyway is not covered.
- **None of this can be bought today:** no insurer sells the policy, the reference price is not built, and the project's own estimator should not be bid from yet ([the estimator](bp-estimator.md)). The estimator is not public yet either. A public version is expected in spring 2027, and once it is out a bidder's first step is to run it beside its own estimate on live tenders and compare.

## Where the opening figures come from

The book's bibliography gives three sources for the chapter's opening. Leslie Guajardo's 2010 article in Engineering News-Record, "Bid-Hit Ratios Provide Valuable Road Map", is the source for general contractors on public works winning about one bid in six to ten. A 2014 Federal Highway Administration report on contractor prequalification as an alternative to performance bonds (FHWA-HRT-14-034) estimated the gap between the lowest and the second-lowest bid at 7 percent. The 2024 Construction Financial Benchmarker of the Construction Financial Management Association put contractors' net income before taxes at 6.3 percent of revenue in 2023 and 5.0 percent in 2022.

## Who is racing

The book pictures the cost of preparing a bid as the heaviest limb of an old oak. AI has cut that limb, light reaches the ground where the shade was deepest, and a thicket of new bidders is racing for it ([what has been counted so far](bp-bid-flood-evidence.md)).

| Bidder | What they need |
|---|---|
| **Small firm** (the whole picture fits in one head) | Nothing from a standard; an off-the-shelf AI already gives a bid to review. Not to be pressed into records it does not need. |
| **Ambitious smaller firm** stretching to a bigger job | A respectable way to confirm its own hand calculation, since it cannot ask competitors. But estimating is only part of capacity; supervision, administration and accounting must grow too, and bonding companies know it. The firm the system is built for. |
| **Medium and large firm** | The market for the check: several estimating offices, managers who sign bids they did not build, bonding lines in the tens of millions. Needs trust between its own people, with a record of what was checked. Among them, the large private firm that trades risk for profit needs slack least, and is the likeliest early adopter. |
| **Largest firms** | Speed without velocity: they bid and build a lot, but size and backlog plateau. |
| **Surgical teams** (in Fred Brooks's sense) | The bidder the project is for in the long run: small teams that stay principals on larger projects, without the paperwork that growth usually demands. |
| **New entrants** feeding sales material to bid-writing tools | A hearing on what they can build, not on how well their tool writes. |

Some of the book's detail on each:

- **The small firm.** Its whole picture, the crews, the equipment, the costs and the appetite for risk, fits in one head. A tool with insurance on top would turn profit into overhead.
- **The ambitious smaller firm.** Firms cannot discuss prices with other bidders under collusion legislation, so this firm would either take a massive amount of risk when bidding a bigger project or use AI to confirm its hand calculation. The check is the second option made respectable.
- **The medium and large firm.** It bids the largest jobs, where a losing bid wastes the most work and where no single person can check everything. For the large private firm that trades risk for profit, autonomous bidding is one more capacity tool with risks to manage, and a turnkey way to manage them is worth paying for.
- **The largest firms.** For them, the book says, velocity has been replaced by speed. There is not much market share left to share, and the velocity of younger firms makes margin growth difficult to sustain.
- **The surgical team.** The term is from chapter 3 of Fred Brooks's *The Mythical Man-Month* (1975): a small team built around one lead, with everyone else there in support. The author writes of having mapped out the documentation needed to go from a single small crew, self-employment with assistants, to an actual business, and of being discouraged to see how much paperwork growth takes. The problem is not a lack of intermediate solutions. It is that every shortcut adopted while growing is an expensive change once the company starts scaling. The book's claim is that AI fixes this, and part of the project's motivation is the need for tools that help surgical teams work together while staying principals on larger projects.
- **The new entrants.** Firms that had never tendered are now feeding their sales material to a bid-writing tool and submitting to everything. The book says they are the thicket.

## One bid, followed through

The book sets four of these bidders side by side and follows one $8 million bid through the check and the insurance. Both are on [one bid, with the check and the insurance](bp-one-bid-walkthrough.md).

## Six things a bidder wants from the tender's door

1. A check before the bid goes in, because the money is in the gap.
2. A way for managers to trust bids they did not build.
3. Fewer wasted bids: clean documents, questions answered before the bids close, and the five losing bids in six costing less to prepare.
4. A fair and predictable hearing, where the same bid gets a consistent answer within a published range and the reasons are given.
5. Room to spread the price their own way, so that a check flags a line for the firm's own review and never sets the price.
6. Their own data kept their own.

## What they fear

- **The record proves what they knew.** A record that proves a clerical slip also proves the firm's bot saw an error in the drawings and the firm said nothing. Bidders will keep a record only if it is theirs and sealed, with the buyer keeping its own ([the reading record](bp-reading-record.md)).
- **Everyone leaning on the same bot.** The winner's curse depends on independent errors; a shared bot correlates them. If the reference runs too low, bidders lose as a group; if it runs too high, buyers lose. The book's answer is more bots, not fewer ([the competition risk](bp-competition-risk.md)).
- **Margins squeezed, and judgment made to look like error.** A firm that spreads its price for good reasons does not want a buyer's tool calling the spread a mistake.
- **Their data.** A firm's bid history is its own record; it will share the market's, not its own.

## What a standard would change for them

- **The cost to bid drops,** the book says, especially with margin insurance on the use of the software. That would reduce firms' overhead while sharpening competition in their niche.
- **The pitch to large companies is a growing pie:** faster tenders, faster life cycles, more projects built, and the capacity to hold a multi-billion dollar project in more than one head.
- **Not every bidder gains.** Firms that win on skill and good cost control gain from clean tenders and a fair check. Firms whose margin comes from unclear documents and the claims that follow lose, and the book expects them to say so.
- **For the surgical team the gain is status.** Cheap paperwork gets a team in the door. A bid the owner can check on the same terms as a large firm's is what makes the team a principal and not a subcontractor, and a public check leaves no shortcut to unwind later when the team grows.
- **In the thicket, a polished bid is a sign of life, and the buyer has stopped reading signs.** A bid that read the same documents, priced the same quantities and pointed its claims at evidence is the bidder showing that it is alive. The book ends the chapter on that: it is what the race for the light turns into once somebody can measure who reached it.

## Aside: read by a machine they cannot see into

The project's reading, not the book's. Nadia Asparouhova's essay "Dangerous Protocols" in The Protocol Reader ends with the Kafka Index, a table of marks that identify a bad protocol. Four of them describe how an AI evaluator used without a standard would look to a bidder. Its outcomes are not visible to the participants. They succeed or fail inexplicably even when all the inputs appear to be the same, because a second run can rank the bids differently. They cannot be explained afterwards by the participants, as in the Army case ([the Trax case](bp-trax-case.md)). And a firm that lives on public work has no other market to turn to.

{{cite: reader-kafka-index}}

The book's three standards answer the first three marks. The published range answers the randomness ([the tool test](bp-tool-test.md)), the record makes each reading visible and rerunnable ([the reading record](bp-reading-record.md)), and the sign-off puts a name and a reason on it ([the sign-off](bp-sign-off.md)). Nothing in the book changes the fourth: a firm that bids public work cannot choose its buyer's evaluator.

Angela Walch's essay "The Protocol System Experience" in the same collection adds a fear the book does not name. A participant may not even be aware that they are taking part in a protocol system. A bidder whose bid is read by a bot it was never told about is in that position. The book does not say that a tender must state when a bot reads the bids, and on the project's reading Walch's point is an argument that it should.

{{cite: reader-not-aware}}

## Aside: the bonding company

A seventh need is a bonding company that sees the difference between a firm that checked its bid and one that did not. The bonding market will be the slowest to move.
