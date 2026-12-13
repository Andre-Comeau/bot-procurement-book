---
id: bp-sign-off
title: "The sign-off: who answers for an AI's reading of a construction tender"
type: proposal
status: draft
summary: >
  The third of the three standards Bot Procurement proposes: before anyone relies on a bot's reading of a
  tender, a named person confirms that the bot passed the test for that kind of work, that it read the
  version of the documents that governs, and that someone able to overrule it looked at what it found,
  then puts their name to the reading. It is a proposal; no profession or buyer has adopted it.
updated: 2026-12-13
audience: [buyers, bidders, designers, lawyers, insurers, standard writers]
questions:
  - Who is responsible when someone relies on an AI's reading of a tender?
  - What should a person check before relying on an AI estimate or bid check?
  - Are there professional standards for relying on AI or on someone else's model?
  - Why does Bot Procurement propose three standards?
  - Who can be sued when a free AI tool gets a construction price wrong?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-reading-record, relation: depends-on}
  - {id: bp-liability-gap, relation: answers}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-ai-frameworks, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-how-standards-get-made, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "Bot Procurement, chapter 11, 'What a legal department needs before relying on a bot'", url: "https://books.andrecomeau.xyz/bot-procurement/the-legal-department/"}
  - {title: "Actuarial Standards Board, ASOP No. 56, Modeling"}
  - {title: "RICS, professional standard on the responsible use of AI in surveying practice (mandatory from 9 March 2026)"}
  - {title: "Trent Van Epps, 'Capital and Enclosure in Software Commons: Linux and Ethereum', in The Protocol Reader (2025)"}
book: [three-standards.md, the-legal-department.md]
terms: [Sign-off, Tool test, Template, Record, Keyholder, Standard bot]
---

# The sign-off: who answers for an AI's reading of a construction tender

> Bot Procurement proposes a sign-off standard for anyone who relies on a bot's reading of a tender. It is a proposal; no profession or buyer has adopted it.

## In short

- **One of three.** The book proposes three standards: one for the documents a bot reads ([the tender template](bp-tender-template.md)), one to test the bot ([the tool test](bp-tool-test.md), with the project's estimator as the first tool to sit it), and this one, for the person who signs for what the bot found. Beside the three sits [the standard bot](bp-reference-bot.md), a published reader that anyone can rerun.
- **What it binds:** the person, not the tool. Whoever relies on the reading signs for it: the buyer's evaluator, the bidder's estimator, or the designer checking that a bot read the drawings as intended.
- **What they check first:** that the bot passed the test for this kind of work, that it read the version of the documents that governs, and that someone able to overrule it looked at what it found.
- **Why a name:** a flag nobody owns is a flag nobody reads.

## Why a test alone is not enough

A testing body measures the product; it does not tell the person using it what to check before relying on it. That takes the kind of standard a profession writes for its own members. The book says Bot Procurement needs both, and a third beneath them, because neither a test nor a signature means much if the documents can be read two ways. All three are addressed to the buyers, designers, bidders and lawyers who already run tenders, because they are the ones who would adopt them. The book's example is the railroad: a testing society measures the rail, and the engineer who lays it signs for using it.

## Someone to answer in court

The book's witness-box case in chapter 16 ([the bot in the witness box](bp-bot-in-the-witness-box.md)) ends with the keyholder, the person who chose to rely on the reading and signed. In the Army case the court could not tell what the tool had done, or who had relied on it ([the Trax case](bp-trax-case.md)). The book adds that buyers of free software have met the same gap. Trent Van Epps, writing in The Protocol Reader about the companies built around Linux, notes that enterprise buyers want contractually obligated long-term support, or an entity to serve suits to. A standard cannot make the bot a defendant. It can make sure there is always someone in the box who can explain why they trusted it.

{{cite: reader-entity-to-sue}}

The project's reading: the template, the test and the estimator are meant to be free, as Linux is, and what a vendor or an insurer would sell beside them is an answerable party ([margin insurance](bp-margin-insurance.md)). Van Epps's essay is mostly a warning about companies that enclose the commons they build on, which is the capture the book also guards against by keeping the template and the test free ([the competition risk](bp-competition-risk.md)).

## Professions that already work this way

- **Actuaries.** In the United States, the Actuarial Standards Board writes standards of practice through public exposure drafts. ASOP 56 covers models: what an actuary must understand, check and disclose before relying on one, including a model somebody else built. An actuary who skips it answers to the profession.
- **Surveyors.** Since 9 March 2026, members of the Royal Institution of Chartered Surveyors must decide, by name, whether an AI output is reliable enough to use. The standard also has members keep a register of the AI they use, ask a supplier in writing what liability it accepts before buying an AI system, and state in their terms of engagement how far their professional indemnity insurance extends to their use of AI, where that insurance is available ([AI frameworks](bp-ai-frameworks.md)).
- **Engineers.** Engineers already seal drawings, and a highway engineer signs a written justification when a bid looks odd.

The book suggests that engineering regulators and estimating societies could write the same duty into their own practice standards, by public exposure drafts as the actuaries do.

## Where the signed readings would live

Anyone may write an extension to the Open Contracting Data Standard, from the Open Contracting Partnership's template and registry. The book proposes one for signed readings, which would put them beside the contract data governments already publish ([existing standards](bp-existing-standards.md)). The record of what the bot read, by which version and when, is a clause in the tool test and the sign-off rather than a standard of its own: without it the test cannot be rerun and the sign-off has nothing to point at ([the reading record](bp-reading-record.md)).

## Why it comes early

A court can work with the documents and the sign-off long before anyone agrees on a tolerance for the test: the documents show what was asked, and the sign-off shows who relied on the answer and what they checked. So the book's order is the documents now, the sign-off as soon as anyone relies on a bot, which is already, and the test when the project's estimator has produced the evidence to set its tolerance.

## An open question: the signer's own insurance

Whether a signer's own professional insurance answers for a signature on a bot's reading, and whether an employee who signs stands differently from a consultant, depends on policies that are being rewritten now. The book cannot answer it. Each signer would have to ask their own insurer, and a professional body would want it answered before writing the sign-off into its practice standard. RICS takes a narrower step: its standard asks a firm to say in its terms of engagement how far its professional indemnity insurance reaches its use of AI, and does not say whether the insurance answers.

{{cite: insurers-rics-cover}}
