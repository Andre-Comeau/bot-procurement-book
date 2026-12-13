---
id: bp-case-against-autonomy
title: "The case against autonomous AI bidding: four objections and the book's answers"
type: risk
status: draft
summary: >
  The book answers the case against autonomous AI bidding point by point, taking it from the published
  guides of Scalera, a Zürich firm that sells AI for suppliers' quotes. Tender data is not structured
  enough for a machine to decide on. Language models give fluent wrong answers and people trust them.
  Pricing stays with people and the rules in the firm's own systems. A public client may ask how a price
  was built. The book grants part of each point and answers the rest with a published test of the bot, a
  public reference price and insurance for the bot's errors.
updated: 2026-12-13
audience: [bidders, AI vendors, buyers, insurers, researchers]
questions:
  - What are the strongest objections to autonomous AI bidding on construction tenders?
  - Is construction tender data structured enough for AI to bid on its own?
  - Does a person checking an AI's output catch its errors?
  - What does Germany's federal IT security office (BSI) advise about checking the outputs of generative AI?
  - What are alert fatigue and the moral crumple zone, and why do they matter for a person who signs an AI's bid?
  - Can an AI bot explain how it built each unit price in a bid?
related:
  - {id: bp-autonomous-bidding, relation: part-of}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-model, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-vs-vendor-playbooks, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 18, 'The goal: more autonomy for the people who build', section 'The case against'", url: "https://books.andrecomeau.xyz/bot-procurement/the-goal/"}
  - {title: "Scalera (RA Scale AG), guides on AI for tenders and quotes, including 'ChatGPT for Bills of Quantities: What Works and What Doesn't', 'Piloting AI tender software: a test plan' and 'Construction tender pricing: how a unit rate is built', read by the book on 25 November 2026", url: "https://scalera.ai/en/"}
  - {title: "Federal Office for Information Security (BSI), Germany, Generative AI Models: Opportunities and Risks for Industry and Authorities, version 2.0, 17 January 2025", url: "https://arxiv.org/abs/2406.04734"}
  - {title: "Maarten Herbosch, 'Liability for AI Agents', North Carolina Journal of Law & Technology 26, no. 3 (2025): 391"}
  - {title: "Madeleine Clare Elish, 'Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction', Engaging Science, Technology, and Society 5 (2019): 40 to 60", url: "https://doi.org/10.17351/ests2019.260"}
book: [the-goal.md]
terms: [Autonomous bidding, Documents standard, Model, Tool test, Reference price, Margin insurance, Bill of quantities, Unit price, Floor]
---

# The case against autonomous AI bidding: four objections and the book's answers

> A risk page. It sets out the objections the book found strongest and says where the book concedes them. Nothing here is a finding about any firm's product.

## In short

- **Where the objections come from:** the published guides of Scalera, a Zürich firm that sells AI for suppliers' quotes. The guides keep a person in the approval step and keep prices in the firm's own systems. The book draws four points from them and answers each.
- **Tender data is not structured enough** for a machine to decide on. The book agrees, more for North America than for Germany, Austria and Switzerland, and makes the documents standard a condition: until a tender meets it, a bot should not bid on it alone.
- **Language models give fluent wrong answers,** and people trust them too much. The book does not rely on the bot being right. It publishes how often the bot is wrong and pays for the misses through insurance, and it adds that a person's check is not a safe net either: the checker tires of warnings (alert fatigue) and ends up holding the blame (the moral crumple zone).
- **Pricing stays with people and the rules in the firm's systems.** The book answers that those rules are already automated pricing, and that its Model is the same thing made public and open to a test. It concedes that it still has to show how a firm's own cost records feed the bot.
- **A public client may ask how a price was built,** and an unusually low bid must be explained or rejected. A bot that bids alone has to explain every line. The Model's four prices are meant to give it a breakdown for each, and the Model is not finished.
- **The objections bear on the long-term goal.** Today's designs keep a named person who signs ([autonomous bidding](bp-autonomous-bidding.md)).

## The source: guides that keep a person in the approval step

Scalera sells AI for suppliers' quotes. Scalera's home page describes software that reads tenders and contacts suppliers by email, says users simply validate the AI's recommendations, and says price calculations remain in the firm's own ERP or CRM system.

{{cite: case-scalera-home}}

The book says that not everyone wants its destination: Scalera calls autonomous bidding hype, and its guides make the case well. The book read the guides in November 2026 and answers them point by point because, in its words, the goal is only as strong as its answers. Its bibliography names three of the guides: "ChatGPT for Bills of Quantities: What Works and What Doesn't", "Piloting AI tender software: a test plan" and "Construction tender pricing: how a unit rate is built", and gives the firm's legal name as RA Scale AG. The four sections below each give the objection, with the page of the guide it rests on, and then the book's answer.

## Objection 1: tender data is not structured enough

Scalera's guide on bills of quantities from PDFs and scans says a bill of quantities is typeset for printing, not for further processing. Tables created automatically from a PDF are not always right, digits in scans are distorted, and uncertain item numbers and quantities should be flagged and not guessed. The guide has staff review and approve the suggestions before they go into a quote.

{{cite: case-pdf-guide}}

The book calls this true, and truer in North America than in Germany, Austria and Switzerland, where bills of quantities already travel as standard files. The goal depends on the documents standard. Until a tender meets it, a bot should not bid on it alone ([the tender template](bp-tender-template.md), [autonomous bidding](bp-autonomous-bidding.md)).

## Objection 2: fluent wrong answers, and people trusting them

Scalera's guide to ChatGPT for bills of quantities says language models also produce wrong content that sounds credible. It describes automation bias, citing the BSI (Germany's federal office for information security), as users adopting outputs without checking them. The guide says the BSI recommends reviewing outputs with potentially critical effects and finalising them manually before use, and that a quote with binding prices falls into that category.

{{cite: case-chatgpt-bsi}}

The book went to the paper the guides cite. The BSI's paper on generative AI, in its second version of January 2025, names both risks among those that arise when a model is used as intended. On output quality it says the models give no guarantee. On over-trust it says that users may come to trust the outputs too much, which it calls automation bias.

{{cite: autonomy-bsi-risks}}

Where the consequences could be critical, the BSI's paper advises that an output be reviewed, checked against other sources where necessary and, if required, finished by hand before it is used further. The guides report that advice fairly.

{{cite: autonomy-bsi-review}}

The same paper also supports the book's side of the argument. Among the questions the BSI suggests asking before a model is chosen are how it was evaluated and on what test data, how its versions are handled, and what provisions apply to liability. Those are the questions the book proposes to answer in public: with a published test, a record of the version that made each reading, and insurance for the misses.

{{cite: autonomy-bsi-selection}}

One detail is the project's own reading of the BSI's paper. Its table matching countermeasures to risks sets automation bias beside two measures, making the model's outputs explainable and raising users' awareness, and not beside the review of outputs. The awareness measure does refer on to the review, so the table does not show that the BSI thinks a person's review is the wrong answer to over-trust, and the point should not be pressed further than that.

{{cite: autonomy-bsi-table}}

The book does not rely on the bot being right. It publishes how often the bot is wrong ([the tool test](bp-tool-test.md)) and pays for the misses through insurance ([margin insurance](bp-margin-insurance.md)). It reads over-trust as an argument against the half-way state, a person who nods through what the machine drafted, which is what a tool with a mandatory human finish sells.

The book gives two reasons the half-way state wears badly. The first is attention. Herbosch, a legal scholar who writes on liability for AI, notes that a person who must frequently override a system's warnings may become less vigilant when a warning should not be ignored, an effect known as alert fatigue.

{{cite: autonomy-alert-fatigue}}

The second is blame. Elish, who studied accidents in automated systems, named the role a moral crumple zone. The crumple zone of a car absorbs the force of a crash to protect the driver. The moral crumple zone protects the technological system, and the nearest person takes the blame for a failure they had little control over.

{{cite: autonomy-crumple-zone}}

On the project's reading, the person in that position on a bid is the one who signs what the bot drafted. The proposal is meant to take the weight off that signature: the test says how often the bot misses, the record shows what the bot read, and the insurance pays for the bot's error ([the sign-off](bp-sign-off.md), [the reading record](bp-reading-record.md)).

The book adds that the human check is not a safe net. Scalera's guide to pricing bills of quantities with Excel or AI reports that in experiments inspectors caught only about 60% of the errors present, and attributes the figure to Ray Panko's audits of spreadsheets.

{{cite: case-excel-60}}

## Objection 3: pricing stays with people and the rules in the firm's systems

Scalera's guide to ChatGPT for bills of quantities also says that prices in a quote should come from the firm's ERP or pricing logic, not from a chat answer, because a chatbot does not know the firm's terms, discounts or stock levels.

{{cite: case-chatgpt-prices}}

The book answers that rules in a firm's own system are already automated pricing: the person approves and the rules decide. Its Model is the same thing made public and open to a test ([the Model](bp-model.md)). The book concedes the fair point inside the objection. It still has to show how a firm's own cost records feed the bot, and it starts with the costs a bidder declares on bid day ([margin insurance](bp-margin-insurance.md)).

## Objection 4: a public client may ask how a price was built

Scalera's guide to reviewing bid tabulations says public clients have to clarify abnormally low prices, and names section 60 of the German VgV, section 137 of the Austrian BVergG 2018 and article 38 of the Swiss federal procurement act. In Germany the client should reject the tender if the low level cannot be satisfactorily explained. In Austria it may exclude the tender only if the prices still cannot be explained in business terms.

{{cite: case-low-bids}}

The book's version of the objection is that a public client may ask a bidder to show how each unit rate was built, so a bot that bids alone has to explain every line. Its answer is that the Model's four prices would give the bot a breakdown for each one, and that the rules on abnormally low bids are outside support for the floor ([the tool test](bp-tool-test.md), [stakeholders: buyers](bp-stakeholder-buyers.md)). The Model is not finished: today it can price the whole job on only about one large contract in eight, so this answer is a design and not a result ([the Model](bp-model.md)).

## Where the book says it and the guides agree

On the rest, the book reports that it and Scalera agree: a tool should be judged on the buyer's own documents against thresholds written down first, and trust is built on low-risk tasks before the price. This is the book's reading of the guides. It adds that the difference is where each stops. Scalera stops before the price, and the book carries the same staging on to it ([autonomous bidding](bp-autonomous-bidding.md)).
