---
id: bp-model-checks-elsewhere
title: "How other fields check a model they did not build: actuaries, hurricane models, property assessors, mortgage valuation models and RICS cost predictions"
type: evidence
status: draft
summary: >
  Other fields already rely on models that someone else built, and have written rules for it. United States
  actuaries follow ASOP 56 before relying on a model. Florida accepts hurricane-loss models against
  published standards. Property assessors score their pricing models against later sales under a published
  standard. A United States rule on automated valuation models, in force since 1 October 2025, asks mortgage
  lenders for five quality controls and sets no number for how far a value may miss. RICS has required an
  accuracy estimate with every cost prediction since 2021. The book borrows from these for its tool test
  and its sign-off.
updated: 2026-12-13
audience: [standard writers, insurers, lawyers, buyers, researchers]
questions:
  - Do other professions have rules for relying on an AI model or a model someone else built?
  - What is ASOP 56?
  - How does Florida decide which hurricane models insurers may use?
  - How do property assessors measure whether a pricing model is accurate?
  - What does the United States rule on automated valuation models require?
  - Does RICS require an accuracy estimate for cost predictions?
related:
  - {id: bp-sign-off, relation: supports}
  - {id: bp-tool-test, relation: supports}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
sources:
  - {title: "Actuarial Standards Board, Actuarial Standard of Practice No. 56, Modeling"}
  - {title: "Florida Statutes, section 627.0628, Florida Commission on Hurricane Loss Projection Methodology", url: "https://m.flsenate.gov/Statutes/627.0628"}
  - {title: "International Association of Assessing Officers, Standard on Ratio Studies, 2013", url: "https://www.iaao.org/"}
  - {title: "Consumer Financial Protection Bureau and five other federal regulators, Quality Control Standards for Automated Valuation Models, final rule, Federal Register, 7 August 2024", url: "https://www.consumerfinance.gov/rules-policy/final-rules/quality-control-standards-for-automated-valuation-models/"}
  - {title: "The same rule as published in the Federal Register, 7 August 2024, document 2024-16197", url: "https://www.federalregister.gov/documents/2024/08/07/2024-16197/quality-control-standards-for-automated-valuation-models"}
  - {title: "RICS, Cost Prediction, professional standard, 1st edition, effective 1 July 2021"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
book: [three-standards.md]
terms: [Tool test, Sign-off, Reference price, Range]
---

# How other fields check a model they did not build: actuaries, hurricane models, property assessors, mortgage valuation models and RICS cost predictions

> Bot Procurement did not invent the idea of checking a model before relying on it. Five fields already do, and the book borrows from each. None of them covers a construction price.

## In short

| Field | The rule | What it asks | What the book borrows |
|---|---|---|---|
| **Actuaries** (United States) | ASOP 56, *Modeling*, from the Actuarial Standards Board | What to understand, check and disclose before relying on a model, including one somebody else built | The sign-off |
| **Hurricane-loss insurers** (Florida) | Statute 627.0628, a state commission on hurricane loss methodology | Models are accepted against published standards, and insurers use the accepted ones | A route for listing an AI estimating system |
| **Property assessors** | The IAAO Standard on Ratio Studies | Score a pricing model against the sales that follow, on three questions, each with a published threshold | The test's third question, about the largest contracts |
| **Mortgage lenders** (United States) | The automated valuation model rule, six federal regulators, in force 1 October 2025 | Five quality controls, which apply when a third party runs the model; no number for how far a value may miss | The duty of a firm that relies on someone else's model |
| **Surveyors** (RICS) | The Cost Prediction standard, effective 1 July 2021 | An accuracy estimate with every cost prediction | The idea that a price comes with its own range |

## Actuaries: relying on someone else's model

American actuaries already work this way. Their board writes standards of practice through public exposure drafts, and ASOP 56 covers models. It tells an actuary what to understand, check and disclose before relying on a model, including one somebody else built, and an actuary who skips it answers to the profession. Insurers work this way with models they did not build, and ASOP 56 says how far they may rely on them. The book takes this as the pattern for its sign-off ([the sign-off](bp-sign-off.md)).

## Florida: a list of accepted models

Florida has accepted private hurricane models against published standards since 1995, the book says. Section 627.0628 of the Florida Statutes creates a commission under the State Board of Administration that adopts findings on whether a method or model is accurate or reliable, and an insurer filing rates uses the accepted ones.

{{cite: checks-florida-commission}}

The book suggests an AI estimating system could be listed the same way.

## Property assessors: scoring a model against what happened

Property assessors price every house in a district with a model, and the International Association of Assessing Officers (IAAO) publishes how to score one against the sales that follow. It asks three questions: is the model right on the whole, how widely do its prices scatter, and does it price the expensive houses low? Each has a published threshold. The third question would catch a bot that underprices the largest contracts, and the book's [tool test](bp-tool-test.md) borrows it.

## Mortgage lenders: a rule that reaches the vendor's model

Six United States federal regulators, the Consumer Financial Protection Bureau (CFPB) among them, published a rule on automated valuation models in August 2024, in force since 1 October 2025. It requires mortgage originators and issuers of mortgage-backed securities that use a model to value a home to keep controls that meet five standards: a high level of confidence in the estimates, protection against manipulated data, efforts to avoid conflicts of interest, random sample testing and review of the model's values, and compliance with nondiscrimination law.

{{cite: checks-avm-rule}}

The rule applies whether the firm runs the model itself or works through a third party. It sets no number for how far a value may miss. It matters here because it treats a model a lender relies on, even one the lender did not build, as the lender's to check. For a case of a vendor that warrants its own valuations, see [who insures AI today](bp-insurance-who-insures-ai.md).

## Surveyors: a range with every price

Since 2021, RICS has required an accuracy estimate with every cost prediction. A price that arrives with a stated accuracy is close to the book's idea of a tolerance around a reference price.

## What the five have in common

- **A published standard says what is acceptable.** ASOP 56, Florida's standards, the assessors' thresholds, the valuation rule's five controls and the RICS standard are all published.
- **A person or a firm keeps the duty.** The actuary and the lender answer for a model even when someone else built it.
- **None sets a number for a construction price.** The assessors' thresholds are for houses, and the valuation rule sets no number at all. A threshold for how far a bot's construction price may miss is what the book's tool test would fix, once there is evidence to fix it ([the liability gap](bp-liability-gap.md)).
