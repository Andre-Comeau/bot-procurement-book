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
related:
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
sources: []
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

## Why administration, and not design hours

Design is often billed by the hour, so a firm that designs faster earns less. Administration usually sits inside a fixed or capped fee, so a firm that administers less keeps the difference.

The book gives the scale from published sources. The fee guide of the Royal Architectural Institute of Canada gives a typical split of 2.5 percent of the architect's fee for bidding and 22.5 percent for contract administration. A 2013 study of 1,362 projects, most of them in Australia and New Zealand, found an average of 796 requests for information on each project, about ten for every million dollars of construction, and each took about a working day to review and answer. The median reply took almost ten days, and a study cited there classed about one request in eight as unnecessary, such as a question the documents already answered.

The book also says what is not known: no study shows what share of that administration a check before tender would remove. The offer is a direction, not a number.

## The second reading

An estimator already rebuilds the project from the drawings and the specification, and every question a bidder sends marks a place where that rebuild failed. One bot that builds a model proves little, because it may have guessed. Several bots that build the same model show that the documents are clear.

Designers already trust this logic in other forms: a checking engineer whose analysis must be independent of the designer's, and accredited laboratories that compare their results on the same sample.

A failed reading has two possible causes, weak documents or a weak bot. So each bot would first sit a set of reference projects where the right model is known, and only bots that pass would count as readers. Bots from different makers can share one blind spot if they run on the same underlying model, so "independent" needs a written meaning.

## What each group needs

The book cites two small studies of where the questions come from. In four Queensland building projects, most questions came from inconsistencies, errors or omissions in the documentation, but on civil works in the same study only about a third came from missing, unclear or wrong information, so "fewer questions" is the weaker line for engineers. In one public building in Edmonton, about 1,400 construction messages were sorted: more than half concerned design revisions, more than a quarter of them from coordination between disciplines.

| Group | What they need | What the check does |
|---|---|---|
| Architects | Fewer questions during construction | Catches the duct drawn through a beam, the specification that disagrees with the drawing, the missing dimension |
| Engineers | Quantities counted twice before tender | Bots count the bid items alone, and their counts are set beside the engineer's list |
| Testers (labs, inspection firms, checking engineers, independent estimators) | A method to be accredited against | Gives them a service to sell: qualifying the bots and reporting on whether documents are clear |

For architects and engineers the draw is less administration. For testers it is revenue, and the book says so plainly.

## What they fear

- **A list of known gaps.** A check leaves a record of what was flagged. Each flag needs a recorded outcome: fixed before issue, answered by addendum, or accepted as intended, with a reason.
- **A higher bar.** Once the check exists, skipping it may start to look careless. The project's reading is that the same check protects bidders: once a reasonable bidder's bot would have found an error, the book says the error is patent, and an error fixed before issue catches no small bidder out ([crystals and mud](bp-crystals-and-mud.md)).
- **The fee.** An owner who sees fewer questions may trim the administration fee.
- **The seal.** A professional may sign only what they prepared or checked, and nobody has written what "checked" means when a machine did the counting.
- **The cost.** Small firms cannot carry the check alone. It spreads only if the owner pays for it as a named item.

## Five stages, each needing the one before

1. **Read.** Bots read the tender set and list the conflicts and gaps. This can be tried now.
2. **Count.** Several qualified bots measure the bid items, each alone. This needs reference projects and a tester to qualify the bots.
3. **Rebuild.** Several bots each build a model from the documents, and the models are compared. This needs bots far better than today's.
4. **The model governs.** The checked model becomes the contract document.
5. **Administer.** Bots answer routine questions from the model and show the source, and the professional signs and takes the exceptions.

The second stage is where this meets the rest of the proposal: counted quantities are what a pricing bot prices, and a price is only as good as the count under it ([tenders written for machines](bp-tender-template.md)).

## Aside: what will not shrink

Ground nobody foresaw, an owner's change of mind, judgement on site and arguments about money stay with people. The offer is less routine administration, never none.
