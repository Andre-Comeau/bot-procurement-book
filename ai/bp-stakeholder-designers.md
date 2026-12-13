---
id: bp-stakeholder-designers
title: "Stakeholders: what architects, engineers and testers stand to gain"
type: stakeholder
status: draft
summary: >
  Bot Procurement is a proposal, and its offer to design firms is less contract administration, earned
  by checking the documents before they are issued. The check is a second reading: several independent
  bots each build their own model of the project from the tender documents. Where the models agree, the
  documents say one thing. Where they differ, a bidder would have asked a question or priced a risk.
  Today's bots cannot do the full version.
updated: 2026-12-13
audience: [designers, architects, engineers, consultants, testers]
questions:
  - What would Bot Procurement offer architects and engineers?
  - How could AI test whether construction documents are clear before tender?
  - Can AI reduce requests for information (RFIs) on a construction project?
  - Who would act as independent testers of AI used in construction procurement?
  - What do design firms fear from an AI check of their drawings?
  - How many requests for information does a construction project generate?
  - Can AI build a building model from drawings today?
  - What would a document check before tender catch?
related:
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 9, 'The designers and consultants: checking the documents before issue'", url: "https://books.andrecomeau.xyz/bot-procurement/the-designers/"}
  - {title: "Jared Black, 'Investigating the Cause of Requests for Information (RFIs) in Civil Construction Projects', honours dissertation, University of Southern Queensland, 2017", url: "https://sear.unisq.edu.au/40892/"}
  - {title: "Achintya S. Bhat, Erik A. Poirier and Sheryl Staub-French, 'Investigating the Potential of BIM to Address Project Delivery Issues', Canadian Society for Civil Engineering conference, Vancouver, 2017", url: "https://legacy.csce.ca/elf/apps/CONFERENCEVIEWER/conferences/2017/pdfs/CONSPEC/FinalPaper_190.pdf"}
  - {title: "Nithyanantham, Kujat, Sesterhenn and others, 'BIM-Edit: Benchmarking Large Language Models for IFC-Based Building Information Modeling', arXiv:2606.20146, June 2026", url: "https://arxiv.org/abs/2606.20146"}
  - {title: "Edgeworth Construction Ltd. v. N. D. Lea & Associates Ltd., [1993] 3 S.C.R. 206, Supreme Court of Canada"}
  - {title: "ISO and IEC, ISO/IEC 17020:2012, Conformity assessment: Requirements for the operation of various types of bodies performing inspection; and ISO/IEC 17025:2017, General requirements for the competence of testing and calibration laboratories. Paid standards, named and not read"}
book: [the-designers.md]
terms: [Tender, Bill of quantities]
---

# Stakeholders: what architects, engineers and testers stand to gain

> A proposal. The check described here can be tried today only in its first stage, and nobody knows yet how much administration it would remove.

## In short

- **The offer:** less administration after the documents are issued, earned by checking them before they go out.
- **The check:** several bots, each working alone, build their own model of the project from the issued documents. Agreement shows the documents are clear. A difference points to the sheet or clause that can be read two ways.
- **Three groups:** architects want fewer questions during construction, engineers want their quantities counted twice, and testers want a method they can be accredited against.
- **Today's limit:** in a 2026 benchmark cited by the book, the best of seven leading AI models completed about half of 324 small changes to building models, and none fully solved more than one task in thirty.
- **What a pass means:** the documents are clear. It does not mean the design is right.

## Who they are

The book says a design firm makes its fee on the documents and loses it after them. Once the drawings and the specification go out to tender, the questions start: bidders ask what a detail means, addenda go out, and during construction come requests for information, submittal reviews (checks of the product data and shop drawings the builder sends in), change pricing and the occasional claim. Most fees pay for all of this with a fixed slice, and a good share of the work traces back to gaps and conflicts in the documents themselves. Three groups hear three versions of the offer:

- **The architects.** On a building, the architect usually leads the design team and administers the construction contract. The architect's set is where structure, mechanical, electrical and finishes have to agree. Most building contracts are for one fixed price, so the owner issues no list of quantities to check against.
- **The engineers.** On roads, bridges and water works, the consulting engineer leads. The firm draws the plans, writes the list of bid items with their quantities, prepares the estimate and often measures the work for payment. Unit-price contracts pay by measured quantity, so every item is counted and agreed through the job.
- **The testers.** Every firm paid to check someone else's work: materials testing labs, inspection firms, commissioning agents, checking engineers and independent safety assessors. Cost consultants belong here when they act as the owner's independent estimator.

## Why administration, and not design hours

Design is often billed by the hour, so a firm that designs faster earns less. Administration usually sits inside a fixed or capped fee, so a firm that administers less keeps the difference.

The book gives the scale from published sources. The fee guide of the Royal Architectural Institute of Canada gives a typical split of 2.5 percent of the architect's fee for bidding and 22.5 percent for contract administration. A practice note from the American Institute of Architects warns that the American rule of thumb of 20 percent will almost always lose money in that phase. In its example, the budget allows under ten hours a week for site visits, submittals, questions, payment requests and changes, all together. A 2013 study by the Navigant Construction Forum of 1,362 projects, most of them in Australia and New Zealand, found an average of 796 requests for information on each project, about ten for every million dollars of construction, and each took about a working day to review and answer. The median reply took almost ten days, and a 2012 study cited there (Hanna, Tadt and Whited) classed about one request in eight as unnecessary, such as a question the documents already answered.

{{cite: designers-raic-fee-split}}

{{cite: designers-aia-20-percent}}

{{cite: designers-navigant-rfis}}

The book also says what is not known: no study shows what share of that administration a check before tender would remove. The large study lists causes such as coordination and incomplete documents but gives no shares, and two small studies give shares for a handful of projects, which is too little to promise a percentage. The offer is a direction, not a number.

## The second reading

An estimator already rebuilds the project from the drawings and the specification, and every question a bidder sends marks a place where that rebuild failed. One bot that builds a model proves little, because it may have guessed. Several bots that build the same model show that the documents are clear.

Designers already trust this logic, and the book gives four examples:

- On British highway structures, the checker's analysis must be independent of the designer's, done without exchanging calculation sheets (National Highways, CG 300, clause 2.74).
- The internet's engineers raise a specification to their top grade only when two independent teams have built products from it that work together, which tests the text and not the products (RFC 6410).
- Accredited labs compare their results on the same sample with other labs' results, and when they disagree, either a lab or the method gets fixed (policy P9 of ILAC, the international group of bodies that accredit labs).
- German engineers call checking of this kind the four-eyes principle (Markus Hennecke, of the federal association of checking engineers, in 2021).

{{cite: designers-cg-300-independent-check}}

{{cite: designers-rfc-6410}}

{{cite: designers-ilac-p9}}

{{cite: designers-hennecke-four-eyes}}

The check starts with what a bid prices: counts and quantities, such as how many doors, how much concrete, how many metres of pipe. Positions and shapes come next, and a full model last. The bots cannot do the full version yet. The 2026 benchmark the book cites is BIM-Edit (Nithyanantham, Kujat, Sesterhenn and others, arXiv:2606.20146), which gave seven leading AI systems 324 small changes to make in existing building models. Those tasks start from a finished model and a plain instruction, and building a model from drawings and a specification is harder.

A failed reading has two possible causes, weak documents or a weak bot. So each bot would first sit a set of reference projects where the right model is known, and only bots that pass would count as readers. Bots from different makers can share one blind spot if they run on the same underlying model, so "independent" needs a written meaning.

## What each group needs

The book cites two small studies of where the questions come from. In four Queensland building projects, most questions came from inconsistencies, errors or omissions in the documentation, but on civil works in the same study only about a third came from missing, unclear or wrong information, so "fewer questions" is the weaker line for engineers. In one public building in Edmonton, about 1,400 construction messages were sorted: more than half concerned design revisions, more than a quarter of them from coordination between disciplines.

| Group | What they need | What the check does |
|---|---|---|
| Architects | Fewer questions during construction | Catches the duct drawn through a beam, the specification that disagrees with the drawing, the missing dimension |
| Engineers | Quantities counted twice before tender | Bots count the bid items alone, and their counts are set beside the engineer's list |
| Testers (labs, inspection firms, checking engineers, independent estimators) | A method to be accredited against | Gives them a service to sell: qualifying the bots and reporting on whether documents are clear |

For architects and engineers the draw is less administration. For testers it is revenue, and the book says so plainly. The book's sources for the two studies above are Jared Black's 2017 honours dissertation at the University of Southern Queensland, on the causes of requests for information, and a 2017 conference paper by Achintya Bhat, Erik Poirier and Sheryl Staub-French on the Edmonton building.

**More on the architects.** The check would also catch the door schedule that does not match the plans, and the missing dimension is one that each bot fills in differently. The architect keeps the design, the seal and the last word on what the documents mean.

**More on the engineers.** Bots that agree with each other and not with the engineer's list point to an error in the list. Bots that disagree with each other point to an unclear drawing. After award, the same counting can support measurement for payment. The book says the method is familiar: Ontario's engineering regulator, Professional Engineers Ontario, has accepted checking software output by hand-calculating a random sample of it since 2011. Highway owners are also moving toward the model as the contract document, and once the model governs, the bid item list can be counted from it ([when the bill itself becomes the zombie](bp-existing-standards.md#when-the-bill-itself-becomes-the-zombie)).

{{cite: designers-peo-random-sample}}

**More on the testers.** Independence is what they sell already, so nobody has to persuade them that a second party should check. Labs work under one international standard (ISO/IEC 17025) and inspection bodies under another (ISO/IEC 17020), and labs already compare results with each other as a condition of accreditation. The book names a Canadian precedent for judging software this way: the Standards Council of Canada accredits independent safety assessors for railway systems as inspection bodies.

{{cite: designers-scc-isa}}

## What they fear

- **A list of known gaps.** A check leaves a record of what was flagged, and without a rule for closing each flag, the report is evidence against the firm that received it. Each flag needs a recorded outcome: fixed before issue, answered by addendum, or accepted as intended, with a reason.
- **A higher bar.** Once the check exists, skipping it may start to look careless. The project's reading is that the same check protects bidders: once a reasonable bidder's bot would have found an error, the book says the error is patent, and an error fixed before issue catches no small bidder out ([crystals and mud](bp-crystals-and-mud.md)).
- **The fee.** An owner who sees fewer questions may trim the administration fee, and rival firms may lower theirs. The first hours saved only stop a loss. After that, the book says, the lasting gain is fewer disputes, not a wider margin.
- **The seal.** A professional may sign only what they prepared or checked, and nobody has written what "checked" means when a machine did the counting. Engineers carry liability for their quantities and estimates, and Canadian courts have let a contractor sue the engineer behind a tender's documents despite the owner's exclusion clause; the book's case is *Edgeworth Construction Ltd. v. N. D. Lea & Associates Ltd.* (Supreme Court of Canada, 1993). A regulator could also treat vouching for a counting tool as engineering.
- **The cost.** Small firms cannot carry the check alone. It spreads only if the owner pays for it as a named lump-sum item, which matters most where transport departments pay for design at cost plus a fee under a ceiling.
- **The testers' own fears.** No method exists yet to be accredited against. A missed flag needs a report that states what it covers, as an inspection report does: an opinion on whether the documents are clear, with stated limits. And no firm can check documents it helped to produce, or a bot it helped to build.

## Five stages, each needing the one before

1. **Read.** Bots read the tender set and list the conflicts and gaps. That removes some bidders' questions and some addenda, and nothing new has to exist first. This can be tried now.
2. **Count.** Several qualified bots measure the bid items, each alone. That removes quantity errors, measurement disputes and some change orders. It needs reference projects and a tester to qualify the bots, and the book calls it near wherever a good model exists.
3. **Rebuild.** Several bots each build a model from the documents, and the models are compared. That removes coordination questions during construction. It needs bots far better than today's, and the book calls it far.
4. **The model governs.** The checked model becomes the contract document. That ends arguments over the drawing against the model, and the separate upkeep of the bid item list. It needs the owner's rule that the model governs, and someone who signs the model.
5. **Administer.** Bots answer routine questions from the model and show the source, check submittals and measure progress for payment. That removes most routine administration. It needs a written meaning of "checked" for each task. The professional signs and takes the exceptions.

The second stage is where this meets the rest of the proposal: counted quantities are what a pricing bot prices, and a price is only as good as the count under it ([tenders written for machines](bp-tender-template.md)).

## What a standard adds

A standard is what turns each stage from one firm's habit into something an owner can ask for. It gives "independent" and "checked" their written meanings. It gives the testers a method to be accredited against, the owner a clause to put in the terms of reference, and the designer a report in a common format with a rule for closing every flag. Without it, the book says, each check is a private opinion. With it, the check is a second reading anyone can repeat.

The book sees a longer road past this one. A bot that cannot build the model from the documents could not build the building from them either, so one day the same check could tell a builder's machines whether a set is fit to build from ([what is next](bp-future.md)). The ask for now is smaller, the book says, and different for each group:

- **Architects:** which questions on your last project would a coordination check before tender have caught?
- **Engineers:** how large a difference between the bots' count and yours would make you look again?
- **Testers:** what would you need, in writing, to run this check for an owner and put your name on the report?

## Aside: what will not shrink

Ground nobody foresaw, an owner's change of mind, judgement on site and arguments about money stay with people. The offer is less routine administration, never none.
