---
id: bp-set-aside-ideas
title: "Bigger ideas for AI in construction that the project set aside, and what would bring each back"
type: alternative
status: draft
summary: >
  Bot Procurement is deliberately small: a readable tender, a published test and a named person who signs
  for what the bot found. The book lists five bigger ideas it set aside for now, with what each promises,
  what makes it risky, and what would change the project's mind: designs negotiated by bots,
  self-organizing teams of estimating bots, tendering each trade separately, legal personhood for bots,
  and bots so reliable that no standard is needed. A flood of AI-written bids, which people often
  ask about alongside them, is not among them: the book's first chapter treats it as a problem to answer.
updated: 2026-12-12
audience: [researchers, field builders, AI vendors, lawyers, buyers]
questions:
  - Could AI agents negotiate a building design between themselves?
  - Could a buyer use AI to tender each trade separately and skip the general contractor?
  - What happens when AI lets every contractor bid on everything?
  - Could AI become reliable enough that construction needs no standard for it?
  - Why not let multi-agent AI swarms prepare construction bids?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-future, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-deleting-a-failed-bot, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
sources:
  - {title: "Jha and others, 's3: Simple Scaling of Swarms via Cooperative Multi-agent RL', arXiv:2611.08615, 5 November 2026"}
  - {title: "City Journal, 'Politics and the Wicks Law'", url: "https://www.city-journal.org/article/politics-and-the-wicks-law"}
  - {title: "Neil Clarke, 'A Concerning Trend', Clarkesworld editor's blog, 15 February 2023", url: "https://neil-clarke.com/a-concerning-trend/"}
book: [09b-the-monsters-we-kept.md]
terms: [Bot Procurement, Bot Construction, "Cap, key, fee and published check", Bid depository]
---

# Bigger ideas for AI in construction that the project set aside, and what would bring each back

> The book calls these its monsters, kept and not slain. None was set aside for being wrong. Most assume machines further along than the years it takes to write a standard.

## In short

| Idea | What it promises | Why it is set aside | What would bring it back |
|---|---|---|---|
| Designs negotiated by bots | Each requirement gets a bot to argue for it, and the search covers far more options than a design team can | A negotiated building has no author to answer for it | An insurer that covers a negotiated design, and a regulator that lets a person sign for a negotiation |
| Self-organizing estimating teams | A builder's bots divide the drawings among themselves and stop measuring the same walls six times | It works inside one firm; between firms nobody is credited or blamed | Teams that check each other's reports, and a way for separate firms to share one score |
| Tendering each trade separately | The buyer keeps the general contractor's margin | Nobody answers for how the pieces fit | A coordinator who can be sued for the coordination, with a bond to match |
| Legal personhood for bots | The bot decides, and the bot pays | A bot with no assets cannot pay | A bot with assets, an insurer and an address: a company with a bot inside it and a bonding company behind it |
| Bots that need no standard | Bots are simply trusted on their record, like a well-run firm | Even a reliable bot will one day be wrong, and someone must make it good | A legal department and an insurer that accept a bot's work without asking for a test |

## Why the project stays small

The book says the project asks for three things: a readable tender, a published test and a named person who signs for what the bot found. Writing a standard takes years, and the next open format for building models, which chapter 4 describes, is planned to become an international standard at the end of 2029 after starting well before this book did. The book's bet is on timing: by the time a standard for any of these bigger ideas could be finished, the machines may have moved on. It grants that timing bets can be lost, and that two years of progress in AI have embarrassed careful forecasts. So each idea is kept with a stated condition for coming back.

## Self-organizing teams of bots: what one experiment found

In November 2026, researchers at the University of Washington and the Allen Institute for AI published an experiment with small teams of identical AI agents. Each team had a job no member could do alone and one shared score. Nobody told the teams how to organize. By the book's account, most teams settled on the same habit: each member says what it knows once, to everybody, before reading anything. When the researchers rewarded each member only for its own answer, the habit collapsed, because sharing only helped the others.

The book's reading, which is the project's own, is that this is good news for a team inside one firm and a warning for groups of separate firms, each with its own margin, insurer and lawyer. The researchers also listed a fault their teams kept: members sometimes trusted a report they had not checked. In estimating, that is the oldest risk there is.

## Tendering each trade separately: the evidence is mixed

New York has required separate trade contracts on many public buildings for more than a century, under what is known as the Wicks Law. Studies of whether that saves money disagree with each other. The book's point is about responsibility more than cost: a single general contractor survives because one party answers for the whole, with a bonding company behind it.

## A flood of bids: not set aside, answered in chapter 1

The book does not set the flood of cheap bids aside. It treats it in its first chapter, as the reason a published check is needed. A science-fiction magazine closed its submissions in February 2023 because machine-written stories were arriving faster than people could read them. For tenders, the tools to manage the same flood are old: a cap on how many firms may bid, a key that lets in only firms approved beforehand, a fee or bond that makes a careless bid cost something, and a published check that every bid must pass. Highway buyers already use rough versions of the key, the fee and the check for prices. The last of these is roughly what Bot Procurement proposes ([the tender as the interface](bp-tender-as-interface.md)).

## Bids run as self-executing code

The book does not list this among its monsters. In this design a bot bids, code binds the bid and pays, and nobody can appeal. The project's answer, with the DAO's reversal in 2016 and the scholarship on smart contracts, is on its own page ([why not smart contracts](bp-why-not-smart-contracts.md)).

## Legal personhood for bots

The case against treating a bot as a legal person, with the European and Canadian sources, is in [who is liable when an AI construction price is wrong](bp-liability-gap.md).

## Bots that need no standard

The book calls this the last creature, the one that could eat the book, and says it would be dishonest to leave it out. A reader who wants the objection that could undo the book can start here. Its answer is that a standard is the rule for who makes good a wrong price, written down in advance by people with time to think. If reliable bots arrive first, that rule will be written afterwards, by a court, in a hurry. And if the bots do arrive early and well, the standard will have been scaffolding, which comes down when the building can stand.

## Aside: what the small project gives the big ideas

Each of these ideas needs something Bot Procurement asks for anyway: documents written for machines, a named person to sign for what a bot read and decided with a record behind the signature, an answer to who makes good an error, and a published test. The test is also the only thing that could show, early, that it is no longer needed.
