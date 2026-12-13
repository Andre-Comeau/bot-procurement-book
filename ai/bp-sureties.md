---
id: bp-sureties
title: "Sureties and AI construction pricing: where a price check helps a bonding company, and where it does not"
type: stakeholder
status: draft
summary: >
  Construction sureties guarantee the builder, not the price, and recover their losses from the
  contractor's owners, so they lose money mainly when firms grow too fast, not when a bid is a little
  low. The project's view is that a price check adds little to what sureties already do with the bid
  spread; its one standing use case, a proposal, is the US Small Business Administration's surety bond
  guarantee program, which could ask for a recorded check on the small contractors' bids it backs.
updated: 2026-12-13
audience: [sureties, insurers, buyers, bidders, researchers]
questions:
  - What does a construction surety do with a bid price?
  - What is a bid spread letter?
  - Would an AI price check help a contractor get bonded?
  - What does a surety gain from a bidder's reading record?
  - Why do sureties lose money on construction bonds?
  - How could the SBA Surety Bond Guarantee Program use a standard price check?
  - Does a surety side with the buyer or the bidder in a bid mistake dispute?
  - Can a bidder withdraw a bid that its AI priced too low?
  - What happens to the bid bond when a bidder refuses to sign at its bot's price?
related:
  - {id: bp-stakeholder-insurers, relation: part-of}
  - {id: bp-estimate-accuracy, relation: see-also}
  - {id: bp-stakeholder-bidders, relation: see-also}
  - {id: bp-margin-insurance, relation: contrasts}
  - {id: bp-who-to-talk-to-first, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 12, 'The insurers: a pilot, then a standard'", url: "https://books.andrecomeau.xyz/bot-procurement/the-insurers/"}
  - {title: "Surety & Fidelity Association of America, Surety Results 2023Y (preliminary)", url: "https://mbasurety.com/wp-content/uploads/2024/04/SFAA-Surety-Results_2023Y.pdf"}
  - {title: "AM Best special report on US surety, 19 January 2026 (summary)", url: "https://www.businesswire.com/news/home/20260119512086/en/"}
  - {title: "Old Republic Surety, Can you explain your bid spread?", url: "https://orsurety.com/blog/can-you-explain-your-bid-spread"}
  - {title: "Surety Information Office, Modern Contractor Solutions, October 2007 (SFAA review of 86 claims)", url: "https://suretyinfo.org/pdf/WhyContractorsFailMCS.pdf"}
  - {title: "Congressional Research Service, SBA Surety Bond Guarantee Program, R42037, updated 18 July 2025", url: "https://www.everycrsreport.com/reports/R42037.html"}
  - {title: "US Small Business Administration, news release 26-20, 13 January 2026 (FY2025 results)", url: "https://legacy.sba.gov/article/2026/01/13/growth-demand-manufacturing-drives-record-surety-bond-guarantees-fy25"}
book: [the-insurers.md, the-bidders.md, insuring-the-bidders-margin.md]
terms: [Surety, Bid spread]
---

# Sureties and AI construction pricing: where a price check helps a bonding company, and where it does not

> A surety underwrites the firm, not the price. Bot Procurement is a proposal; its test has not been run.

## In short

- **What a surety is:** a bonding company, a company that guarantees a builder's promise to a buyer, through a bid bond and then performance and payment bonds. Surety is the industry's own word; the rest of the book says bonding company, and chapter 12 uses surety in the section it writes for them. On most public work in North America a bidder needs a surety's bond to bid and another to sign the contract, and if the builder fails, the surety pays to finish the job. The book says sureties have stood behind construction bids longer than anyone, though what they guarantee is the builder, not the price.
- **Closer to a lender than to an insurer:** the contractor and usually its owners sign an indemnity agreement to repay any loss, so the surety pays only when the firm cannot. It underwrites the firm and not the price: its character, its capacity to do the work and its capital.
- **How well that works:** in 2023 US sureties wrote about $9.5 billion of premium with a direct loss ratio of 22.2 percent (SFAA, all surety lines, preliminary), which the book puts as about 22 cents in losses for each dollar of premium earned. Underwriting profit has exceeded $2 billion a year from 2022 to 2024 (AM Best).
- **What they do with a price:** after the bids open, one large surety asks its contractor for a letter when the next bid is more than 10 percent higher, with five questions (comfort with the bid, anything omitted, arithmetic errors, expected profit, the engineer's estimate). Over time, sureties track a contractor's bids for patterns, such as a firm that keeps underbidding, and when a pattern shows they ask for more frequent reports on the work in progress.
- **How often the letter would go out:** on about one highway contract in three. The project's count found the second-lowest bid more than 10 percent above the low bid on 33 percent of Texas contracts (2017 to 2024) and 35 percent of California contracts (2000 to 2008).
- **Where a check adds little:** the spread questions are already answered. Estimating software does the arithmetic, bid-levelling tools look for gaps in scope, bid-history services give the comparison, and the spread itself is, in the book's words, the market's own free second opinion. The biggest surety losses come from growth, not estimating (the project's view).
- **The use case that stands, a proposal:** the SBA Surety Bond Guarantee Program, which guarantees 80 to 90 percent of a surety's loss on small contractors' bonds (contracts up to $9 million, $14 million on some federal work) and backed $10.6 billion of contract value in fiscal 2025, could ask for a recorded check with each guaranteed bid or charge less for checked bids, and so back more small firms for the same risk.

## Why sureties lose money

In a Surety & Fidelity Association of America review of 86 claims (reported 2007), unrealistic growth was the leading factor (37 percent), including big jumps in the size of single jobs, followed by performance problems (36 percent). Estimating sat inside accounting problems (29 percent), with "bidding jobs too low" named as a warning sign. A better price does not give a firm the supervisors, managers and accountants a bigger job needs. An ambitious smaller firm stretching to a bigger job is the exception worth naming, but the surety's structural reasons for refusing still stand ([bidders](bp-stakeholder-bidders.md)).

## Slip or bet: whose side is the surety on?

In a dispute over whether a low bid was a clerical slip or a deliberate bet, the surety stands with its contractor: if the bidder proves a slip, the surety is released from the bid bond too (for example *Olympus Painting v. West Virginia DOT*, West Virginia Intermediate Court of Appeals, 2025, not final). A record that tells slips from bets protects the buyer. For the surety its use comes earlier: knowing quickly whether to back the bidder's claim or to prepare for a losing job.

A bot's wrong price is neither a slip nor a bet. It is an error of judgment: nothing was miscopied, and nobody meant to bid low. The bot read the documents and the market and came out with a price that looked reasonable and was wrong. The book says American courts rarely excuse such an error and Canadian courts hold a bidder to it, and that it is the loss [margin insurance](bp-margin-insurance.md) is there to carry.

California's Public Contract Code draws the line in a statute. A bidder that asks a court to be relieved of its bid must show, among other things, that the mistake was made in filling out the bid and was not an error in judgment.

{{cite: sureties-judgment-california}}

In Canada the bid binds even when the mistake was a slip in the bidder's own calculation ([the liability gap](bp-liability-gap.md)). So the bot's typical failure, a price that is plausible and wrong, falls where the mistake rules of neither country reach it. The bidder carries it, and the project found no insurer offering insurance for a bot's construction pricing errors.

## After the bids open: two ways out, and both cost money

The book's insurance chapter says the check has to come before the bid is sealed. Before that, a wrong price costs nothing to change. Once the bids are opened, a bidder whose bot priced the job far too low has two ways out.

- **Build the job at a loss.** The bid stands, and the shortfall is the bidder's.
- **Refuse to sign and forfeit the bid bond.** The bid bond is the guarantee that the low bidder will sign at its price. The bonding company usually pays the owner the gap to the next bid, up to the amount of the bond, and then collects that sum from the bidder under the indemnity agreement. The forfeit is the bidder's own loss, not the bonding company's.

On a bid that is far enough off, losing the bond is the cheaper of the two. That is why the proposal sends a bot's price that sits more than 15 percent below the reference price back to a person before the bid goes in ([margin insurance](bp-margin-insurance.md)). The policy pays part of a loss afterwards. The check is the only step that can stop the loss, and it works only before the bid is sealed.

## The SBA program as a buyer of the check

The Congressional Research Service sets out the program's terms in a report updated in July 2025: contracts of up to $9 million, or $14 million on federal work where a contracting officer certifies the need, with 80 to 90 percent of the surety's loss covered on a default.

{{cite: sureties-sba-terms}}

The US Small Business Administration reported in January 2026 that fiscal 2025 was the program's largest year, with $10.6 billion in guarantees for more than 2,200 small businesses.

{{cite: sureties-sba-fy2025}}

Here the buyer of a check would be the agency, not the surety. How much risk it removes depends on how many of the program's claims start with an underpriced bid. The program does not publish claims by cause; the newest public loss figures found are from the US Government Accountability Office for bonds issued in fiscal 1991 to 1993.

## The question the project asks sureties

The book calls its ask for sureties narrow: what would a bid file need to show for a reading like this to count in your review of a bid?

## Aside: how often prices run low

The base rates behind the spread letter, and what they do and do not say about losses, are in [how accurate construction estimates are](bp-estimate-accuracy.md).
