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
updated: 2026-12-13
audience: [researchers, field builders, AI vendors, lawyers, buyers]
questions:
  - Could AI agents negotiate a building design between themselves?
  - Could a buyer use AI to tender each trade separately and skip the general contractor?
  - What happens when AI lets every contractor bid on everything?
  - Could AI become reliable enough that construction needs no standard for it?
  - Why not let multi-agent AI swarms prepare construction bids?
  - Should an AI be a legal person that can be sued?
  - What did the 2026 experiment with self-organizing teams of AI agents find?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-future, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-deleting-a-failed-bot, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-flooded-door-answers, relation: see-also}
  - {id: bp-bid-flood-evidence, relation: see-also}
  - {id: bp-set-aside-ideas-sources, relation: see-also}
sources:
  - {title: "Jha and others, 's3: Simple Scaling of Swarms via Cooperative Multi-agent RL', arXiv:2611.08615, 9 November 2026", url: "https://arxiv.org/abs/2611.08615"}
  - {title: "City Journal, 'Politics and the Wicks Law'", url: "https://www.city-journal.org/article/politics-and-the-wicks-law"}
  - {title: "Neil Clarke, 'A Concerning Trend', Clarkesworld editor's blog, 15 February 2023", url: "https://neil-clarke.com/a-concerning-trend/"}
  - {title: "European Parliament, Resolution of 16 February 2017 with recommendations to the Commission on Civil Law Rules on Robotics (2015/2103(INL)), paragraph 59(f)", url: "https://www.europarl.europa.eu/doceo/document/TA-8-2017-0051_EN.html"}
  - {title: "Moffatt v. Air Canada, 2024 BCCRT 149, British Columbia Civil Resolution Tribunal, paragraph 27", url: "https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do"}
  - {title: "Bot Procurement, chapter 5, 'Bigger ideas set aside for now'", url: "https://books.andrecomeau.xyz/bot-procurement/bigger-ideas-set-aside/"}
book: [bigger-ideas-set-aside.md]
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

The book compares the chapter to the section of a research paper that most readers skip, where the authors list the approaches they considered and set aside. It calls that section one of the most honest parts of a paper, because it shows what the authors bet against. Each idea is described with what it promises, the trait that makes it a monster, and what would open the cage. If a cage opens early, the book says it should be the first to say so.

## Designs negotiated by bots: the parliament of requirements

The book calls this the boldest of the five. Today the requirements of a building are gathered into one central model, and the model dictates: the fire separation is drawn, the accessible route is drawn, and the budget is a number someone checks against the drawings afterwards. Once the documents are written for machines first, each requirement could be given its own advocate, a bot that speaks for it and bargains for it. The design becomes whatever the advocates agree on.

The promise is large. A negotiation can search far more arrangements than a design team has evenings, and every requirement gets a voice, including the ones usually remembered at the last coordination meeting. The book also calls it an old idea in new clothes: a good design meeting already works like this, with people in the chairs.

The trouble is authorship. A negotiated building has no author. When it fails, every advocate did its job and the failure lives in the space between them, which no court has ever sued. The book names three things that would have to be true first:

1. **One shared score** for the building as a whole, because an advocate rewarded only for its own requirement never gives ground.
2. **A veto, not a vote, for some advocates,** because the building code is not a preference to be traded for floor area.
3. **A record a stranger can read,** with every offer and every concession, so that when something fails someone can find where.

The designer's job would change too. The book's picture is a gardener: the consultant stops drawing the solution and starts tending the advocates that produce it, deciding what gets planted, how much room each plant gets and what to prune. A designer who loves finding the form by hand loses the part of the work they enjoy most. A designer who loves weighing one need against another gets more of it. The book expects the profession would split along that line ([designers](bp-stakeholder-designers.md)).

## Self-organizing teams of bots: what one experiment found

The book calls this one the hive and says it is already half out. A general contractor pricing a building runs a small swarm of its own: every trade sends in a price, and the bid fails if one is missing, if two trades price the same piece of work, or if a piece of work falls between them.

In November 2026, researchers at the University of Washington and the Allen Institute for AI published an experiment with small teams of identical AI agents (Jha and others, "s3: Simple Scaling of Swarms via Cooperative Multi-agent RL"). Each team had a job no member could do alone, and the members could message each other whenever they liked. The whole team got one score: a win if any member handed in the right answer, minus a small charge for every word the team used. Nobody told the teams how to organize.

{{cite: setaside-s3-design}}

By the book's account the teams organized themselves anyway. Early on, many teams had a silent member who never shared what it knew, and those teams lost. Later, members messaged each other one at a time, then broadcast to everyone, over and over. By the end most teams had settled on the same habit: each member says what it knows once, to everybody, before reading anything. Speak first, then listen. When the researchers rewarded each member only for its own answer, the habit collapsed. Sharing only helped the others, so every member learned to wait for someone else to go first, and in the end nobody went. The book says builders will recognize the trades who hold their prices until the last minute so that nobody can shop them to a competitor, and the [bid depository](bp-glossary.md#bid-depository), which enforces the same habit with a lid ([the trades](bp-stakeholder-trades.md)).

The promise of the hive is a builder's estimating team that organizes itself, divides the drawings without being told, and stops measuring the same walls six times. Inside one firm the book finds little to fear, because the firm answers for its bid whoever in the hive got it wrong. The trouble shows when the hive crosses a property line. The researchers' teams worked because nobody inside them was credited or blamed. The book's reading, which is the project's own, is that this is excellent for a team that shares one wallet and terrible for a group of separate firms, each with its own margin, its own insurer and its own lawyer. The researchers also listed a fault their teams kept: members sometimes trusted a report they had not checked. In estimating, that is the oldest risk there is. The book's condition for letting the hive out is a hive that checks its members' reports as a matter of habit, and a way for separate firms to share one score without sharing one wallet. Until then the hive lives inside the firm, and between firms the tender stays.

## Tendering each trade separately: the evidence is mixed

The book calls this one the hydra, with one head for each trade. If machines can read the documents, a buyer could tender each trade separately, through many doors instead of one, and keep the general contractor's margin for itself. The promise is a cheaper building, at least on paper. New York has required separate trade contracts on many public buildings for more than a century, under what is known as the Wicks Law. Studies of whether that saves money disagree with each other, which the book takes as a kind of answer ([the studies](bp-set-aside-ideas-sources.md)).

The book's point is about responsibility more than cost. Each head can be held responsible for its own piece, and none for how the pieces fit. A single door survives because one party behind it answers for the whole, with a bonding company behind that party to make the answer worth something. Cut off the general contractor and the buyer becomes the one holding everything together, whether or not it meant to. What would bring the idea back is someone, bot or firm, who coordinates the pieces and can be sued for the coordination, with a bond to match.

## A flood of bids: not set aside, answered in chapter 1

The book does not set the flood of cheap bids aside. It treats it in its first chapter, as the reason a published check is needed. A science-fiction magazine closed its submissions in February 2023 because machine-written stories were arriving faster than people could read them. For tenders, the tools to manage the same flood are old: a cap, a key, a fee and a published check, and the last is roughly what Bot Procurement proposes ([the four answers to a flooded door](bp-flooded-door-answers.md), [what has been counted so far](bp-bid-flood-evidence.md)).

## Bids run as self-executing code

The book does not list this among its monsters. In this design a bot bids, code binds the bid and pays, and nobody can appeal. The project's answer, with the DAO's reversal in 2016 and the scholarship on smart contracts, is on its own page ([why not smart contracts](bp-why-not-smart-contracts.md)).

## Legal personhood for bots

The book calls this one the electronic person. If a bot could be sued, nobody else would have to answer for it, and a corporation already lets a crowd of people be sued as one. Europe asked the question first: in 2017 the European Parliament invited the Commission to consider a status of "electronic persons" for the most autonomous robots, experts answered with an open letter against it, and the idea went no further. The book adds that several American states have since passed laws to rule it out ([the letter and the four states](bp-set-aside-ideas-sources.md)).

The promise is a clean line: the bot decides, and the bot pays. It also seems to solve a puzzle, since a machine has no intent to prove. The book answers that the law rarely needs intent: a broken contract or careless advice is paid for without anyone asking what was meant. Its example is *Moffatt v. Air Canada* (2024), where a British Columbia tribunal refused to treat the airline's website chatbot as a separate legal entity and made the airline pay ([who is liable when an AI construction price is wrong](bp-liability-gap.md)).

The trouble is the empty wallet. A judgment against a person who owns nothing is a piece of paper. A company is a person because owners and assets stand behind it, and a bot would need assets too. Held in escrow, the book says, they are dead capital, and held on a blockchain they may sit beyond the reach of any local court. A lean bot that spends part of its fees on insurance does better, but an insurer needs someone to sign the policy, and that someone is a company again. Courts already look behind the code: the book cites a 2023 American decision, *Sarcuni v. bZx DAO*, that let users who had lost money in a hack plead that the token holders of a blockchain organization were partners, each answerable for the whole.

{{cite: setaside-sarcuni-partnership}}

What would bring the idea back is a bot with assets, an insurer and an address where a claim can be served, which the book describes as a company with a bot inside it and a bonding company behind it. Personhood changes who gets sued. It does not change what has to be proved, and the benchmark for a wrong price is still the standard ([the standard bot](bp-reference-bot.md)).

## Bots that need no standard

The book calls this the last creature, the one that could eat the book, and says it would be dishonest to leave it out. A reader who wants the objection that could undo the book can start here. Everything in Bot Procurement assumes that machines will need help being trusted: a readable tender, a published test, a clear answer to who is liable. That assumption rests on how unreliable today's bots are and on how long they take to improve. If swarms of bots become stable enough, quickly enough, they might simply be trusted the way a large, well-run firm is trusted today, on its record, and the machines would be the standard. The book calls this a real possibility that the last two years have made more real. Its answer is that a standard is the rule for who makes good a wrong price, written down in advance by people with time to think. If reliable bots arrive first, that rule will be written afterwards, by a court, in a hurry. And if the bots do arrive early and well, the standard will have been scaffolding, which comes down when the building can stand, and nobody calls that a failure of the scaffolding. The sign to watch for, in the book's terms, is a buyer's legal department that signs off on a swarm's evaluation of a public tender without asking for a test, and an insurer that insures it without asking for one either.

## Aside: what the small project gives the big ideas

Each of these ideas needs something Bot Procurement asks for anyway: documents written for machines, a named person to sign for what a bot read and decided with a record behind the signature, an answer to who makes good an error, and a published test. The test is also the only thing that could show, early, that it is no longer needed. In the book's words, "A cage is not a grave": every one of these ideas is fed a little, on purpose. Bot Procurement is the part small enough to try first, and Bot Construction, the field, is where the bigger ideas live and where some of them will one day be let out.
