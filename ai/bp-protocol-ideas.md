---
id: bp-protocol-ideas
title: "Ideas from The Protocol Reader that help explain Bot Procurement: engineered arguments, soft protocols, safety as a non-event, and what standards are for"
type: reference
status: draft
summary: >
  Five ideas from The Protocol Reader (Summer of Protocols, edited by Venkatesh Rao, 2025) that help
  explain Bot Procurement, a proposal for AI in construction procurement: an API as an engineered
  agreement and a protocol as an engineered argument; hard and soft protocols; safety as a dynamic
  non-event; the three purposes of standards; and managing a problem instead of solving it once and
  for all. The book uses the first two, in chapters 1 and 16; the other three are the project's reading.
updated: 2026-12-13
audience: [researchers, standards bodies, AI vendors, buyers, lawyers]
questions:
  - What is the difference between an API and a protocol?
  - Is a construction tender an API or a protocol?
  - What is a soft protocol, and why does an AI evaluator make tender evaluation one?
  - Why are the savings from claims that never started hard to count?
  - What are standards for, and which purpose does each Bot Procurement standard serve?
  - Why does Bot Procurement plan to manage AI errors instead of eliminating them?
  - What does The Protocol Reader have to do with AI in construction procurement?
related:
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-evaluator, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-flooded-door-answers, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
sources:
  - {title: "Venkatesh Rao, ed., The Protocol Reader (Summer of Protocols, Ethereum Foundation, 2025)"}
  - {title: "Bot Procurement, chapter 1, 'The tender and the flood of AI bids'", url: "https://books.andrecomeau.xyz/bot-procurement/the-tender-and-the-flood-of-ai-bids/"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
book: [the-tender-and-the-flood-of-ai-bids.md, three-standards.md]
terms: [Tool test, Template, Sign-off, Margin insurance]
---

# Ideas from The Protocol Reader that help explain Bot Procurement

> Five ideas from a book about protocols, and where each meets the project. The book uses two of them; the other three are the project's reading. A list at the end points to the other pages that draw on the Reader.

## In short

- **The source:** *The Protocol Reader* (2025), essays from the Summer of Protocols, a program run under the Ethereum Foundation that became the Protocol Institute, edited by Venkatesh Rao. It says almost nothing about courts, procurement or insurance. What it gives the project is vocabulary.
- **An engineered agreement and an engineered argument:** one party sets an API; no one party settles a protocol. The tender is the buyer's agreement, and the bids are the argument (the book, chapter 1).
- **Hard and soft protocols:** a hard protocol errs at small deviations; a soft one accommodates a wide range of behaviours. Tender rules were written for hard protocols, a bot that reads with a language model is soft, and the tool test's published range lets the soft one meet the hard rules (the book, chapter 16).
- **Safety as a dynamic non-event:** nobody counts the accidents that did not happen. The evaluator's largest saving, claims that never started, is of this kind (the project's reading).
- **Three purposes of standards:** safety, interoperability and performance. The documents standard serves interoperability and the tool test serves performance; the sign-off fits less cleanly (the project's reading).
- **Managing bears, not exterminating wolves:** trying to solve a problem once and for all is the usual mistake. The project plans to measure a bot's misses, sign for them and cover them, instead of waiting for a bot that never misses (the project's reading).

Other essays in the Reader are used on other pages, listed at the end. The quotes below come from the text of the Reader. The Reader is licensed CC BY-NC 4.0, and its front matter says the contributions pass to CC BY 4.0 after 13 December 2026.

## An engineered agreement and an engineered argument

Chapter 1 of the book redescribes construction procurement as software: the design, the tender as the interface (API), and construction as the compilation. It also says where the metaphor fails. Two programs that send an API the same call get the same answer. Two bidders that price the same tender send different prices, and that difference is the information the buyer paid for. The metaphor holds at the door and fails at the price.

In the introduction to The Protocol Reader, Venkatesh Rao defines a protocol as an engineered argument and sets it beside Tim Beiko's definition of an API as an engineered agreement. An API usually comes from one dominant party that aims to solve a problem once and for all; a protocol evolves through arguments that no one party can dominate.

{{cite: reader-engineered-argument}}

{{cite: reader-engineered-agreement}}

The book draws the line through the tender. The tender is the buyer's agreement, and the bids are the argument. That is why the standard the project asks for is a check on each bid, and not a bot that writes one ([the tender as interface](bp-tender-as-interface.md)). On the project's reading, a single bot writing every bidder's bid would turn the argument back into one party's agreement, which is the capture that chapter 1 warns about: one vendor's bot reading for the buyer and writing for the bidders.

## Hard and soft protocols

The essay "The Unreasonable Sufficiency of Protocols", by Venkatesh Rao, Tim Beiko, Danny Ryan, Josh Stark, Trent Van Epps and Bastian Aue, sorts protocols from hard to soft. A hard protocol has inflexible expectations, and a small deviation causes an error. A soft protocol accommodates a wide range of behaviours, and protocols with AI elements in them can be soft.

{{cite: reader-hard-soft}}

Chapter 16 of the book uses the distinction for the tool test. Tender rules were written for hard protocols: bids are judged on objective criteria published in advance, and a bid in the wrong form is excluded. A bot that reads tenders with a language model is soft: asked twice, it may give two answers, and a bid it ranks first on one run may come second on the next. The tool test does not try to make the bot hard, which would throw away what probabilistic reasoning is good for. It publishes the range a reasonable bot's answers should fall within, the way courts use the reasonable person, and the published range lets a soft protocol meet hard rules ([the tool test](bp-tool-test.md#why-a-range-and-not-one-answer)).

## Safety as a dynamic non-event

Timber Stinson-Schroff's essay "Safe New World" in The Protocol Reader calls safety a dynamic non-event, citing the organization theorist Karl Weick's 1987 paper on high-reliability organizations and drawing on Erik Hollnagel's safety research. People notice events and stop noticing the non-events that careful work produces: the stapler that pricks a thumb is remembered, and the thousands of clean staples are not. Rao's introduction makes the same point about protocols: people become aware of most of them only when they fail.

{{cite: reader-dynamic-non-event}}

{{cite: reader-aware-when-fail}}

The project's reading: the evaluator's largest saving is a non-event. The book names two benefits a buyer can count from the evaluator, the reviews not paid for and the claims never started ([the evaluator](bp-evaluator.md)). The first shows on the books. The second is a sustained absence of disputes, and nobody records a dispute that did not begin. A buyer that wants to see it has to count against a baseline, such as disputes per change order before and after the evaluator, and the evaluator's signed memos give the count of changes checked. The standard as a whole would succeed the same way, as tenders that close quietly.

## What standards are for

David Lang's essay "Standards Make the World", which the book uses in chapter 16, takes from the historians JoAnne Yates and Craig Murphy three purposes the early standards served: safety, as with the codes for steam boilers; interoperability, as with screw threads; and performance, as with steel rails, where makers needed a way to show durability and justify a higher price. Lang adds that the categories are not perfect, and that the first question in making a standard is which of the three it is for.

{{cite: reader-three-purposes}}

The project's reading: two of its three standards fall into these purposes. The documents standard, the template, is for interoperability, like the screw thread: any bot can read any tender written to it. The tool test is for performance, like the steel rail; the book tells its story through Charles Dudley, the railroad chemist who measured how rails held up in service and became the first president of ASTM. The sign-off fits less cleanly. It is closest to safety, because it exists so that a reading someone relies on does not do harm unnoticed, but it binds a person rather than a product, the way a profession's standard of practice does ([where each standard would attach](bp-standards-map.md)).

## Managing bears, not exterminating wolves

Rao's introduction to The Protocol Reader retells a 2014 commencement address by the designer Frank Chimero, "Only Openings". Park rangers nearly exterminated the gray wolf in the American West at the behest of ranchers, which destabilized the ecosystem. Later, with bears, they managed the tensions instead of trying to solve the bear problem once and for all. Rao reports that the program's own research found the wolf approach far more common.

{{cite: reader-bears}}

The project's reading: the book takes the bears' side on AI error. It does not wait for a bot that never misses. It measures the misses (the [tool test](bp-tool-test.md)), puts a person's name on each reading that is relied on (the sign-off), and pays for the tails ([margin insurance](bp-margin-insurance.md)). The book's chapter on how AI fails makes the same choice in its own images: a world without monsters loses its liveness, and a world with too many loses its life ([AI failure modes](bp-ai-failure-modes.md)).

## Aside: hardness, and what margin insurance measures

Josh Stark's essay "Atoms, Institutions, Blockchains" in The Protocol Reader defines hardness as the capacity of a system to make something very likely to be true in the future. Stark measures it in two ways: the probability that the promise holds, and what it would cost to make it false.

{{cite: reader-hardness}}

The project's reading: a bid is a promise about the future, that the work can be done for the price, and margin insurance is a way to make that promise harder. The premium prices the chance that a bot's price breaks it, and the payout is part of the cost of breaking it, measured against a published reference price on the day of award ([margin insurance](bp-margin-insurance.md)).

Stark's essay also describes a pattern the book puts in its own words in chapter 1. New technology removes a limit that nature used to set, and an institution takes its place. In the early 1800s, news in North America travelled no faster than a pigeon, so results from the east could not sway voting in the west; once technology broke that limit, Canada made it law not to report results before a set time. On the project's reading, AI has removed two such limits in a tender, the cost of preparing a bid and the cost of reading one, and the standard is the institution meant to take their place ([the tender as interface](bp-tender-as-interface.md)).

{{cite: reader-pigeon}}

## Where else the project uses the Reader

Other essays in The Protocol Reader feed other pages. Each is marked as the book's use or the project's reading.

- **Email's answer to spam, and its price** (Rao and co-authors, "The Unreasonable Sufficiency of Protocols"): spam left email to a few large providers. The book calls the published check the answer that shuts out the fewest, not one that shuts out nobody. The book, chapter 1; [the tender as interface](bp-tender-as-interface.md).
- **Do the losers keep faith?** (Sarah Friend, "Good Death"): a way of deciding is robust when its losers keep faith in the process. The book, chapter 6; [buyers](bp-stakeholder-buyers.md).
- **An entity to serve suits to** (Trent Van Epps): buyers of free software pay for someone answerable. The book, chapter 16; [the sign-off](bp-sign-off.md).
- **A stable process of change** (Janna Tay, after Lon Fuller): a standard that must change needs a fixed way of changing. The book, chapter 16; [the tool test](bp-tool-test.md#keeping-the-tolerance-current).
- **A good death** (Alice Noujaim, on Orkut): a retired bot stays runnable until the last claim on it is closed. The book, chapter 18; [deleting a failed bot](bp-deleting-a-failed-bot.md).
- **The Kafka Index** (Nadia Asparouhova) and **unaware participants** (Angela Walch): how an AI evaluator without a standard looks to a bidder. The project's reading; [bidders](bp-stakeholder-bidders.md).
- **Nested killswitches** (Alston, Killian and David): switches of different reach, each with a named holder. The project's reading; [deleting a failed bot](bp-deleting-a-failed-bot.md).
- **A referee, the difficulty bomb, and the engine, not the camera** (Alston, Killian and David; Friend; Steve Powers quoting Donald MacKenzie): keeping a published check current as bidders learn it. The project's reading; [the tool test](bp-tool-test.md).
- **A failure of the commons to materialize, the SAFE, and a hardened commons** (David Lang; Rao's afterword): why nobody has written the standard yet, and a model for a free insurance clause. The project's reading; [the standards map](bp-standards-map.md).
- **A protocol that serves its seller, and food that seems to come from somewhere else** (Shreeda Segan; Chenoe Hart): whose interest a vendor's bot serves, and naming the bot's maker in the record. The project's reading; [vendors](bp-stakeholder-vendors.md).
- **Links that break and floors that go missing** (Dorian Taylor; Chenoe Hart): requirement numbers that are never reused. The project's reading; [the tender template](bp-tender-template.md).
- **Hardness without human discretion** (Josh Stark, "Atoms, Institutions, Blockchains"): code that leaves no room for discretion makes small mistakes severe, and hardness is a tool, not an end. The project's reading; [why not smart contracts](bp-why-not-smart-contracts.md), beside Carol Rose on [crystals and mud](bp-crystals-and-mud.md).
