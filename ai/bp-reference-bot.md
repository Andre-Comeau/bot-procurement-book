---
id: bp-reference-bot
title: "The standard bot: a reasonable reader a court can rerun"
type: proposal
status: draft
summary: >
  The project's proposal for a published, versioned standard bot that reads a tender the way the
  standard says it should be read, so that anyone can run it again and find its readings within a
  published range, and courts, insurers and buyers have a concrete measure of what a reasonable bot
  would have read, as the reasonable person is the measure for people. It is a proposal; no standard
  bot has been adopted and its test has not been run. Earlier versions of this edition called it the
  reference bot.
updated: 2026-12-13
audience: [lawyers, standard writers, buyers, researchers, AI vendors]
questions:
  - What is a standard bot in construction procurement?
  - What would a "reasonable bot" standard look like?
  - Does a standard bot have to give the same answer every time?
  - Why would a court care about a standard bot?
  - Is the standard bot the same as the reference bot?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-liability-gap, relation: answers}
  - {id: bp-tender-template, relation: depends-on}
  - {id: bp-reading-record, relation: depends-on}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-competition-risk, relation: contrasts}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-flooded-door-answers, relation: see-also}
  - {id: bp-new-nature, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Bot Procurement, prologue", url: "https://books.andrecomeau.xyz/bot-procurement/prologue/"}
  - {title: "David Lang, 'Standards Make the World', Summer of Protocols (Protocol Institute)"}
book: [prologue.md, three-standards.md, the-legal-department.md]
terms: [Standard bot, Reasonable bot, Record, Template, Tool test, Sign-off, Model]
---

# The standard bot: a reasonable reader a court can rerun

> Bot Procurement proposes a published, versioned standard bot as the measure of a reasonable bot's reading of a tender. It is a proposal; no standard bot has been adopted and its test has not been run.

## In short

- **What it is:** a bot, frozen at a named version, that reads a tender the way the standard says it should be read and states what it found. It reads, and the price comes from the [Model](bp-model.md), the project's published estimate of what a job should cost.
- **What makes it a standard:** anyone can run it again on the same documents, as often as they like, and find its readings within a published range, the way the runs of a Monte Carlo simulation fall within a range of outcomes. A hosted AI that changes underneath its users cannot do this, and a bot with pinned weights can, which is why the project's early work uses offline open-weight models.
- **What it does not promise:** the same answer every time. A step that uses a language model can give a slightly different answer on each run, even with every setting fixed. So the standard publishes the range a reasonable bot's answers should fall within, the record of the run that was actually used is the evidence, and a rerun is a check against that range.
- **What it is for:** a measure, not an oracle. A court asking whether a bidder's bot read the tender reasonably, or an insurer asking whether a loss came from the bot or from the bidder, compares with what the standard bot read.
- **What it is not:** a price-setter. The project's rule is "check and record, never set": the check flags lines for the firm's own review and never sets a price. Each firm runs the public standard privately on its own bid, and nobody else sees the result before the bids are in ([the competition risk](bp-competition-risk.md)).

## Why a legal instrument before a technical one

Courts already have a fiction for judging conduct: the reasonable person. The fiction works because people share an intuition of reasonableness. A bot's reading has no such intuition behind it. Two models can read the same drawing differently; the same model can read it differently twice. The standard bot makes the fiction concrete for bots: the standard says which reading binds, so a reasonable reading can be pointed at, rerun and argued about. Nobody is asked to trust the bot. They are given a reasonable reader they can cite.

This also moves the project from the "innovation" bucket, where public buyers are cautious, into the "standards" bucket, where they already know how to take part.

In Carol Rose's terms, the reasonable person is mud: a standard such as reasonableness, under which nobody can say exactly what they are entitled to until the consequences arrive. The project reads the standard bot as mud made reproducible. "Reasonable" stays a standard, but anyone can rerun the bot before the bid and see the range, so less is left for a court to settle afterwards ([crystals and mud](bp-crystals-and-mud.md)).

{{cite: rose-reasonableness}}

## What it needs to work

1. **Documents it can read without guessing.** A PDF tender forces every bot to guess at tables and drawings, and guesses differ. The [tender template](bp-tender-template.md) gives the standard bot the same text every bidder's bot reads.
2. **A record of each reading.** Without a record of which version read which document with what settings, a later dispute cannot rerun anything. The record is a clause in the tool test and the sign-off, not a standard of its own ([the reading record](bp-reading-record.md)).
3. **A stated error.** A measure that does not say how far it misses invites being treated as exact. A court will ask how often the reader is wrong, measured on contracts it never saw, as it asks of expert evidence. For a bot's prices, that is the tool test, the second of the book's three standards: the project's own estimator would be the first tool to sit it, and any other vendor's bot can sit it too ([the tool test](bp-tool-test.md)). The project's draft standard measures misses on contracts let after the bot's version was frozen (the project's draft standard, not yet public).
4. **Someone who stands behind it.** A measure with nobody liable for it is a suggestion. Whoever relies on a reading signs for it ([the sign-off](bp-sign-off.md)), and the book's base case is the buyer as its own insurer ([buyer as insurer](bp-buyer-as-insurer.md)).

## How a standard like this gets made

The project once assumed a good enough model, published, would gather the field on its own ([how standards get made](bp-how-standards-get-made.md) has the history in full). It now follows David Lang's account of standards-making: standards "are made and remade by (usually small) groups of people", along one of two paths. The formal path runs proposal, expert draft, public comment, revision, vote and publication. The Internet's path is "rough consensus and running code": build something that works, get it used, and bring it to a committee with something already running. Construction procurement has walked both: ISO 10845 grew from South Africa's national standards; the Open Contracting Data Standard was written by a small team and adopted one government at a time ([existing standards](bp-existing-standards.md)).

The book gives the formal path a famous failure. In 1977 the International Organization for Standardization set up a committee to design Open Systems Interconnection, OSI, a complete plan for how computers would talk to each other. When two camps of engineers disagreed, the committee kept both designs, so the plan grew larger and slower, and its standards had to be bought on paper, one copy at a time. The Internet's own protocols, TCP/IP, were free and already running. Andrew Russell's history of OSI in IEEE Spectrum, the book's source, adds two dates. On 1 January 1983 the American defence research agency stopped supporting its network's old protocol, so its contractors had to adopt TCP/IP. In 1988 the US Department of Commerce required OSI in computers bought by government agencies after August 1990. By the early 1990s OSI had all but stalled. Russell quotes Einar Stefferud, an Internet advocate: "OSI is a beautiful dream, and TCP/IP is living it!"

{{cite: standard-bot-osi}}

## Aside: why one standard bot and not many

A single standard bot makes every bidder's bot comparable with one thing. It also creates the risk the project takes most seriously: if every bot leans on the same reference, their errors stop being independent and their prices can move together. The draft standard's answer is to keep the check a check, never a price, to send a run's output for a live tender to nobody but its own user before the bids close, and to measure the independence of any two implementations before calling them separate. The book's answer is several programs scored against the same public baseline ([the competition risk](bp-competition-risk.md)).

## Aside: what the standard bot can and cannot catch

Sorted by the book's four failure modes ([what AI gets wrong](bp-ai-failure-modes.md)): the standard bot is strongest against miscommunication (everyone reads the same text), useful against misadventure (there is always a last version to roll back to), weak against deliberate manipulation (publishing it shows a manipulator where to aim, so bonds and escrow carry that weight), and has nothing to add against outright malice.
