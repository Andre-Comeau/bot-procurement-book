---
id: bp-crystals-and-mud
title: "Crystals and mud: hard rules, flexible standards, and where Bot Procurement puts each"
type: reference
status: draft
summary: >
  Carol Rose's essay "Crystals and Mud in Property Law" (1988) shows the law swinging between
  hard-edged rules set in advance (crystals) and standards settled after the fact, such as
  reasonableness (mud), and finds that a loss far out of proportion to the lapse behind it is what
  pushes courts toward mud. The book uses her for the bid that binds, which a small firm's hard case
  could soften, and for margin insurance, meant to keep that rule crisp as title insurance did for land.
  The map of the proposal as crystal and mud, and most design notes here, are the project's reading.
updated: 2026-12-12
audience: [lawyers, researchers, insurers, buyers, AI vendors, standards bodies]
questions:
  - What do crystals and mud mean in law?
  - Should contracts between AI agents use hard rules or flexible standards?
  - Does Bot Procurement make construction bidding more rigid or more flexible?
  - Will courts keep holding a bidder to a price its AI got wrong?
  - How is margin insurance like title insurance?
  - Why not let a bidder pay a fixed price to withdraw a bid its bot got wrong?
  - Who decides whether a buyer's reference price was wrong?
related:
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-why-not-smart-contracts, relation: has-part}
  - {id: bp-buyer-as-insurer, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-autonomous-bidding, relation: see-also}
  - {id: bp-stakeholder-lawyers, relation: see-also}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
sources:
  - {title: "Carol M. Rose, 'Crystals and Mud in Property Law', 40 Stanford Law Review 577 (1988)", url: "https://openyls.law.yale.edu/handle/20.500.13051/1088"}
  - {title: "Bot Procurement, chapter 11, 'What a legal department needs before relying on a bot'", url: "https://books.andrecomeau.xyz/bot-procurement/06c-the-blessing-of-the-legal-department/"}
  - {title: "Bot Procurement, chapter 6, 'The buyers: more bids than they can read'", url: "https://books.andrecomeau.xyz/bot-procurement/02b-the-buyers/"}
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/09-the-protocol-that-follows/"}
book: [06c-the-blessing-of-the-legal-department.md, 02b-the-buyers.md, 09-the-protocol-that-follows.md, app-c-glossary.md]
terms: [Crystals and mud, Forfeiture, Adjudication, Margin insurance, Reference price, Reasonable bot, Patent and latent errors, Floor, Range, Record, Sign-off, Buyer as its own insurer]
---

# Crystals and mud: hard rules, flexible standards, and where Bot Procurement puts each

> An idea from property law, applied to bids priced by bots. The book uses it in chapter 11, and draws on it in chapters 6 and 16. The map of the proposal below and most of the design notes are the project's reading of Rose, not the book's text and not Rose's own claims.

## In short

- **The idea:** Carol Rose calls hard-edged rules that tell everyone in advance where they stand crystals, and standards settled after the fact, such as "reasonableness", mud. Property law has never settled on one. It swings between them.
- **What drives the swing:** forfeiture, a loss far out of proportion to the lapse behind it. Crisp rules get overloaded, careless parties lose too much, and judges, who see each case after the fact, soften the rule.
- **The way back:** contracts and statutes make things crisp again, and so can a product. Rose's example is title insurance, which made buying land crisp after courts had muddied the land records.
- **For AI bids:** in Canada the bid binds, which is a crystal. A small firm held to a loss far larger than its bot's lapse is the kind of case that could soften it (the book, chapter 11). The same happened to code in 2016, when the network that ran a fund by code reversed the code's result after a large loss.
- **Bot Procurement in these terms:** crisp at the start (the documents and the record) and crisp at the trigger (a formula fixed on award day), with judgement kept to a published range and a named signature. Margin insurance takes the relief a court might grant and prices it in advance (the project's reading, building on chapter 11).
- **What changed in the book:** chapter 6 now names construction adjudication as a quick answer to who decides whether a buyer's number was wrong, and chapter 16 lets the tolerance review come early once hard cases pile up. A priced exit for a bot's mistake was considered and set aside.

## What Rose argues

Carol Rose's essay "Crystals and Mud in Property Law" starts from rules that tell everyone exactly where they stand. Miss a payment and lose the land. Forget to record a deed and lose it to the next buyer. She calls such rules crystals. Over time courts muddy them with exceptions and second-guessing, and she calls the result mud.

{{cite: rose-crystals-defined}}

Mud is the language of standards. Rose's examples are "fairness" and "reasonableness", rules under which nobody can say exactly what they are entitled to until the consequences arrive.

{{cite: rose-reasonableness}}

The early English mortgage is her clearest crystal. Rose quotes Littleton, writing in the fifteenth century: a borrower who did not pay on the agreed day lost the land for ever. Courts of equity then muddied the rule, and by the eighteenth century they were giving borrowers several extensions to pay, even on weak excuses.

{{cite: rose-mortgage}}

Rose's central finding is that the law does not choose between the two. Crisp rules get muddied, people answer with new crisp rules in contracts and statutes, and those get muddied in turn.

{{cite: rose-oscillate}}

### What pushes a rule toward mud

Rose's answer is forfeiture. A crisp rule is attractive because its consequences are fixed, so it gets used by more people and for more purposes than it was built for. She calls that overloading, and forfeiture is its symptom.

{{cite: rose-overload}}

The loss itself is what moves a court. Rose finds that a party losing far more than its lapse deserves is what shows a simple rule to be a trap, and such a loss can only be seen after the fact.

{{cite: rose-forfeiture}}

Rose gives the story two characters: the careless party who loses too much, and the sharp dealer who goes looking for such parties. Both have counterparts in bidding with bots: the firm that lets a bot bid unchecked, and the rival or attacker that studies the bot's blind spots (the project's reading).

{{cite: rose-fools}}

Judges stand where the forfeiture is visible. Rose finds that they lean toward mud to spare the careless, while legislatures, like parties writing contracts, lean toward crystal.

{{cite: rose-judges-lean}}

### The way back to crystal

A product can turn mud back into crystal. Once courts began asking what a buyer of land should have known, Rose writes, a title came to be judged by whether it was open to reasonable doubt, and title insurance grew up to carry that doubt for buyers.

{{cite: rose-title-insurance}}

### Both kinds of rule are answers to strangers

Rose ties both kinds of rule to dealings between strangers. Crisp rules stand in for the trust strangers lack before a deal, and muddy ones for the adjustments partners would have made after it. Between parties with a lasting tie, the two blur together.

{{cite: rose-strangers}}

{{cite: rose-long-tie}}

## How the book uses it

The book uses Rose in chapter 11, in its section on a bot that bids on its own. In her terms the bid that binds is a crystal, and a small firm held to a loss far larger than its bot's lapse is the kind of case that could soften it. The book also says margin insurance is meant to do for a bot's bid what title insurance did for land. The bid still binds, and the insurer carries part of the loss that might otherwise move a court, at a price fixed in advance ([margin insurance](bp-margin-insurance.md)).

The book's example from code is the DAO, a venture fund run by smart contracts on the Ethereum network. In June 2016 an attacker used a flaw in its code to take about a third of its money, as Fortune reported at the time.

{{cite: dao-hack}}

About a month later the Ethereum Foundation's post "Hard Fork Completed" announced that new software, run by most of the network's miners, had moved the DAO's ether into a recovery contract that was already paying the fund's token holders back.

{{cite: dao-fork}}

The longer case against bidding by self-executing code is on its own page ([why not smart contracts](bp-why-not-smart-contracts.md)).

## Bot Procurement, piece by piece

The table is the project's reading. It places each part of the proposal on Rose's map.

| Part | Crystal or mud | Why |
|---|---|---|
| The documents standard: the template beside the PDF, with a rule for which copy governs | Crystal | Says in advance which words count ([tender template](bp-tender-template.md)) |
| The record: fingerprinted inputs and a time-stamped estimate file | Crystal | Fixes the facts before anyone argues about them ([the reading record](bp-reading-record.md)) |
| The trigger: the bid against the reference price on award day, the first 5% kept by the bidder, 80% of the rest paid | Crystal | A formula, fixed that day; prices that move later stay with the bidder |
| The floor (the Model's lowest price) and the policy's range edge (a bid more than 15% below the reference price is not covered) | Crystal | Bright lines for errors that could be seen before the bid went in |
| The tool test's published range for a reasonable bot | Mud, made reproducible | "Reasonable" stays a standard, but anyone can rerun the standard bot and see the range ([the tool test](bp-tool-test.md)) |
| The sign-off | Mud with a crisp form | A named person's judgement, recorded against a checklist ([the sign-off](bp-sign-off.md)) |
| The payment ceiling, never more than the job really lost, checked against the bidder's books | Mud | Settled after the job, from the bidder's records |
| The alternative trigger, an average margin across many jobs | Muddier | A judgement over many jobs about when the software is in default |
| The buyer standing behind its number | Mud held inside crystal | "Wrong number or bad work?" is decided after a loss, under a rule fixed before the bids open ([buyer as insurer](bp-buyer-as-insurer.md)) |
| Today's law on a mistaken bid | Crystal in Canada, mud in the United States | In *Ron Engineering* the Supreme Court of Canada said the parties' rights had "crystallized"; American law often lets a proven clerical slip be withdrawn ([the liability gap](bp-liability-gap.md)) |

{{cite: liability-bid-binds}}

The shape is crisp at both ends, with the judgement squeezed into a published range and a named signature. Next to a design of pure code, the proposal adds one thing that looks like mud: relief for a loss out of proportion to the lapse. It delivers that relief in crisp form, priced before the bid and paid by formula (the project's reading).

## Where the mud goes

**Relief from forfeiture, priced in advance.** Judges muddy a rule to spare a party a loss out of proportion to its lapse. Margin insurance pays part of that loss by formula, so a bidder held to its bot's plausible error is not left with all of it, and a court has less reason to soften the bid that binds (the book, chapter 11). The policy's terms also fit Rose's note on remedies: courts accept a remedy matched to the fault and refuse one that is not, as contract law accepts liquidated damages and refuses penalties. The bidder keeps the first 5 percent of the contract price, and the policy pays 80 percent of the gap beyond it, never more than the job really lost. That ties the payment to the bot's share of the loss (the project's reading).

{{cite: rose-remedy-fault}}

**A quick referee for what is left.** "Wrong number or bad work?" stays a question for after the loss. Chapter 6 of the book now points to construction adjudication for it. Ontario's Construction Act has let either party to a construction contract send a payment dispute to an adjudicator since 2019, the adjudicator decides within 30 days of receiving the documents, and the parties can agree to send other disputes the same way. The details, and the United Kingdom's 28-day version, are with the buyer's promise ([buyer as insurer](bp-buyer-as-insurer.md)).

{{cite: ontario-adjudication-time}}

In Rose's terms, adjudication is mud with a deadline: a judgement after the fact, made quickly by someone who reads the file, and binding only until a court says otherwise (the project's reading).

## What Rose predicts for bots that bid

These are the project's reading, except the first, which is the book's.

1. **The bid that binds will meet its hard case.** A firm that let a bot bid unchecked and lost its margin on a plausible error is the forfeiture Rose describes (the book, chapter 11). Canada is the likeliest place, because there the bid binds even when the bidder reports its error before award ([the liability gap](bp-liability-gap.md)).
2. **The patent-error rule will bite harder, then soften.** The book says that once a reasonable bidder's bot would have found an error, the error is patent, and the old duty "simply bites harder" (chapter 16). A small bidder with no bot, held to an error only a bot would find, is the sympathetic case. The buyer's own reading of its documents before issue, the first stage the book sets out for designers, takes most of the sting out, because an error fixed by addendum catches nobody ([stakeholders: designers](bp-stakeholder-designers.md)).
3. **Cheap bids overload the old crisp rules.** The rule that the lowest valid bid wins worked when a bid was costly to prepare. A flood of AI-written bids stretches it past what it was built for, which is Rose's overload ([the tender as interface](bp-tender-as-interface.md)).
4. **Judges will lean to mud, and contracts will lean back.** So the crisp parts of the proposal belong in documents a court reads as written: the template's rule for which copy governs, the policy's trigger and the buyer's adjudication clause.
5. **Repeat players need less of either.** Rose finds that both kinds of rule matter most between strangers. Long records turn strangers into repeat players: a score for each frozen bot version, the record of each reading, and an insurer's claims history for each bidder. Gilson, Sabel and Scott describe contracts that braid the two, with courts enforcing the process terms lightly and trust carrying the rest. A firm's costs would still never reach a rival.

{{cite: braiding-process}}

## What the project changed, and what it set aside

- **Adopted in the book (December 2026):** the Rose passage and the DAO in chapter 11; construction adjudication as the answer to "who decides" in chapter 6; an early review of the tool test's tolerance once enough hard cases are on record, in chapter 16 ([the tool test](bp-tool-test.md)).
- **Already in the book:** the buyer's own reading of its documents before issue (chapter 9).
- **The project's reading, not in the book:** a count of hard cases kept beside the record, the repeat-player records above, and the map on this page.
- **Considered and set aside:** a priced exit, which would let a bidder withdraw before award a bid the record shows to be a bot's error, at a fixed cost such as its bid security. Rose's note on remedies points that way, but the project set it aside. Canadian courts hold a bidder to its bid even when it reports an honest error before award (*Ron Engineering*, and *Calgary v. Northern Construction*), so a published exit would change Canadian tendering, not just a pilot's terms. A fixed exit price is also an option: a bidder could bid low and walk away once the opened bids show how much it left on the table. Withdrawals could also be coordinated, so that a partner's higher bid wins. And the design already has a home for each kind of error: the floor and the range edge catch the manifest ones before the bid goes in, and margin insurance pays part of the plausible ones.

## Reading list

The works on code, contracts and rules that the project read beside Rose are listed with [why not smart contracts](bp-why-not-smart-contracts.md).

| Work | How the project read it |
|---|---|
| Carol M. Rose, "Crystals and Mud in Property Law", 40 Stanford Law Review 577 (1988) | In full |
| Ronald Gilson, Charles Sabel and Robert Scott, "Braiding" (2010) | Skimmed |
| Anthony Casey and Anthony Niblett, "The Death of Rules and Standards" (2017) | Not read. Known only through an interview with one author: machines could issue rules tailored to each case, which the authors call micro-directives |
| Richard Lazarus, "Crystals and Mud in Nature", and Michael Heller, "The Rose Theorem?" (2006) | Opening pages only |
| Stewart Macaulay, "Non-Contractual Relations in Business" (1963) | Not read; known through Rose |
