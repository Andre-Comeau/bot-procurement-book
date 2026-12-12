---
id: bp-vs-vendor-playbooks
title: "How Bot Procurement differs from what construction AI vendors sell"
type: alternative
status: draft
summary: >
  Construction AI vendors and Bot Procurement sell the same thing, time saved, to different readers. A
  vendor's guide or playbook sells the hours one product saves, with accuracy measured on the vendor's
  own tests and terms that leave an error with the user. Bot Procurement, a proposal, adds what those
  hours need in order to last: a public test any tool can sit, a public reference price, and someone who
  pays when the bot is wrong. It sits beside the vendors' tools as the test they would take, not as a
  product that competes with them.
updated: 2026-12-12
audience: [bidders, buyers, AI vendors, software vendors, everyone]
questions:
  - How is Bot Procurement different from what construction AI vendors sell?
  - How does the book differ from a software vendor's guide or playbook on AI in construction procurement?
  - Does Bot Procurement compete with AI estimating software?
  - Why don't construction AI vendors publish how far their prices miss, or pay when they are wrong?
related:
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-case-against-autonomy, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 10, 'The software vendors: why a shared test suits them'", url: "https://books.andrecomeau.xyz/bot-procurement/02d-the-vendors/"}
  - {title: "Bot Procurement, chapter 18, 'The goal: more autonomy for the people who build', section 'The case against'", url: "https://books.andrecomeau.xyz/bot-procurement/10-the-meta-goal/"}
book: [02d-the-vendors.md, 10-the-meta-goal.md]
terms: [Tool test, Reference price, Margin insurance, Autonomous bidding, Model]
---

# How Bot Procurement differs from what construction AI vendors sell

> A comparison of two kinds of offer, not a review of any product. What it says of vendors is the project's reading of what they publish. Bot Procurement is a proposal; its test has not been run.

## In short

- **The same promise.** Vendors sell time saved: more bids for each estimator, faster awards. The book sells the same hours. It is written for readers who ask what happens when the number is wrong: owners, insurers, legal departments and the people who run a contracting firm.
- **Whose test.** A vendor reports accuracy on its own tests. The book's survey of November 2026 found no vendor that publishes how far its prices miss. The proposal is a public test that any tool can sit, with one fixed way of scoring ([the tool test](bp-tool-test.md)).
- **Whose data.** A vendor's prices come from each customer's own past jobs, and the vendor's terms decide what happens to them. The proposal's reference price would be built from bids opened in public, and published ([the Model](bp-model.md)).
- **Who pays for an error.** The vendors' terms cap their liability and leave the checking with the user ([who is liable](bp-liability-gap.md)). The proposal adds insurance for the bot's error, and expects the vendor to be the one who sells it ([margin insurance](bp-margin-insurance.md)).
- **Where each stops.** The vendors the book surveyed keep a person in the approval step, and the guides it answers stop before the price. The book carries the same staging on to the price, and names a bot that bids on its own as the goal ([autonomous bidding](bp-autonomous-bidding.md)).
- **Not a competitor.** The proposal sits beside the tools as the test they would take. In the book's words, the referee is not your competitor ([stakeholders: vendors](bp-stakeholder-vendors.md)).

## Side by side

| | A vendor's guide or playbook | Bot Procurement (a proposal) |
|---|---|---|
| What is sold | Hours saved by one product | The same hours, with the conditions that let a firm rely on them |
| How accuracy is shown | The vendor's own tests on its own data | A public test set, one way of scoring, a published miss rate |
| Where the prices come from | The customer's own history, held in the vendor's product | Bids opened in public, and a published reference price |
| When the number is wrong | The user carries the loss, under the vendor's terms | Insurance pays part of the loss, at a price fixed in advance |
| The person in the loop | Kept, as the safeguard | Today's step, on the way to a bot that bids alone |
| What "procurement" means | Often tracking and buying materials after the contract is signed, and comparing subcontractors' quotes | The tender itself: pricing a bid and checking one |

The vendor column is the project's reading of what vendors publish. No company is named in it, and a reader should check any one vendor's current terms at the source.

## The hours last only if the error is measured and paid for

The book does not argue that the vendors sell the wrong thing. Its argument is about what the hours rest on. If the user carries every loss, the careful user checks every number the bot produced, and the time the bot saved is spent again on the check ([who is liable](bp-liability-gap.md)). The book's answer has two parts: measure how often the bot is wrong, in public, and pay for the misses through insurance. The insurance is what lets the person stop checking every line ([margin insurance](bp-margin-insurance.md)).

## Where the two agree

The book reports that it agrees with the guides of one vendor, Scalera, on how a tool should be chosen: judge it on the buyer's own documents against thresholds written down first, and build trust on low-risk tasks before the price. Scalera's home page says users simply validate the AI's recommendations and that price calculations remain in the firm's own systems.

{{cite: case-scalera-home}}

The difference is where each stops. The four objections the book takes from those guides, and its answer to each, are on their own page ([the case against autonomous bidding](bp-case-against-autonomy.md)).

## Why a vendor would not write this book

This section is the project's reading, not the book's. Four reasons would keep a vendor from proposing what the book proposes.

- **Its data is its edge.** The book calls the vendors' real moat data, service, habit and compatibility, and says a standard touches none of those. A public reference price is a different matter. The book expects open bid results to undercut a dataset sold under licence, and a vendor that has built a private price library has little reason to help publish a public one.
- **Its terms leave the risk with the user.** Carrying a pricing error would turn that model around, and the project found no insurer offering to share it ([who is liable](bp-liability-gap.md)).
- **The price is the customer's secret.** Contractors guard the bid number, and it is the part of the work a vendor could be blamed for.
- **Nobody asks for it.** The project found no owner, bonding company or tender rule that requires a pricing bot to sit a public test or carry insurance. The book says vendors notice a standard when a buyer writes it into a tender, not when a book describes it.

None of the four is a criticism. They suggest that the first move is more likely to come from a buyer, an insurer or a standards body, and the book's chapter on vendors is about why a vendor would join once the test exists ([stakeholders: vendors](bp-stakeholder-vendors.md)).

## What this comparison leaves out

The book does not review or rank products, and it does not cover AI used after the contract is signed, to buy materials, track orders or match invoices. Those are well served by the vendors, and they are outside the book's subject, which is the price on a tender and who is liable when a bot gets it wrong.
