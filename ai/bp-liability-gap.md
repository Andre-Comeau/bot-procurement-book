---
id: bp-liability-gap
title: "Who is liable when an AI construction price is wrong"
type: problem
status: draft
summary: >
  Today the person or firm that relied on a bot's price carries the loss: construction software vendors'
  terms cap their liability and make checking the user's job, insurers are adding exclusions for
  generative AI, and the bot holds no assets. Without a measure of what a reasonable bot would have read,
  courts and insurers have nothing to compare a bot's reading with.
updated: 2026-12-13
audience: [lawyers, buyers, bidders, insurers, vendors]
questions:
  - Who is liable when an AI estimate for a construction bid is wrong?
  - Do construction software vendors accept liability for AI errors?
  - Does insurance cover AI pricing errors in construction?
  - Does a contractor's general liability or professional liability insurance pay for a bid priced too low?
  - Can a bidder rely on tender documents prepared by the buyer's engineer?
  - Can an AI bot be sued or made a legal person?
  - Is a contractor bound by a bid its AI priced too low?
  - Should a public buyer run a chatbot that answers bidders' questions?
related:
  - {id: bp-overview, relation: part-of}
  - {id: bp-reference-bot, relation: answers}
  - {id: bp-buyer-as-insurer, relation: answers}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
  - {id: bp-stakeholder-insurers, relation: see-also}
  - {id: bp-trax-case, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-model-checks-elsewhere, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-deleting-a-failed-bot, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-vs-vendor-playbooks, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-bot-in-the-witness-box, relation: see-also}
  - {id: bp-set-aside-ideas-sources, relation: see-also}
sources:
  - {title: "Insurance Business, 'ISO's generative AI exclusion is already on thousands of CGL policies', 16 September 2026", url: "https://www.insurancebusinessmag.com/us/news/professional-liability/isos-generative-ai-exclusion-is-already-on-thousands-of-cgl-policies-589971.aspx"}
  - {title: "Maarten Herbosch, 'Liability for AI Agents', North Carolina Journal of Law & Technology 26, no. 3 (2025): 391"}
  - {title: "Legal 500, 'Focus on construction: liability of consultants in tendering process' (quoting Cardinal Construction v Brockville, 1984)", url: "https://www.legal500.com/intelligence/canada/real-estate-and-construction/focus-on-construction-liability-of-consultants-in-tendering-process"}
  - {title: "United States v. Spearin, 248 U.S. 132 (1918), Supreme Court of the United States"}
  - {title: "MT Højgaard A/S v E.ON Climate & Renewables UK Robin Rigg East Ltd, [2017] UKSC 59, Supreme Court of the United Kingdom, 3 August 2017, paragraph 22"}
  - {title: "Martel Building Ltd. v. Canada, 2000 SCC 60, [2000] 2 S.C.R. 860, Supreme Court of Canada"}
  - {title: "Don Jergler, 'Insurer Interest in AI Coverage Exclusions Growing as Risk Becomes Omnipresent', Insurance Journal, 17 August 2026", url: "https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm"}
  - {title: "Calgary (City) v. Northern Construction Co., [1987] 2 S.C.R. 757, Supreme Court of Canada (a bidder held to a mistaken price it disclosed before award)"}
book: [the-vendors.md, insuring-the-bidders-margin.md, three-standards.md, the-legal-department.md, bigger-ideas-set-aside.md]
terms: [Reasonable bot, Patent and latent errors]
allow_words: [certified]
---

# Who is liable when an AI construction price is wrong

> Today, almost always the person or firm that relied on it. Nothing here is legal advice; each statement names its jurisdiction and source.

## In short

- **The vendor:** contract terms for construction software's AI features cap liability (one major vendor at a year's fees or US$1,000), call the outputs recommendations, and make checking them the user's job. "Today the user pays, and the vendor sells the shovel."
- **The insurer:** Verisk's ISO form CG 40 47 (edition 01 26, available from January 2026) lets insurers exclude injury and damage arising from generative AI from general liability policies. General liability never covered a pure pricing loss, so the exclusion shows the direction of travel. The one contractors' professional liability form the project read excludes claims arising out of bid inaccuracies. The project found no insurer offering insurance for a bot's construction pricing errors.
- **The bot:** holds no assets and cannot be sued in any useful sense. Making it a legal person would change who gets sued, not what has to be proved.
- **The bidder:** answers for its own reading of the tender, including the reading its bot made, and in Canada is bound by the bid even when the price was a mistake.
- **The buyer and designer:** answer for the documents they issued (in Canada, an engineering firm that prepares tender documents can owe a duty of care to bidders known to rely on them).
- **What is missing:** a measure of what a reasonable bot would have read, so that "the bot got it wrong" can be told apart from "the bidder priced it badly" or "the documents were wrong".

## Party by party

### Software vendors

The project read the AI terms of the major construction software platforms in November 2026. One caps liability at a year's fees or US$1,000 and excludes defects in output; one calls AI output "recommendations only"; others put verification on the user. One platform requires its own AI suppliers to indemnify it, which is the same rule facing the other way. So the deep pockets a user might sue are, by contract, empty for exactly this loss: a number the bot got wrong and the user relied on.

### Insurers

Verisk's CG 40 47 excludes bodily injury, property damage and personal and advertising injury arising from generative AI; CG 40 48 and CG 35 08 are narrower variants. A pricing loss is a pure economic loss, which general liability policies never covered, so the gap for a bot's price was always there; the exclusions show insurers moving away from AI risk rather than toward it. The book's source for how fast liability policies, and some professional ones, are being written with these exclusions is Don Jergler's article in Insurance Journal of 17 August 2026, "Insurer Interest in AI Coverage Exclusions Growing as Risk Becomes Omnipresent". Specialist AI insurance exists for some products (for example performance guarantees underwritten one product at a time), but each needs its own validation.

A contractor might expect one of its ordinary policies to answer for a bid its bot priced too low. The book says none does, and none did before AI. The standard American liability form, CG 00 01, pays what the contractor becomes legally obligated to pay others as damages for bodily injury or damage to property, and a low price is neither.

{{cite: liability-cgl-insuring}}

Professional liability pays claims that others bring against the contractor over its professional services. One insurer's form for contractors, CNA's form of 2011, goes further and excludes claims arising out of "any bid inaccuracies".

{{cite: liability-cna-bid-inaccuracies}}

The bond protects the owner and not the bidder ([sureties](bp-sureties.md)). The optional exclusions for generative AI take away liability coverage that never reached this loss. A mispriced bid is the contractor's own loss: nobody has made a claim against the contractor and nothing has been damaged, so these policies have nothing to pay. The project read one professional liability form, and other insurers' wordings may differ.

### Bidders

In common-law tendering, a bidder answers for its reading of the documents. A bot does not change that: the bidder that bids on its bot's number answers for the number. The book expects liability for what a bot reads to sit with the bot's user, not with the owner of a bot that supplied the information, which matches how contract law already works. An AI vendor can tell its own customer to use the tool at their own risk. A company whose bot answers strangers cannot so easily, because a bot's answer can bind its owner when someone reasonably relies on it. Two statements are true at once: the bidder's bot's reading is the bidder's responsibility, and the buyer and its designers still answer for documents free of errors. Those documents are written for people today, which is why the book says a move to documents written for bots needs a standard, and that until one limits what a designer answers for, few designers will write for machines. A bidder's bot that sees an error in the tender raises a second question, whether to tell the buyer; the book gives the case for and against ([worked case: the quantity everyone saw](bp-cases.md#the-quantity-everyone-saw)).

In Canada the bid also binds. In *Ron Engineering* (1981), the Supreme Court of Canada held that submitting a tender creates a contract of its own, and that a bidder who had made an error in its calculation could not take the bid back without losing its deposit, even though it told the owner of the error soon after the tenders were opened.

{{cite: liability-bid-binds}}

American law is often kinder to a proven clerical slip: where it lets the bidder withdraw, the bonding company is released from the bid bond too ([sureties](bp-sureties.md)). A price that is plausible but wrong is not a slip, and it binds.

A bidder that loses money this way has few routes to recover it from the bot's maker. Some legal scholars argue that the developer of an AI agent should pay for the harm it causes, with insurance alongside; Maarten Herbosch makes that case in a 2025 law review article. The book's reading is that the argument is built for injury and damaged property, and a price that is too low causes neither. It causes pure economic loss, which products liability does not cover and negligence rarely reaches. So the realistic routes are contract terms and insurance ([margin insurance](bp-margin-insurance.md)).

### Buyers and designers (Canada)

The Supreme Court of Canada held in *Edgeworth Construction v N.D. Lea & Associates* ([1993] 3 SCR 206) that the engineering firm that prepared tender documents could be liable to a bidder who relied on them. An Ontario court put it as: a bidder "is entitled and expected to rely on the tender documents", as the best information the engineer can give (*Cardinal Construction v Brockville*, 1984). The law also separates errors a careful bidder should have seen (patent) from those it could not reasonably find (latent).

{{cite: liability-designer-answers-to-bidder}}

{{cite: liability-bidder-relies-on-documents}}

### A buyer's bot that answers bidders (Canada)

The book argues that a buyer should not run a bot that answers bidders' questions about a tender. Bidders would each ask differently, a bot answers from probabilities, and the answers would differ from one bidder to the next. In Canada the buyer has to treat bidders equally (the book's source is *Martel Building v. Canada*, Supreme Court of Canada, 2000, on a buyer's implied duty to treat all bids fairly and equally), and a bidder who lost could say it relied on what it was told. A shared bot would turn every answer into a liability.

Canada's federal buying site shows the caution in practice. CanadaBuys offers suppliers a chatbot called Procura, in beta in 2026. Its page says the tool gives generic answers about the federal procurement process, cannot give information that applies to a user's particular circumstances, and can make mistakes, and that the Crown is not responsible for the content generated.

{{cite: liability-procura-disclaimer}}

Procura is the nearest thing the project found to a buyer's bot that talks to bidders. It keeps to general answers and leaves the risk of relying on them with the supplier, the same pattern as the software vendors' terms. Whether such a notice would hold against a bidder who relied on an answer has not come before a court, as far as the project found. The book's own design for the buyer is a different thing: the [Listener](bp-glossary.md#listener), a bot that collects bidders' questions so that each one is answered once, to every bidder, by a new version of the [template](bp-tender-template.md).

### Following a standard (Canada, United States, England)

Meeting a published standard is evidence of reasonable care, not automatically a complete defence. The Supreme Court of Canada held in *Ryan v Victoria (City)* (1999) that following a statutory standard does not displace the common-law duty to act reasonably, though in some circumstances it fully satisfies it.

{{cite: liability-standard-not-a-defence}}

The book sets two more decisions beside it. In the United States, an owner who hands a contractor a specification generally carries the risk that the specification is wrong: in *United States v. Spearin* (Supreme Court, 1918), a contractor did not answer for defects in the plans and specifications the owner supplied. In England, a contractor who promised a working result paid for the failure even though the industry standard it followed was itself wrong, by a factor of about ten (*MT Højgaard v E.ON*, Supreme Court of the United Kingdom, 2017). The book calls these answers uncomfortable ones.

So a standard alone does not limit liability; contracts, insurance or legislation do.

## Why this blocks the productivity gain

If the user carries every loss, the rational user checks every number the bot produced, and the time saved by the bot is spent again on checking it. The book's opening question is how the gains from automating the administrative side of procurement can be realised if humans must always review the work of bots. Its answer is a shared measure of reasonable reading ([the standard bot](bp-reference-bot.md)) and an agreed party to stand behind it ([the buyer as its own insurer](bp-buyer-as-insurer.md)).

## Aside: the reasonable person, and why bots lack one

Common-law systems resolve most disputes about conduct by asking what a reasonable person would have done. The fiction works because everyone has a rough idea of a reasonable person. Nobody has an idea of a reasonable bot: two bots given the same tender can read it differently, and the same bot can read it differently twice. The project's proposal is to give the fiction a concrete, rerunnable form, so a judge can ask what the standard bot read and compare.

## Aside: will the bid that binds stay binding?

The book adds a warning from property law in chapter 11. In Carol Rose's terms the bid that binds is a crystal, a hard-edged rule that says in advance where everyone stands, and the law has a long habit of softening such rules after a hard case. Rose found the push comes from forfeiture, a loss far out of proportion to the lapse behind it.

{{cite: rose-forfeiture}}

A small firm held to a loss far larger than its bot's lapse is the kind of case that could soften the bid that binds. The book's answer is margin insurance, meant to keep the rule crisp the way title insurance did for land, by carrying part of the loss at a price fixed in advance. The project's map of the whole proposal in these terms is on its own page ([crystals and mud](bp-crystals-and-mud.md)), and so is the case against bids run as self-executing code ([why not smart contracts](bp-why-not-smart-contracts.md)).

## Aside: why not make the bot a legal person

If a bot could be sued as itself, nobody else would have to answer for it. The book sets the idea aside, for now, for one reason: the empty wallet. A judgment against a person who owns nothing is a piece of paper, and a bot would need assets, an insurer and an address where a claim can be served. That is a company with a bot inside it.

The idea has been tried in argument. In 2017 the European Parliament invited the European Commission to consider a status of "electronic persons" for the most autonomous robots; experts answered with an open letter against it, and the idea went no further. The letter, and the laws four American states have since passed against legal personhood for AI, are on [the sources for the ideas set aside](bp-set-aside-ideas-sources.md).

{{cite: liability-electronic-persons}}

In *Moffatt v Air Canada* (2024), a British Columbia tribunal dealt with an airline whose website chatbot had given a customer wrong information. The tribunal said the airline was in effect treating the chatbot as a separate legal entity, and held the airline responsible.

{{cite: liability-chatbot-not-separate}}

Personhood would change who gets sued. It would not change what has to be proved, and the measure of a wrong price would still be the standard.

That leaves the builder of the bot. On the project's reading, offering a bot free of charge, as a public service, does not shelter whoever builds it. Good Samaritan laws protect people who help in an emergency. Ontario's Good Samaritan Act, 2001, for example, protects someone who gives emergency health care or first aid without expecting to be paid, and it says nothing about advice on a tender.

{{cite: liability-good-samaritan}}

## Aside: the court record has already started

In *TRAX International v United States* (2026), the first court challenge the project found over an agency's AI-assisted evaluation, the protest was denied, but the court ordered the AI evaluations into the record ([the Trax case](bp-trax-case.md)). The first precedents on bots in tenders are likely to come from disputes like this, before any standard exists.
