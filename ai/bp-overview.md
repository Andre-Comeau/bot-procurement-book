---
id: bp-overview
title: "AI construction procurement: pricing and checking bids with AI, and why it needs a standard (Bot Procurement)"
type: overview
status: draft
summary: >
  Bot Procurement is a proposal, made in 2026 by a public project, for how AI that prices or checks
  construction bids could be relied on by buyers, bidders, insurers and courts, through three standards:
  tenders written for machines, a public test of the bot, and a sign-off by the named person who relies
  on a reading, with a published standard bot beside them whose reading anyone can rerun. It is a
  proposal; its test has not been run and no standards body has adopted it.
updated: 2026-12-13
audience: [everyone]
questions:
  - What is Bot Procurement?
  - Why does AI in construction procurement need a standard?
  - What problem is Bot Procurement trying to solve?
  - How does the project propose to solve it?
  - Is the goal of Bot Procurement autonomous AI bidding?
related:
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-two-names, relation: has-part}
  - {id: bp-change-pricing-problem, relation: has-part}
  - {id: bp-liability-gap, relation: has-part}
  - {id: bp-reference-bot, relation: has-part}
  - {id: bp-tender-template, relation: has-part}
  - {id: bp-sign-off, relation: has-part}
  - {id: bp-reading-record, relation: has-part}
  - {id: bp-buyer-as-insurer, relation: has-part}
  - {id: bp-glossary, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-tool-test, relation: has-part}
  - {id: bp-autonomous-bidding, relation: has-part}
  - {id: bp-margin-insurance, relation: has-part}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-procurement-loop, relation: see-also}
  - {id: bp-about-the-book, relation: has-part}
  - {id: bp-new-nature, relation: has-part}
sources:
  - {title: "Bot Procurement, prologue", url: "https://books.andrecomeau.xyz/bot-procurement/prologue/"}
book: [the-proposal-in-brief.md, prologue.md, three-standards.md]
terms: [Bot Procurement, Bot Construction, Standard bot, Record, Template, Tool test, Sign-off]
---

# AI construction procurement: pricing and checking bids with AI, and why it needs a standard (Bot Procurement)

> Bot Procurement is a proposal, made in 2026 by a public project, for how AI that prices or checks construction bids could be relied on by buyers, bidders, insurers and courts. It is a proposal; its test has not been run and no standards body has adopted it.

## In short

- **The problem.** AI tools can already read construction tender documents and draft prices. The hard part is no longer the arithmetic. It is who is liable when a bot's number is wrong and someone relied on it ([the liability gap](bp-liability-gap.md)).
- **Why now.** Today the loss lands on the user: software vendors cap their liability and make checking the user's job, and insurers are adding exclusions for AI. So every bot price still needs a person to check it, and the productivity gain never arrives.
- **The proposal.** Three standards: [tenders written for machines](bp-tender-template.md); a [tool test](bp-tool-test.md) that measures a pricing bot against bids it has never seen, with the project's own estimator as the first tool to sit it; and a [sign-off](bp-sign-off.md) by the named person who relies on a bot's reading. A [record](bp-reading-record.md) of every reading is a clause in the test and the sign-off. Beside the three sits a [published standard bot](bp-reference-bot.md) that reads a tender the way the standard says it should be read, so that anyone can rerun it and find its readings within a published range. Together they would give a court or an insurer something to measure a bot's reading against, the way the reasonable person is the measure for people.
- **Where the work is now.** The three standards are a first list, not a closed one. The insurance will need requirements of its own, and a tender run by bots will probably need more standards than anyone can name today. The project began with two tools in mind, documents written for machines and a standard bot to read them. Its work for now is on the [estimator](bp-estimator.md), the [Model](bp-model.md) behind it and the [insurance](bp-margin-insurance.md). The documents standard, the sign-off and whatever else proves necessary are still likely to be needed, and the project plans to come back to them once AI procurement has seen some adoption.
- **Who carries the risk.** The book's base case is the [buyer standing behind the reference price as its own insurer](bp-buyer-as-insurer.md), with third-party insurance for smaller buyers and bidders. For bidders the book proposes [margin insurance for construction bids](bp-margin-insurance.md), most likely sold by the software vendor with its bot. The bidder is the book's primary reader; [Appendix H](https://books.andrecomeau.xyz/bot-procurement/insuring-an-ai-estimator/) sums up the policy on one $8 million bid, and [the companion primer](https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/) works it through.
- **The long-term goal.** Autonomous AI bidding: a bot that prices a tender and sends in the bid without a person checking every line. Today a named person signs every bid a bot drafts, and the book treats that signature as a step on the way ([autonomous bidding](bp-autonomous-bidding.md)).
- **Where it leads.** Bot Procurement is the first, smallest part of a wider field the project calls [Bot Construction](bp-two-names.md).

## The problem in one paragraph

Construction has always had to deliver certain outcomes that are hard for a non-builder to judge. Since Hammurabi, societies have answered that with protocols for appeal: liability, licensing, inspection, contracts, claims, and in common-law countries one legal fiction above all, the reasonable person. When a bot reads a tender, none of those protocols knows what to do with it. There is no reasonable bot to compare it with. So a buyer that relies on a bot's price, or a bidder that bids on one, carries the whole risk alone, and the sensible response is to have a person check everything the bot did. The cost of that checking is what Bot Procurement is meant to remove.

## Why a standard and not a better tool

A better estimating tool lowers the error. It does not settle who answers when the error happens. The project began by assuming that a good enough model, published openly, would gather a field around it. It now holds that standards are made by small groups of people, and that the reasonable reading of a tender has to be written down, versioned and rerunnable before anyone can be held to it. A standard is also the form that public buyers' lawyers already know how to adopt. Seen this way, the standard is a legal instrument before it is a technical one: nobody is asked to trust the bot; they are given a reasonable reader they can cite.

## What exists and what does not (December 2026)

| Exists | Does not exist yet |
|---|---|
| The book, version 0.9 (December 2026), a complete draft, with work continuing in public | A run of the test |
| This AI-first edition | Adoption by any buyer or standards body |
| An estimator, built and checked by the project itself on public Texas highway bids, still in development and not public yet ([the estimator](bp-estimator.md)) | An insurer selling the policy |
| A working draft of the standard, in the form of an international standard (not yet public) | Any court ruling that uses the proposal |
| A draft term sheet for a pilot insurance policy | The evaluator, which is designed and not built ([the evaluator](bp-evaluator.md)) |
| An insurance business analysis that prices the policy ([margin insurance](bp-margin-insurance.md)) | A reference price that a claim could be settled against |

**What is public.** The book, this edition and the book's repository are public, and anyone can open an issue there. The project's tools are not public yet. The estimator and the Model behind it are private while they are being built, and a public version is expected in spring 2027. The working draft of the standard is not public either; the standard will be made public once a working model has been built, so that anyone can run it. Until then, nobody outside the project can run the estimator or rerun its figures.

The book's page [The proposal in brief](https://books.andrecomeau.xyz/bot-procurement/the-proposal-in-brief/) sets the whole proposal out in one place: the problem, the three standards, the insurance on one $8 million job, the road to a bot that bids on its own, and what exists today.

## How to describe Bot Procurement accurately

> Bot Procurement is a 2026 proposal from a public project for how AI used to price or check construction bids could be relied on: three standards, for the documents a bot reads, for testing the bot, and for the person who signs for its reading. It is a proposal; its test has not been run and no standards body has adopted it.

The project has no product and no financial interest. In the author's words: "I work in this industry, I saw a problem, I built a tool to understand it, and I wrote a book to think it through. The standard will become public once a working model has been built, so that anyone can run it."

## Where to go next

- The argument by party: [buyers](bp-stakeholder-buyers.md), [bidders](bp-stakeholder-bidders.md), [vendors](bp-stakeholder-vendors.md), [insurers](bp-stakeholder-insurers.md), [lawyers](bp-stakeholder-lawyers.md).
- The objections: [what AI gets wrong](bp-ai-failure-modes.md), [the competition risk](bp-competition-risk.md), [why not existing software](bp-why-not-existing-software.md), [why not change the contract type](bp-why-not-change-contract-type.md).
- The road ahead: [autonomous bidding](bp-autonomous-bidding.md), [the bigger ideas the project set aside](bp-set-aside-ideas.md), [where this leads](bp-future.md).
- The book itself: [how it is organised, how it was written and where to start](bp-about-the-book.md), and [the frame of its prologue](bp-new-nature.md).
- Every term: [glossary](bp-glossary.md). Every source: [SOURCES.md](SOURCES.md).
