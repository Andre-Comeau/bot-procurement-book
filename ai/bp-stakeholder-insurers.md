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
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-pilot-term-sheet, relation: see-also}
  - {id: bp-who-to-talk-to-first, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 2, 'Insuring the bidder's margin'", url: "https://books.andrecomeau.xyz/bot-procurement/insuring-the-bidders-margin/"}
  - {title: "Bot Procurement, chapter 12, 'The insurers: a pilot, then a standard'", url: "https://books.andrecomeau.xyz/bot-procurement/the-insurers/"}
  - {title: "Artificial Intelligence Underwriting Company, AIUC-1, a standard for AI agents; requirements E004 and E015 in its evidence index, read 19 November 2026; terms of use, 15 July 2025", url: "https://standard.aiuc-1.com/"}
  - {title: "Munich Re, 'Insure AI' and its FAQ", url: "https://www.munichre.com/en/solutions/for-industry-clients/insure-ai.html"}
  - {title: "Armilla AI, 'Armilla Launches Affirmative AI Liability Insurance with Lloyd's Underwriter Chaucer'", url: "https://www.armilla.ai/resources/armilla-launches-affirmative-ai-liability-insurance-with-lloyds-underwriter-chaucer"}
  - {title: "Nancy Germond, 'Verisk to Roll Out New General Liability Exclusions for Generative AI Exposures', Big I Virtual University, IndependentAgent.com, 21 October 2025", url: "https://www.independentagent.com/vu_resource/verisk-to-roll-out-new-general-liability-exclusions-for-generative-ai-exposures/"}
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

## Where the proposal sits among the four kinds of AI insurance

Chapter 12 of the book sorts the market for insuring AI, as of late 2026, into four kinds: guarantees that pay when an AI's measured error rate passes an agreed level (Munich Re and Armilla sell them), liability policies that pay when an outsider makes a claim against the AI's user (Armilla, Testudo, Relm and HSB, among others), clauses added to ordinary policies, with standards such as AIUC-1 setting what a product must show before it is insured, and ordinary policies that are starting to leave AI out. Most of that market is less than two years old ([who insures AI](bp-insurance-who-insures-ai.md)).

The book places margin insurance with the guarantees: it pays the user's own loss when the bot's measured error passes an agreed level, and nobody has to prove negligence. Chapter 2 prices it with the bidder as the insured, buying through the vendor as the insurer's licensed agent. The draft term sheet instead puts the vendor as the insured, which is closer to the arrangements insurers have published.

## The two organizations closest to the project

The book says two organizations are closest to the project, that both are a few years ahead of it, and that neither is working on construction pricing.

**AIUC.** The Artificial Intelligence Underwriting Company is a venture-funded firm founded in 2025. It wrote AIUC-1, a standard for AI agents with about fifty requirements. Products are audited against it, given a certificate for a year and retested every quarter, and the firm arranges insurance for the products that pass. Two of its requirements come close to the project's estimate file: a named lead who approves each material change to the system (requirement E004, "Assign accountability") and a log of the system's inputs and outputs (E015, "Log AI system activity"). The book counts speed as its strength: within about seven months it had a standard built on existing frameworks, an accredited auditor and a first insured customer. Its weaknesses for the project are that it was written for chatbots and agents, sets no accuracy threshold and runs no statistical test, and that one company owns the text, the tests and the certificate. In the project the price is the product, and its accuracy is what drives adoption. That needs a fair point of comparison and an agreed range around it, which AIUC-1 does not have, and a text anyone may copy and adapt, which the terms of use of AIUC's website forbid. So the book says the project should keep going on its own, with a mapping that cites AIUC-1's requirement numbers so that a vendor could hold both certificates without doing the work twice ([AI frameworks](bp-ai-frameworks.md)).

**Munich Re and Armilla.** Munich Re, one of the world's largest reinsurers, has insured the performance of AI systems since about 2018. It assesses the AI and how it has performed in the past. The guarantee is that the AI performs to an agreed level, and when it falls short the policy pays the losses that follow, with no need to prove anyone was negligent. The book calls this close to what insurance for bot procurement could look like. Armilla, a smaller firm in Toronto that writes policies through Lloyd's, assesses an AI in a similar way before insuring it. Its main product insures liability for losses that an AI causes to third parties, which the book calls a separate space, since most problems in a tender are between two parties, the buyer and the bidder.

The weakness of both firms, on the book's account, is that each evaluation is custom. The metric is agreed client by client, the method is public only in outline, and two quotes from two insurers may not measure the same thing. Neither firm knows much about tendering law or the gap between a bid and a cost. So the project is not a competitor to either: it does not sell insurance and has no financial interest in doing so. What it can offer is the common point of comparison that their processes have to rebuild for every client. A public way to measure the misses, a public test and an agreed range for construction pricing would make each evaluation cheaper and each quote comparable, and would give any insurer, not only one, something to write a policy against.

The book lists the open market issues plainly: no loss history yet, a bad year shared by every bidder on the same bot, the keenest buyers being the riskiest, and a range that can be gamed. The market may also be too small for an insurer to build a product alone. The project is not meant to solve these. In the book's words, it exists to show that the conversation is worth having.

## Why insurance speeds adoption

The adoption bottleneck for AI tools is the trial period. Munich Re's public material on AI insurance argues that no AI can be perfect, that the tails will always exist, and that insurance-backed guarantees can replace long proofs of concept. For the project: insurers picking up the tail risk would let buyers and bidders use a tool before its trials end, and give vendors cash flow for the next version.

## What an insurer would need to see

1. Where the product's normal error ends and a defect begins.
2. How the tails are capped or priced.
3. A record fixed before bid close: the bid, the estimate file and the declared costs, time-stamped.
4. A reference range in force on bid day that does not move afterwards.

## Two questions for underwriters

The first is what ranges an off-the-shelf policy would require: how far off a bot's price may be, how often, and how steady that must be before an insurer could sell a standard policy rather than a custom one. The project's starting values are in the draft term sheet ([margin insurance](bp-margin-insurance.md)), there to be marked up. The second is which of the three ways of measuring a shortfall an underwriter would rather write: job by job against a reference price, as an average across jobs, or as a guarantee across a vendor's clients.

The project's starting values, from its insurance analysis and the draft term sheet, are set out in a table in chapter 12 of the book and on the page about [the draft term sheet](bp-pilot-term-sheet.md). The bidder keeps the first 5 percent of the contract price ($400,000 on an $8 million contract), the policy pays 80 percent of the gap beyond that, and a bid more than 15 percent below the reference price is outside the policy. The most it pays on one contract is about 10 percent of the contract price (about $810,000), and the insurer holds capital of about 0.08 percent of the contract price (about $6,600), or about a fifth of that with a reinsurer. The book asks which of these an underwriter would change first.

## A pilot, then a standard

The book expects the ask to change in three steps. Once the project's estimator and Model are good enough, one insurer would write a small, capped policy on them, used by a few willing bidders on real tenders. The terms tried out in that pilot would then become the first requirements of an industry standard. The book's reason for the second step is that large-scale adoption needs firmer limits on liability than any single policy can give, and an industry standard is where those limits get written. With the standard in place, insurers could cover any product that passes the same public test. Private companies and programmers could then walk through the door, if they find the market attractive enough. The book says they can build much better estimating software than the project, and the project's tools would stay only as the floor everyone is measured against. The reference tools do not need to be the best. They need to be good enough to run the pilot, build the standard and build the market. What the pilot teaches would go into an open standard, so an insurer would gain no proprietary product from it, which the book admits may cool some appetite for the experiment. What the insurer would gain is first-hand experience with the technology and the standard before anyone else, a real first-mover advantage. It would also help build a field that bidders are willing to enter, because they could finally put a value on the insurance. The book's argument is that a proprietary product would be worth more to one firm, but a field is far more likely to grow into a market, to the benefit of the first mover, with latecomers trying to keep up. A pilot should start with medium and large firms, whose estimating departments span regions and bid the largest jobs, and above all with the large private firms that already trade risk for profit ([bidders](bp-stakeholder-bidders.md)).

Barker is a working example of the pilot, for a different kind of price. It values hard assets such as watches, jets and GPU servers and warrants its valuations: if an asset later sells for less, Barker pays the difference, or part of it, and Munich Re's aiSure policy reimburses Barker for what it owes its customers, up to 50 percent of any shortfall. The wording and the price of the policy are not public, and the project found no public standard or outside test behind it. It is a private arrangement between one vendor and one insurer, with the vendor as the insured, which is the lead structure in the draft term sheet. Barker settles a claim against the price an asset later sells for. A bid has no sale to settle against, so the reference price and the public test would have to serve that purpose, and a second vendor would have to negotiate the same terms alone ([who insures AI today](bp-insurance-who-insures-ai.md)).

{{cite: insurers-barker-50}}

There is a lower-stakes place to start first. The [evaluator](bp-evaluator.md), which is designed and not built, would price change orders after a contract is awarded. No bid is at risk there, a named person signs each price, and a miss on one change is small beside a miss on a whole job, so an owner could try it with no policy at all. It would not replace the bid pilot, because it never tests a reference price for a whole job. What it would give an insurer is a signed record, change by change, of what the tool priced and what was paid, before the first bid is insured.

## Who answers for the reading

The book expects liability for what a bot reads to sit with the user of the bot, as it does for a human estimator: the buyer answers for its documents, and each bidder answers for its own reading of them. So the policy is the bidder's, for the bidder's own bot. The book also argues the buyer should not run a bot that answers bidders' questions, because answers that differ from one bidder to the next would each be a liability ([who is liable](bp-liability-gap.md)). The buyer's [Listener](bp-glossary.md#listener) is a different thing: a bot that collects bidders' questions, so that each one is answered once, to every bidder, by a new version of the template.

## Aside: correlated failure

A standard makes bots alike, and alike bots fail together in the same week. That correlation is what an insurer cannot diversify, and it is the strongest argument for a measured independence requirement between implementations (the project's draft standard, not yet public).
