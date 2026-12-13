---
id: bp-ai-frameworks
title: "AI frameworks near a price-checking bot: NIST AI RMF, EU AI Act Article 15, ISO/IEC 42001, MITRE ATLAS, AIUC-1 and RICS"
type: evidence
status: draft
summary: >
  Frameworks for governing AI already exist, and an underwriter or a lawyer will look for them first: the
  NIST AI Risk Management Framework (72 subcategories, voluntary), Article 15 of the EU AI Act (declared
  accuracy and its metrics, for high-risk systems), ISO/IEC 42001 (a certifiable management system for the
  organization that runs the AI), MITRE ATLAS (a catalogue of attacks on AI, poisoned data among them),
  AIUC-1 (controls for AI agents) and the RICS standard on AI for surveyors. None says how to check whether
  a price is right. Bot Procurement's plan is to follow their lead and add only that.
updated: 2026-12-13
audience: [insurers, lawyers, standard writers, AI vendors, buyers]
questions:
  - How does Bot Procurement relate to AI standards like AIUC-1 or the NIST AI RMF?
  - Which AI frameworks would a construction pricing bot follow?
  - Does the EU AI Act say anything about the accuracy of an AI system?
  - What does ISO/IEC 42001 certify?
  - Is there an AI standard that tests whether a price is accurate?
  - Does the RICS standard on AI apply to cost estimating?
related:
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-margin-insurance-open-questions, relation: see-also}
sources:
  - {title: "National Institute of Standards and Technology, Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, January 2023", url: "https://doi.org/10.6028/NIST.AI.100-1"}
  - {title: "Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 15", url: "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"}
  - {title: "ISO/IEC 42001:2023, Information technology, Artificial intelligence, Management system. A paid standard, cited by clause number"}
  - {title: "MITRE ATLAS, Adversarial Threat Landscape for Artificial-Intelligence Systems", url: "https://atlas.mitre.org/"}
  - {title: "AIUC-1, the Artificial Intelligence Underwriting Company's standard for AI agents", url: "https://standard.aiuc-1.com/"}
  - {title: "RICS, Responsible use of artificial intelligence in surveying practice, professional standard, 1st edition, mandatory from 9 March 2026", url: "https://www.rics.org/profession-standards/rics-standards-and-guidance/conduct-competence/responsible-use-of-ai"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Bot Procurement, chapter 12, 'The insurers: a pilot, then a standard'", url: "https://books.andrecomeau.xyz/bot-procurement/the-insurers/"}
book: [three-standards.md, the-insurers.md]
terms: [Tool test, Sign-off, Estimate file, Tolerance band, Standard bot]
allow_words: [certified]
---

# AI frameworks near a price-checking bot: NIST AI RMF, EU AI Act Article 15, ISO/IEC 42001, MITRE ATLAS, AIUC-1 and RICS

> Bot Procurement does not need to invent a framework for AI. Several exist. None of them says how to check whether a price is right, and the book's tool test is built to add that.

## In short

| Framework | What it covers | What it leaves out for a price-checking bot |
|---|---|---|
| **NIST AI Risk Management Framework** (United States, January 2023) | A voluntary structure for governing AI risk: four functions, 19 categories and 72 subcategories | Anything specific to tenders or prices, and any figure for accuracy |
| **EU AI Act, Article 15** (2024) | Accuracy, robustness and cybersecurity of high-risk AI systems; the levels of accuracy and their metrics are declared in the instructions of use | A figure for accuracy. The book reads a tender bot as not a high-risk system under the Act |
| **ISO/IEC 42001** (2023) | A certifiable management system for the organization that runs an AI | The AI's own accuracy |
| **MITRE ATLAS** | A catalogue of attacks on AI systems, poisoned data among them | Defences specific to bid histories |
| **AIUC-1** | Controls for AI agents: 51 requirements in six areas, audited by an accredited auditor | A numeric test of price accuracy |
| **RICS standard on AI** (mandatory from 9 March 2026) | A named surveyor decides whether an AI output is reliable enough to use; questions to suppliers; a statement of its insurance | A test of the AI's accuracy |

## What the frameworks leave out

None of them says how to check whether a price is right. The tool test adds that, in three parts. The first is an agreed way to measure how far an AI estimate misses. The second is a fair point of comparison, which here is what contractors actually bid. The third is a range around that comparison, wide enough that a sound bid rarely falls outside it, which an insurer can write a policy against ([the tool test](bp-tool-test.md)).

## How the project would follow them

The project's plan is to write its standards as a profile under the frameworks that exist. Following their lead has three advantages, as the book sets them out. A reader from insurance, law or IT security sees familiar ground and can check the profile against what they already use. The project borrows years of consensus instead of building it. And a crosswalk to each framework lets a commercial product show that it meets the project's standard and theirs at the same time.

The book adds a limit. None of these frameworks sets a number, and following them is evidence of care, not a shield. Deciding who is liable is still left to the policy and the contract.

## The six, one at a time

**NIST AI RMF.** The book calls the NIST AI RMF the backbone. It lists 72 subcategories under four functions, Govern, Map, Measure and Manage, for mapping, measuring and managing the risks of an AI system. NIST is a United States federal agency, and the book notes that the text is free to quote and adapt, so the project's standard can be written as a profile under it without anyone buying a copy.

{{cite: frameworks-nist-core}}

Texas has already written it into law. A 2025 act, S.B. 1964, requires state agencies and local governments to adopt an AI code of ethics that aligns with the framework, and minimum standards for AI systems that need heightened scrutiny that are consistent with it.

{{cite: frameworks-texas-nist}}

**EU AI Act, Article 15.** A tender bot is not a high-risk system under the Act, in the book's reading. Article 15 matters anyway, because in the frameworks the project read it is the only clause that asks a provider to declare its accuracy and the metrics behind it. It is the precedent for publishing how far the estimates miss and the range a sound bid should fall within.

{{cite: frameworks-eu-article-15}}

**ISO/IEC 42001.** This is a certifiable management system for the organization that runs the AI, not for the AI itself. It is a paid standard, so the project cites its clause numbers and does not quote its text. Several of its controls match the estimate file, the bidder's time-stamped record of an estimate and what went into it.

**MITRE ATLAS.** This is a catalogue of attacks on AI systems. The one that matters most here is poisoned data: fake or rigged bid results fed into the price history that a standard bot learns from. The book's answer is to draw the history only from bids opened in public.

**AIUC-1.** The Artificial Intelligence Underwriting Company wrote AIUC-1, a standard for AI agents. Its home page names six areas: data and privacy, security, safety, reliability, accountability and society. A product that passes an accredited auditor's checks is certified.

{{cite: frameworks-aiuc-areas}}

ElevenLabs's explainer on AIUC-1 describes 51 requirements and 130 controls, a certificate valid for 12 months, technical tests on the agent every quarter and a full re-audit every year.

{{cite: frameworks-aiuc-cycle}}

Two accountability requirements come close to the estimate file: a named lead who approves each material change to the system, and a log of the system's inputs and outputs ([the reading record](bp-reading-record.md)), which the standard suggests, and does not require, making tamper-evident. The standard sets no price-accuracy test. The book weighs joining it and decides against, because joining would mean writing under terms that rule out an open text, which is the main thing the project offers. The plan is a crosswalk that cites AIUC-1's requirement numbers, so a vendor could hold both certificates without doing the work twice. For what AIUC does as an insurer, see [who insures AI today](bp-insurance-who-insures-ai.md).

The terms in question are those of the standard's website. One company owns AIUC-1's text, its tests and its certificate, and the website's terms of use, last updated on 15 July 2025, do not let a user copy, change, distribute or adapt what the company publishes there. The project wants a text that anyone may copy and adapt.

{{cite: frameworks-aiuc-terms}}

AIUC-1 was written for chatbots and agents, and not all of it fits a price check. Its security area names jailbreaks and prompt injection among the keywords of three of its ten requirements. On the project's reading a jailbreak has little to act on in a weighted median of past prices, while prompt injection, text planted in a document to steer the bot that reads it, applies wherever a language model reads a tender or a bid ([what AI gets wrong](bp-ai-failure-modes.md)).

{{cite: frameworks-aiuc-security}}

**RICS standard on AI.** The Royal Institution of Chartered Surveyors made its standard on the responsible use of AI mandatory for members on 9 March 2026. It asks the same thing the book's sign-off asks: that a named person decide whether an AI output is reliable enough to use ([the sign-off](bp-sign-off.md)). It also has members keep a register of the AI they use. Before a regulated firm buys an AI system, it must ask the supplier in writing, among other things, what type and extent of liability the supplier accepts. A firm's terms of engagement must state how far its professional indemnity insurance extends to its use of AI, where that insurance is available.

{{cite: insurers-rics-cover}}

The book calls RICS the one construction body the project found already setting rules for AI, and says lawyers expect courts to read its standard when judging negligence.

## Aside: where the frameworks sit beside the three standards

The three standards the book proposes are the documents a bot reads, the test of the bot and the sign-off of the person ([where each would attach](bp-standards-map.md)). The frameworks above sit around all three. NIST and ISO/IEC 42001 describe how an organization governs AI, AIUC-1 how an agent is audited, MITRE ATLAS what attackers do, and Article 15 and RICS what a provider or a professional must say about accuracy and insurance. The tool test is the piece that puts a number on a price.
