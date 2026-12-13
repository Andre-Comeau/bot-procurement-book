---
id: bp-existing-standards
title: "Standards near the tender: OCDS, ISO 10845, GAEB, ISO 19650 and building-model formats"
type: evidence
status: draft
summary: >
  Several standards sit next to Bot Procurement and none covers its question. The Open Contracting Data
  Standard records public contracts but links the tender documents as files; ISO 10845 fixes procurement
  procedure; Germany's GAEB makes the tender a data file; the ISO 19650 series puts the client's
  information requirements into the tender documents; IFC describes the design and leaves out cost,
  quantities and the steps of a tender. None computes or checks a price, or publishes how far a bot that
  reads the tender misses.
updated: 2026-12-13
audience: [standard writers, researchers, lawyers, buyers]
questions:
  - Is there an existing standard for AI in construction procurement?
  - Does the Open Contracting Data Standard include bills of quantities?
  - What is GAEB, and how is software certified for it?
  - What does ISO 19650 say about tender documents and about keeping a record of a bid?
  - Is anyone writing a tender layer for IFC?
  - Could a building model replace the bill of quantities?
  - Could ISO or another standards body certify bidding bots?
related:
  - {id: bp-tender-template, relation: supports}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-procurement-machines, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
  - {id: bp-glossary-construction, relation: see-also}
  - {id: bp-tenders-as-data-sources, relation: see-also}
sources:
  - {title: "ISO 10845-1:2020, Construction procurement, Part 1: Processes, methods and procedures (first published 2010)", url: "https://www.iso.org/standard/72467.html"}
  - {title: "Open Contracting Data Standard", url: "https://standard.open-contracting.org/"}
  - {title: "GAEB, certification of data-exchange software", url: "https://www.gaeb.de/de/produkte/gaeb-datenaustausch/zertifizierung/"}
  - {title: "ISO 19650-2:2018, Organization and digitization of information about buildings and civil engineering works, including building information modelling (BIM), Information management using building information modelling, Part 2: Delivery phase of the assets. A paid standard"}
  - {title: "UK BIM Alliance, Centre for Digital Built Britain and BSI, Information Management according to BS EN ISO 19650, Guidance Part 1: Concepts, April 2019"}
  - {title: "Centre for Digital Built Britain, The Gemini Principles, 2018", url: "https://doi.org/10.17863/CAM.32260"}
  - {title: "buildingSMART International, Information Delivery Specification (IDS), version 1.0, 4 June 2024", url: "https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/"}
  - {title: "Bot Procurement, chapter 4, 'Where bids already travel as data'", url: "https://books.andrecomeau.xyz/bot-procurement/where-bids-already-travel-as-data/"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "R. B. Watermeyer, 'A Generic and Systemic Approach to Procurement: The Case for an International Standard', Public Procurement Law Review, no. 1 (2005): 39 to 61"}
book: [three-standards.md, where-bids-already-travel-as-data.md]
terms: [Template, Three standards, Bill of quantities]
allow_words: [certified, certifies]
---

# Standards near the tender: OCDS, ISO 10845, GAEB, ISO 19650 and building-model formats

> Every standard below stops at the edge of the question Bot Procurement asks: how far does a bot that reads a tender miss, and who stands behind its reading?

## In short

| Standard | What it fixes | What it leaves out |
|---|---|---|
| **Open Contracting Data Standard (OCDS)**, version 1.0 in 2015; infrastructure version (OC4IDS) with CoST, 2019 | A public contract's record from plan to payment, including changes to it | The tender documents themselves, which it links as files. There is room for items, quantities and unit prices, but few publishers fill it in |
| **ISO 10845** (first edition 2010), built on South Africa's national standards | Procurement procedure; Part 3 sets standard conditions of tender | Any computation or check of a price |
| **GAEB** (Germany), a public committee since 1966 | The tender as data: a file for each step, from the description of the work to the final invoice. Programs are certified one version at a time, for five years | A published error for any bot or program that prices the file |
| **US highway bid files** (44 state agencies) | Pay items and quantities as a data file; bidders return unit prices from a shared program | Drawings and specifications, still read as pages; any price-error standard |
| **ISO 19650** (information management for buildings and civil works) | The client's information requirements as part of the tender documents; a shared data environment that gives each file a status, a revision and an approval | Pricing, and any check of a bot's reading |
| **IFC 4.3, IDS and the planned IFCX** (buildingSMART) | The design model, including roads, rail and bridges; requirements a program can check | Cost, quantities and the steps of a tender |

## Why OCDS is the closest ally

OCDS follows a public contract from start to finish. It gives each contracting process an identifier and a shape that runs from the plan through the tender, the award and the contract to the payments. The infrastructure version, written with CoST in 2019, adds the project itself and the changes to its contracts. Most of the frame a bot would need around a construction tender is already built.

{{cite: standards-ocds-scope}}

What OCDS does not carry is the tender itself. A tender in OCDS points to its documents, and those documents are still the drawings and specifications that bidders price, usually as PDFs. There is room for items, quantities and unit prices, but few publishers fill it in, and those are the numbers a price check needs.

Stopping there was probably wise. The tender documents are where each country keeps its own law, trade customs and units of measure, and a standard written for every government at once had good reason to leave them alone. The project goes deeper because its question lives in those documents: a bot that judges a price has to read what was priced. The book says that makes OCDS an ally and not a rival: its three standards can hang off the frame OCDS built instead of building a second one beside it, and the project's [tender template](bp-tender-template.md) is designed that way.

## GAEB: certified programs, no published error

The book's full account of the three places where a bid is already a data file (Germany, United States highways and Austria) is on [where bids already travel as data](bp-tenders-as-data.md), and the source behind each of its facts is on [a page of its own](bp-tenders-as-data-sources.md).

Germany's tender format is kept by GAEB, a joint committee founded in 1966. A software association, the BVBS, certifies the programs that read and write the format. A certificate names one software version and lasts five years.

{{cite: standards-gaeb-cert}}

Certification checks that a program exchanges the files correctly. It does not measure how far a bot's prices miss, and no system does. The book puts the gap this way: Germany certifies the programs that write its files, and 16 American states are paying to certify the programs that read and write design models, but nobody checks the bot that reads the tender. The 16 are the partners in a pooled fund study of the state transportation departments, TPF-5(565), led by Iowa's.

{{cite: standards-tpf-5-565}}

## ISO 19650: a place for the template and for the record

The international standard for managing building information, ISO 19650, already has a place for both the template and the record. Under its second part, the client's information requirements form part of the tender documents, and the UK guidance asks that they be written so that both people and technology can read them. The project's reading is that a bot-readable tender is an information requirement for the bid itself ([the tender template](bp-tender-template.md)).

The standard's common data environment moves each file through four states, from work in progress to shared, published and archived, with a status, a revision and an approval at each step. The project's reading maps the bid onto it: the bid as sent is a published file, and the record a court or insurer reads later is the archived one ([the reading record](bp-reading-record.md)).

The Gemini Principles, the values Britain set out in 2018 for connecting its digital twins, ask that quality be "transparent, defined and measured", which is the idea the published miss rate applies to prices. They also say that issues of liability and risk must be addressed, and go no further. Liability is what the book's three standards are about.

## The next IFC leaves the tender layer open

buildingSMART, which keeps IFC, the open format for building models, is writing the next version as small records in plain JSON, stacked in layers that each party writes for itself. It began as IFC 5 and is now called IFCX. Its core is planned to become an ISO standard at the end of 2029, and its project plan puts "contractual" guides out of scope. Nothing in it covers cost, quantities or the steps of a tender, and nobody is writing the tender layer. The book suggests the project could.

{{cite: standards-ifcx-iso-2029}}

In the book's design, the owner's tender layer would sit on the design model and hold the items, the counting rules and the quantities, written once. Each bidder would add a thin layer of its own, holding nothing but its prices, and an addendum would be a small change to one layer instead of a fresh pile of pages. In one 2026 test, reported in a conference paper by Léon van Berlo and eight co-authors, a change travelled as about 400 bytes (0.0004 megabytes), against 7.9 megabytes to resend the whole file the old way.

{{cite: standards-van-berlo-change-size}}

## When the bill itself becomes the zombie

The layered stack is also where, in the book's account, the bill of quantities itself starts to look like a zombie, the book's word for a document that walks around looking alive ([the PDF zombie](bp-pdf-zombie.md)). A list of items typed by hand is a copy of what the model already knows, and copies drift from their source. The book says counting from a well-built model is nearly solved: one 2026 study (Nusantara and others, in Jurnal Teknik Sipil) differed from hand measurement by at most 0.75 percent on a concrete building. Once bots can count the model under rules anyone can read, a separate hand-typed list is one more thing that walks around looking alive.

{{cite: standards-nusantara-deviation}}

What survives is the itemizing. The prices move onto the model's own elements, and the bid becomes a layer of prices on the design. A short list stays for what no model shows: site setup, temporary works, the formwork that is the bidder's own business, and anything priced by time.

Until the model can carry the rest, the book calls the list a bridge that can be built to come down. Each line can say where its number came from: the owner's measure, a count from the model under a named rule, or the bidder. Then today's lists and tomorrow's models fit the same format, and the list for any kind of work can retire on a test instead of an argument. It retires when two bots built by different people count the same model under the same published rules and agree, and the contract says the model governs. The book would try this first on American highways: Texas issues item lists today, and its draft standard, the Model Development Standards guidance of August 2025, looks ahead to the model as the legal document on select projects. Pennsylvania has piloted that since 2023, according to an article by the software maker Solibri.

{{cite: standards-txdot-mald}}

{{cite: standards-solibri-pennsylvania}}

## Two ways standards get made

ISO 10845 took the formal path: Ron Watermeyer built it on South Africa's working national standards, and it was first published in 2010. OCDS took the other path: a small team wrote a data format, and governments picked it up one at a time. The project expects to need both, a working tool and test first and a committee after ([where the three standards would attach](bp-standards-map.md)).

Chapter 4 of the book says the checking of bots need not be invented. A standards body such as ISO, ANSI or CSA could hold the standard, and accredited auditors could certify the bots, much as Germany's software association certifies programs and testing bodies certify everything from boilers to bike helmets. The book points to a condition in the fine print. ISO's usual licence forbids turning its documents into data models or software, and forbids using them for machine learning, evaluating AI systems included. A bot standard that bots may not read would be an odd thing to certify against. So the book says the format and the test should stay free and open, the way buildingSMART publishes IFC for free while ISO sells the same text as ISO 16739-1, and a standards body can host the certification and a formal edition beside them ([where the three standards would attach](bp-standards-map.md)).

{{cite: standards-iso-licence}}

{{cite: standards-ifc-free}}

{{cite: standards-iso-16739-price}}

## Aside: the other standards the project reads

This page covers standards about tenders and building information. The AI frameworks, such as the NIST AI Risk Management Framework, EU AI Act Article 15, ISO/IEC 42001, MITRE ATLAS and AIUC-1, are in [AI frameworks near a price-checking bot](bp-ai-frameworks.md). The rules other fields use to check a model they did not build are in [how other fields check a model](bp-model-checks-elsewhere.md).
