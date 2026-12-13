---
id: bp-ai-strengths
title: "What AI does well in procurement: averages, speed and reading"
type: risk
status: draft
summary: >
  AI's strengths for tender work are the other side of its weaknesses. It finds averages across far more
  past prices than a person can hold, works at a speed no office can match, and reads messy documents
  well enough to match new work to similar past work. Because it works on probabilities, its error can be
  made small and measured but never zero, which is why the project pairs it with a named reviewer and a
  published error.
updated: 2026-12-13
audience: [everyone, buyers, estimators, insurers, AI vendors]
questions:
  - What is AI good at in construction procurement?
  - Can AI read old tender documents and turn them into data?
  - Why can AI estimating error never reach zero?
  - Are general AI models as good as specialised tools?
  - Why does the book keep a named person signing if the bot does the reading and the pricing?
related:
  - {id: bp-ai-failure-modes, relation: contrasts}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-flooded-door-answers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/"}
  - {title: "Bot Procurement, chapter 15, 'The estimator and the evaluator: a second opinion on every price'", url: "https://books.andrecomeau.xyz/bot-procurement/the-estimator-and-the-evaluator/"}
  - {title: "Vals AI, legal research benchmark, October 2025, as reported by LawNext, 23 October 2025"}
  - {title: "Bot Procurement, chapter 14, 'What AI gets right'", url: "https://books.andrecomeau.xyz/bot-procurement/what-ai-gets-right/"}
book: [insuring-the-bidders-margin.md, the-estimator-and-the-evaluator.md, the-vendors.md, what-ai-gets-right.md]
terms: [Estimator (the project's), Second opinion]
---

# What AI does well in procurement: averages, speed and reading

> The strengths and the weaknesses are one property seen from two sides: a model that predicts from probabilities is fast and broad, and is never exactly right. In the words of chapter 14 of the book, the drunken sailor and the useful bot are the same machine.

## In short

- **Averages:** a model can draw on every past price for similar work, not the handful a person remembers. On the project's own development checks, its [estimator](bp-estimator.md) missed the average of the three lowest bids by a median of 21 percent line by line, against 29 percent for the state engineer's estimate. These are the project's own figures, made while choosing between versions, and nobody outside has rerun them.
- **Speed:** a reading that takes an office days takes a bot minutes, so a check can run on every price instead of a sample.
- **Reading:** general assistants can already read a messy bid summary and fill a standard table from it. That opens a way out of the problem of old tenders locked in PDFs ([the PDF zombie](bp-pdf-zombie.md)), with a person checking each converted file.
- **Matching work to similar work:** where a contract is priced as lump sums rather than line by line, pricing a change means finding past work that looks like it and combining those prices. That is reading, not arithmetic, and it is where AI earns its place.
- **The limit that comes with it:** error can be measured and reduced, never removed. The tails stay, and the project's answer is to publish the error and decide who carries it ([margin insurance](bp-margin-insurance.md), [the buyer as its own insurer](bp-buyer-as-insurer.md)).

## The three strengths, as the book gives them

Chapter 14 of the book says a bot does three things well in a tender: it finds averages, it works fast, and it reads.

**Averages.** An estimator prices new work from what similar work has cost before. A person carries a few dozen jobs in their head: the ones they bid, the ones that went wrong, the one from last spring. A bot can draw on every past price for similar work in the record, and an average over thousands of prices is steadier than a memory of a few.

**Speed.** A reading that takes an office days takes a bot minutes, and the book says that changes what a buyer can afford to check. A flooded buyer ends up reading a sample, and the award becomes a lottery with better prose ([the four answers to the flood](bp-flooded-door-answers.md)). A check that runs in minutes can run on every bid and on every change after award, not only on the few that someone had time for.

**Reading.** The book calls this the newest strength and the one the project is betting on. Decades of old tenders sit in archives as PDFs that a person can read and a machine mostly cannot. A bot that reads them well enough can turn them into what chapter 1 calls the forest floor, the market's record of what the work has cost, with a person checking each file it converts.

The book adds that none of the three seems to need a specialized tool. If the lesson from legal research holds in construction (the aside below), the record matters more than the bot that reads it, which is why the project wants a public test that any tool can take.

## Why zero error is the wrong goal

The book's underwriters' chapter puts it this way: bringing a pricing bot's error to zero would lose the prediction that makes it useful. Its strength lies in discovering averages and reaching answers at superhuman speed; the tails are part of the product. The practical questions are how big the usual miss is, who reads the flags outside it, and where an underwriter draws the line between error that comes with the product and a defect.

## Aside: general-purpose AI against specialised tools

The one head-to-head comparison the project has found comes from another profession. In a 2025 legal research benchmark (Vals AI), a general AI model scored about 80 percent, specialised legal tools 79 to 81 percent, and practising lawyers 71 percent. The specialists kept a small edge on citing the right authority (76 against 70 percent), drawn from their own databases. The project's reading: the data was the advantage, the writing was not. If the same holds in construction, a general model with access to open bid data could match a specialised estimating tool, which is why the project cares about a public test that any tool can take ([the tool test](bp-tool-test.md)).

{{cite: strengths-vals-lawyers}}

## Aside: what the strengths do not cover

The strengths come with tails, the few prices a bot misses badly. So the book's useful questions are how big the usual miss is, who reads the prices that fall outside it, and who carries the cost when a tail is expensive.

Speed and breadth do not make a reading accountable. A bot cannot sign a memo, and a court will want to know what a person considered and what the tool did. In the Army case the book tells in chapter 1, the court ordered the tool's output into the record even though no error was traced to it ([TRAX v United States](bp-trax-case.md)). The bot can draft, but someone has to answer for the draft.

That is why, for now, the project's design keeps a named person on every decision and treats the bot's price as a [second opinion](bp-glossary.md#second-opinion). The bot brings the averages, the speed and the reading, and the person brings the signature. The book calls the signature a starting point, not the end state: the aim is a bot whose record, test and insurance answer for the draft, so that the person may still sign but no longer has to ([autonomous bidding](bp-autonomous-bidding.md)).
