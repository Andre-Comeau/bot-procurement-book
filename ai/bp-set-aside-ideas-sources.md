---
id: bp-set-aside-ideas-sources
title: "The ideas set aside: the source behind each fact"
type: evidence
status: draft
summary: >
  The sources behind chapter 5 of the book, fact by fact: the 2026 experiment with self-organizing teams
  of AI agents, New York's Wicks Law and the studies that disagree about what it costs, the experts' open
  letter against a legal status of electronic person, the four American states that have ruled out legal
  personhood for AI, and the 2023 court order on the token holders of a blockchain organization. Each
  source was read again on 13 December 2026. Bot Procurement is a proposal.
updated: 2026-12-13
audience: [researchers, lawyers, reviewers, AI assistants]
questions:
  - What is the s3 swarm experiment that Bot Procurement cites, and what did it find?
  - What is New York's Wicks Law, and do studies agree on what it costs?
  - Which American states have passed laws against legal personhood for AI?
  - What did the experts' open letter to the European Commission say about electronic persons?
  - What did the court decide in Sarcuni v. bZx DAO about token holders?
related:
  - {id: bp-set-aside-ideas, relation: supports}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-stakeholder-vendors, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 5, 'Bigger ideas set aside for now'", url: "https://books.andrecomeau.xyz/bot-procurement/bigger-ideas-set-aside/"}
  - {title: "Marie Boran, 'Robotics experts tell EU to stop relying on science fiction', Irish Times, 26 April 2018 (the source for the month of the open letter)"}
book: [bigger-ideas-set-aside.md, the-vendors.md]
---

# The ideas set aside: the source behind each fact

> Chapter 5 of the book sets five bigger ideas aside and states facts along the way. This page names the source for each fact and says what the source says. Every source was read again on 13 December 2026. Bot Procurement is a proposal.

## In short

- **What this page adds.** [The ideas the project set aside](bp-set-aside-ideas.md) restates the chapter. This page gives the source behind each fact, with the words that were checked.
- **The swarm experiment** is a paper posted to arXiv on 9 November 2026.
- **The studies of New York's law disagree.** One finds that requiring separate contracts raises costs by 8 percent. Another finds that projects let as several prime contracts cost about 5 percent less.
- **Four American states** have passed laws that rule out legal personhood for AI.
- **The court order on token holders** came at an early stage of the case, and the people suing were users who had lost money.

## The swarm experiment

The paper is "s3: Simple Scaling of Swarms via Cooperative Multi-agent RL" (Jha and others, arXiv:2611.08615), by Kunal Jha and eight co-authors at the University of Washington and the Allen Institute for Artificial Intelligence. It was submitted on 9 November 2026. A team is several copies of one model. No agent leads, none has a role, and there is no turn order. The whole team shares one reward, paid only when the task is solved, less a charge on everything the team writes. The abstract reports that the agents took up complementary roles without being given any, and that swarms twice the size used in training solved over 25 times more problems than the strongest method they were compared with.

{{cite: setaside-s3-design}}

The book says the charge was on every word the team used. The paper counts tokens, the pieces of words that a model writes.

## Separate trade contracts in New York

New York's law is known as the Wicks Law. Joseph Rose's article "Politics and the Wicks Law" (City Journal, Summer 1992) dates the state's first law requiring multiple contracts to 1921 and the name to a bill of 1946. When Rose wrote, the law applied to public building work over $50,000 and required separate contracts for general construction, plumbing, electrical work, and heating and ventilation. Rose reports a 1987 finding by the state's Division of the Budget that the law adds at least 20 percent to what a project costs, and notes that the law's supporters say separate contracts save money.

{{cite: setaside-wicks-rose}}

The book says the studies disagree, and two of them show how. Orley Ashenfelter, David Ashmore and Randall Filer (1997) measured the law's effect on public building in New York City and found that it raises costs by 8 percent and delays construction by more than a year. Eddy Rojas (2008) used a national sample of state projects and found that projects let as several prime contracts tend to have 5 percent lower direct costs than projects let to one prime contractor. For both papers only the abstract was read.

{{cite: setaside-wicks-ashenfelter}}

{{cite: setaside-wicks-rojas}}

## Legal personhood for robots and AI

**The open letter.** In 2017 the European Parliament asked the European Commission to consider a status of electronic persons for the most autonomous robots ([who is liable today](bp-liability-gap.md)). The experts' answer was the "Open Letter to the European Commission: Artificial Intelligence and Robotics". The open letter calls a legal personality for a robot inappropriate whatever legal model is used. It says the case for an electronic person rests on the incorrect claim that liability for damage would be impossible to prove. The letter's site gives no date. The Irish Times reported the letter on 26 April 2018.

{{cite: setaside-open-letter}}

**The state laws.** The book says several American states have since passed laws to rule personhood out, and chapter 10 says the same in other words. Writing in AI Frontiers on 1 September 2026, Heather Alexander and Lucius Caviola count four: Idaho in late 2022, North Dakota in 2023, Utah in 2024, and Tennessee.

{{cite: setaside-personhood-states}}

## The court order on token holders

The decision the book cites is *Sarcuni v. bZx DAO*, an order of 27 March 2023 of the United States District Court for the Southern District of California. The plaintiffs were users of the bZx protocol, which runs on a blockchain, and they lost about $1.7 million when it was hacked. They argued that the organization behind the protocol was a general partnership and that everyone holding its governance token was a partner. The court held that they had stated enough facts to allege such a partnership. In a general partnership every partner answers for the whole of its obligations. The court was ruling on motions to dismiss: it decided that the claim could go forward, and it did not decide that the token holders were liable.

{{cite: setaside-sarcuni-partnership}}
