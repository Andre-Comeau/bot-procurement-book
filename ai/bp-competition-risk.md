---
id: bp-competition-risk
title: "The competition risk: when every bidder leans on the same bot"
type: risk
status: draft
summary: >
  A shared reference price can act as a focal point that moves bids together, and bots built alike make
  the same mistakes at the same time. The evidence on publishing a buyer's estimate cuts both ways. In
  the project's design the check flags and never sets a price, each firm runs it privately on its own
  bid, and nobody else sees the result before the bids are in. The question is open and belongs with
  competition lawyers.
updated: 2026-12-13
audience: [lawyers, bidders, buyers, standard writers, researchers]
questions:
  - Could a shared AI reference price help bidders collude?
  - What happened when a highway agency published its engineer's estimate?
  - Why does the project say "check and record, never set"?
  - Is one dominant pricing bot a danger, and what is the answer?
related:
  - {id: bp-reference-bot, relation: contrasts}
  - {id: bp-buyer-as-insurer, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-tender-as-interface, relation: see-also}
  - {id: bp-flooded-door-answers, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
sources:
  - {title: "De Silva, Dunne, Kankanamge and Kosmopoulou (2008), 'The impact of public information on bidding in highway procurement auctions', European Economic Review 52(1): 150-181", url: "https://eprints.lancs.ac.uk/id/eprint/52461"}
  - {title: "Bot Procurement, chapter 7, 'The bidders: what a check and insurance change'", url: "https://books.andrecomeau.xyz/bot-procurement/the-bidders/"}
  - {title: "Competition Bureau Canada, Algorithmic Pricing and Competition: Discussion Paper, June 2025", url: "https://competition-bureau.canada.ca/en/node/963"}
  - {title: "United States Department of Justice, press release on the proposed RealPage settlement, 'Justice Department Requires RealPage to End the Sharing of Competitively Sensitive Information', 24 November 2025", url: "https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and"}
book: [the-buyers.md, the-bidders.md, insuring-the-bidders-margin.md, the-legal-department.md]
terms: [Standard bot, Reference price]
allow_words: [tested]
---

# The competition risk: when every bidder leans on the same bot

> The project's rule: check and record, never set. The open question is whether that is enough.

## In short

- **The worry:** a reference price everyone can see before close becomes a target. Bids cluster around it; estimating effort weakens; collusion gets easier. Japan's ministries warn of exactly this about published reserve prices.
- **The evidence the other way:** when Oklahoma began releasing its engineer's estimate to bidders (from 1999 to 2000), average bids fell about 5 percent relative to Texas and their spread narrowed; winning bids did not move significantly (De Silva et al., 2008).
- **The correlated-error worry:** the winner's curse works because each bidder's estimate has its own error. If every bidder uses the same bot, errors stop being independent, and the same mistake lands in every bid in the same week.
- **The project's position:** the check flags lines for each firm's own review and never sets a price; each firm runs it privately on its own bid, and nobody else sees the result before the bids are in; the price history behind it is drawn only from bids opened in public, and a firm's own costs are never shown to another bidder; the firm sets its own spread.

## The answer the book gives: more bots, not fewer

The book's answer to one reference pulling the whole market one way is many references, not none. Prices made common by a shared check are a public good, the way standard steel sections and bolt sizes are. The best defence against a market pulled one way by one program is several independent programs scored against the same public baseline, and that baseline is what lets a second and a third program enter. Each firm chooses its own lean as a setting of its risk appetite, with margin insurance as the backstop for the tool's error. If one program comes to dominate anyway, that is a problem to deal with when it appears, as competition law already does.

## Where the line is in competition law

Bidders may not discuss prices with each other. Pooling non-public competitor data through a shared tool is where recent cases have drawn the line. A public reference built on public bid results, used by each firm privately to check its own bid, is different from a shared engine setting prices, but the boundary has not been tested in a tender case. The project leaves the question to competition counsel and asks for a competition authority's view before any part of the standard goes beyond trial use.

The book's bibliography lists two sources on pricing software that competitors share. One is the Competition Bureau of Canada's discussion paper *Algorithmic Pricing and Competition* (June 2025). The other is the United States Department of Justice's press release of 24 November 2025 on its proposed settlement with RealPage, titled "Justice Department Requires RealPage to End the Sharing of Competitively Sensitive Information". The book's own sentence on the point is that a shared reference that moves prices together can look like coordination when nobody agreed to anything, which is one more reason the check flags and never prices.

## How the draft standard handles it

From the project's working draft (not public): before the bids close, a run's output for a live tender goes to nobody but its own user; no shared no-cost reference; no public per-contract price vectors; and before two implementations are called independent, their independence is measured and published (from the project's draft standard, not yet public). So once the standard is public, a bidder can run it on its own bid before the tender closes, which is what the policy's range relies on ([margin insurance](bp-margin-insurance.md)), and nothing passes from one bidder to another. Whether a buyer that stands behind its number reveals it to bidders before the bids close is still open ([the buyer as its own insurer](bp-buyer-as-insurer.md)).

## Aside: never say winning bids fell

The Oklahoma result is easy to overstate. Average bids fell and tightened; the winning bid did not move significantly. A later experiment (Oo, 2017) found lower, tighter bids but no clearly lower winning bid. The honest reading is that public information disciplines the field without obviously changing the price the buyer pays.

{{cite: competition-oklahoma-disclosure}}

## Aside: the smaller ambitious firm

The case for a shared check is strongest for a smaller firm stretching to a bigger job. It cannot ask competitors what they think; a check is the respectable way to confirm its own hand calculation. The case against is strongest for the largest jobs, with few bidders, where a focal point matters most.
