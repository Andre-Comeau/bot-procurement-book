---
id: bp-stakeholder-buyers
title: "Stakeholders: what construction buyers stand to gain"
type: stakeholder
status: draft
summary: >
  Public and private construction buyers face more bids than eyes as AI makes bidding cheap, and they
  need decisions that survive a challenge. Bot Procurement, a proposal, would offer them a published
  check that keeps its answers on the same bid within a published range, faster fair-and-reasonable
  reviews of changes, and a record a legal department can defend.
updated: 2026-12-13
audience: [buyers, public owners, lawyers]
questions:
  - What does Bot Procurement offer a public construction buyer?
  - How will AI-written bids affect public tenders?
  - Which buyers are most exposed to a flood of AI bids?
  - How can a buyer tell whether losing bidders trust a tender read by AI?
  - What should a buyer do when a tender draws only a few bids and all of them are high?
related:
  - {id: bp-tender-as-interface, relation: part-of}
  - {id: bp-change-pricing-problem, relation: see-also}
  - {id: bp-evaluator, relation: see-also}
  - {id: bp-buyer-as-insurer, relation: see-also}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-case-against-autonomy, relation: see-also}
  - {id: bp-bid-flood-evidence, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 6, 'The buyers: more bids than they can read'", url: "https://books.andrecomeau.xyz/bot-procurement/the-buyers/"}
  - {title: "Sarah Friend, 'Good Death', in The Protocol Reader (2025)"}
  - {title: "Kara Kittel and Toby Shorin, 'Unprotocolized Knowledge', in The Protocol Reader (2025)"}
  - {title: "Directive 2014/24/EU of the European Parliament and of the Council of 26 February 2014 on public procurement, Articles 58 and 69"}
book: [the-buyers.md]
---
# Stakeholders: what construction buyers stand to gain

> Buyers meet the flood of AI-written bids first. Bot Procurement is a proposal; its test has not been run.

## In short

- **The pitch:** a published check that keeps its answers on the same bid within a published range, so more bids do not need more eyes; a second opinion on every change price; and a record a legal department can defend.
- **The catch:** the buyer is the natural first insurer of the reference price, a proposal whose rule is not written and whose saving is not proven ([buyer as insurer](bp-buyer-as-insurer.md)), and a public buyer must keep the door open to all qualified bidders.
- **Who decides after a loss:** the book points to construction adjudication, which Ontario has run since 2019. An adjudicator decides within 30 days of receiving the documents, the decision binds until a court or an arbitrator decides otherwise, and the parties can agree to send the buyer's promise the same way ([buyer as insurer](bp-buyer-as-insurer.md)).

## Five buyers, five doors

| Buyer | Their door | Exposure to the flood |
|---|---|---|
| **Highway agency** | Measures the work itself; bids are prices per item and travel as data files; prequalifies and bonds bidders | Lowest for priced bids; the written parts (design-build proposals, qualifications) are exposed |
| **Public building owner** (school, hospital, water plant) | Drawings and specifications; each bidder measures its own quantities; bids come back as PDFs | Highest: evaluation is all reading |
| **Megaproject procurer** (P3, large design-build) | Months or years to procure; in Ontario, firms answering the province's invitations fell from more than five to about two and a half in a decade, and four billion-dollar projects drew a single bid each | The flood looks like polish: proposals matched to the criteria |
| **Private owner** | Can shut the door and pay a premium for established firms | Low; wants speed and confidence, not protest-proof decisions |
| **Buyer's agent** (construction manager, owner's consultant) | Answers to the owner for every award | Their discretion is the first thing a losing bidder questions |

## What they need

- **Volume without hiring.** Opening tenders to the widest field guards against nepotism and bid-fixing, but staffing up human review is politically sensitive.
- **Decisions that survive a challenge.** In US protest law, a protester who shows two substantively indistinguishable proposals were scored differently can win; AI makes proposals alike, so small scoring differences matter more. AI may be more essential as a back-checker of claims than as a writer of them.
- **The door kept open.** Trade law lets a public buyer ask for capacity that fits the job, not for a firm to be established; Europe caps the turnover a buyer may demand at twice the contract value, and a pending proposal would lower that and allow drawing lots among qualified firms.
- **Faster change reviews** ([the change-pricing problem](bp-change-pricing-problem.md)).

## Do the losing bidders keep faith?

The book borrows a plain test from Sarah Friend's essay "Good Death" in The Protocol Reader: a way of deciding is robust when the losers of an outcome keep faith in the process itself. In a tender the losers are every bidder but one. The book's reading is that a losing bidder who can run the same check and get the same range has less reason to protest.

{{cite: reader-losers-faith}}

The project's reading adds the mechanism from another essay in The Protocol Reader. Kara Kittel and Toby Shorin, writing about the public attempts in 2023 to replicate a claimed superconductor, say that people can tolerate more doubt when they watch the work happen in real time. A check that every bidder can run before sending its bid, and that a court can run afterwards, lets the losers watch the work. For a buyer the test is countable: protests and claims from losing bidders, before and after its tenders are read by a published check.

{{cite: reader-watching-work}}

## When the check flags a bid

The rule a person signs when the check flags a bid is not written yet, and a pilot would have to write it. The book has five pieces of it.

- **The check flags and a person decides.** It never sets a price, and a person still signs the award.
- **A flag needs an owner.** Brazil's tender-screening machine fell into disuse, and came back once critical alerts had to be analysed ([procurement machines](bp-procurement-machines.md)). The sign-off puts a name on every reading a buyer relies on ([the sign-off](bp-sign-off.md)).
- **A low bid is first a question for the bidder.** Under the European Union's directive on public procurement, a buyer must ask the bidder to explain a bid that appears abnormally low, and may reject it only where the explanation does not account for the low price. A North American highway agency writes down its reasons when a bid looks odd.
- **A few high bids are a question for the buyer.** When a tender draws only two or three bidders and every bid sits well above the highest of the [Model](bp-model.md)'s four prices for the job, the Model is wrong about today's price, because the market is short of interested bidders. The gap is still a clue for the buyer: the work is overpriced, and tendering again later may be worth the cost of the delay, where the tender's terms allow it. The check does not decide that. It gives the buyer a number to set beside the bids, and the award or the wait is still a person's decision.
- **The check doubts itself before it doubts the bid.** In the [tool test](bp-tool-test.md), a winning bid below the floor, the lowest price the project's [Model](bp-model.md) gives a job, gets a close look, but it counts against the Model first. Unless the bid proves unsound or a deliberate loss, the Model is taken to be wrong.

## What the book asks of a buyer

Three things, and a fourth for the base case: publish the bid tabulations under an open licence; issue the [template](bp-tender-template.md), the tender written as plain text that a bot can read without guessing, beside the PDF, and say which copy governs; answer any bot's question to every bidder; and, for the base case, publish a reference price for the job and stand behind it. A first step is one tender issued with the template beside the PDF, with every reading signed.

## Aside: a one-page ask to buyers (draft, not yet agreed)

Once the [evaluator](bp-evaluator.md) is built, run it beside your current fair-and-reasonable review on finished changes; compare its flags with what your reviewers found; and keep the record. Nothing changes in your process until the comparison says it should.
