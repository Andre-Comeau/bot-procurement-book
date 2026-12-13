---
id: bp-pdf-zombie
title: "The PDF zombie: why construction tenders are still PDFs"
type: problem
status: draft
summary: >
  Construction tender documents still travel as PDFs because the PDF inherited the stamped paper set's
  place in law: it is the frozen copy a court reads. The book calls it an undead protocol, safe but
  without liveness, and the practices built around it a walled garden. Bots read it unreliably, which
  is why the project proposes a machine-readable copy beside it.
updated: 2026-12-13
audience: [everyone, buyers, designers, AI vendors]
questions:
  - Why do construction tenders still use PDF documents?
  - What is the "zombie garden"?
  - Why is the PDF a problem for AI in procurement?
related:
  - {id: bp-tender-template, relation: answers}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-glossary, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-procurement-loop, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 1, 'The tender and the flood of AI bids'", url: "https://books.andrecomeau.xyz/bot-procurement/the-tender-and-the-flood-of-ai-bids/"}
  - {title: "Bot Procurement, chapter 4, 'Where bids already travel as data'", url: "https://books.andrecomeau.xyz/bot-procurement/where-bids-already-travel-as-data/"}
  - {title: "Bot Procurement, chapter 14, 'What AI gets right'", url: "https://books.andrecomeau.xyz/bot-procurement/what-ai-gets-right/"}
  - {title: "Deutsches Institut für Normung, DIN 476, 'Papierformate' (paper formats), Berlin, 1922"}
  - {title: "International Organization for Standardization, ISO 216, 'Writing paper and certain classes of printed matter: Trimmed sizes: A and B series', Geneva, 1975"}
book: [the-tender-and-the-flood-of-ai-bids.md, where-bids-already-travel-as-data.md, what-ai-gets-right.md]
terms: [PDF zombie (the zombie garden)]
---

# The PDF zombie: why construction tenders are still PDFs

> As a technology the PDF died with the fax machine. As a protocol it keeps walking, because it carries the seal.

## In short

- Standard paper sizes let printers, copiers and fax machines produce an analog final copy of a digital product; the PDF carried that paper sheet into the digital age. The book's bibliography names the two standards behind those sizes: DIN 476 (1922), the German standard for paper formats, and ISO 216 (1975), the international standard for the A and B series of trimmed sizes.
- The paper set carries the engineer's seal and the contract's signatures, so the file inherited the paper's place in law: stamped, issued, frozen, and read by a court when a dispute arrives.
- A protocol owes its users safety (nothing bad happens) and liveness (something good eventually happens). The PDF has safety in abundance and no liveness: it cannot be modified. That is what makes it undead.
- Construction procurement built a walled garden of practices to control the damage and refuses to kill the zombies. Only the people who live with them, buyers, consultants, bidders and courts, can decide to.

## What it costs

Every drawing, specification and addendum is a file that needs zooming on a phone, wastes screen space on margins, and resists both human and AI reading. People count take-offs by hand, retype quantities from one document into another, and hunt through three addenda for the one that changed a detail. The book calls this the cognitive serfdom of documentation; freeing people from it is the treasure the project is after.

## Why the garden is hard to leave

The garden is slow, but it moves information between buyers and bidders reliably, and the courts have settled most of its disputes. Anyone proposing to replace it has to keep what it guarantees: one frozen, sealed, citable copy. The project's answer keeps the sealed copy and adds a machine-readable one tied to it by fingerprint ([the tender template](bp-tender-template.md)).

## Aside: what would retire it

Nobody would choose the PDF for a digital industry today, the book says, and yet it rules, because the file holds the stamped paper's place in law. So a better format is not enough on its own. Chapter 4 of the book follows a German case where a data file won. A buyer asked for the priced bill as a data file and excluded the cheapest bid, which came as PDFs. In 2023 the Federal Court of Justice held that the electronic means a buyer asks for are part of a bid's form, as much as a signature, and in 2024 the court in Cologne found the exclusion lawful, because the format and the programs to fill it in were generally available and the buyer offered bidders a free one ([the tender template](bp-tender-template.md#aside-the-zombie-that-lost-to-a-file-format)). Until buyers can require a data file and courts uphold the requirement, the contract stays written, in the book's software terms, on the one medium the compiler cannot open.

## What can go wrong

The book's danger is old technology crushing innovation, as maintaining the system becomes a rent-seeking enterprise. Meanwhile the waste goes on in plain sight. Every bidder reads the same drawings, takes off the same quantities and prices the same work, and on a job with six bidders, five of them do it for nothing. Their effort comes back as overhead in the next bid, and the buyers pay for it in the end. One measure from chapter 4: around 1969, the US National Bureau of Standards reckoned that the takeoffs of everyone bidding on one $5 million building cost about $540,000 in all, roughly 11 percent of its value ([why not change the contract type](bp-why-not-change-contract-type.md)).

## The plan

The book's plan is a documentation system built bot-first: specifications that machines cannot misread and that adjust to the display, whether a phone, a computer or a robot's instructions. That specification would be the first living document in the garden. The technology exists, but designers' reasonable fears of liability will keep them from adopting it unless standards fix the appropriate techniques and standards of care. Once the PDF is dead it has to stay dead, and the documentation standard only starts that. A standard bot would check the documents for machine reading, so that designers can confirm that an AI interprets their documents correctly. When the designers sign off on its outputs, a baseline exists, and custom bots can be supplied to the market for the bidders' different strategies. The book turns the plan into three standards: the documents, the test of the bot and the sign-off ([where each would attach](bp-standards-map.md)).

## Aside: the treasure

The book's list of what killing the zombie would release:

- **Productivity and options.** Improved productivity in construction, lower costs and wider options.
- **Sealed alternates.** Alternative bids are hard to judge, because the selection criteria cannot be written in advance without knowing the value engineering. A working, open-source estimator makes the method itself the criterion disclosed in the tender, so bidders can model their proposals on their own copy before closing and the buyer judges them the same way afterwards. The same file always gets the same price, whoever runs it, because the pricing step is an ordinary statistical model that repeats exactly. The steps where an AI reads the documents can vary from run to run, and the standard keeps them within a published range. A person still reviews each alternative, since it may conflict with a need the tender never stated. The tender can say up front that alternatives pass or fail on the engineer's technical review, with written reasons, and that a back-up lowest-cost bid applies if none is suitable.
- **People.** Above all, the release of people from documentation and administration to exploration, creation and community building.
- **The model and the robots.** BIM modelling has existed long enough that its absence from the tender and the contract should be considered structural, and standards for bots could grow to include it. Robots that now need data translated between formats could one day program themselves from the documents the bidders priced, and a tradesperson could teach a better jigbot ([the trades](bp-stakeholder-trades.md)).
