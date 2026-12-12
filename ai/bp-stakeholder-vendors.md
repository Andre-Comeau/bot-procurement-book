---
id: bp-stakeholder-vendors
title: "Stakeholders: what construction software vendors stand to gain"
type: stakeholder
status: draft
summary: >
  Construction software vendors are building AI that reads drawings, counts quantities and drafts
  estimates, but none publishes how far its prices miss, and their terms leave AI errors with the
  user. A published check, a proposal, would give them a target to build to, a source of demand from
  users who must show a bonding company or owner their numbers were checked, and protection from general-
  purpose AI.
updated: 2026-12-12
audience: [AI vendors, software vendors, bidders]
questions:
  - Do construction software vendors publish how accurate their AI estimates are?
  - Why would a software vendor want a public standard?
  - Will general AI models replace specialist construction estimating tools?
  - Whose interest does an AI bidding tool serve, the vendor's or the contractor's?
  - Could a software vendor build a private reference price from its customers' quotes?
related:
  - {id: bp-tender-as-interface, relation: part-of}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-vs-vendor-playbooks, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 10, 'The software vendors: why a shared test suits them'", url: "https://books.andrecomeau.xyz/bot-procurement/02d-the-vendors/"}
  - {title: "Shreeda Segan, 'Dangerous Dating Protocols', in The Protocol Reader (2025)"}
  - {title: "Chenoe Hart, 'Addressable Space', in The Protocol Reader (2025)"}
book: [02d-the-vendors.md]
allow_words: [certified]
---
# Stakeholders: what construction software vendors stand to gain

> Players, not referees. Today the user pays, and the vendor sells the shovel.

## In short

- **Big platforms** hold the building model and the project record; their bots read PDF drawings, count, measure and spot revisions. Nothing they sell checks a price against the market.
- **Estimating specialists** sell to bidders: agents draft a first estimate from the firm's past jobs, flag every AI number, and leave the call to a person.
- **Startups** price straight from PDF plans with a general-purpose AI and a supplier's price list, close to the project's own approach. None publishes how far its prices miss.
- **The bid platform:** in the United States one company sits on both sides of nearly every state highway letting and sells the states' bid data back under licence. It owns the record; it does not price.
- **A private price record** may be forming as well: one vendor's terms make anonymized copies of its customers' material the vendor's own, which would let it pool their quotes into a reference price that only it can read.
- **Germany's vendors** compete to read and write a public data standard, certified per program. Nobody there publishes a price error either, but the referee's whistle exists.
- **General-purpose AI** with a chosen level of effort may erode the specialists' edge.

## What a published check gives them

1. **A target to build to.** A strict, public format lets a new tool compete on equal terms; a published check does the same for a bot.
2. **Demand.** Each tool sold creates a user who relies on numbers under terms that leave the risk with them, and who will want a check they can show a bonding company or owner. Email authentication is the precedent: when the big mail providers required it, about two million domains adopted the standard in a year. The same history carries a warning about who runs the check: spam also left email to a few large providers ([the tender as interface](bp-tender-as-interface.md)).
3. **Protection from general-purpose AI.** Insurance on outputs, and the ability to use numbers without being solely responsible for them, would favour tools that pass a published check ([margin insurance](bp-margin-insurance.md)).
4. **Something to sell beside the software.** The book expects the vendor to be the natural seller of insurance for its own bot's misses, because the vendor knows its own tool's error better than anyone else. In the project's insurance analysis the policy costs less sold this way: about 0.037 percent of the contract against about 0.050 percent through a broker, which is about $3,000 against $4,000 on an $8 million contract. The same vendor would hold the declared costs of firms that bid against each other, so it would have to keep each firm's estimate file from every other client, as a bonding company already does with the books of contractors who compete. A precedent exists on the job side: Procore, one of the largest construction management platforms, set up its own licensed insurance brokerage, Procore Risk Advisors, in 2023, and offers builder's risk and liability programs to its own customers, backed by large insurers. The book says that is every piece of the route it proposes except one: Procore insures the job, and the proposal insures the price. A vendor acting as agent for its own bot could also settle claims from the record its software already keeps and let the bidder choose how much of a miss to keep through the estimator's settings. As AI makes software cheaper to copy, the insurance may be what a vendor keeps that a copy cannot.

## What the standard asks of a vendor

Sit the [tool test](bp-tool-test.md) in public, with a version of the bot that is frozen, so that the bot that sat the test is the bot insured, and fingerprinted, with a short code that changes completely if a single character of its files changes. State its scope, with what the bot is not for written down, so that the scope can go into a contract. The test is drafted and not yet built, so the first step waits on it: when a public test set exists, run the bot on it and publish the score. What sitting the test would cost a vendor is not known.

## The objection vendors raise

Some vendors hold that a tool right nine times in ten is good enough, as long as a person checks the tenth, and that a bot bidding on its own is hype. The book answers that the person's check is the estimating cost the bot was meant to cut ([autonomous bidding](bp-autonomous-bidding.md)). What vendors sell and what the proposal adds are set side by side on their own page ([how Bot Procurement differs from what vendors sell](bp-vs-vendor-playbooks.md)).

## Aside: a private reference price before a public one

The book sets a second record beside the bid platform's. One vendor whose software compares subcontractors' quotes for General Contractors says in its terms that it may collect, copy and use anonymized copies of its customers' material to maintain and improve the product, and that once the material is anonymous it is the vendor's and no longer the customer's. The project read the vendor's general terms, dated 2023, in December 2026. Like the book, this page does not name the vendor.

The terms do not say that the vendor pools prices, and the project has not seen it do so. The book's point is what terms like these would allow: a vendor could pool its customers' quotes into a reference price that only it can read. The market could then get a private reference before it gets a public one, which the book takes as a reason to publish the public one early. A pool of prices that are not public, held in one shared tool, is also where recent competition cases have drawn the line ([the competition risk](bp-competition-risk.md)).

## Aside: the data was the moat

The one head-to-head the project found comes from legal research: in 2025 a general-purpose AI scored level with specialised tools on accuracy, both beat lawyers, and the specialists kept a small edge on citing the right authority from their own databases. The writing was not the moat; the data was.

## Aside: whose interest a vendor's bot serves

The project's reading, not the book's. Two essays in The Protocol Reader describe products that end up serving their seller rather than their user. Shreeda Segan, writing on dating apps, says their incentives discourage showing compatible matches, because a user who finds one no longer needs the app, and she calls it a standard principal-agent problem.

{{cite: reader-dating-incentive}}

A bidding bot sold on the number of bids it sends could drift the same way, toward more bids rather than better margins for the contractor. Insurance that makes the vendor pay for its own bot's misses, the route the book expects vendors to take, puts the two interests back in line.

Chenoe Hart's essay "Addressable Space" describes a pizza brand that appeared on delivery apps in 2020 as if it were a local business, while its pizzas were made in a national chain's kitchens. On the project's reading, the record of a reading should name the bot's maker and version, and not only the brand that resold it ([the reading record](bp-reading-record.md)).

{{cite: reader-ghost-kitchen}}
