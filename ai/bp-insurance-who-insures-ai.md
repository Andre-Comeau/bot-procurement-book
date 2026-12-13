---
id: bp-insurance-who-insures-ai
title: "Who insures AI today: performance guarantees, liability policies, exclusions and the Barker warranty"
type: evidence
status: draft
summary: >
  AI insurance exists, and it is young and small: no insurer publishes its prices, its policy wordings or
  the claims it has paid. The book's insurance primer finds four kinds as of November 2026: performance
  guarantees (Munich Re, Armilla), AI liability policies, AI clauses added to ordinary policies, and
  exclusions that take AI out of them. Outside the two guarantee sellers the project found no insurer that
  pays a user's own loss from a wrong number with the AI's measured error as the trigger, and none that
  sells insurance on a construction bid or estimate. Barker, which warrants asset valuations, is a working case
  of a vendor insured for its own AI's errors.
updated: 2026-12-13
audience: [insurers, AI vendors, buyers of AI tools, lawyers, researchers]
questions:
  - Who sells insurance for AI errors?
  - What is Munich Re's aiSure?
  - What is the difference between an AI performance guarantee and an AI liability policy?
  - Are insurers excluding AI from ordinary policies?
  - Does any insurer cover an AI estimator's bid price?
  - What is Barker's price warranty, and who insures it?
related:
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: supports}
  - {id: bp-margin-insurance, relation: supports}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-pilot-term-sheet, relation: see-also}
  - {id: bp-insurance-any-ai-product, relation: see-also}
  - {id: bp-insuring-an-ai-estimator, relation: see-also}
sources:
  - {title: "Testudo, Relm, HSB, Cowbell and Beazley: their own pages and news reports, read in part by a research agent for the primer; six of the primer's sources were opened a second time to check the numbers used"}
  - {title: "Trades Coverage data on exclusions, as reported by PHCP Pros, and Gallagher's note on the exclusion form for contractors. The primer marks them read in part"}
  - {title: "Deloitte, 'Risk insurance for AI', 29 May 2024. The primer marks it read in part"}
  - {title: "Financial Times, 22 December 2025, for the phrase 'excess errors'. The primer takes it from this project's note of 24 November 2026"}
  - {title: "Duane Morris, 'AI bidding errors: who bears the risk?', 30 September 2025. The primer could read only the opening of the article"}
  - {title: "Travelers, published material on its project loss insurance, as recorded in this project's note of 28 November 2026"}
  - {title: "Insurance Business UK, 'How to structure insurance solutions for AI risks', an interview with Munich Re's head of Insure AI", url: "https://www.insurancebusinessmag.com/uk/news/technology/how-to-structure-insurance-solutions-for-ai-risks-479932.aspx"}
  - {title: "Munich Re, Insure AI case studies on Barkr (documents 2026-019 and 2025-074, revised June 2026), as the book's bibliography lists them; Munich Re spells the company Barkr. This link is document 2026-019; the best-practices case study is quoted below from its own record", url: "https://www.munichre.com/content/dam/munichre/contentlounge/website-pieces/documents/2026-019-AI-Case-Study-Barkr.pdf"}
book: [ai-insurance-primer.md, the-insurers.md, pilot-term-sheet.md, the-legal-department.md, three-standards.md]
terms: [Performance guarantee, Liability, Own loss, Aggregate limit, Accumulation, Underwriter]
---

# Who insures AI today: performance guarantees, liability policies, exclusions and the Barker warranty

> The market as of November 2026, from the sellers' own pages and the trade press, as the book's insurance primer reports it. No insurer publishes its prices, its wordings or its paid claims.

## In short

- **Four kinds exist.** Performance guarantees pay when an AI's measured error passes an agreed limit. AI liability policies pay when an outsider is harmed. Clauses added to ordinary policies confirm that named AI events are insured. Exclusions take AI out of ordinary policies.
- **Two sellers write guarantees:** Munich Re, a reinsurer that issued its first AI policy in 2018, and Armilla, a Toronto company that writes for Lloyd's insurers.
- **A standard first:** the Artificial Intelligence Underwriting Company publishes AIUC-1, checks products against it, and arranges insurance for those that pass.
- **Exclusions are spreading.** Optional generative-AI exclusion forms dated January 2026 had been adopted 4,078 times in state filings by the end of July 2026, by one review's count.
- **Barker is a working case.** It values hard assets and warrants its valuations, and Munich Re's aiSure reimburses Barker for what it owes its customers, up to 50 percent of any shortfall.
- **Nobody sells insurance on a construction bid.** The closest ordinary product is the project loss insurance Travelers sells to contractors.
- **Professional rules are arriving.** The RICS standard on AI asks regulated firms to ask suppliers in writing about liability, and to state in their terms of engagement how far their professional indemnity insurance extends to AI.

## The four kinds

| Kind | What sets off a payment | Sellers named in the primer |
|---|---|---|
| Performance guarantee | The AI's measured error passes a limit agreed in advance; no lawsuit is needed | Munich Re, Armilla |
| AI liability policy | An outsider is harmed by what the AI said or did, and makes a claim | Armilla, Testudo, Relm, HSB |
| AI clause added to an ordinary policy | An AI event that the clause names, most often inside a cyber policy | Coalition, AXA XL, Hiscox, CFC, Beazley |
| Exclusion | Nothing; the clause takes AI out of an ordinary policy | The standard American liability forms |

Three parties can hold the loss from a wrong output, and each calls for its own insurance. When someone else is harmed, the loss is **liability**, and liability insurance pays the claim and the lawyers; Air Canada's chatbot told a customer a bereavement fare could be claimed after the trip, and a British Columbia tribunal ordered the airline to pay the customer 812 Canadian dollars. When the user is harmed, it is the user's **own loss**, and software vendors usually cap what they owe for a wrong output at a few months of fees, so the loss stays with the user. When a vendor promises its customers a level of accuracy and an insurer stands behind the promise, it is a **performance guarantee**.

## Performance guarantees

Munich Re, one of the world's largest reinsurers, says it issued its first AI policy, for an anti-fraud model, in 2018, and sells insurance on the performance of AI under the name aiSure.

{{cite: insurers-munich-re-2018}}

The book's primer lists published examples: a battery-analytics firm, a satellite service that checks land for deforestation, and a mortgage-screening model whose lenders are insured against what the arranger's chief executive called "excess errors" in the AI, a phrase the primer takes from a Financial Times report of 22 December 2025. It reports limits from 5 million to 50 million per model, in dollars in the primer and in euros in a trade-press interview with Munich Re's head of Insure AI, and a check that takes three to four weeks, after which about nine applicants in ten are offered a policy. The trade-press interview does not repeat the last two figures.

Armilla, a Toronto company, is the second seller, and the primer names it as the arranger of the mortgage policy above. The primer says it spent its first years checking AI systems and was approved in 2024 to write policies on behalf of Lloyd's insurers. It sells both a guarantee and a liability policy. Its own page says it expanded its standalone AI liability policy to limits of up to $25 million per organization, underwritten by certain underwriters at Lloyd's, and that it also provides AI software performance warranties.

{{cite: insurers-armilla}}

## AI liability policies

Armilla launched its standalone AI liability policy in April 2025. According to the primer, Testudo sells one through Lloyd's that pays the defence and the settlement when a company is sued over something its generative AI produced; Relm, a Bermuda insurer, launched three AI policies in January 2025; HSB, a Munich Re company, added AI liability insurance for small businesses in March 2026; and Cowbell has announced a policy for January 2027 that is meant to pay a small business's own losses as well, for example when an AI payments agent pays the same bill twice.

## A standard first

The Artificial Intelligence Underwriting Company, known as AIUC, works in a different order: standard, then audit, then insurance. It publishes a standard for AI agents called AIUC-1, checks products against it every quarter, and arranges insurance for those that pass. ElevenLabs says its voice agents went through 5,835 technical tests across 14 risk categories under AIUC-1 certification from AIUC, and that it has rolled out an AI insurance policy enabled by that certification; its post of 12 February 2026 does not name the insurer.

{{cite: insurers-aiuc-elevenlabs}}

That order, standard then audit then insurance, is also the order the project's margin insurance design depends on ([margin insurance](bp-margin-insurance.md)).

## Clauses added to ordinary policies, and exclusions

Since 2024 several cyber and technology insurers have added short clauses saying that certain AI events are covered. Most confirm what the policy already did. The primer names one exception: Beazley began in September 2026 to pay a business for the earnings it loses when it switches off its own malfunctioning AI.

The traffic also runs the other way. Armilla's page says its expansion comes as traditional insurers increasingly exclude or restrict AI-related risks.

{{cite: insurers-armilla-exclusions}}

The primer adds that the office that writes standard policy forms for American insurers has published optional exclusions for generative AI, dated January 2026, and that insurers have taken them up quickly: one review of public state filings, Trades Coverage's count as reported by PHCP Pros, counted 4,078 adoptions across 49 states and Washington, D.C. by the end of July 2026, of which 2,369 had taken effect. A note from the broker Gallagher for construction firms lists AI-assisted estimating and quantity takeoff among the uses the exclusion could touch. Coverage that existed only because nobody had thought to mention AI is being replaced by an explicit yes or an explicit no.

The large AI companies also promise their business customers a defence against copyright claims over what their models produce. Those promises are contract terms and not insurance, and they do not reach a wrong answer.

## Barker: a vendor insured for its own AI's valuations

Barker values hard assets such as watches, jets and GPU servers, and warrants its valuations: its documentation says that if an asset sells for less than Barker's valuation, Barker will pay the difference.

{{cite: insurers-barker-docs}}

Barker's press release of 18 November 2025 says the company raised $3.5 million, that it has conducted $2 billion in valuations, and that its valuations are warrantied through Munich Re's aiSure performance guarantee insurance. These are the company's own claims. Chapter 12 of the book adds that Barker counts those valuations from early 2025, when its partnership with Munich Re began, and calls it a small company.

{{cite: insurers-barker-release}}

Munich Re's case study on Barker, which spells the company Barkr, says that if Barkr's valuation was wrong, aiSure reimburses Barkr for its liabilities to its customers, up to 50 percent of any shortfall. It gives no settlement price, timing or treatment of market-wide shocks.

{{cite: insurers-barker-50}}

The warranty on loans secured by GPU servers is described by Barker's lending partner USD.AI: if the servers are sold below an agreed floor, Barkr covers part of the shortfall, subject to the warranty's conditions, which include suspension during a market-wide shock.

{{cite: insurers-barker-shock}}

The warranty's own wording and its price are not public, and as far as the project could find no public standard or outside test stands behind it. It is a private arrangement between one vendor and one insurer, with the vendor as the insured, which is the lead structure in the project's draft term sheet ([margin insurance](bp-margin-insurance.md)). Barker settles a claim against the price an asset later sells for. A bid has no sale to settle against, so the reference price and the public test would have to serve that purpose.

## What the guarantee sellers ask for

Munich Re publishes a process and not a pass mark. The primer finds four conditions running through its material.

1. **One named task.** The policy covers a specific job, not "the AI" in general.
2. **A threshold set in advance.** The error that counts as a failure is fixed before the policy starts.
3. **A test on representative data.** The insurer wants a record of the AI's misses on cases like the ones it will meet ([how an AI's error is measured](bp-insurance-measuring-error.md)).
4. **Monitoring.** The measuring continues after the sale, and a change to the model means a new test.

For anyone who makes or buys an AI product, the primer lists three things worth checking now: whether the ordinary policies have begun to exclude AI, what the vendor's contract promises about wrong outputs, and whether the product could pass the four conditions.

## What nobody sells

Outside the two guarantee sellers, the project found no insurer that pays for a user's own loss from a wrong number, with the AI's measured error as the trigger. The law does not fill the gap either: the primer reports that Europe's new product liability rules treat software as a product but leave out losses that are purely financial.

For an estimator's bid price, no insurer sells a policy. The closest ordinary product, the primer reports, is the project loss insurance that Travelers sells to contractors, which lists bad estimates among the causes it covers. It is triggered by an accounting loss on the contractor's own books, carries large deductibles, and is meant for catastrophic losses. The law firm Duane Morris expects contractors to be held responsible for the errors of their AI tools, as they are for any other bid mistake ([who is liable](bp-liability-gap.md)).

## What professional rules now ask

The Royal Institution of Chartered Surveyors' standard on the responsible use of AI, mandatory from 9 March 2026, asks a regulated firm to ask an AI supplier in writing, among other things, what type and extent of liability the supplier accepts. It also asks the firm to state in its terms of engagement how far its professional indemnity insurance extends to its use of AI, where that insurance is available.

{{cite: insurers-rics-cover}}

## How big the market is

The only published forecast the primer found is Deloitte's from 2024: around $4.7 billion of yearly premium worldwide by 2032, which the primer puts at about half of one percent of what American property and casualty insurers alone collected in 2025.

## Dated events

- 2018: Munich Re issues its first AI policy, for an anti-fraud model.
- 2024: Armilla becomes a Lloyd's coverholder dedicated to AI liability.
- January 2025: Relm launches three AI policies.
- April 2025: Armilla launches its standalone AI liability policy.
- November 2025: Barker announces $3.5 million of funding and its insurance from Munich Re.
- January 2026: the standard American generative-AI exclusion forms carry this date.
- February 2026: AIUC-1 backs ElevenLabs' first AI policy after 5,835 tests; USD.AI describes Barker's warranty on GPU loans.
- March 2026: HSB adds AI liability insurance for small businesses; the RICS standard becomes mandatory on 9 March.
- July 2026: a review counts 4,078 adoptions of the exclusion forms in state filings.
- September 2026: Beazley pays for earnings lost when a business switches off its own AI.
- January 2027: Cowbell's announced policy for a small business's own AI losses is due.

The primer's own timeline has ten of these events, and eight of the ten fall after the start of 2025. It adds that clauses added to ordinary cyber policies since 2024 are not shown and that sellers may be missing. The Barker and RICS entries are not on the primer's timeline. They come from elsewhere in the book.
