---
id: bp-tender-template
title: "The tender template: tender documents written for machines"
type: proposal
status: draft
summary: >
  The project's proposal for a tender package a bot can read without guessing: plain text, Markdown for
  the parts people read, JSON for the parts machines count, an identifier on every requirement, a shared
  name for every pay item, and a new version of the file for every addendum, while the engineer still
  certifies the canonical copy. It is a proposal; no buyer issues tenders this way yet.
updated: 2026-12-13
audience: [buyers, designers, standard writers, AI vendors, bidders]
questions:
  - What would a machine-readable construction tender look like?
  - Why are PDF tender documents a problem for AI?
  - How would a tender template fit with the Open Contracting Data Standard?
  - Does a machine-readable tender replace the sealed drawings?
  - Should requirement numbers in a tender ever be reused?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-pdf-zombie, relation: answers}
  - {id: bp-reference-bot, relation: supports}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-existing-standards, relation: depends-on}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-case-against-autonomy, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Bot Procurement, chapter 4, 'Where bids already travel as data'", url: "https://books.andrecomeau.xyz/bot-procurement/where-bids-already-travel-as-data/"}
  - {title: "GAEB, certification of data-exchange software", url: "https://www.gaeb.de/de/produkte/gaeb-datenaustausch/zertifizierung/"}
  - {title: "Dorian Taylor, 'Retrofitting the Web', in The Protocol Reader (2025)"}
  - {title: "Chenoe Hart, 'Addressable Space', in The Protocol Reader (2025)"}
book: [three-standards.md, where-bids-already-travel-as-data.md, what-ai-gets-right.md]
terms: [Template, PDF zombie (the zombie garden), Tender]
allow_words: [certified, certifies]
---

# The tender template: tender documents written for machines

> The project proposes a tender format written for machines, kept beside the engineer's certified copy. It is a proposal; no buyer issues tenders this way yet.

## In short

- **Plain text.** Markdown for what people read, JSON for what machines count.
- **Identifiers.** Every requirement carries one, every pay item a name from a shared list.
- **Versions, not piles.** Every addendum is a new version of the file, so two versions can be compared line by line.
- **Fingerprints.** Each version gets a fingerprint (a hash), so anyone can later prove which version a bot read.
- **The seal stays.** Engineers and architects still certify the canonical copy; the template is the copy a bot reads.

## Why the PDF fails a bot

A PDF tender is a picture of paper. Machines read its tables and drawings unreliably, it carries no metadata a bot can use, and two bots can extract two different quantity tables from the same page. It survives because it inherited the stamped paper set's place in law: it is the frozen copy a court reads ([the PDF zombie](bp-pdf-zombie.md)). The template does not fight that. It adds a second, machine-readable copy whose fingerprint is tied to the sealed one. The PDF can keep the seal for a while, as the stamped copy a court reads, with the template issued beside it "for reading". The order of precedence flips only when the villagers are ready, the book says, and that flip lays the zombie to rest.

## What a pay item looks like

From the book's example:

```json
{"item": "Excavation, common", "unit": "m3", "quantity": 1250,
 "requirement": "02-310-3.2", "version": "addendum 2"}
```

Nothing in it is new technology. A bidder's bot can read it without guessing, a person can read it without software, and two versions can be diffed.

## How it fits existing standards

- **Open Contracting Data Standard (OCDS).** OCDS records a public contract from plan to payment and is published by governments today. It links the tender documents as files; there is room for items, quantities and unit prices, but few publishers fill it in. The template is designed to hang off the OCDS frame rather than build a second one ([existing standards](bp-existing-standards.md)).
- **Germany's GAEB.** German public tenders have travelled as data files for decades, under a format kept by a public committee founded in 1966; buyers can require it, and the programs that read and write it are certified, one version at a time, for five years. GAEB shows a tender-as-data standard can work at national scale. It does not publish a price error for any bot that reads it.
- **United States highways.** State transportation agencies measure their own designs and issue pay items with quantities; on the lettings of 44 state agencies that list arrives as a data file, bidders return unit prices in a free program the states own together through their national association, and an addendum is a new version of the same file. Only the drawings and specifications are still read as pages. North Carolina has taken highway bids through a web page since July 2026, and the desktop program is due to retire in June 2027. North American building work, by contrast, still tenders mostly as PDFs that every bidder measures for itself.
- **Austria.** Its format, ÖNORM A 2063, is a national standard that costs about €430 for its two parts, while the words that go in it are free: the federal ministry publishes standard item texts for building and building services, and a bill built on them prices each item twice, once for labour and once for everything else. The law stands behind the habit: Austria's federal procurement act, the Bundesvergabegesetz 2018, has the buyer settle how far each price is to be broken down, for example into labour and other costs, and take standard texts of this kind into account where they exist.
- **ISO 19650.** The international standard for managing building information puts the client's information requirements into the tender documents and asks that they be readable by people and by technology. The book reads a bot-readable tender as an information requirement for the bid itself ([existing standards](bp-existing-standards.md)).

{{cite: standards-ocds-scope}}

{{cite: standards-gaeb-cert}}

{{cite: template-austria-price-split}}

## Where the template would attach

The pay-item names need a shared list, and the lists already exist: a civil engineering method of measurement such as CESMM4, or a state transportation department's catalogue of pay items. The template needs a published crosswalk to them, not a new method. The requirement identifiers could tie to the design model through IFC 4.3 and buildingSMART's Information Delivery Specification, which lets a designer state requirements a program can check. In Canada, CCDC 23 could carry a note on issuing the template beside the PDF and naming which one governs ([where the three standards would attach](bp-standards-map.md)).

The design side is moving too. The next version of IFC is planned as small records in plain JSON, stacked in layers that each party writes for itself, and nothing in it covers cost, quantities or the steps of a tender. The book suggests the project could write that tender layer: the owner's items, counting rules and quantities, written once, with each bidder adding a thin layer of its own that holds only its prices ([existing standards](bp-existing-standards.md)).

## Who pays for it

The designer carries more cost and more risk, because paper can be checked by eye more easily than a model. The book's answer is that the template is cheap (plain text), that buyers can phase it in item by item starting with pay items, and that a richer building model could later become the specification itself.

## Aside: requirement numbers that never change meaning

The project's reading, not the book's. Every requirement in the template carries an identifier, and two essays in The Protocol Reader suggest a rule the book does not state: an identifier is never reused, and an addendum that retires one keeps a record of the old number and what replaced it. Dorian Taylor, in "Retrofitting the Web", explains why web links break: renaming a file is cheap, and updating every place that points to it is expensive, if not impossible.

{{cite: reader-links-break}}

Chenoe Hart's essay "Addressable Space" has a building case. One Burrard Place in Vancouver was sold as a 60-storey tower with 54 physical floors, because its developers skipped unlucky floor numbers, and while it was under construction in 2015 the city banned omitted floor numbers after fire-safety concerns about the confusion they could cause. A requirement number that comes to mean something else after an addendum is the tender's version of a missing floor: a bidder, a bot or a court can follow it to the wrong place.

{{cite: reader-floor-numbers}}

## Aside: the zombie that lost to a file format

In March 2019 a German firm sent the cheapest bid for a public contract and lost it over a file. The buyer had asked for the priced bill as a GAEB data file; the firm sent PDFs and was excluded. In 2023 the Federal Court of Justice held that the electronic means a buyer asks for are part of a bid's form, as much as a signature, and sent the case back; in 2024 the court in Cologne found the exclusion lawful. The lesson the project draws: a format wins when a buyer can require it, a court upholds the requirement, and a market of programs competes to read it. All three are needed; a good format alone does not move a market.
