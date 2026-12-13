---
id: bp-margin-insurance-open-questions
title: "Margin insurance: four open questions, bid inflation and the games to expect"
type: risk
status: draft
summary: >
  Chapter 2 of the book ends its proposal for margin insurance on construction bids with four
  questions the project cannot answer alone, one unwanted effect it expects (bids drawn up towards
  the insured range) and four ways the rule could be gamed, each with the answer the book gives. The
  policy is a proposal. No insurer has been asked any of these questions.
updated: 2026-12-13
audience: [insurers, AI vendors, bidders, buyers, researchers]
questions:
  - What does the book not know about insuring an AI estimator's bids?
  - Where does an AI product's normal error end and a defect begin?
  - Could insurance let a vendor sell an AI tool before long trials are finished?
  - Would margin insurance push construction bids up?
  - How could a bidder or a vendor game margin insurance?
  - What is poisoned data in a bid history, and what answers it?
  - Is an AI tool that is right nine times in ten good enough without insurance?
related:
  - {id: bp-margin-insurance, relation: part-of}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-buyer-as-insurer, relation: see-also}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-ai-strengths, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin', section 'Four open questions'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/#four-open-questions"}
  - {title: "Dakshina G. De Silva, Timothy Dunne, Anuruddha Kankanamge and Georgia Kosmopoulou, 'The Impact of Public Information on Bidding in Highway Procurement Auctions', European Economic Review 52, no. 1 (2008), pages 150-181; the book read the figures in the authors' working paper of November 2005"}
  - {title: "MITRE, ATLAS: Adversarial Threat Landscape for Artificial-Intelligence Systems", url: "https://atlas.mitre.org/"}
book: [insuring-the-bidders-margin.md]
terms: [Margin insurance, Reference price, Range, Reinsurer, Standard bot]
---

# Margin insurance: four open questions, bid inflation and the games to expect

> What the book says it does not know about its own insurance proposal. No underwriter has been asked these questions, and none of the answers below has been tried.

## In short

- **Four questions for underwriters:** where normal error ends and a defect begins, whether insurance could speed up adoption, how the rare large misses should be covered, and whether a shared standard would lower premiums.
- **An effect the book expects and cannot size:** bids drawn up towards the insured range, which it calls bid inflation.
- **Four games it foresees,** each with an answer in the design.
- **Who has to move:** underwriters. In the book's words, the courts would not need to move for this to happen.

## 1. Where does the product's normal error end and a defect begin?

An AI pricing bot works with probabilities, and the book says that bringing its error to zero would lose the prediction that makes it useful. Its strength lies in finding averages and reaching solutions at great speed. The tails, the few prices it misses badly, will always be there with a technology built on probabilities, and insurance can pick up the tails left over after the bot is tuned. The question the book puts to an underwriter is where to draw the line between error that comes with the product and a defect.

## 2. Could insurance speed up adoption?

The book's argument is that by picking up the tails, insurers would allow faster iterations. Software developers and their clients could forgo a lengthy trial period and begin using tools that raise productivity much earlier. That is good for the client, which receives the productivity gains, and good for the developer, which receives cash flow to develop the next version. The question for an underwriter is what an insurer would need to see before insuring a tool that has not finished its trials.

The book also answers a common view in the software market, that nobody needs this insurance: a tool that is right nine times in ten is good enough, as long as a person checks the tenth. The book calls that a fair description of the market today and names two costs it leaves in place. The person's check is the estimating cost the bot was meant to cut, so the hours saved are spent again on checking. And checkers miss things too, more so when every firm runs similar bots and the misses line up across bids. Those two costs are what insurance prices. Paying for them is what lets the person stop checking every line.

## 3. How should the tails be covered?

With careful measurement and validation, the book says, it should be possible to insure a product on its own characteristics, but insuring the tails would be tricky. The project's analysis points to a yearly cap, or to a reinsurer that carries the worst years. A cap hands part of a major failure back to the vendor and its clients. A reinsurer earns its place only if it charges well under five times what it expects to pay, and no reinsurer has been asked. The question for an underwriter is which of the two it would choose, and at what price ([errors that arrive together](bp-insurance-shared-errors.md)).

## 4. Would a shared standard lower insurance premiums?

The book says a shared standard would ease both questions about the tails. A standard estimating system would give insurers a baseline they could use to limit what they pay out. Since the standard would produce estimates with error ranges, commercial products could be measured against it, and premiums could be capped by making the distance from the standard a condition of each policy. A bidder who prices below the standard's range is free to do so, but that bid is not insured. The standard would be public, so a bidder could run it before the tender closes and see a claim coming. Without the rule, a bidder could bid below the range on purpose to win the job and leave the insurer to pay for the gap. The question for an underwriter is how much a shared standard would need to tell an insurer before it changes the price of a policy.

The chapter's opening makes the same point from the vendor's side. To insure a risk, an insurer has to measure it. Insurers already measure AI products one at a time, but each product needs its own custom assessment, which makes it hard for a vendor to shop around for the best price. A shared standard would give every insurer the same baseline for measuring how far an estimating bot strays. The book adds why it went to underwriters before lawyers: underwriters put a price on harm before it happens, and that turned out to be more useful for the project than asking who is liable afterwards.

## Bid inflation, and what might offset it

The book names a cost of its own rule. By refusing to insure bids that may be too low by the standard's measure, insurers would give bidders a reason to keep their bids closer to the expected outcome, and buyers as a group could end up paying more. The book calls this bid inflation. The offset it hopes for is the growth of custom bids: alternatives that a standard estimator can price the same way for every bidder ([what AI gets right](bp-ai-strengths.md)).

How large the effect could be is not known. The nearest evidence the book has is about a number that was published, not one that was insured: Oklahoma's release of its engineer's estimate before bidding, studied by De Silva and three co-authors. Measured against Texas, the average bid in Oklahoma fell by about 5 percent and the bids on each job drew closer together, while the winning bids did not change by an amount the study could tell from chance ([the competition risk](bp-competition-risk.md) has the details). The book's reading is that a public number drew the field together without clearly moving the price the buyer paid. Insurance adds a reason not to bid below the range, which Oklahoma did not have. In the project's analysis that reason touches about 2 bids in 100 at the accuracy target, the ones the check sends back to a person, and the book says a pilot would have to watch what those bidders do next.

## Four games the book foresees

The book says any rule that pays money will be gamed, and lists four games with the answer to each.

| The game | What answers it |
|---|---|
| A bidder aims every bid just above the edge of the range, the lowest price that is still insured | The record would show bids bunching at the edge, and an insurer can price that bunching or narrow the range |
| A vendor tunes its bot to the public test instead of to the market | Each round of the test uses tenders the bot has never seen, chosen after the bot's version is fixed |
| Someone feeds fake or rigged bid results into the price history the standard learns from, the poisoned data that catalogues of attacks on AI warn about | The history is drawn only from bids opened in public |
| A bidder insures only its riskiest jobs | The policy is sold with the bot, for every bid the bot prices, which leaves no jobs to pick |

The catalogue the book has in mind for the third game is MITRE ATLAS ([AI frameworks](bp-ai-frameworks.md)). The games a buyer or a group of bidders could play against a reference price that the buyer stands behind are on the page about [the buyer as its own insurer](bp-buyer-as-insurer.md).

## Who would have to move

The book closes the section with its aim: to make an uncertain price insurable inside a bidding system that pretends every price is certain. It adds that the courts would not need to move for this to happen, and that underwriters would. The project does not propose to invent a framework for AI either. Several exist, and the book names the ones it follows and what its own test adds to them ([AI frameworks](bp-ai-frameworks.md)).
