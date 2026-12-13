---
id: bp-bot-bids-alone-law
title: "When a bot bids on its own: what contract law says today"
type: risk
status: draft
summary: >
  Chapter 11 of the book reads three strands of legal writing on contracts made by programs. One says
  the bid binds, mistakes included (Matthew Oliver; Quoine v B2C2, Singapore, 2020). One says the
  user carries the loss, with a narrow exit for a manifest error (Maarten Herbosch). One asks what
  care looks like: meeting a published standard and keeping a record. The book reads them together
  as the job the standard and margin insurance were built for, and cites Lauren Henry Scholz on
  insurance as an alternative to a person approving each deal. Not legal advice.
updated: 2026-12-13
audience: [lawyers, bidders, insurers, AI vendors, researchers]
questions:
  - Is a bid binding if an AI sent it and nobody signed it?
  - Can a bidder withdraw a bid because its bot made a mistake?
  - What did Quoine v B2C2 decide about contracts made by trading programs?
  - Does the law require a human to approve every contract an AI makes?
  - What counts as reasonable care when a firm lets an AI contract for it?
  - How does margin insurance fit the law on algorithmic contracts?
related:
  - {id: bp-autonomous-bidding, relation: supports}
  - {id: bp-stakeholder-lawyers, relation: part-of}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-crystals-and-mud, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 11, 'What a legal department needs before relying on a bot'", url: "https://books.andrecomeau.xyz/bot-procurement/the-legal-department/"}
  - {title: "Matthew Oliver, 'Contracting by Artificial Intelligence: Open Offers, Unilateral Mistakes, and Why Algorithms Are Not Agents', ANU Journal of Law and Technology 2, no. 1 (2021): 45", url: "https://anujolt.org/article/24466"}
  - {title: "Quoine Pte Ltd v. B2C2 Ltd, [2020] SGCA(I) 2, Court of Appeal of Singapore"}
  - {title: "Maarten Herbosch, Intelligent contracteren: Het precontractueel gebruik van systemen op basis van artificiële intelligentie, PhD thesis, KU Leuven, 2023; published as a book by Wolters Kluwer, 2023", url: "https://lirias.kuleuven.be/4031921"}
  - {title: "Maarten Herbosch, 'Contracting with Artificial Intelligence: A Comparative Analysis of the Intent to Contract', Rabels Zeitschrift für ausländisches und internationales Privatrecht 87, no. 4 (2023): 672"}
  - {title: "Maarten Herbosch, 'Liability for AI Agents', North Carolina Journal of Law & Technology 26, no. 3 (2025): 391"}
  - {title: "Lauren Henry Scholz, 'Algorithmic Contracts', Stanford Technology Law Review 20 (2017): 128 (insurance beside a human approval as a way to show intent to be bound, page 167)", url: "https://law.stanford.edu/wp-content/uploads/2018/03/3_SCHOLZ-FINAL_Formatted_Mar18.pdf"}
  - {title: "Carol M. Rose, 'Crystals and Mud in Property Law', Stanford Law Review 40 (1988): 577", url: "https://openyls.law.yale.edu/handle/20.500.13051/1088"}
  - {title: "R. v. Ron Engineering & Construction (Eastern) Ltd., [1981] 1 S.C.R. 111, Supreme Court of Canada (a bid, once opened, binds the bidder)"}
  - {title: "Calgary (City) v. Northern Construction Co., [1987] 2 S.C.R. 757, affirming [1986] 2 W.W.R. 426 (Alta. C.A.), Supreme Court of Canada (a bidder held to a mistaken price it disclosed before award)"}
  - {title: "Vitalik Buterin, 'Hard Fork Completed', Ethereum Foundation Blog, 20 July 2016", url: "https://blog.ethereum.org/2016/07/20/hard-fork-completed"}
book: [the-legal-department.md]
terms: [Autonomous bidding, Keyholder, Crystals and mud, Forfeiture]
---

# When a bot bids on its own: what contract law says today

> Draft. The book's reading of three strands of legal writing. None of the writers looked at construction tenders, and the fit is the book's reading of their work, not theirs. Nothing here is legal advice.

## In short

- **The bid binds.** A firm that runs a program that makes contracts is bound by its deals, the unprofitable with the profitable.
- **The user carries the loss,** with a narrow exit for a declaration that is manifestly wrong. A plausible but wrong price binds.
- **Care has a shape.** A user who meets a published standard is in principle careful, and a user who keeps no record cannot prove the system was fit for the job.
- **The book's reading:** the floor in the tool test catches the manifest errors before the bid goes in, and margin insurance is for the plausible ones that bind.
- **The person who signs today is a step on the way,** not something the law requires.

## Strand one: the bid binds

Matthew Oliver argues, in a 2021 article in the ANU Journal of Law and Technology, that a firm running a program that makes contracts has made an open offer to contract on whatever terms the program agrees. It takes the unprofitable deals with the profitable ones, and a mistake made by the program is not the kind of mistake that lets it walk away.

Singapore's highest court reached a similar result in *Quoine v B2C2* in 2020. After a glitch, two trading programs dealt at about 250 times the going rate, and the platform reversed the trades. The court held that the trades stood. Whether anyone knew of the mistake was judged by what the programmer had in mind when writing the program, and the programmer had meant no trick.

The book reads this both ways. For autonomous bidding it is good news, because a bid with no signer still counts. It is also the risk, because every error the bot makes is the bidder's. Canadian tender law already holds a human bidder to a mistaken price: the book's bibliography cites *Ron Engineering* (1981), where a bid once opened bound the bidder, and *Calgary v. Northern Construction* (1987), where a bidder was held to a mistaken price it had disclosed before award ([who is liable](bp-liability-gap.md)).

## Strand two: the user carries the loss, with a narrow exit

Maarten Herbosch, in his 2023 doctoral thesis on contracting with AI at KU Leuven, finds that today's AI makes errors a user can foresee, so the harm traces back to whoever chose to deploy it. A declaration that is manifestly wrong may still be escaped, because the other side could not in good faith believe the user meant it. The book compares this to the room Canadian law makes for an error apparent on the face of a tender. A plausible but wrong price binds.

## Strand three: what care looks like

Herbosch also finds that a user who meets a published standard or certificate is in principle careful, and that a user who keeps no record of the system's outputs and settings cannot later prove that it was fit for the job. A duty to check every output would, in his words as the book gives them, hollow out the benefits of using the system at all.

Herbosch's 2025 article in the North Carolina Journal of Law & Technology adds a measure for the harm itself. It should be judged not only against a world without the AI but against the outcomes reasonably achievable with AI systems and agents. The book calls that close to its reasonable bot, and says a published test with a known miss rate is how a court would learn what was reasonably achievable ([the standard bot](bp-reference-bot.md)).

{{cite: herbosch-achievable}}

## The three strands read together

The book reads the three strands as a description of the job the standard and margin insurance were built for:

- **The published test and the record** are what a court would look to for care. They show what the bot read and which line went wrong, so a clerical slip can be told from a pricing judgement. Where the law lets a bidder withdraw for a proven slip, as American law often does, that record is the evidence both sides would turn to ([the reading record](bp-reading-record.md)).
- **The floor in the tool test** catches the manifest errors, the ones the buyer could not rely on anyway, before the bid goes in ([the tool test](bp-tool-test.md)).
- **Margin insurance** is for the plausible errors, the ones that bind: the bid stands, and the insurer carries part of the shortfall ([margin insurance](bp-margin-insurance.md)).
- **The vendor,** which knows its bot's record best, can sell that insurance. The book says this gives the bidder what Herbosch wanted developer liability to give, without asking tort law to reach economic loss.

Because the insurance pays for errors nobody checked, nobody has to check every line. The book cites Lauren Henry Scholz, who made the same point about trading programs in 2017: a firm can show it meant to be bound by what its program does either by having a person approve each deal or by insuring the program against its own uncertainty. So the person who signs today is a step on the way, not something the law requires ([autonomous bidding](bp-autonomous-bidding.md)).

## Will the bid that binds stay binding?

In Carol Rose's terms, the bid that binds is a crystal, a hard-edged rule that says in advance where everyone stands, and her word for the opposite is mud, a standard such as "reasonable" that is settled after the fact. In her 1988 essay on property law the early mortgage was a crystal: a borrower who missed the repayment day lost the land for good. By the eighteenth century, courts of equity were giving borrowers as many as three or four extensions to pay, "even when the excuse was lame". Rose found that the move to mud tends to follow a forfeiture, a loss far out of proportion to the lapse that caused it.

The book adds a case from code. In 2016 a flaw let an attacker take about a third of the money in the DAO, an investment fund run by code on the Ethereum network, and a month later most of the network's miners ran new software that let the investors take their money back ([why not smart contracts](bp-why-not-smart-contracts.md)). A small firm held to a loss far larger than its bot's lapse is the kind of case that could soften the bid that binds.

Rose also showed insurance pushing the other way. Courts muddied land records by asking what a buyer should have known, and title insurance then, in her words, "once again makes crystals out of the recording system's mud". The book means margin insurance to do the same for a bot's bid: the bid still binds, and the insurer carries part of the loss that might otherwise move a court, at a price fixed in advance ([crystals and mud](bp-crystals-and-mud.md)).

{{cite: rose-title-insurance}}
