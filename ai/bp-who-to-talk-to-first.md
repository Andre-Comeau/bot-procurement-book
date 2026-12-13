---
id: bp-who-to-talk-to-first
title: "Who the Bot Procurement project would talk to first, and what it would ask each of them"
type: proposal
status: draft
summary: >
  Appendix F of the book sets out the first conversations the proposal needs, in order: the people who
  hold the data and could run the test, then the people who would price the risk, then the bodies that
  would carry the three standards. It names kinds of people and bodies, not individuals. Nobody listed
  has been approached about the standard, and none endorses it. Each conversation would end with the
  same question: what would it take for you to say no?
updated: 2026-12-13
audience: [everyone, public buyers, bidders, insurers, standards bodies, AI vendors]
questions:
  - Who would the Bot Procurement project approach first?
  - What would Bot Procurement ask a state transportation department, a reinsurer or a standards body?
  - Has any insurer, buyer or standards body agreed to the Bot Procurement proposal?
  - In what order would the Bot Procurement standards be taken to the bodies that could carry them?
  - How can someone answer one of the asks in Bot Procurement?
related:
  - {id: bp-standards-map, relation: part-of}
  - {id: bp-about-the-book, relation: see-also}
  - {id: bp-pilot-term-sheet, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-sureties, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
sources:
  - {title: "Bot Procurement, Appendix F, 'Who to talk to first'", url: "https://books.andrecomeau.xyz/bot-procurement/who-to-talk-to-first/"}
book: [who-to-talk-to-first.md]
terms: [Tool test, Sign-off, Documents standard, Template, Margin insurance, Bid spread]
---

# Who the Bot Procurement project would talk to first, and what it would ask each of them

> A plan for conversations that have not taken place. Nobody listed on this page has been approached about the standard, and none of them endorses it.

## In short

- **What it is:** Appendix F of the book, which goes with the stakeholder chapters. It names the kinds of people and the bodies the project would approach first, and what it would ask each.
- **What it leaves out:** names of individuals and contact details. The appendix holds neither.
- **The order:** the first conversations are the ones that can prove the project wrong cheaply. The people who hold the data come first, then the people who would price the risk, then the bodies that would carry the standards.
- **What each conversation needs:** the book, the estimator's scores so far with their limits stated, and the draft term sheet.
- **How each one ends:** with the same question, what would it take for you to say no?
- **Anyone may answer:** asked or not, through an issue in the book's repository on GitHub.

## First: the data and the test

| Who | Why first | The ask |
|---|---|---|
| A state transportation department that publishes every bid, such as Texas | Its bid tabulations are the market's record that the estimator learns from and that the test is scored against | Confirm the licence for reuse, and whether newer tenders can be kept aside as a fresh test |
| Bidders on civil work, of every size | They are the primary users, and only their books can show whether a margin really fell short. The smaller firm reaching for a bigger job is the one the system is built for, and the large private firm is the likeliest to try it first | Once a public version of the estimator is out, run it beside their own estimate on live tenders, and share the outcome on jobs won |
| Estimating societies, such as AACE International and the Canadian Institute of Quantity Surveyors | They already publish how accurate an estimate should be at each stage | Comment on the tool test as a conformance class beside the estimate classes |

The estimator is not public yet, so the second ask waits for it ([the estimator](bp-estimator.md), [stakeholders: bidders](bp-stakeholder-bidders.md)).

## Second: the people who would price the risk

| Who | Why | The ask |
|---|---|---|
| A reinsurer already insuring AI performance, such as Munich Re | It pays claims on an AI product's performance without anyone proving negligence | Guidance on how an open standard should be written so that software built to it can be underwritten. The book would ask after it is complete, through the reinsurer's public form |
| A bonding broker, and the surety associations in the United States and Canada | They already read a bid spread and ask for a letter when it is wide | Whether margin insurance could sit beside the bond, placed by the same broker at award |
| A software vendor with its own insurance brokerage | It already sells insurance only to its own users, priced from its data | Whether insurance on the bot's price, sold with the bot, would fit its programs |

The three asks are taken up on the pages for [insurers](bp-stakeholder-insurers.md), [sureties](bp-sureties.md) and [vendors](bp-stakeholder-vendors.md).

## Third: the bodies that would carry the standards

| Who | Which standard | The ask |
|---|---|---|
| The Canadian Construction Documents Committee | Documents | A note in CCDC 23 on issuing the template beside the PDF and naming which governs |
| buildingSMART International | Documents | How the template's requirement identifiers could tie to IDS and IFC 4.3 |
| The Open Contracting Partnership | Sign-off | An extension for signed readings, beside the contract data governments already publish |
| ISO TC 59/SC 18, through the Standards Council of Canada | Tool test | Whether a part of ISO 10845 could hold a public test set and tolerance |
| RICS, and engineering regulators | Sign-off | Whether their AI practice duties could name a reading signed against the tool test |
| A public owner willing to pilot | All three | One tender issued with the template beside the PDF, with every reading signed. The book calls this the second rung of its ladder |

The existing standards behind these asks, and where each proposed standard could be carried, are on the [standards map](bp-standards-map.md). The rungs are on the page about [autonomous bidding](bp-autonomous-bidding.md).

## What to bring, and the question to end on

The appendix says each conversation needs the same three things: the book, the estimator's scores so far with their limits stated, and the draft term sheet in Appendix E ([the pilot term sheet](bp-pilot-term-sheet.md)). Each one ends with the same question: what would it take for you to say no?

An answer is welcome from anyone, asked or not. The public way to send one is an issue in the book's [repository on GitHub](https://github.com/Andre-Comeau/bot-procurement-book/issues/new/choose). Issues there are public.
