---
id: bp-why-not-smart-contracts
title: "Why not run construction bids as smart contracts? Code-is-law bidding and where it breaks"
type: alternative
status: draft
summary: >
  A design of pure code would let a bot bid, bind the bid automatically and allow no appeal. The law
  already leans that way for a program's deals, as the book shows. The project's reading is that pure
  code breaks where Carol Rose says crisp rules break, after a loss far out of proportion to the lapse,
  as when the Ethereum network reversed the DAO hack in 2016. Bot Procurement, itself a proposal, keeps
  code for the facts and the trigger and leaves the payment ceiling, the sign-off and disputes to people.
updated: 2026-12-13
audience: [researchers, AI vendors, lawyers, standards bodies, insurers]
questions:
  - Why not use smart contracts or a blockchain for construction tenders?
  - Can an AI agent's construction bid be enforced automatically by code?
  - What happened when the DAO's code produced a result nobody intended?
  - Which parts of Bot Procurement could run as code?
  - Should contracts between AI agents be fully automated, with no room for error?
related:
  - {id: bp-crystals-and-mud, relation: part-of}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-bot-bids-alone-law, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 11, 'What a legal department needs before relying on a bot'", url: "https://books.andrecomeau.xyz/bot-procurement/the-legal-department/"}
  - {title: "Josh Stark, 'Atoms, Institutions, Blockchains', in The Protocol Reader (2025)"}
book: [the-legal-department.md]
terms: [Crystals and mud, Record, Trigger, Reference price, Sign-off, Margin insurance, Autonomous bidding]
---

# Why not run construction bids as smart contracts?

> The book does not discuss smart contracts by name. It gives the law's version of pure code, in which a program's deals bind, and it uses the DAO as an example of code softened after a loss. The rest of this page is the project's reading.

## In short

- **The design:** a bot bids, the bid binds by code, payment runs by code, and nobody can appeal. In Carol Rose's terms this is all crystal and no mud ([crystals and mud](bp-crystals-and-mud.md)).
- **The law already leans that way:** Matthew Oliver argues that a firm running a contracting program is bound by its deals, the unprofitable with the profitable, and Singapore's highest court let glitched trades between programs stand (the book, chapter 11).
- **Where it breaks:** a loss far out of proportion to the lapse. In 2016 a flaw let an attacker take about a third of the money in the DAO, a fund run by code on the Ethereum network, and within about a month most of the network reversed the result.
- **What scholars expect:** when code does something nobody intended, the parties or the state bring back adjudication (Werbach and Cornell). Code also drops what contracts quietly rely on: vague terms kept on purpose, terms nobody enforces, and the choice not to enforce (Levy).
- **What Bot Procurement takes from code:** the record, a chain of fingerprints that the book calls most of what a blockchain offers, and the trigger, a formula fixed on award day. What it leaves to people: the sign-off, the payment ceiling, the exclusions and disputes about the buyer's number.

## The full-crystal design, and the law that already supports it

The book's chapter 11 sets out the law's nearest version of pure code. Matthew Oliver argues that a firm running a program that makes contracts has made an open offer on whatever terms the program agrees, and takes the unprofitable deals with the profitable ones. Singapore's highest court reached a similar result in *Quoine v B2C2* in 2020. After a glitch, two trading programs dealt at about 250 times the going rate, the platform reversed the trades, and the court held that the trades stood. For autonomous bidding the book calls this good news, because a bid with no signer still counts, and also the risk, because every error the bot makes is the bidder's.

*Quoine* also shows that a court can hold a crystal when a private party has muddied it. Rose says judges lean "ever so slightly" toward mud, not always (the project's reading).

{{cite: rose-judges-lean}}

## The DAO: code softened after a loss

The DAO was a venture fund run by smart contracts on the Ethereum network. In June 2016 an attacker used a flaw in its code to take about a third of its money, as Fortune reported at the time.

{{cite: dao-hack}}

The attacker's defence was the code itself. Fortune reports an open letter attributed to the attacker arguing that the ether had been taken through a feature of the code and so had been rightfully claimed.

{{cite: dao-attacker-letter}}

The network did not accept it. About a month later the Ethereum Foundation's post "Hard Fork Completed" announced new software, run by most of the network's miners, that had moved the DAO's ether into a recovery contract already paying the fund's token holders back.

{{cite: dao-fork}}

On the project's reading this is Rose's pattern in its purest form. A crisp rule (whatever the code allows stands) met a sharp dealer and a loss out of proportion to anyone's lapse, and the community muddied it after the fact. The book uses the case in chapter 11 for that reason.

## What code leaves out

Kevin Werbach and Nicolas Cornell's "Contracts Ex Machina" argues that contract law is a remedial institution, and predicts that when a smart contract does something nobody intended, the parties or the state will bring back the machinery of adjudication. The DAO's hard fork came within about a month.

{{cite: werbach-remedial}}

Karen Levy's "Book-Smart, Not Street-Smart" names what self-executing code leaves out of how contracts work among people: terms a court would not enforce, terms left vague on purpose, and the choice not to enforce a term at all.

{{cite: levy-what-code-drops}}

Jeremy Sklaroff counts the cost of the inflexibility: smart contracts give up the open-ended language and the after-the-fact correction that ordinary contracts rely on.

{{cite: sklaroff-flexibility}}

Henry Smith's "Equity as Meta-Law" describes the safety valve that pure code lacks: equity as law about law, aimed at opportunism and opened by fraud, accident, mistake and disproportionate hardship. A bot's plausible error is a mistake, and a small firm's loss from one can be a hardship. Bot Procurement builds the valve in advance, as insurance with a formula, so a court does not have to build it after the loss (the project's reading).

{{cite: smith-safety-valve}}

Josh Stark, writing in The Protocol Reader on hardness, the capacity of a system to make something very likely to be true in the future, makes the same point about blockchains.

{{cite: reader-human-discretion}}

Stark does not treat hardness as a goal in itself, and the project reads Bot Procurement the same way: hard where a promise must hold, and adaptable around it ([ideas from The Protocol Reader](bp-protocol-ideas.md)).

{{cite: reader-hardness-tool}}

## Which parts of Bot Procurement could run as code

The table is the project's reading.

| Part | As code? | Why |
|---|---|---|
| The record: a fingerprint of every file, chained, with the latest fingerprint published daily | Yes | The book calls it most of what a blockchain offers, without the blockchain. A chain proves when something was written down, not that it was true ([the reading record](bp-reading-record.md)) |
| The reference price, fixed and fingerprinted before the bids open | Yes | Once fixed, it cannot be revised ([buyer as insurer](bp-buyer-as-insurer.md)) |
| The trigger: the bid against the reference price on award day, the first 5% kept, 80% of the rest paid | Yes | A formula on numbers fixed that day ([margin insurance](bp-margin-insurance.md)) |
| The range check before the bid goes in | Yes | Each bidder runs it privately on its own bid |
| The payment ceiling, never more than the job really lost | No | Needs the bidder's books and an audit after the job |
| The exclusions, such as changes in scope after award | No | Facts that arise after award and need someone to weigh them |
| The sign-off | No, today | A named person's judgement, and the step the book expects to fall away last ([autonomous bidding](bp-autonomous-bidding.md)) |
| Disputes over whether the buyer's number was wrong | No | An adjudicator who reads the record, within a deadline (chapter 6 of the book) |

## Aside: why crisp rules still suit a bot's check

Louis Kaplow gives the economist's version of the choice: a rule costs more to write and less to apply, so it pays for conduct that recurs often. A bot that runs the same check on every line of every tender recurs as often as conduct can, which on this reading favours crisp rules for the check (the project's reading).

{{cite: kaplow-frequency}}

Oliver Hart and John Moore's "Contracts as Reference Points" explains why a price fixed in advance can feel fair later: a contract struck in a competitive market becomes the reference point for what each side feels entitled to. An open tender is that market, which supports keeping the bid binding (the project's reading).

{{cite: hart-moore-price-first}}

## Aside: AI alignment as an incomplete contract

Dylan Hadfield-Menell and Gillian Hadfield compare aligning an AI system with what people want to writing an incomplete contract. People fill the gaps in their contracts with law and social norms, and the authors argue that AI systems will need comparable outside structures. For a bot's bid, those structures are the standard, the record and the insurance, not a better-written bot (the project's reading).

{{cite: hadfield-incomplete}}

## Reading list

| Work | How the project read it |
|---|---|
| Karen Levy, "Book-Smart, Not Street-Smart" (2017) | Through a summary of the full text, with quotes |
| Kevin Werbach and Nicolas Cornell, "Contracts Ex Machina" (2017) | Skimmed |
| Jeremy Sklaroff, "Smart Contracts and the Cost of Inflexibility" (2017) | Skimmed |
| Henry E. Smith, "Equity as Meta-Law" (2021) | Skimmed |
| Louis Kaplow, "Rules versus Standards: An Economic Analysis" (1992) | Skimmed |
| Oliver Hart and John Moore, "Contracts as Reference Points" (2006) | Skimmed |
| Dylan Hadfield-Menell and Gillian Hadfield, "Incomplete Contracting and AI Alignment" (2018) | Skimmed |
| Josh Stark, "Atoms, Institutions, Blockchains", in The Protocol Reader (2025) | In full |
| Fortune, "Blockchain-based Venture Capital Fund Hacked for $60 Million" (2016) | Read |
| Ethereum Foundation, "Hard Fork Completed" (2016) | Read |
| The Block, "Here's how Ethereum's governance was reshaped after The DAO attack" | Skimmed |
