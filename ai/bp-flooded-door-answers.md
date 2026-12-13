---
id: bp-flooded-door-answers
title: "Caps, keys, fees and published checks: four answers to a flood of bids"
type: alternative
status: draft
summary: >
  Chapter 1 of the book borrows four answers that software has to a flooded interface and finds each
  one's twin in construction: a cap (the shortlist), a key (prequalification), a fee (the bid bond) and
  a published check. It argues that the first three help one party at another's expense, and that a
  published check shuts out the fewest callers, with email's fight against spam as both the evidence
  and the warning. A published check on bids is the book's proposal; none is in use.
updated: 2026-12-13
audience: [buyers, bidders, AI vendors, researchers, standard writers]
questions:
  - How can a public buyer cope with a flood of AI-written bids?
  - Why not limit the number of bidders on a public tender?
  - Why not charge bidders a fee to bid?
  - Did charging for email ever stop spam?
  - What does email's fight against spam teach about checking bids?
  - Why can a check on bids not be a check of the writing?
  - What thins out a crowd of AI-written bids?
related:
  - {id: bp-tender-as-interface, relation: part-of}
  - {id: bp-bid-flood-evidence, relation: depends-on}
  - {id: bp-slack-and-capacity, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-stakeholder-buyers, relation: see-also}
  - {id: bp-ai-strengths, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 1, 'The tender and the flood of AI bids', section 'Four ways to answer a flooded door'", url: "https://books.andrecomeau.xyz/bot-procurement/the-tender-and-the-flood-of-ai-bids/#four-ways-to-answer-a-flooded-door"}
  - {title: "World Trade Organization, Agreement on Government Procurement, as revised in 2012 (in force 2014), Articles IV, VIII and IX"}
  - {title: "Cynthia Dwork and Moni Naor, 'Pricing via Processing or Combatting Junk Mail', in Advances in Cryptology: CRYPTO '92, Lecture Notes in Computer Science 740 (Springer, 1993), pages 139-147"}
  - {title: "Ben Laurie and Richard Clayton, ''Proof-of-Work' Proves Not to Work', Workshop on the Economics of Information Security, Minneapolis, May 2004", url: "https://www.cl.cam.ac.uk/~rnc1/proofwork.pdf"}
  - {title: "UNCITRAL, Guide to Enactment of the UNCITRAL Model Law on Public Procurement (United Nations, 2012), paragraphs 101 to 102"}
  - {title: "Dark Reading, 'Google's DMARC Push Pays Off, but Email Security Challenges Remain', February 2025", url: "https://www.darkreading.com/remote-workforce/google-dmarc-push-email-security-challenges"}
  - {title: "Daniel Kahneman, Olivier Sibony and Cass R. Sunstein, Noise: A Flaw in Human Judgment (Little, Brown Spark, 2021)"}
  - {title: "Paul Graham, 'A Plan for Spam', August 2002", url: "https://www.paulgraham.com/spam.html"}
  - {title: "Justin M. Rao and David H. Reiley, 'The Economics of Spam', Journal of Economic Perspectives 26, no. 3 (2012), pages 87-110"}
book: [the-tender-and-the-flood-of-ai-bids.md]
terms: ["Cap, key, fee and published check", Thicket, Standard bot]
---

# Caps, keys, fees and published checks: four answers to a flood of bids

> The book's comparison of four ways to handle too many bids. The fourth, a published check, is what the book proposes. No such check is in use on bids.

## In short

- **Four answers.** Limit how many may call (a cap), let in only the approved (a key), charge for each call (a fee), or take every call and check it against rules anyone can read (a published check).
- **Construction has a twin for each:** the shortlist, prequalification, the bid bond, and the check the book proposes.
- **The first three help one party at another's expense.** The buyer gets less to read and the newcomer is shut out.
- **Email is the evidence for the fourth,** and also the warning: the rules for authenticating mail are public, but a few firms own the filters.
- **The check cannot read the prose.** AI-written bids look like any other. The check has to look at the price and at claims that point to evidence.

## The four answers in software

In software a call is one request sent to an interface, and for a tender each bid is a call. Chapter 1 of the book says software has met a flood of calls before and has four answers. It can limit how many calls anyone may make, which is a cap. It can take calls only from those it has approved, which is a key. It can charge for each call, which is a fee. Or it can take every call and check it against rules that anyone can read, which the book calls a published check. Construction has a twin for each, and the book uses the twins to show which answers a public buyer can live with.

## Caps: the shortlist

A cap is a limit on how many may come in. The book's two online examples are the science-fiction magazine Clarkesworld, whose closed door turned away seven hundred real stories to stop five hundred fakes, and the arXiv preprint server, whose limit of two papers a month falls on established authors too ([the counts](bp-bid-flood-evidence.md)). Construction's cap is the shortlist, the few firms a buyer invites to bid. The book says trade law allows a shortlist only when it is announced in advance with the criteria stated, and cites the World Trade Organization's Agreement on Government Procurement. Its verdict: a cap hits good and bad callers alike.

## Keys: prequalification

A key lets in only those approved beforehand. It says who sent the request, not whether the request is right. Online, arXiv tightened who may vouch for a newcomer. Construction has prequalification, a buyer's approval before a firm may bid, and capacity ratings, which limit how much work a firm may hold at once. The book says trade law already bars a public buyer from requiring prior contracts, because tight keys favour the firms already inside, and cites the same agreement. A private buyer is free to narrow the door, as [the page for buyers](bp-stakeholder-buyers.md) explains. A public buyer is not.

## Fees: the bid bond

A fee makes the sender pay. The book calls it the oldest idea in the fight against junk mail, proposed in 1992, and the most carefully studied failure. The 1992 proposal is Cynthia Dwork and Moni Naor's paper "Pricing via Processing or Combatting Junk Mail". In 2004 Ben Laurie and Richard Clayton showed, in a paper titled "'Proof-of-Work' Proves Not to Work", that a price high enough to stop spam would also block a measurable share of honest senders.

Construction's fee is the bid bond, a guarantee that the winner will sign at the price it bid. The book grants that it screens out desperate bids. It also reports that the United Nations' guide to its model procurement law, the UNCITRAL Guide to Enactment (2012, paragraphs 101 to 102), notes that participation falls wherever a charge is levied, and that several countries swap the bond for a signed declaration below a threshold so that small contractors can bid at all. Its verdict: the fee falls hardest on the newcomers a public buyer is supposed to welcome.

The book's bibliography names two of those countries. In Guyana, Stabroek News reported in July 2021 that bidders for the smaller state contracts sign a declaration in place of a bid security, with the aim of sending more state work to small contractors. In Tanzania, the Public Procurement Regulatory Authority says a signed declaration replaces the tender security wherever a tender falls below the thresholds reserved for local firms.

{{cite: door-guyana-declaration}}

{{cite: door-tanzania-declaration}}

## Published checks: what email did

A published check takes every call and checks it against rules that anyone can read. The book says it shuts out the fewest callers, and gives email as the proof. From 2024, two of the largest mail providers required every bulk sender to authenticate, which is to prove who it is, under public standards. Unauthenticated mail reaching the larger provider's users fell by about 65 percent, some 265 billion messages in a year, and legitimate senders were spared the fee that would have blocked some of them. The book's source is a Dark Reading article of February 2025, "Google's DMARC Push Pays Off, but Email Security Challenges Remain". Construction's twin would check every bid the same way, against rules published with the tender: the price read against the market's record, and claims pointed at evidence.

## What email's answer cost

The book also gives the price email paid. An essay in The Protocol Reader, "The Unreasonable Sufficiency of Protocols" by Venkatesh Rao and five co-authors, says that spam drove the largest providers, such as Gmail and Outlook, to create a de facto oligarchy of spam-resistant email service, so that running a mail service of your own has become effectively impossible for all but the largest organizations.

{{cite: reader-email-oligarchy}}

The book's reading is that the rules for authenticating mail are public, but the filters that decide what gets delivered belong to the few firms that hold most of the inboxes. A check on bids keeps the door open only if it is run in the open as well, by many bots and by nobody who sells bids.

## Why a published check pays as the flood grows

The book gives two findings. Louis Kaplow showed in 1992, in "Rules versus Standards: An Economic Analysis", that a rule costs more to write once and less each time it is applied, while judgment costs the same every time, so the more often a question comes up, the better a rule pays. A flood of bids is that frequency.

{{cite: kaplow-frequency}}

The second finding is from Noise, the 2021 book by Daniel Kahneman, Olivier Sibony and Cass Sunstein. It reports an insurer that asked its underwriters to price identical cases. Their prices for the same case typically differed by 55 percent, where the executives had expected about ten. The book's point is that bids judged case by case carry the same noise, and that a protest is a losing bidder who has noticed.

## What highway work already has

Highway construction already has rough forms of three of the four answers for its prices, the book says. A firm must be approved before it may bid, which is a key. It must post a bid bond, which is a fee. And its prices go on a form the owner wrote, so every bid can be compared line by line and reviewed with written reasons, which is a rough check. The written parts of a bid, the qualifications, the method statements and the technical proposals, have no such check. What has and has not been counted about the flood itself is on the page about [the evidence](bp-bid-flood-evidence.md).

## Why the check cannot read the prose

The book adds a rule the check has to obey. Paul Graham's spam filter of 2002, described in his essay "A Plan for Spam", worked because spam had to say spammy things. To beat it, Graham wrote, spammers would have to make their mail indistinguishable from yours. AI-written bids already are. So the check cannot be a check of the prose. It has to look at what the prose cannot change: the price read against the market's record, and the claims pointed at evidence.

## What thins a thicket

The book calls the crowd of new bids a thicket, and says a thicket does not stay a thicket. In a forest the first plants to reach the canopy shade out the rest. In a tender, the book says, it will be one of three things:

- **Noise.** The buyer reads a sample, and the award becomes a lottery with better prose.
- **Capture.** One vendor's bot reads for the buyer and writes for the bidders, and the market's record becomes its property.
- **A published check.** AI reads every bid against the public record under a standard anyone can read, keeping its answers on the same bid within a published range, with its miss rate measured and public and kept by nobody who sells bids.

In the book's image the first wastes the light, the second fences it, and only the third lets the forest grow back as a forest. The [standard bot](bp-reference-bot.md) is the baseline the book proposes for the third.

Even a published check needs upkeep. The book cites the economists who costed spam, Justin Rao and David Reiley in "The Economics of Spam" (2012), who warned that every proposal fails if it assumes away the spammers' ability to adapt. Bidders will learn any check that is published, which the book says is the point of publishing it, and the check's miss rate has to be measured again as they do.
