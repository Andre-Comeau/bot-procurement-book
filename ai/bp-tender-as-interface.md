---
id: bp-tender-as-interface
title: "The tender is the interface: construction procurement as software"
type: problem
status: draft
summary: >
  The book redescribes construction procurement as software: the design, the tender as the interface
  (API), and construction as the compilation. One interface means one builder answers for everything
  behind it, usually with a bonding company behind the builder. But the interface is a stack of PDFs, tried once
  by each bidder, and AI is about to flood it with cheap bids. The book's answer is a check anyone can run:
  AI to read every bid against the market's public record, a standard that says how, and insurance for the times it misses.
updated: 2026-12-13
audience: [everyone, buyers, bidders, AI vendors, researchers]
questions:
  - How is a construction tender like a software API?
  - Why does a single point of responsibility matter in construction?
  - What happens to public tenders when AI makes bidding cheap?
  - Are construction tenders already machine-readable?
  - What can a buyer still trust when AI writes every bid?
  - Why should the record of past construction prices stay public?
  - Did email's answer to spam shut anyone out?
related:
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: has-part}
  - {id: bp-stakeholder-bidders, relation: has-part}
  - {id: bp-stakeholder-vendors, relation: has-part}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-procurement-loop, relation: see-also}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-bid-flood-evidence, relation: has-part}
  - {id: bp-flooded-door-answers, relation: has-part}
  - {id: bp-slack-and-capacity, relation: has-part}
sources:
  - {title: "Bot Procurement, chapter 1, 'The tender and the flood of AI bids'", url: "https://books.andrecomeau.xyz/bot-procurement/the-tender-and-the-flood-of-ai-bids/"}
  - {title: "Neil Clarke, 'A Concerning Trend', Clarkesworld editor's blog, February 2023", url: "https://neil-clarke.com/a-concerning-trend/"}
  - {title: "Canadian Construction Documents Committee, CCDC 23 (2018), A Guide to Calling Bids and Awarding Construction Contracts"}
  - {title: "Venkatesh Rao, Tim Beiko, Danny Ryan, Josh Stark, Trent Van Epps and Bastian Aue, 'The Unreasonable Sufficiency of Protocols', in The Protocol Reader (2025)", url: "https://venkatesh-rao.gitbook.io/summer-of-protocols"}
  - {title: "Jiannan Xu, Gujie Li and Jane Yi Jiang, 'AI Self-preferencing in Algorithmic Hiring: Empirical Evidence and Insights', arXiv:2509.00462 (2025)", url: "https://arxiv.org/abs/2509.00462"}
  - {title: "Steve Yegge, 'Stevey's Google Platforms Rant', Google+ post, October 2011, widely mirrored"}
book: [the-tender-and-the-flood-of-ai-bids.md, the-buyers.md, the-bidders.md, the-vendors.md]
terms: [The tender as the interface, Tender]
---

# The tender is the interface: construction procurement as software

> Design, interface, compilation. The tender is the interface between the design and the builder, and each bid is a call on it.

## In short

- **Three components:** the design; the tender, which is the interface; and construction, which compiles the design. The builder agrees, in an auction, to provide everything needed to compile it.
- **The virtue of an interface:** neither side reads the other's source code. The designer need not know how the builder schedules crews; the builder need not know why the engineer chose that beam.
- **The second virtue:** one door means one builder answers for everything behind it, and on most North American public work a bonding company stands behind that builder.
- **The flaw:** the interface is a stack of PDFs, and unlike software interfaces it is tried once by each bidder, in a few weeks, with its errors found by the people least placed to say so.
- **The threat:** when writing a bid becomes nearly free, the door floods.
- **What still counts:** the price, read against the market's public record by more than one bot, under a standard that nobody owns.

## The Amazon mandate, in construction

The book borrows the 2002 Amazon mandate as Steve Yegge told it years later, in a post that the book says escaped onto the open internet (his "Google Platforms Rant" of October 2011): every team exposes its data and functions through a service interface, no team reaches into another's code, and anyone who does not comply will be fired. The book gives the two software terms in plain words. An API is the fixed set of requests one program agrees to answer for another, and compiling turns written code into a program that runs. In construction the teams are a design consultant and a builder, and the interface is the tender package. Exposing one's own workings to strangers invites exploitation, so neither side wants to.

## Where the software metaphor stops

The book says plainly where its own metaphor fails. Two programs that send an API the same call get the same answer. Two bidders that price the same tender send different prices, and that difference is the information the buyer paid for. The metaphor holds at the door and fails at the price. Chapter 1 takes two phrases from The Protocol Reader, a collection of essays edited by Venkatesh Rao, to name the difference: an API is an engineered agreement, in Tim Beiko's phrase, and a protocol is an engineered argument. One party sets an agreement, and no one party settles an argument. The tender is the buyer's agreement, and the bids are the argument, which is why the standard the project asks for is a check on each bid, and not a bot that writes one ([ideas from The Protocol Reader](bp-protocol-ideas.md)). The book calls the question of whether the software description is more than a useful metaphor the deepest open question in the project, and the one it has examined least.

{{cite: reader-engineered-argument}}

{{cite: reader-engineered-agreement}}

## An untested interface

Every other interface in the world is tried thousands of times before anyone depends on it. A tender is tried once, by each bidder, before the bids close. Three-dimensional building models (BIM for short), AI review and licensed professionals help screen designs for errors, but bug-free drawings remain a mythical beast. The errors surface during construction, which is where the book's chapter on [who is liable](bp-liability-gap.md) begins. The book adds that a rich enough building model would be the specification itself, and that bots would rather read the model's files than the drawings made from it. The catch is that the designer then carries more cost and more risk, because paper can be checked by eye far more easily than the code behind a high-rise.

## The flood

In February 2023 the science-fiction magazine Clarkesworld closed submissions. It had taken stories from anyone since 2006; when chatbots made a passable story free, people following "write for money" schemes sent them in. By the twentieth of the month it had received about five hundred machine-written stories and about seven hundred real ones, and its editor could no longer sort the piles fast enough. The real writers lost their door with the fakes. A public tender is a bigger door, and the same crowd is on its way. The other counts the book gives, and what has not been measured, are on the page about [the evidence for a flood](bp-bid-flood-evidence.md). How each party meets it: [buyers](bp-stakeholder-buyers.md), [bidders](bp-stakeholder-bidders.md), [vendors](bp-stakeholder-vendors.md).

{{cite: flood-clarkesworld-counts}}

{{cite: flood-clarkesworld-why}}

## What the thicket cannot fake

When writing a bid costs almost nothing, a polished bid stops proving anything. What still tells a buyer who can do the work, the book argues, is the price, because a price has to come from knowing what the work costs, and the bidder who wins lives with it. A price can also be too low. Up to a point, a low price is the bidder's loss and the buyer's saving, which the book says is what a lump sum is for. Past that point, a bidder heading for bankruptcy tends to slow down, cut corners and file claims, and the saving goes on lawyers and delays. A price low enough may still leave the buyer ahead, but nobody can tell which side of the line a bid is on by reading it. When a low price is a genuine mistake, Canada's guide to calling bids, CCDC 23 (2018), advises the buyer not to accept the bid and not to penalize the bidder. Spotting such a price in time takes the market's record of what this kind of work has cost, on this kind of job, in this region, under these conditions, much of it already public in the prices of past bids. Held up against that record, a price far below it shows before award: to the buyer, to the bidder who may have slipped, and to the bonding company behind the bid. With AI to read it, checking a thousand bids against the record costs little more than checking three.

The book asks for the record to stay public and plural: open for anyone to read, and read by more than one bot. It gives three reasons. A bot tends to favour its own writing: in a 2025 study of hiring by Xu, Li and Jiang, an AI screening tool shortlisted résumés written by the same AI up to 60 percent more often. A company that owns the record, and sells one bot that reads for the buyer and another that writes for the bidders, sits on both sides of every tender. And when every bidder prices with the same program, the prices move together, which can look like collusion even when nobody agreed to anything ([competition risk](bp-competition-risk.md)).

So the standard the book proposes is not one bot, and nobody owns it. Like a standard bolt size, it fixes in the open what is checked and how, so that many bots from many makers can do the reading and each can be checked against the others. In the book's words, plurality is about who does the reading, and the standard is about what a reading means. AI without the standard leaves the award to chance, or to whoever owns the only bot. The standard without AI cannot keep up with the flood.

## How much of a tender a machine can already read

A bot that bids on its own needs a tender it can read without guessing ([autonomous bidding](bp-autonomous-bidding.md)). The book argues that most of that work is done. A public road tender in North America already comes with a schedule of items: a standard item number for each line, tied to the owner's standard specifications, with the quantities set by the buyer. Germany, Austria and Switzerland exchange bills of quantities as standard files. What is still loose is the edge of the tender: special provisions, addenda and drawings sent as PDFs. Bringing that edge into the same structure is the step the standard asks of buyers ([the tender template](bp-tender-template.md)).

## Aside: four ways software handles a flooded interface

The full comparison, with the book's sources for each answer, is on the page about [caps, keys, fees and published checks](bp-flooded-door-answers.md). In brief: In software a call is one request sent to an interface, and for a tender each bid is a call. Software has four answers to too many calls. A cap limits how many calls anyone may make; engineers call it a rate limit. A key takes calls only from those approved beforehand. A fee charges for each call. A published check takes every call and tests it against rules that anyone can read. Construction has a twin for the first three. Its cap is the shortlist, the few firms a buyer invites to bid, which trade law allows only when it is announced in advance with the criteria stated. Its key is prequalification, a buyer's approval before a firm may bid. Its fee is the bid bond. Each of the three helps one party at another's expense: the buyer gets less to read, and the newcomer is shut out. Highway construction already has rough forms of a key, a fee and a check for its prices, since a firm must be approved before it may bid, must post a bid bond, and prices its bid on a form the owner wrote, so that bids can be compared line by line and reviewed with written reasons. The written parts of a bid have no such check. The missing piece is the fourth, a published check: AI reading every bid against the public record under a standard anyone can read, keeping its answers on the same bid within a published range, with its miss rate measured and public. The [standard bot](bp-reference-bot.md) would set the baseline every other reading is measured against.

Email is the book's proof that a published check works, and the book also gives its price. From 2024 the largest mail providers required bulk senders to authenticate under public standards, and unauthenticated mail fell by about 65 percent with no fee charged to honest senders. Over the longer run, an essay in The Protocol Reader, "The Unreasonable Sufficiency of Protocols" by Venkatesh Rao and five co-authors, says that spam drove the largest providers, such as Gmail and Outlook, to create what it calls a de facto oligarchy of spam-resistant email service, so that running a mail service of your own has become effectively impossible for all but the largest organizations.

{{cite: reader-email-oligarchy}}

The book's reading is that the rules for authenticating mail are public, but the filters that decide what gets delivered belong to the few firms that hold most of the inboxes. So it calls the published check the answer that shuts out the fewest callers, not one that shuts out nobody, and says a check on bids keeps the door open only if it is run in the open as well, by many bots and by nobody who sells bids.
