---
id: bp-standards-map
title: "Where the book's three standards could attach: eight existing standards and a new part of ISO 10845"
type: proposal
status: draft
summary: >
  A proposal for where Bot Procurement's three standards (the documents a bot reads, the tool test and the
  sign-off) could attach to standards that already exist: OCDS, IFC and IDS, a method of measurement,
  professions' practice standards, CCDC 23, ISO 10845-3, AACE's estimate classes and IEEE 3119, with a new
  part of ISO 10845 to hold a public test set and tolerance. No body named here has agreed to carry any of
  it, and none has been approached. The first steps need nobody's permission; the last needs a national
  standards body and years.
updated: 2026-12-13
audience: [standard writers, buyers, designers, lawyers, insurers, researchers]
questions:
  - Which existing standards could carry the book's proposals?
  - Who would the project approach first about a construction AI standard?
  - Where would the tool test for AI estimating bots live?
  - How would a standard like this get adopted, and what would make it fail?
  - How would the proposal be proved wrong?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-evaluator, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
  - {id: bp-who-to-talk-to-first, relation: has-part}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Bot Procurement, appendix F, 'Who to talk to first'", url: "https://books.andrecomeau.xyz/bot-procurement/who-to-talk-to-first/"}
  - {title: "David Lang, 'Standards Make the World', essay for the Summer of Protocols"}
  - {title: "Venkatesh Rao, 'Afterword', The Protocol Reader (2025)"}
  - {title: "David Lang, opening talk and roundtable on field building, with Timber Stinson-Schroff and Venkatesh Rao, Protocol Symposium 2026, 23 September 2026", url: "https://www.youtube.com/watch?v=nx-3L5Apbgw"}
  - {title: "Nadia Eghbal (now Nadia Asparouhova), Working in Public: The Making and Maintenance of Open Source Software, Stripe Press, San Francisco, 2020"}
  - {title: "Institute of Electrical and Electronics Engineers, IEEE 3119-2025, IEEE Standard for the Procurement of Artificial Intelligence and Automated Decision Systems, New York, 2025"}
  - {title: "Daubert v. Merrell Dow Pharmaceuticals, Inc., 509 U.S. 579 (1993), Supreme Court of the United States"}
  - {title: "R. v. Mohan, [1994] 2 S.C.R. 9, Supreme Court of Canada"}
book: [three-standards.md, who-to-talk-to-first.md]
terms: [Three standards, Documents standard, Template, Tool test, Sign-off, Listener]
---

# Where the book's three standards could attach: eight existing standards and a new part of ISO 10845

> A proposal. None of the bodies named here has been approached, and none endorses it.

## In short

- **Nothing new to start with.** Each of the three standards (the documents a bot reads, the tool test, the sign-off) can ride on an existing standard kept by people who already meet.
- **A first list, and a narrower focus for now.** The book says the three are not a closed list: the insurance will need requirements of its own, and a tender run by bots will probably need more. The project's own work for now is on the estimator, the Model behind it and the insurance; it plans to come back to the other standards, and to the route on this page, once AI procurement has seen some adoption.
- **The order is the plan.** An extension to the Open Contracting Data Standard, a crosswalk to a pay-item list and a profession's practice note need nobody's permission. Guide notes and profiles need a membership and a committee. The last step, a new part of ISO 10845 that holds a public test set and tolerance, needs a national standards body and years. Each step gives the next one something already running.
- **Why attach at all.** A standard written first, by committee, for everyone, can be complete and still never run, so the project builds working parts first and goes looking for a home second ([how standards get made](bp-how-standards-get-made.md)).

## The map

The book draws the route as a map of nine levels and a castle. Eight of the levels are standards that already exist.

| Level | What already exists | The standard it would carry | The change asked |
|---|---|---|---|
| 2-1 | Nothing yet: this level is building the field | None of the three | Name it loudly, define it slowly, gather a small group |
| 2-2 | Open Contracting Data Standard (OCDS) and its infrastructure version | The sign-off | An extension for signed readings, beside the contract data |
| 2-3 | IFC 4.3 and the Information Delivery Specification (IDS), from buildingSMART | The documents | Requirements a bot can check before the bid, not after |
| 2-4 | A method of measurement such as CESMM4, or a state transportation department's catalogue of pay items | The documents | A published crosswalk, so that each pay item has one name and prices can be compared |
| 2-5 | The professions' practice standards, such as the one RICS wrote on AI | The sign-off | A named person signs for what the bot read and found |
| 2-6 | CCDC 23, the Canadian industry's guide to calling bids | The documents | A note on issuing the template beside the PDF, and on which one governs |
| 2-7 | ISO 10845-3, the standard conditions of tender | The documents | A question from any bidder's bot is answered to every bidder |
| 2-8 | AACE's five estimate classes | The tool test | A conformance class beside them |
| 2-9 | IEEE 3119, on how a buyer procures AI | The tool test | A construction profile requiring that any bot the buyer relies on has passed the test |
| The castle | Nothing yet: a new part of ISO 10845 | The tool test | A public test set, a tolerance and a required record |

## Where the documents go

The pay-item names need a shared list, and the lists already exist: a civil engineering method of measurement like CESMM4, or a state transportation department's catalogue of pay items. The template needs a published crosswalk to them, not a new method ([the tender template](bp-tender-template.md)).

On the cost side, the template can borrow names that are already free to use. The RICS Data Standard, at version 3.3.3 when the project read it, publishes its schema and example files in XML and JSON under the MIT licence. It replaces RICS's earlier data standards for IPMS and ICMS, the international standards for measuring property and for classifying construction costs, with one schema.

{{cite: standards-rics-data-standard}}

On the design side, IFC 4.3 already covers roads, rail and bridges, and IDS lets a designer state requirements a program can check, which would tie the template's requirement identifiers to the model. In Canada, CCDC 23 could carry a note on issuing the template beside the PDF and naming which one governs. ISO 10845-3 could add the rule the book gives the buyer's Listener, the bot that collects bidders' questions: a question raised by any bidder's bot is answered to every bidder, by a new version of the template. The standards these would sit beside are described in [existing standards](bp-existing-standards.md).

## Where the test goes

AACE's estimate classes say how accurate an estimate can be expected to be at each stage of design. A conformance class beside them would measure a bot against the bids it is meant to check ([the tool test](bp-tool-test.md)). IEEE 3119 could gain a construction profile requiring that any bot a buyer relies on has passed the test. The castle is a new part of ISO 10845 holding the public test set and the tolerance, reached through a national standards body. Whether Canada sits on the ISO subcommittee for construction procurement is the first thing the book says to find out.

## Where the sign-off goes

Professions already sign. Engineers seal drawings, and a highway engineer signs a written justification when a bid looks odd. RICS has written the AI duty for surveyors, and engineering regulators and estimating societies could write the same duty into their own practice standards, by public exposure drafts as the actuaries do ([the sign-off](bp-sign-off.md), [how other fields check a model](bp-model-checks-elsewhere.md)). Anyone may write an extension to OCDS, starting from the Open Contracting Partnership's template and registry, so one for signed readings needs nobody's permission, only work. Past all three is the courthouse, where expert evidence needs a method that can be put to the test and a known error rate, as the cases that follow Daubert in the United States and Mohan in Canada ask.

## Whom the project would ask first

Appendix F of the book names the kinds of bodies, not people, and says none has been approached. For the standards themselves it lists six asks. The appendix puts two groups ahead of these, the people who hold the data and the people who would price the risk ([who the project would talk to first](bp-who-to-talk-to-first.md)).

| Who | Which standard | The ask |
|---|---|---|
| The Canadian Construction Documents Committee | Documents | A note in CCDC 23 on issuing the template beside the PDF, and which governs |
| buildingSMART International | Documents | How the template's requirement identifiers could tie to IDS and IFC 4.3 |
| The Open Contracting Partnership | Sign-off | An extension for signed readings, beside the contract data governments publish |
| ISO TC 59/SC 18, through the Standards Council of Canada | Tool test | Whether a part of ISO 10845 could hold a public test set and tolerance |
| RICS, and engineering regulators | Sign-off | Whether their AI practice duties could name a reading signed against the tool test |
| A public owner willing to pilot | All three | One tender issued with the template beside the PDF, with every reading signed |

## What would make the standards stick

The book quotes David Lang, who borrows a line from the standards veteran Carl Cargill: most efforts fail before the committee, when nobody launches them, or after it, when the finished standard finds no one who wants it. Lang's words are that "the danger zone for standards is sometimes in the starting but always in the sticking."

{{cite: standards-lang-danger-zone}}

Sticking means waiting. The courts will not lean on a standard that does not exist yet, a standards body will not write one without a pilot, and a buyer will not fund a pilot without a return it can count. The book's way out is a benefit one of them can capture now, the evaluator's savings, which arrive before any standard does. That is also why the first two standards are small: a template and a signature cost a buyer little, and they pile up the evidence the test will need.

The book takes the rest of the checklist from Lang's talk at the Protocol Symposium on 23 September 2026, an opening talk and roundtable on field building with Timber Stinson-Schroff and Venkatesh Rao. It takes five points. Name the thing enthusiastically and define it hesitantly, so that "the reasonable bot" can grow into its test set (Bot Construction is the enthusiastic name and Bot Procurement the hesitant one). Make artifacts: the estimator, the template and the book. Recruit keystone people: someone who has sat on a standards committee, a construction lawyer who has argued over a reading, and owner's staff who defend change-order prices in disputes. Beware capture by a platform vendor whose own format becomes the standard by default, which is the book's strongest reason to keep the template and the test free. Find the economic flywheel, here the evaluator's savings, the claims never started and the reviews never paid for.

Upkeep is the other risk. A project with many users and few maintainers is what the writer Nadia Eghbal (now Nadia Asparouhova) calls a stadium in the book Working in Public (2020), and its lasting cost is attention, not the first build. The estimator has one maintainer. A liability standard is most fragile at that stage, because a court needs it to be there, unchanged, when a claim arrives years later. It also has to change as bidders learn the check, so the book asks for a stable process of change: a review date on the tolerance, a fixed way of renewing it, and every past version kept ([keeping the tolerance current](bp-tool-test.md#keeping-the-tolerance-current)). The way out is a consortium or standards body where those who rely on the standard share its upkeep. IFC, the open format for building models, shows how long the road can be: it began in 1994 as a club of twelve companies invited by one software vendor, became a neutral alliance in 1996, was not required on UK central government projects until 2016, and its version for roads and bridges became an ISO standard in 2024.

The book takes that long road as a reason not to build alone: the neighbouring bodies on the map already meet, and joining them may be faster than founding a new one. Owners can help before any of that. Kelly Roegies's "A Government Guide to Open Protocols" (Protocolized, March 2026) says that a procurement framework which treats a supplier's contributions to the open protocols it builds on as a sign of resilience does more than pick better suppliers: it changes what suppliers have reason to do. On the project's reading, a public owner could reward the suppliers who contribute to the template and the test in the same way.

{{cite: standards-roegies-upstream}}

## Aside: why nobody has written it yet

The project's reading, not the book's. The book's account of why sticking means waiting fits a pattern David Lang names in "Standards Make the World": standards problems often show up not as a tragedy of the commons but as a failure of the commons to materialize in the first place, where each party meets just enough friction to leave the problem unsolved even though solving it would benefit everyone.

{{cite: reader-commons-fail}}

Lang's essay also gives a model for a free contract standard. Y Combinator wrote the SAFE, a standard document for early-stage investment, released it for free and open use, and it quickly reshaped the norms of startup investing. On the project's reading, a free standard clause for margin insurance, written once and usable by any buyer or bidder, could do the same for insuring a bot's misses ([margin insurance](bp-margin-insurance.md)).

{{cite: reader-safe-note}}

Venkatesh Rao's afterword to The Protocol Reader states the aim of the program behind it: to create a hardened commons around the art and science of protocols, and then stop. On the project's reading, the book's move into a consortium or standards body has the same aim, so that the standards do not depend on their first maintainer.

{{cite: reader-hardened-commons}}

## Aside: what each standard is for

David Lang's essay "Standards Make the World", which the book draws on for its advice on getting standards to stick, takes from the historians JoAnne Yates and Craig Murphy three purposes the early standards served: safety (steam boilers), interoperability (screw threads) and performance (steel rails). On the project's reading, the documents standard is for interoperability and the tool test for performance. The sign-off fits less cleanly: it is closest to safety, but it binds a person rather than a product, as a profession's standard of practice does ([ideas from The Protocol Reader](bp-protocol-ideas.md#what-standards-are-for)).

{{cite: reader-three-purposes}}

## How the book says it could be proved wrong

The book gives the forecast a date. If by 2035 no public owner anywhere runs a tender whose questions, addenda, bids and evaluation pass through bots on a published data format, the forecast failed. The standard itself is further out, in the ten to fifteen years the CubeSat suggests, and its first court challenge will probably come before it, from a dispute fought under the old rules. The rungs from today's signer to a bot that bids on its own are in [autonomous bidding](bp-autonomous-bidding.md).
