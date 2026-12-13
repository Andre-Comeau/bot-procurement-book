---
id: bp-stakeholder-insurers
title: "Stakeholders: what insurers stand to gain"
type: stakeholder
status: draft
summary: >
  Insurers already measure AI products one at a time, with custom validation each time. A shared
  reference standard, a proposal, would give them a baseline for measuring how far any estimating
  product deviates. The project proposes insuring the shortfall in margin on a job won at a bot's
  price, paying only the part the bot caused, measured against a published reference price on the
  day of award.
updated: 2026-12-13
audience: [insurers, sureties, AI vendors]
questions:
  - Would insurers cover AI construction estimating?
  - How would a standard help insurers price AI risk?
  - What do insurers need to see before covering an AI tool?
  - Where do sureties fit among the insurers of AI construction estimating?
related:
  - {id: bp-margin-insurance, relation: has-part}
  - {id: bp-buyer-as-insurer, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-sureties, relation: has-part}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-estimator, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/"}
  - {title: "Bot Procurement, chapter 12, 'The insurers: a pilot, then a standard'", url: "https://books.andrecomeau.xyz/bot-procurement/the-insurers/"}
book: [insuring-the-bidders-margin.md, the-insurers.md, pilot-term-sheet.md]
---
# Stakeholders: what insurers stand to gain

> Underwriters put a price on harm before it happens. To underwrite a risk, they need to measure it. Bot Procurement is a proposal; its test has not been run.

## In short

- **Today:** insurers measure AI products one at a time, each with custom validation, which makes it hard for a vendor to shop for a better price. General liability insurers are adding exclusions for generative AI.
- **The nearest product today:** outside the guarantees some AI vendors buy, little covers a customer's own loss from a wrong answer. The closest ordinary product is the project loss insurance Travelers sells to contractors, which lists bad estimates among the causes it covers. It pays on an accounting loss on the contractor's own books, carries large deductibles and is meant for catastrophic losses ([who insures AI](bp-insurance-who-insures-ai.md)).
- **The contractor's ordinary policies:** none answers for a bid its bot priced too low, and none did before AI. General liability pays for injury and damaged property, professional liability pays claims that others bring, and the bond protects the owner. A mispriced bid is the contractor's own loss ([who is liable](bp-liability-gap.md)).
- **The pitch:** a reference standard as a common baseline for measuring how far any estimating product deviates; a record that settles, after a loss, whether the bot or the bidder caused it.
- **The product the project proposes:** [margin insurance](bp-margin-insurance.md). On the day of award the bid is set beside a published reference price for the same job; the bidder keeps the first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond that, never more than the job really lost. Two other designs, an average across a bidder's jobs and a guarantee across a vendor's clients, are kept for underwriters to weigh. The project's insurance analysis, for a bot at the 4.5 percent target, puts the lowest workable price at about 0.050 percent of the contract through a broker ($4,000 on an $8 million contract) and about 0.037 percent sold by the software vendor with its bot ($3,000). A draft term sheet exists for an underwriter to mark up.
- **Bonding companies (sureties):** they guarantee the builder, not the price, and lose money mainly on firms that grow too fast; the project's one standing use case for bonding companies is the SBA guarantee program. A bot's wrong price is an error of judgment, which the rules on bid mistakes do not reach, and it is the loss margin insurance is there to carry ([sureties](bp-sureties.md)).
- **The base rate:** human prices run far below the market often (the low bid more than 20 percent under the engineer's estimate on one Texas highway contract in eight) and lose money less often ([estimate accuracy](bp-estimate-accuracy.md)).
- **The base case for large buyers:** the buyer as its own insurer, with third-party insurance essential for small buyers and marginal bidders ([buyer as insurer](bp-buyer-as-insurer.md)).

## Why insurance speeds adoption

The adoption bottleneck for AI tools is the trial period. Munich Re's public material on AI insurance argues that no AI can be perfect, that the tails will always exist, and that insurance-backed guarantees can replace long proofs of concept. For the project: insurers picking up the tail risk would let buyers and bidders use a tool before its trials end, and give vendors cash flow for the next version.

## What an insurer would need to see

1. Where the product's normal error ends and a defect begins.
2. How the tails are capped or priced.
3. A record fixed before bid close: the bid, the estimate file and the declared costs, time-stamped.
4. A reference range in force on bid day that does not move afterwards.

## Two questions for underwriters

The first is what ranges an off-the-shelf policy would require: how far off a bot's price may be, how often, and how steady that must be before an insurer could sell a standard policy rather than a custom one. The project's starting values are in the draft term sheet ([margin insurance](bp-margin-insurance.md)), there to be marked up. The second is which of the three ways of measuring a shortfall an underwriter would rather write: job by job against a reference price, as an average across jobs, or as a guarantee across a vendor's clients.

## A pilot, then a standard

The book expects the ask to change in three steps. Once the project's estimator and Model are good enough, one insurer would write a small, capped policy on them, used by a few willing bidders on real tenders. The terms tried out in that pilot would then become the first requirements of an industry standard. With the standard in place, insurers could cover any product that passes the same public test, and the project's tools would stay only as the floor everyone is measured against. What the pilot teaches would go into an open standard, so an insurer would gain no proprietary product from it, but it would gain first-hand experience with the technology and the standard before anyone else.

Barker is a working example of the pilot, for a different kind of price. It values hard assets such as watches, jets and GPU servers and warrants its valuations: if an asset later sells for less, Barker pays the difference, or part of it, and Munich Re's aiSure policy reimburses Barker for what it owes its customers, up to 50 percent of any shortfall. The wording and the price of the policy are not public, and the project found no public standard or outside test behind it. It is a private arrangement between one vendor and one insurer, with the vendor as the insured, which is the lead structure in the draft term sheet. Barker settles a claim against the price an asset later sells for. A bid has no sale to settle against, so the reference price and the public test would have to serve that purpose, and a second vendor would have to negotiate the same terms alone ([who insures AI today](bp-insurance-who-insures-ai.md)).

{{cite: insurers-barker-50}}

There is a lower-stakes place to start first. The [evaluator](bp-evaluator.md), which is designed and not built, would price change orders after a contract is awarded. No bid is at risk there, a named person signs each price, and a miss on one change is small beside a miss on a whole job, so an owner could try it with no policy at all. It would not replace the bid pilot, because it never tests a reference price for a whole job. What it would give an insurer is a signed record, change by change, of what the tool priced and what was paid.

## Who answers for the reading

The book expects liability for what a bot reads to sit with the user of the bot, as it does for a human estimator: the buyer answers for its documents, and each bidder answers for its own reading of them. So the policy is the bidder's, for the bidder's own bot. The book also argues the buyer should not run a bot that answers bidders' questions, because answers that differ from one bidder to the next would each be a liability ([who is liable](bp-liability-gap.md)). The buyer's [Listener](bp-glossary.md#listener) is a different thing: a bot that collects bidders' questions, so that each one is answered once, to every bidder, by a new version of the template.

## Aside: correlated failure

A standard makes bots alike, and alike bots fail together in the same week. That correlation is what an insurer cannot diversify, and it is the strongest argument for a measured independence requirement between implementations (the project's draft standard, not yet public).
