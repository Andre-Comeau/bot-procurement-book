---
id: bp-tool-test
title: "A test for AI construction estimating tools: measuring how far a pricing bot misses"
type: proposal
status: draft
summary: >
  The tool test is a proposal, the second of Bot Procurement's three standards: a public set of tenders a
  pricing bot has not seen, one fixed way of scoring its prices against what bidders actually bid, and a
  published miss rate with a tolerance around it. It has not been run. Its tolerance waits for evidence
  from the project's own estimator, which would be only the first tool to sit it.
updated: 2026-12-13
audience: [AI vendors, bidders, buyers, insurers, standard writers]
questions:
  - Is there a standard test for how accurate AI construction estimating software is?
  - How would you measure the accuracy of an AI bid pricing tool?
  - Why can no estimate match the winning construction bid to within two or three percent?
  - What are the four prices in the project's Model?
  - How often should the tolerance for an AI pricing tool be reviewed?
  - What happens to a test set or a version of a bot when it is retired?
related:
  - {id: bp-reference-bot, relation: part-of}
  - {id: bp-sign-off, relation: next}
  - {id: bp-tender-template, relation: depends-on}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-model, relation: see-also}
  - {id: bp-margin-insurance, relation: supports}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-overview, relation: see-also}
  - {id: bp-insurance-measuring-error, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-case-against-autonomy, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-vs-vendor-playbooks, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
  - {id: bp-insurance-how-much-record, relation: see-also}
sources:
  - {title: "AACE International, Recommended Practice 17R-97, Cost Estimate Classification System", url: "https://web.aacei.org/"}
  - {title: "International Association of Assessing Officers, Standard on Ratio Studies", url: "https://www.iaao.org/"}
  - {title: "Janna Tay, 'A Phenomenology of Protocols', in The Protocol Reader (2025)"}
  - {title: "Sarah Friend, 'Good Death', in The Protocol Reader (2025)"}
  - {title: "Steve Powers, 'Protocolized Economics', in The Protocol Reader (2025)"}
  - {title: "Eric Alston, Seth Killian and Garrette David, 'Killswitch Protocols, or On Engineering Recursive Safety', in The Protocol Reader (2025)"}
book: [three-standards.md, the-estimator-and-the-evaluator.md]
terms: [Tool test, Standard bot, Model, Range, Estimator (the project's), Bid spread]
---

# A test for AI construction estimating tools: measuring how far a pricing bot misses

> A proposal. The test has not been run, and no tool has sat it.

## In short

- **What it is:** the second of the book's three proposed standards, and in the book's words Dudley's half of the problem: measure what is being sold, in a way the seller cannot argue with ([how standards get made](bp-how-standards-get-made.md)). A public set of tenders the bot has not seen, one fixed way of scoring its prices against what bidders actually bid, and a published miss rate with a tolerance around it. A bot that lands inside the tolerance on that set passes.
- **Why it is needed:** software vendors publish no comparable accuracy figures, so a contractor, a buyer or an insurer has nothing to compare one pricing tool with another.
- **Who sits it:** any vendor's bot. The book says the test is written backwards from what it has to catch, so the project's own estimator would be only the first tool to sit it, and a second vendor's bot can pass it too.
- **What it does not have yet:** a tolerance. The book says that a tolerance written today would be a guess with a version number, so the standard is drafted now and its number is fixed when there is evidence.
- **What sitting it would cost a vendor:** not known, because the test has not been run yet.
- **Who uses the result:** the person who signs for a bot's reading ([the sign-off](bp-sign-off.md)), and an insurer pricing insurance for the bot's misses ([margin insurance](bp-margin-insurance.md)).

## Why not "within two or three percent of the winning bid"

No estimate can match the winning bid that closely, because bidders pricing the same drawings typically differ from each other by 5 to 8 percent. A test that asked a bot to hit the winning number would be asking it to predict which bidder happened to be hungriest that month.

So the proposed test measures something a bot can be held to. The project's [Model](bp-model.md), its published estimate of what a job should cost, gives four prices for a job, not one:

| Price | What it includes |
|---|---|
| Owner-operator floor | Every item at its lowest cost, with no payroll costs, coordination, overhead or profit |
| Small-firm band | The floor plus the costs a small firm carries |
| Middling-firm band | The costs a middling firm carries |
| Large-firm band | The costs a large, integrated firm carries |

A winning bid should sit above the band for a firm its size by about that firm's profit, which is a few percent. The test reports the share of contracts where it does.

A winning bid below the floor gets a close look, but it counts against the Model first. Unless the bid proves unsound or a deliberate loss, the Model is taken to be wrong, and the contract becomes a lesson for the next version. The book calls the bands a rough stand-in, since the gap between a band and a bid mixes margin with bidders reading the job differently. A true cost check waits for records from finished jobs. On the project's reading, an estimator built on the Model may also need wider bands until it can read enough of each job's drawings and specifications to see what sets that job apart.

## Why a range and not one answer

The tolerance matters most to the buyer who evaluates bids, because tender rules ask for bids to be judged on objective criteria published in advance. A bot that reads tenders with a language model is probabilistic: asked twice, it may give two answers, and a bid it ranks first on one run may come second on the next. If that is left open, whoever picks the run or sets up the tool has a say in who wins, and every losing bidder has grounds for a claim. The test does not promise the same answer every time, which would throw away what probabilistic reasoning is good for. It publishes the range a reasonable bot's answers should fall within. A vendor's tool that lands inside that range on the test set can be deemed reasonable, and a choice made with it can stand. When two bids are so close that the [standard bot](bp-reference-bot.md) itself changes its mind between runs, the tender can settle the tie in advance: the first run counts, or the best of seven.

The book puts the same point in the terms of The Protocol Reader. An essay there by Venkatesh Rao and five co-authors calls a protocol hard when a small deviation causes an error, and soft when it accommodates a wide range of behaviours, as protocols with AI in them can. Tender rules were written for hard protocols, and the published range lets a soft one meet them ([ideas from The Protocol Reader](bp-protocol-ideas.md#hard-and-soft-protocols)).

{{cite: reader-hard-soft}}

## Keeping the tolerance current

The book says the tolerance cannot stay fixed forever. Bidders will learn any check that is published, which is the point of publishing it, and the check's miss rate has to be measured again as they do. A court, on the other hand, needs the standard to still be there, unchanged, when a claim arrives years later. The book reconciles the two with Janna Tay's essay "A Phenomenology of Protocols" in The Protocol Reader, which paraphrases the legal philosopher Lon Fuller: a protocol that changes every day is worse than no protocol at all, so a protocol designed to change needs a stable process of change that itself stays the same.

{{cite: reader-fuller-change}}

For the tool test, the book says that could mean a tolerance with a review date written on it, a fixed way of renewing it on evidence, and every past version kept, so that a claim is judged by the version in force when the bid went in.

The book treats what is replaced the same way. A test set or a version of a bot that is retired would get a date and a named successor, and stay on file where it can still be cited. The reason is the claim that arrives years later: a court or an insurer has to be able to find the test set a bot was measured on, and the version of the bot that made the reading, after both have gone out of use. For a bot, the book adds that the retired version should stay runnable until the last claim on its readings is closed ([deleting a bot that fails](bp-deleting-a-failed-bot.md)). The book also says that new versions will need funding, and that the pace of revisions will follow the value the market places on the standard.

The book adds that the review could also come early, once enough hard cases are on record. It draws on Carol Rose's "Crystals and Mud in Property Law": a loss far out of proportion to the lapse behind it is what moves a court to soften a crisp rule, so a standard that counts those losses can change before a court changes it.

{{cite: rose-forfeiture}}

On the project's reading, a hard case is any of these, kept beside the record: a bidder held to a loss far larger than its bot's lapse; a bid below the floor that turned out sound; a claim cut by the payment ceiling; an error held to be patent that only the standard bot would have found. A count past a threshold written into the standard would open the review, the way the review date does ([crystals and mud](bp-crystals-and-mud.md)).

The project's reading adds a harder form of the review date. Sarah Friend's essay "Good Death" in the same collection describes Ethereum's difficulty bomb, a deadline written into the protocol that forced an upgrade the community might otherwise have put off. It was postponed five times, and each postponement became an occasion to renegotiate other terms. A tolerance with an expiry date would force its review the same way, and the bomb's history shows that such a deadline can still be pushed back.

{{cite: reader-difficulty-bomb}}

Steve Powers's essay "Protocolized Economics" in the Reader gives one more reason the measuring never ends. He quotes the sociologist Donald MacKenzie: models are not the camera, they are the engine. On the project's reading, a published range for a reasonable bot will pull bidders' prices toward it, so the range describes a market it is also shaping, and has to be measured again for that reason as well.

{{cite: reader-engine-camera}}

## A working cousin: how property assessors score their models

Property assessors price every house in a district with a model, and their international association publishes how to score such a model against the sales that follow. It asks three questions, each with a published threshold: is the model right on the whole, how widely do its prices scatter, and does it price the expensive houses low? The book borrows the third question directly, because it would catch a bot that underprices the largest contracts.

## Where the test would live

The book does not propose a new institution. It names three existing homes ([existing standards](bp-existing-standards.md)):

- **Cost engineering practice.** AACE International's estimate classes say how accurate an estimate can be expected to be at each stage of design. A new class beside them would measure a bot against the bids it is meant to check.
- **Buying AI.** IEEE 3119, a standard on how a buyer procures AI, could gain a construction profile requiring that any bot a buyer relies on has passed the test.
- **Construction procurement.** A new part of ISO 10845 would hold the public test set and the tolerance, reached through a national standards body.

## What the test needs from the other two standards

A test can only be rerun if someone recorded which version of the bot read which version of the documents, with what settings. So [a record of each reading](bp-reading-record.md) is a clause in the test. And a test means little if the documents can be read two ways, which is the case for [tenders written for machines](bp-tender-template.md).

## Aside: why the test comes last of the three

A court can work with the other two standards long before anyone agrees on a tolerance. The documents show what was asked, and the sign-off shows who relied on the answer and what they checked. The test, when it comes, adds the known error rate. The book's order is therefore the documents now, the sign-off as soon as anyone relies on a bot, and the test when there is evidence to set its number.

## Aside: a referee for a check bidders will learn

The project's reading, not the book's. The killswitch essay in The Protocol Reader, by Eric Alston, Seth Killian and Garrette David, describes game tournaments with money at stake. Their rules state the why as well as the how, so that a tournament director can disqualify a player who wins by playing around the rules rather than within them.

{{cite: reader-tournament-why}}

The killswitch essay also warns that cheat-like behaviour is very hard to distinguish from excellence. A bidder that learns the published check is doing what publishing it invites, and a bidder that games it can look the same at first. A tender leaves less room for a referee's discretion than a tournament does, because tender rules exist to remove discretion. So on the project's reading the check would state its purpose beside each rule, and the referee would act between versions, through the stable process of change the book asks for, rather than on a single bid.

{{cite: reader-cheat-like}}
