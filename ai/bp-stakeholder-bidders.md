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
sources:
  - {title: "Bot Procurement, chapter 7, 'The bidders: what a check and insurance change'", url: "https://books.andrecomeau.xyz/bot-procurement/the-bidders/"}
  - {title: "Nadia Asparouhova, 'Dangerous Protocols', in The Protocol Reader (2025)"}
  - {title: "Angela Walch, 'The Protocol System Experience', in The Protocol Reader (2025)"}
book: [the-bidders.md]
---
# Stakeholders: what bidders stand to gain

> The money is in the gap between the lowest two bids. Bot Procurement is a proposal; its test has not been run.

## In short

- Public work runs at about one win in six to ten bids, and estimating is overhead paid from the jobs won.
- On a typical public highway job the gap between the lowest and second-lowest bid is about 5 to 8 percent, about the same as a well-run contractor's profit after all costs. Bid 5 percent high and the job goes elsewhere; bid 5 percent low and the job pays nothing.
- **The pitch:** a check before the bid goes in; trust between offices; fewer wasted bids; a fair, predictable hearing; and room to set the price their own way, since a check flags a line for the firm's review and never sets it.
- **The long-term goal:** a bot that prices a tender and sends in the bid without a person checking every line, with a test, a reference price and insurance behind it ([autonomous bidding](bp-autonomous-bidding.md)). Today a named person signs every bid.
- **Who would buy insurance for a bot's misses:** the policy is most useful to the smaller firm reaching for a bigger job, since a firm with a handful of bids a year cannot carry its own misses. For a mid-sized firm, in the project's insurance analysis, it is worth about what it costs, and about a third more if a yearly cap or a reinsurer takes the worst years. The large private firm that trades risk for profit can carry its own misses, but may still buy, to have the risk side handled for it ([margin insurance](bp-margin-insurance.md)).
- **Before the bid goes in:** the bidder runs the public standard on its own bid, privately, and nobody else sees the result before the bids are in. A price more than 15 percent below the reference price goes back to be priced by hand, and a bid sent in at that price anyway is not covered.
- **None of this can be bought today:** no insurer sells the policy, the reference price is not built, and the project's own estimator should not be bid from yet ([the estimator](bp-estimator.md)). The estimator is not public yet either. A public version is expected in spring 2027, and once it is out a bidder's first step is to run it beside its own estimate on live tenders and compare.

## Who is racing

| Bidder | What they need |
|---|---|
| **Small firm** (the whole picture fits in one head) | Nothing from a standard; an off-the-shelf AI already gives a bid to review. Not to be pressed into records it does not need. |
| **Ambitious smaller firm** stretching to a bigger job | A respectable way to confirm its own hand calculation, since it cannot ask competitors. But estimating is only part of capacity; supervision, administration and accounting must grow too, and bonding companies know it. The firm the system is built for. |
| **Medium and large firm** | The market for the check: several estimating offices, managers who sign bids they did not build, bonding lines in the tens of millions. Needs trust between its own people, with a record of what was checked. Among them, the large private firm that trades risk for profit needs slack least, and is the likeliest early adopter. |
| **Largest firms** | Speed without velocity: they bid and build a lot, but size and backlog plateau. |
| **Surgical teams** (in Fred Brooks's sense) | The bidder the project is for in the long run: small teams that stay principals on larger projects, without the paperwork that growth usually demands. |
| **New entrants** feeding sales material to bid-writing tools | A hearing on what they can build, not on how well their tool writes. |

## What they fear

- **The record proves what they knew.** A record that proves a clerical slip also proves the firm's bot saw an error in the drawings and the firm said nothing. Bidders will keep a record only if it is theirs and sealed, with the buyer keeping its own ([the reading record](bp-reading-record.md)).
- **Everyone leaning on the same bot.** The winner's curse depends on independent errors; a shared bot correlates them ([the competition risk](bp-competition-risk.md)).
- **Their data.** A firm's bid history is its own record; it will share the market's, not its own.

## Aside: read by a machine they cannot see into

The project's reading, not the book's. Nadia Asparouhova's essay "Dangerous Protocols" in The Protocol Reader ends with the Kafka Index, a table of marks that identify a bad protocol. Four of them describe how an AI evaluator used without a standard would look to a bidder. Its outcomes are not visible to the participants. They succeed or fail inexplicably even when all the inputs appear to be the same, because a second run can rank the bids differently. They cannot be explained afterwards by the participants, as in the Army case ([the Trax case](bp-trax-case.md)). And a firm that lives on public work has no other market to turn to.

{{cite: reader-kafka-index}}

The book's three standards answer the first three marks. The published range answers the randomness ([the tool test](bp-tool-test.md)), the record makes each reading visible and rerunnable ([the reading record](bp-reading-record.md)), and the sign-off puts a name and a reason on it ([the sign-off](bp-sign-off.md)). Nothing in the book changes the fourth: a firm that bids public work cannot choose its buyer's evaluator.

Angela Walch's essay "The Protocol System Experience" in the same collection adds a fear the book does not name. A participant may not even be aware that they are taking part in a protocol system. A bidder whose bid is read by a bot it was never told about is in that position. The book does not say that a tender must state when a bot reads the bids, and on the project's reading Walch's point is an argument that it should.

{{cite: reader-not-aware}}

## Aside: the bonding company

A seventh need is a bonding company that sees the difference between a firm that checked its bid and one that did not. The bonding market will be the slowest to move.
