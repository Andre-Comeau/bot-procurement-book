---
id: bp-bot-in-the-witness-box
title: "The bot in the witness box: what a court would need to judge a bot's reading of a tender"
type: risk
status: draft
summary: >
  Chapter 16 of the book imagines a dispute that has not happened: a tender with a wrong quantity,
  three bidders' bots, one bidder whose bot saw the error and who said nothing, and a losing bidder who
  sues. The court's old question, whether a reasonable bidder should have seen the error, gets a new
  measure once a reasonable bidder's bot would have found it. The book lists four things the court
  would need: a reader anyone can run again, its known error rate, a trail, and a person who signed.
updated: 2026-12-13
audience: [lawyers, buyers, bidders, insurers, standards bodies]
questions:
  - What would a court need to judge whether a bot read a tender reasonably?
  - If a bidder's AI spots an error in a tender and the bidder says nothing, what happens in a dispute?
  - What is a patent error in a tender, and how do bots change it?
  - What is the difference between an accurate bot and a defensible one?
  - Who is liable when bots read a tender with a wrong quantity?
related:
  - {id: bp-reference-bot, relation: supports}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-bot-evidence-in-court, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-cases, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/#the-bot-in-the-witness-box"}
  - {title: "Blue & Gold Fleet, L.P. v. United States, 492 F.3d 1308 (Fed. Cir. 2007), US Court of Appeals for the Federal Circuit"}
  - {title: "Triax Pacific, Inc. v. West, 130 F.3d 1469 (Fed. Cir. 1997), US Court of Appeals for the Federal Circuit"}
  - {title: "Daubert v. Merrell Dow Pharmaceuticals, Inc., 509 U.S. 579 (1993), Supreme Court of the United States"}
  - {title: "R. v. Mohan, [1994] 2 S.C.R. 9, Supreme Court of Canada"}
  - {title: "Trax v. United States, No. 26-796, US Court of Federal Claims, opinion public 22 September 2026"}
  - {title: "Trent Van Epps, 'Capital and Enclosure in Software Commons: Linux and Ethereum', in The Protocol Reader (2025)"}
book: [three-standards.md]
terms: [Standard bot, Reasonable bot, Patent and latent errors, Listener, Keyholder, Record, Tool test, Sign-off]
---
# The bot in the witness box: what a court would need to judge a bot's reading of a tender

> A case that has not happened, as the book imagines it. It describes law in general terms and is not legal advice. Bot Procurement is a proposal; its test has not been run.

## In short

- **The case:** a wrong quantity in a tender, three bidders' bots, one bidder who saw the error and priced it without a word, and a losing bidder who sues.
- **The old question:** should a reasonable bidder have seen the error? Once a reasonable bidder's bot would have found it, the error is one the bidder should have seen.
- **Four things the court needs:** a reasonable reader anyone can run again, how often that reader is wrong, a trail of who read which version and when, and a person.
- **Two properties, not one:** accuracy is the estimator's job and is measured in percent. Defensibility is the standard's job and is measured under cross-examination.
- **Where liability lands:** the design with the designer, the reading with the bidder whose bot made it, and the addendum with whoever issued it, but only if all four things exist.

## The case

The book introduces it as a case that has not happened yet. A town tenders a road with an excavation line whose quantity is twice what the ground will need. Three bidders' bots read the tender. One of them spots the error, and its bidder prices the line cheap, the way bidders on Texas highway work have done ([the quantity everyone saw](bp-cases.md#the-quantity-everyone-saw)), and says nothing. The buyer's Listener, the bot that collects bidders' questions, gathers one about the neighbouring line and misses this one. The job is awarded, the quantity is short, and the winning bidder makes up the difference elsewhere. A losing bidder sues, saying the tender was wrong and the winner knew it.

## The old question in a new form

The book says the court asks an old question in a new form. In the United States a bidder who should have seen an obvious error, which lawyers call a patent one, and did not ask before the bids closed, usually cannot rely on it later. The contractor cannot charge for it, and in a federal bid protest a losing bidder who stayed silent cannot raise it against the award. The book's bibliography gives a decision of the US Court of Appeals for the Federal Circuit for each half. In Triax Pacific v. West (1997) a patent ambiguity was read against a contractor that did not ask about it. In Blue & Gold Fleet v. United States (2007) the court held that a patent error in a solicitation has to be raised before the bids close, or the objection is lost in a later protest.

"Should have seen" is measured against a reasonable bidder. The book's point is that once a reasonable bidder's bot would have found the error, the error is patent. No new duty has been written. In the book's words, the old one simply bites harder ([who is liable](bp-liability-gap.md)).

## Four things the court needs

1. **A reasonable reader.** A published version of the standard bot that anyone can run again on the same tender as often as they like, and find its readings within a published range. A hosted AI that changes underneath its users cannot do this, and a bot kept at a fixed version can ([the standard bot](bp-reference-bot.md)).
2. **How often that reader is wrong,** measured on contracts it never saw. Courts already ask this of expert evidence, through Daubert v. Merrell Dow Pharmaceuticals (1993) in the United States and the cases that followed R. v. Mohan (1994) in Canada: a method that can be put to the test, and a known rate of error. The book adds that a reading anyone can run again meets the first of those before anyone has agreed on a tolerance ([the tool test](bp-tool-test.md), [a bot's evidence in court](bp-bot-evidence-in-court.md)).
3. **A trail** showing who read which version of the tender, and when ([the reading record](bp-reading-record.md)).
4. **A person** ([the sign-off](bp-sign-off.md)).

## Accurate is not the same as defensible

The book says the case separates two things it has sometimes run together. Accuracy is the estimator's job, and it is measured in percent. Defensibility is the standard's job, and it is measured under cross-examination. A bot can be accurate and still be useless in court if nobody can rerun it, and a bot with modest scores can be good evidence if its misses are known.

## Where liability lands

Liability then lands where the book's earlier chapters said it should. The design sits with the designer, the reading with the bidder whose bot made it, and the addendum with whoever issued it. The book adds the condition: that holds only if each of the four things exists. Without them, the court is left with three bidders' word against each other and a bot nobody can call back.

## The last witness

The last witness is the keyholder, the person who chose to rely on the reading and signed. The book points to the Army case it tells in chapter 1, where the court could not tell what the tool had done, or who had relied on it ([the Trax case](bp-trax-case.md)). It adds that buyers of free software have met the same gap. Trent Van Epps, writing in The Protocol Reader about the companies built around Linux, notes what enterprise buyers want.

{{cite: reader-entity-to-sue}}

The book's conclusion is that a standard cannot make the bot a defendant. It can make sure there is always someone in the box who can explain why they trusted it.
