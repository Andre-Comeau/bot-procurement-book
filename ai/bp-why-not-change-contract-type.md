---
id: bp-why-not-change-contract-type
title: "Why not change the contract type instead?"
type: alternative
status: outline
summary: >
  A buyer could avoid pricing changes line by line by choosing another contract type: a lump sum,
  cost plus, or progressive design-build. Each moves the risk rather than removing it. Lump sums cost
  more where quantities are uncertain; cost plus pays every cost; open books help only if someone can
  read them. The author's view that the lump sum can act as a forcing function is still to be written.
  Bot Procurement is a proposal; this module is an outline.
updated: 2026-12-13
audience: [buyers, lawyers, estimators, researchers]
questions:
  - Why not use lump-sum contracts instead of unit prices?
  - Does cost-plus contracting solve the change-pricing problem?
  - Are lump-sum contracts cheaper than unit-price contracts?
  - How do delivery methods share risk between buyer and builder?
related:
  - {id: bp-change-pricing-problem, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-tender-template, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-procurement-loop, relation: see-also}
  - {id: bp-delivery-methods, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-tenders-as-data-sources, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 3, 'Why does the hard bid survive?'", url: "https://books.andrecomeau.xyz/bot-procurement/why-does-the-hard-bid-survive/"}
  - {title: "Bolotnyy and Vasserman, Econometrica, 2023 (model of 440 Massachusetts bridge projects, 1998 to 2015)"}
  - {title: "Ellis et al., University of Florida, study of lump-sum and unit-price contracts for the Florida Department of Transportation, 2007"}
  - {title: "Constructing Excellence, 'Bid Cost Survey Blog 1: Bid Cost as % of Project Value', blog post by Philip Collard, 28 January 2016, on a MarketingWorks survey of bids made in 2014", url: "https://constructingexcellence.org.uk/4015-2/"}
  - {title: "National Bureau of Standards (United States), A Cost Analysis/Cost Synthesis System, NBS Report 9691, prepared for the Veterans Administration, about 1969", url: "https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport9691.pdf"}
  - {title: "Anglo-American Council on Productivity, Building: Report of a Visit to the U.S.A. in 1949 of a Productivity Team Representing the Building Industry, London, 1950. Not read"}
book: [why-does-the-hard-bid-survive.md, where-bids-already-travel-as-data.md]
terms: [Change (change order), Engineer's estimate]
---

# Why not change the contract type instead?

> Outline. Every contract type moves the pricing risk somewhere; none makes it disappear.

## In short

- **Lump sum** (hard bid, in design-bid-build or design-build): the price is fixed before the work is fully known, and the builder carries the risk of getting it wrong. It works when the buyer knows what it wants, how to ask for it, and what it should cost. It needs some degree of adversarial relationship.
- **Cost plus:** the builder works for the buyer and is paid its costs plus a fee. The scope and price float, and the buyer pays every cost. With a percentage fee, each extra dollar spent earns the builder a little more.
- **Progressive design-build:** the team is chosen for its qualifications, and the price is agreed with open books one package at a time. As of 2024 only sixteen US jurisdictions had a law allowing it for public roads. Open books help only if someone on the buyer's side can read them.
- **The common thread:** each type still needs someone to judge a price, at the bid or after it, which is the gap Bot Procurement addresses ([the change-pricing problem](bp-change-pricing-problem.md)).

The book's full tour of the ways to build, with its chart of who works for whom, is on [the map of delivery methods](bp-delivery-methods.md).

## What the evidence says about lump sums

- **Where quantities are uncertain, a lump sum costs more,** because each bidder carries the quantity risk and prices it like an insurer. A model of 440 Massachusetts bridge projects (1998 to 2015) estimated that asking for lump sums instead of unit prices would have raised the department's spending by 133 percent on average and 85 percent on the middle project (Bolotnyy and Vasserman, 2023).
- **On simple, well-defined work the gap shrinks and can reverse.** Florida keeps lump sums for work such as fencing, signs and resurfacing. A 2007 study of about 2,400 of its contracts found lump sums about four points dearer at award than unit-price contracts, measured against the department's estimate, and about two and a half points cheaper by the end, because they grew far less during construction.
- **Unit prices move the reading risk to the owner without removing it.** In the Massachusetts data, bidders priced higher on items whose quantities later overran, by about 0.085 percent for each 1 percent of overrun.

## Who measures: the owner or each bidder

In Germany and other countries that bid from a bill of quantities, the owner measures the design once, before the tender, and every bidder prices the same list. A North American building is bid as one lump sum, and every bidder measures the same drawings for itself, a job the trade calls the takeoff. The book dates this to the 1870s, when general contracting took hold in the United States. A British productivity team that toured the United States in 1949 found no quantity surveyors, and at a meeting of British surveyors the following year one speaker put the difference in a sentence: in America, "the contractor took the responsibility for the accuracy of the tender information".

The source for the 1870s is a paper by Sara Wermiel on two early general contractors, Norcross and Fuller. The source for the British team is the account of a meeting of the Royal Institution of Chartered Surveyors on 15 June 1950, which discussed the team's report. There M. H. Thackray said the professional quantity surveyor, as British practice knew the role, did not exist in the United States, and P. F. Barrington made the remark about the tender information. The team's own report, published by the Anglo-American Council on Productivity in 1950, was not read.

{{cite: contract-wermiel-1870s}}

{{cite: contract-rics-1950-no-surveyor}}

{{cite: contract-rics-1950-tender-information}}

Around 1969 the US National Bureau of Standards tried to put a price on the duplication. For one $5 million government office building it reckoned that the takeoffs of every general contractor, subcontractor and supplier bidding on it cost about $540,000 in all, roughly 11 percent of the building's value. It proposed giving every bidder the same quantities, and nothing seems to have come of it. The book calls the duplication the cost of the North American way and the misreadings its risk, and a bidder's bot inherits both ([the PDF zombie](bp-pdf-zombie.md)).

A bill is not free either. Someone has to measure the design before the tender, which needs a finished design and a paid measurer; Germany's fee scale gives the designer a tenth of its fee for preparing the tender, the quantities and the bill included. A 2014 survey of British contractors put the cost of preparing a bid at about 0.57 percent of the project's value, without saying whether a bill came with it, and the book notes that nobody seems to have measured what a bill saves the bidders. Germany polices the unit-price game with rules: a unit price can be reset when its quantity moves by more than 10 percent, and unless the contract says otherwise the new price follows the actual cost plus a reasonable markup, not the bid ([tenders as data in other countries](bp-existing-standards.md)).

## To write

The author's position that a lump sum can serve as a forcing function for speed ("Lump-Sum as forcing function for velocity", from the author's plan of November 2026) is not yet written out under that name. Chapter 3 of the book now closes with a related argument, that return is margin times velocity and that velocity lives in the hard-bid corner ([the map of delivery methods](bp-delivery-methods.md)). Whether that is the whole of the author's position has not been confirmed, so this page stays an outline.
