---
id: bp-autonomous-bidding
title: "Autonomous AI bidding on construction tenders: the long-term goal, and what stands in the way"
type: future
status: draft
summary: >
  The long-term goal of Bot Procurement, a proposal made in 2026, is autonomous AI bidding: a bot that
  prices a construction tender and sends in the bid without a person checking every line. Today a named
  person signs every bid a bot drafts, and the book treats that signature as a step on the way. What
  stands between the two is a public test of the bot, a public reference price, cover for the bot's
  errors, and tenders a bot can read without guessing.
updated: 2026-11-28
audience: [bidders, AI vendors, buyers, insurers, researchers]
questions:
  - Can AI bid on construction tenders on its own, without a person reviewing and signing the bid?
  - What has to exist before AI can bid on construction work autonomously?
  - Is autonomous AI bidding just hype?
  - Will a person still sign construction bids when AI prepares them?
related:
  - {id: bp-sign-off, relation: depends-on}
  - {id: bp-tool-test, relation: depends-on}
  - {id: bp-margin-insurance, relation: depends-on}
  - {id: bp-tender-template, relation: depends-on}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-future, relation: part-of}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-two-names, relation: see-also}
  - {id: bp-faq-answers, relation: see-also}
  - {id: bp-overview, relation: see-also}
sources: []
book: [00b-prologue.md, 02-the-tender-is-the-api.md, 00c-introduction.md, 10-the-meta-goal.md, 06e-the-underwriters-chapter.md]
terms: [Keyholder, Sign-off, Tool test, Margin insurance, Template]
---

# Autonomous AI bidding on construction tenders: the long-term goal, and what stands in the way

> The goal is a bot that bids on its own. Today a person signs. Nothing described here exists yet.

## In short

- **The goal:** autonomous AI procurement, with bots that prepare and send in bids on their own.
- **Today's step:** a named person, the keyholder, signs every bid a bot drafts and gives a reason. The book calls that signature a step on the way, not the destination.
- **What has to exist first:** a published test of the bot, a public reference price, cover for the bot's errors, and tenders written so that a bot can read them without guessing.
- **What changes for the person:** they may still sign, and many will want to, but they will not have to. What stays with them is deciding what to bid on, changing a price when they disagree, and appealing what was decided.
- **The objection:** some software vendors call autonomous bidding hype. The book takes the objection seriously enough to answer it.

## Why the signature is a step and not the end

A person who must check every line of a bot's bid spends the hours the bot saved. The book's opening question is how the gains from automating procurement can ever be realised if people must always review the work of bots ([the liability gap](bp-liability-gap.md)).

Its answer is to make the signature cheaper to give and safer to rely on, until it is no longer needed. In the book's words, the aim is a bot whose record, test and insurance answer for the draft, so that the person may still sign but no longer has to.

## Four things that have to exist first

1. **A test of the bot.** A published miss rate, measured the same way for every vendor, so that anyone relying on the bot knows how far it can be wrong ([the tool test](bp-tool-test.md)).
2. **A public reference price.** A reading of the tender that anyone can rerun, which gives a court or an insurer something to compare a bot's price with ([the reference bot](bp-reference-bot.md)).
3. **Cover for the bot's errors.** In Canada a bid binds the bidder even when the price was a mistake, and the loss is of a kind that is hard to recover from a software vendor. Insurance is what lets a firm send a bid nobody checked line by line ([margin insurance](bp-margin-insurance.md)).
4. **Tenders a bot can read without guessing.** The book argues most of this work is done. A public road tender in North America already comes with a schedule of items: a standard item number for each line, tied to the owner's standard specifications, with the quantities set by the buyer. Germany, Austria and Switzerland exchange bills of quantities as standard files. What is still loose is the edge of the tender: special provisions, addenda and drawings sent as PDFs ([the tender template](bp-tender-template.md)).

## The answer to "it is hype"

A common view in the software market is that a tool that is right nine times in ten is good enough, as long as a person checks the tenth. The book calls that a fair description of the market today and names two costs it leaves in place. The person's check is the estimating cost the bot was meant to cut. And checkers miss things too, more so when every firm runs similar models and the misses line up across bids. Those two costs are what insurance prices, and paying for them is what lets the person stop checking every line.

The book also grants the critics two weak points in its own case. North American tenders are messier than a schedule of items suggests. And a bot can only price from a firm's own costs if the firm has kept records of them.

## What does not change

The buyer still answers for its documents, and each bidder still answers for its own reading of them, whoever or whatever did the reading. Autonomous bidding does not move that line. It changes how the bidder satisfies itself that the reading is good enough to stand behind.

## Aside: how far away is it

The book gives no date for autonomous bidding. Its one dated forecast is narrower: if by 2035 no public owner anywhere runs a tender whose questions, addenda, bids and evaluation pass through agents on a published data format, the forecast failed ([where this leads](bp-future.md)).
