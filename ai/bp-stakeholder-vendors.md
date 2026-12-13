---
id: bp-stakeholder-vendors
title: "Stakeholders: what construction software vendors stand to gain"
type: stakeholder
status: draft
summary: >
  Construction software vendors are building AI that reads drawings, counts quantities and drafts
  estimates, but none publishes how far its prices miss, and their terms leave AI errors with the
  user. A published check, a proposal, would give them a target to build to, a source of demand from
  users who must show a bonding company or owner their numbers were checked, and protection from general-
  purpose AI.
updated: 2026-12-13
audience: [AI vendors, software vendors, bidders]
questions:
  - Do construction software vendors publish how accurate their AI estimates are?
  - Why would a software vendor want a public standard?
  - Will general AI models replace specialist construction estimating tools?
  - Whose interest does an AI bidding tool serve, the vendor's or the contractor's?
  - Could a software vendor build a private reference price from its customers' quotes?
  - Who is liable today when construction software's AI gets a number wrong?
  - Will general-purpose AI replace specialized estimating software?
  - Has any regulator licensed an AI to practise a profession?
related:
  - {id: bp-tender-as-interface, relation: part-of}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-margin-insurance-pricing, relation: see-also}
  - {id: bp-vs-vendor-playbooks, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-who-to-talk-to-first, relation: see-also}
  - {id: bp-stakeholder-one-pagers, relation: see-also}
  - {id: bp-set-aside-ideas-sources, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 10, 'The software vendors: why a shared test suits them'", url: "https://books.andrecomeau.xyz/bot-procurement/the-vendors/"}
  - {title: "Shreeda Segan, 'Dangerous Dating Protocols', in The Protocol Reader (2025)"}
  - {title: "Chenoe Hart, 'Addressable Space', in The Protocol Reader (2025)"}
  - {title: "Martin Thomson and David Schinazi, Maintaining Robust Protocols, RFC 9413, Internet Architecture Board, June 2023", url: "https://www.rfc-editor.org/rfc/rfc9413.html"}
  - {title: "Solicitors Regulation Authority, 'SRA approves first AI-driven law firm', press release, 6 May 2025", url: "https://www.sra.org.uk/sra/news/press/garfield-ai-authorised/"}
  - {title: "Vals AI, VLAIR: Legal Research, October 2025, as reported by LawNext, 23 October 2025", url: "https://www.lawnext.com/2025/10/vals-ais-latest-benchmark-finds-legal-and-general-ai-now-outperform-lawyers-in-legal-research-accuracy.html"}
  - {title: "Dark Reading, 'Google's DMARC Push Pays Off, but Email Security Challenges Remain', February 2025", url: "https://www.darkreading.com/remote-workforce/google-dmarc-push-email-security-challenges"}
  - {title: "Procore Technologies, 'Procore Launches Construction Insurance Brokerage to Empower Builders', press release, Business Wire, 21 March 2023", url: "https://www.businesswire.com/news/home/20230321005294/en/Procore-Launches-Construction-Insurance-Brokerage-to-Empower-Builders"}
book: [the-vendors.md]
allow_words: [certified]
---
# Stakeholders: what construction software vendors stand to gain

> Players, not referees. Today the user pays, and the vendor sells the shovel.

## In short

- **Big platforms** hold the building model and the project record; their bots read PDF drawings, count, measure and spot revisions. Nothing they sell checks a price against the market.
- **Estimating specialists** sell to bidders: agents draft a first estimate from the firm's past jobs, flag every AI number, and leave the call to a person.
- **Startups** price straight from PDF plans with a general-purpose AI and a supplier's price list, close to the project's own approach. None publishes how far its prices miss.
- **The bid platform:** in the United States one company sits on both sides of nearly every state highway letting and sells the states' bid data back under licence. It owns the record; it does not price.
- **A private price record** may be forming as well: one vendor's terms make anonymized copies of its customers' material the vendor's own, which would let it pool their quotes into a reference price that only it can read.
- **Germany's vendors** compete to read and write a public data standard, certified per program. Nobody there publishes a price error either, but the referee's whistle exists.
- **General-purpose AI** with a chosen level of effort may erode the specialists' edge.

## What the survey found

Chapter 10 of the book reports a survey, made in November 2026, of what construction's software vendors are building with AI, sorted by who sells what to whom. The author's first reaction, in the book's words, was that this is "sort of good news": the technology is being used, but the vendors may be able to outcompete an open approach thanks to high levels of service and pockets deep enough for a user to sue for product malfunctions. The book still sees room for an open solution. Some detail beyond the summary above:

- **The big platforms.** Their plugs let an outside AI work inside a building model or a project file, and their newest agents compare subcontractors' quotes for a general contractor. To them "procurement" means tracking materials after the contract is signed.
- **The estimating specialists.** One sells itself on the line that nothing finalizes without the user's approval. The book calls this the bidder's private cost check, and says a public market check would sit beside it, not replace it.
- **The startups.** If their approach is done cheaply and well, the book grants, bidders could use it without needing a new standard.
- **The bid platform.** The one company holds the agency's estimate, the bid file, the encrypted bid, the results and the analysis afterwards.
- **General-purpose AI.** The author expects the specialized tools' edge to be temporary, given the pace at which computing capacity is being built. The option to pick an AI plus a level of effort should resolve the misses over time faster than the specialized tools can update. The alternative the book names is that AI will eat the costs and margins of the specialized tool.

## Who is liable today

Every major vendor's terms for its AI say the same thing in different words. Liability is capped at a year's fees or a thousand dollars, the outputs are recommendations only, and verification is the user's job. One platform's own AI suppliers must indemnify it for their errors, which the book calls the same rule facing the other way. So the deep pockets a user might sue are, by contract, empty for exactly the loss the book cares about: a number the bot got wrong and the user relied on ([who is liable when an AI construction price is wrong](bp-liability-gap.md)).

## What a published check gives them

1. **A target to build to.** The internet's engineers learned that when a format tolerates malformed input, its flaws become rules that every new program must copy, which raises the cost of entry. The book's source is RFC 9413, "Maintaining Robust Protocols", by Martin Thomson and David Schinazi (Internet Architecture Board, June 2023). A strict, public format lets a new tool compete on equal terms, and a published check does the same for a bot: pass the test and you are in the market, whoever you are.
2. **Demand.** The book says the software vendors offering estimation are not actual competition for the project. They are a source of demand. Each tool sold creates a user who relies on numbers under terms that leave the risk with them, and who will want a check they can show a bonding company or owner. Email authentication is the precedent: when the big mail providers required it, about two million domains adopted the standard in a year and most still had not, which the book calls a standing market for the firms that help them (Dark Reading, February 2025). The same history carries a warning about who runs the check: spam also left email to a few large providers ([the tender as interface](bp-tender-as-interface.md)).
3. **Protection from general-purpose AI.** Insurance on outputs, and the ability to use numbers without being solely responsible for them, would favour tools that pass a published check ([margin insurance](bp-margin-insurance.md)). The book expects the market for sign-offs to push AI towards being treated like a licensed professional, with standards providing the licence and insurers the insurance. Its evidence to November 2026 is that the licence goes to the firm, not the machine. England's Solicitors Regulation Authority authorised the first AI-driven law firm in May 2025 and said named, regulated solicitors remain accountable, with insurance as a condition, and several American states have barred legal personhood for AI ([four by September 2026](bp-set-aside-ideas-sources.md)). The book says that still gives the vendor what it wants: a tool that passes a public test, made by a firm that carries the insurance, is licensed and insured like a professional, and liable through its maker.
4. **Something to sell beside the software.** The book expects the vendor to be the natural seller of insurance for its own bot's misses, because the vendor knows its own tool's error better than anyone else. In the project's insurance analysis the policy costs less sold this way, because a vendor acting as agent would take a smaller commission than a broker: about 0.037 percent of the contract against about 0.050 percent through a broker, which is about $3,000 against $4,000 on an $8 million contract, a saving the book puts at about a quarter of the premium. The same vendor would hold the declared costs of firms that bid against each other, so it would have to keep each firm's estimate file from every other client, as a bonding company already does with the books of contractors who compete. A precedent exists on the job side: Procore, one of the largest construction management platforms, set up its own licensed insurance brokerage, Procore Risk Advisors, in 2023, and offers builder's risk and liability programs to its own customers, backed by large insurers. The book says that is every piece of the route it proposes except one: Procore insures the job, and the proposal insures the price. A vendor acting as agent for its own bot could also settle claims from the record its software already keeps and let the bidder choose how much of a miss to keep through the estimator's settings. As AI makes software cheaper to copy, the insurance may be what a vendor keeps that a copy cannot.

5. **Their moat, kept.** The vendors' real moat is data, service, habit and compatibility, and a standard touches none of those. What it removes is the moat made of friction, the lock-in and the private format, and the book expects them to notice.

## What it costs them

- **A market with a certificate.** The project's answer is a certification like Germany's, hosted by a standards body such as ISO, ANSI or CSA and checked by the normal auditing process ([standards near the tender](bp-existing-standards.md)). Many tools compete on a public format and a public test. In the book's words, the vendors become "test-takers, not targets".
- **The referee nobody is building.** No vendor, startup, platform or German program publishes how far its prices miss. A public test with a measured miss rate is what lets a buyer, a bonding company or an insurer tell a good bot from a cheap one, and it is what lets a cheap one prove itself. That cuts both ways: a standard that makes cheap code credible squeezes the margins of expensive code. If AI eats the other programs, the book says, code gets cheap and trust does not, and the rulebook the cheap tools run under is the scarce thing left.
- **A contest.** The author writes of having hoped for a greenfield exploration and of now expecting the project's goals to be contested: on the data, where open bid results undercut a licensed dataset, and on the standard, where every incumbent wants a hand on the pen. On the referee itself, the book says, the field is still empty.
- **The premium market.** Insurance on outputs needs a measured error rate, and nobody has one for construction prices. The standard's test is the table an underwriter prices from. Insurers already back vendors' performance guarantees in other fields when the error is measured ([who insures AI](bp-insurance-who-insures-ai.md)). The vendor that wants protection from general-purpose AI gets it the same day someone measures the miss.

The book adds a plain observation about how vendors behave: they join public tests they expect to do well on, and they notice a standard when a buyer writes it into a tender, not when a book describes it. Its pitch to them is the one it makes to every player: the referee is not your competitor. Chapter 1 says the vendors would like to own the sun, and chapter 10 ends by calling a standard the industry saying, in writing, that the sun was never for sale.

## What the standard asks of a vendor

Sit the [tool test](bp-tool-test.md) in public, with a version of the bot that is frozen, so that the bot that sat the test is the bot insured, and fingerprinted, with a short code that changes completely if a single character of its files changes. State its scope, with what the bot is not for written down, so that the scope can go into a contract. The test is drafted and not yet built, so the first step waits on it: when a public test set exists, run the bot on it and publish the score. What sitting the test would cost a vendor is not known.

## The objection vendors raise

Some vendors hold that a tool right nine times in ten is good enough, as long as a person checks the tenth, and that a bot bidding on its own is hype. The book answers that the person's check is the estimating cost the bot was meant to cut ([autonomous bidding](bp-autonomous-bidding.md)). What vendors sell and what the proposal adds are set side by side on their own page ([how Bot Procurement differs from what vendors sell](bp-vs-vendor-playbooks.md)).

## Aside: a private reference price before a public one

The book sets a second record beside the bid platform's. One vendor whose software compares subcontractors' quotes for General Contractors says in its terms that it may collect, copy and use anonymized copies of its customers' material to maintain and improve the product, and that once the material is anonymous it is the vendor's and no longer the customer's. The project read the vendor's general terms, dated 2023, in December 2026. Like the book, this page does not name the vendor.

The terms do not say that the vendor pools prices, and the project has not seen it do so. The book's point is what terms like these would allow: a vendor could pool its customers' quotes into a reference price that only it can read. The market could then get a private reference before it gets a public one, which the book takes as a reason to publish the public one early. A pool of prices that are not public, held in one shared tool, is also where recent competition cases have drawn the line ([the competition risk](bp-competition-risk.md)).

## Aside: the data was the moat

The one head-to-head the project found comes from legal research: in 2025 a general-purpose AI scored level with specialised tools on accuracy, both beat lawyers, and the specialists kept a small edge on citing the right authority from their own databases. The writing was not the moat; the data was.

## Aside: whose interest a vendor's bot serves

The project's reading, not the book's. Two essays in The Protocol Reader describe products that end up serving their seller rather than their user. Shreeda Segan, writing on dating apps, says their incentives discourage showing compatible matches, because a user who finds one no longer needs the app, and she calls it a standard principal-agent problem.

{{cite: reader-dating-incentive}}

A bidding bot sold on the number of bids it sends could drift the same way, toward more bids rather than better margins for the contractor. Insurance that makes the vendor pay for its own bot's misses, the route the book expects vendors to take, puts the two interests back in line.

Chenoe Hart's essay "Addressable Space" describes a pizza brand that appeared on delivery apps in 2020 as if it were a local business, while its pizzas were made in a national chain's kitchens. On the project's reading, the record of a reading should name the bot's maker and version, and not only the brand that resold it ([the reading record](bp-reading-record.md)).

{{cite: reader-ghost-kitchen}}
