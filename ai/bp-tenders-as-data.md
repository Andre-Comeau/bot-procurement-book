---
id: bp-tenders-as-data
title: "Where bids already travel as data: Germany, United States highways and Austria"
type: evidence
status: draft
summary: >
  Chapter 4 of the book visits three places where a construction bid is already a data file: Germany
  (GAEB), United States highway work (a bid file shared by 44 state agencies) and Austria (ÖNORM A
  2063). All three share one design: the owner measures the work, the bid is a file, and the bidder
  fills in prices. The chapter says what a bill of quantities costs, who carries its mistakes, why the
  project should copy the design and not any one file, and what none of the three has: a published
  figure for how far a bot that reads the tender misses. Bot Procurement is a proposal.
updated: 2026-12-13
audience: [standard writers, buyers, bidders, AI vendors, lawyers, researchers]
questions:
  - In which countries are construction bids already submitted as data files?
  - How does a GAEB tender file work?
  - How do United States highway agencies take bids as data?
  - What is ÖNORM A 2063, and what does it cost?
  - Why does it matter to an AI estimator that the owner measures the quantities?
  - Can an AI read construction drawings accurately?
  - Can a new open standard copy the GAEB or ÖNORM format?
  - Could a building model replace the bill of quantities?
  - Can a public buyer require bids in a particular file format?
related:
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-tender-template, relation: supports}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
  - {id: bp-why-not-existing-software, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
  - {id: bp-stakeholder-designers, relation: see-also}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-tenders-as-data-sources, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 4, 'Where bids already travel as data'", url: "https://books.andrecomeau.xyz/bot-procurement/where-bids-already-travel-as-data/"}
  - {title: "Bundesgerichtshof (Federal Court of Justice, Germany), judgment of 16 May 2023, XIII ZR 14/21. The book knows it through Hermann Summa, 'Der BGH: schlecht in Form', Vergabeblog, 4 December 2023", url: "https://vergabeblog.de/2023-12-04/der-bgh-schlecht-in-form-bgh-urt-v-16-05-2023-xiii-zr-14-21/"}
  - {title: "Oberlandesgericht Köln (Higher Regional Court of Cologne), judgment of 7 February 2024, 11 U 118/20. The book knows it through Heuking, 'Leistungsverzeichnisse nur im geforderten Dateiformat', 11 December 2024", url: "https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/leistungsverzeichnisse-nur-im-geforderten-dateiformat.html"}
  - {title: "World Trade Organization, Agreement on Government Procurement, as revised in 2012 (in force 2014), Articles IV, VIII and IX"}
  - {title: "European Union, Directive 2014/24/EU on public procurement, Articles 22, 58 and 69 (electronic tools that are generally available)"}
  - {title: "Bolotnyy and Vasserman, 'Scaling Auctions as Insurance: A Case Study in Infrastructure Procurement', Econometrica 91, no. 4 (2023): 1205 to 1259", url: "https://doi.org/10.3982/ECTA17673"}
  - {title: "Ellis, Pyeon, Herbsman, Minchin and Molenaar, Evaluation of Alternative Contracting Techniques on FDOT Construction Projects, final report to the Florida Department of Transportation, contract BDC51, July 2007 (tables 3-2 and 3-4)", url: "https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bdc51-rpt.pdf"}
  - {title: "Constructing Excellence, 'Bid Cost Survey Blog 1: Bid Cost as % of Project Value', blog post by Philip Collard, 28 January 2016, on a MarketingWorks survey of bids made in 2014", url: "https://constructingexcellence.org.uk/4015-2/"}
  - {title: "National Bureau of Standards (United States), A Cost Analysis/Cost Synthesis System, NBS Report 9691, prepared for the Veterans Administration, about 1969", url: "https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport9691.pdf"}
book: [where-bids-already-travel-as-data.md]
terms: [Bill of quantities, Unit price, Lump sum, Template]
allow_words: [certified]
---

# Where bids already travel as data: Germany, United States highways and Austria

> Draft. Chapter 4 of the book, restated. The source behind each fact, with the words that were checked, is on [a page of its own](bp-tenders-as-data-sources.md).

## In short

- **Three keepers, one design.** In Germany, on United States highways and in Austria, the owner measures the work, the bid is a file, and the bidder's job is to fill in the prices.
- **Why it matters for bots.** With the owner's quantities in a file, a bot reads words and numbers, which today's AI does well, and never has to count a door on a drawing, which it does badly.
- **A bill is not free.** Someone measures the design before the tender, the owner carries the measuring mistakes, and bidders price the mistakes they can see.
- **Copy the design, not the file.** None of the three formats can simply be republished in an open standard. What they share can be written down afresh.
- **What none of them has.** No system publishes how far a bot's prices miss, measured the same way for every bot.

## The bid that lost to a file format

The chapter opens in Germany. In March 2019 a construction firm sent in the cheapest bid for a public contract and lost it over a file. The buyer had asked for the priced bill of quantities, the itemized list of the work with a price on every line, as a data file in the format German tendering software reads. The firm sent PDFs. The buyer excluded the bid, the firm went to court, and the case reached the Federal Court of Justice. In its judgment of 16 May 2023 that court held that the electronic means a buyer asks for are part of a bid's form, as much as a signature is, and that a bid which ignores them must be excluded. It sent the case back to Cologne, where the Higher Regional Court found the exclusion lawful on 7 February 2024. The cheapest bid stayed out.

The book grants that a North American reader may find this harsh. In North America a bid is a price on a form, and the drawings are PDFs that every bidder measures for itself. But in Germany the bid has been data for decades, and a bid that arrives as a printed table, however neat, cannot go through the same machinery as the others ([the PDF zombie](bp-pdf-zombie.md)).

## Three keepers, one design

**Germany: GAEB.** The format is named after the joint committee that keeps it, founded in 1966. It has a file for each step of a tender: the description of the work, the invitation to tender, the bid, an alternative bid, the award, and on through the measured quantities to the final invoice. The buyer writes the bill item by item, with a long text that binds and a short text that does not, and puts its own quantity on every line. The bidder's program fills in the prices and the blanks the buyer left. Each blank is numbered so that it comes back in the right place. Competing programs read and write the format, and a software association certifies them. German contract rules make unit prices against the buyer's quantities the normal contract. They also put the burden of clarity on the buyer: the work must be described so that every firm reads it the same way and can price it without extensive preparation.

**United States highways.** Each state transportation agency measures its own designs and issues a list of pay items with quantities, and bidders return unit prices. For the tenders of 44 state agencies that list arrives as a data file. The bidder opens it in a free program, types in its prices, signs with a digital ID and submits. An addendum arrives as a new version of the same file. The states own the program together through their national association, and a private company builds and hosts it. Only the drawings and the specifications are still read as pages. The file itself is changing: North Carolina has taken highway bids through a web page since July 2026, and the desktop program is due to retire in June 2027. The book says American highways have worked this way for most of the life of the internet.

**Austria: ÖNORM A 2063.** The book calls Austria Germany's sibling with one thing reversed. The format is a national standard, and reading it costs about €430 for its two parts. The words that go in it are free: the federal ministry publishes standard item texts for building and for building services, free to download. A bill built on the ministry's texts prices each item twice, once for labour and once for everything else, and each part is adjusted for inflation on its own. Every such bill also ranks its own texts, so that when two disagree everyone knows which one wins.

| | Germany | United States highways | Austria |
|---|---|---|---|
| The format | GAEB, kept by a public committee | The bid file of one shared program, owned by the states' association | ÖNORM A 2063, a national standard |
| The item texts | Licensed | Each state's own, free | The ministry's, free |
| Who measures | The owner | The owner | The owner |
| What a bidder needs | Any certified program | The states' free program, moving to a web page | Any program that supports the standard |

Norway and Switzerland run the same idea under standards of their own, and Britain has priced buildings from a bill of quantities drawn up for the owner since at least the 1820s. The book's reading: when several countries reach the same answer by different roads, that is the shape of a standard waiting to be written down, not a German habit.

## Why the owner measures

Every system in the table shares one rule, and the book says it matters more for bots than anything in the file: the owner measures. Someone counts the doors, the cubic metres and the tonnes once, and every bidder prices the same list. That turns the bidder's job from reading pictures into reading words and numbers.

The book gives a measure of the difference. On a 2026 test built from architectural and engineering drawings, the best AI systems answered about 95 percent of the questions about the text on a sheet correctly, and counted symbols right only 40 to 55 percent of the time. They found the bedrooms and the toilets, which come with labels, and miscounted most of the doors, which do not. With a bill, a bot never has to count a door.

The drawings keep their engineering role, as the instrument the engineer seals and the builder builds from, and people read them as they always have. The project's estimator is to work this way, from the owner's quantities, and may still read the drawings and specifications for what sets a job apart ([the estimator](bp-estimator.md)). The North American habit of having every bidder measure the drawings, and the 1969 estimate of what that duplication costs, are on [why not change the contract type?](bp-why-not-change-contract-type.md).

## What a bill costs, and who carries its mistakes

A bill needs a finished design and a paid measurer. Germany's fee scale gives the designer a tenth of its fee for preparing the tender, the quantities and the bill included. The book says what the owner buys with that tenth shows up at both ends of the job. The evidence from Massachusetts bridges (Bolotnyy and Vasserman, 2023), from about 2,400 Florida contracts (Ellis and others, 2007) and from a 2014 British survey of what a bid costs to prepare is set out on [why not change the contract type?](bp-why-not-change-contract-type.md). The book adds that nobody seems to have measured what a bill saves the bidders, and calls that a strange gap in an industry that measures everything else.

A bill moves the reading risk to the owner without removing it, and bidders notice. In the Massachusetts study, bidders priced higher on items whose quantities later overran. Texas shows the same habit from the other side. The state publishes the quantity it tendered on each line of its highway contracts and the quantity it later paid. On the lines where it ended up paying for far less than it had asked bidders to price, every bidder had priced the line cheap, well under the state's own estimate. In the book's words, at least some of the overstated quantities were visible to the market: "They were priced, and they were not reported."

Germany polices that game with rules. A unit price can be reset when its quantity moves by more than 10 percent, and unless the contract says otherwise the new price follows the actual cost plus a reasonable markup, not the bid. A bid that shifts money between items, or prices an item to exploit the buyer, can be excluded, under a line of rulings that the book traces back to 2004. The owner pays for its own measuring mistakes, and the rules try to stop it paying for them twice.

**The bidder's method.** A bill fixes the unit, but the bidder's method sets the cost. The book's example is formwork, the moulds that concrete is poured into. Germany's rules for concrete work measure formwork by the square metre and leave the choice of formwork to the contractor, and a rate built on reusing one set of forms twenty times is the wrong rate for one extra wall. Three countries have three answers:

- **Britain:** its method of measurement for civil engineering has let bidders price their methods as separate items, apart from the quantities, since 1976.
- **Germany:** federal buyers ask the leading bidders for a breakdown of each unit price, kept confidential and outside the contract, and use it to price changes.
- **Austria:** bills split each unit price into labour and other costs in the bill itself.

For a bot any of the three is cheap, because a bidder's bot can explain its price at almost no cost. The book leaves open whether bidders will want it to.

## Copy the design, not the file

The book says GAEB's design is the right one, with decades of German tendering behind it, and that its file is not the project's to adopt:

- **GAEB's documentation** is a free download, published in its own words as the basis for developing software. It carries the copyright of DIN, the German standards body, and no licence, and its one rule about the schema files is that they "may not be changed".
- **Austria's format** costs about €430, and buying it gives no right to copy it. Its item texts are free to use, but not to change or to sell.
- **The American file** belongs to one program that the states license.

None of these can simply be republished as part of an open standard. What does travel is a design. The book cites two rules of law: in 2012 the Court of Justice of the European Union held that the format of data files is not protected by the copyright in a program, and American law has long excluded any "system" or "method of operation" from copyright. So the project can take what the three versions share and write it down in its own words as an open format. They share four things:

1. the owner's quantities;
2. a fixed list of lines with numbered blanks for the prices;
3. a new version of the file for every addendum;
4. a rule for which text binds.

From Germany and Austria the project can add a file for each step and the links into the design model. It can then publish a mapping to each version, so that a German, Austrian or American buyer could issue the open file without changing what its bidders already know ([the tender template](bp-tender-template.md)).

**Trade law** adds the rule the German case turned on. When a public tender runs electronically, the Agreement on Government Procurement of the World Trade Organization (WTO), which binds Canada, the United States and the European Union, requires the buyer to use systems and software that are generally available. German tender law carries the same rule by way of the European Union's procurement directive. The Cologne court found that the buyer could insist on its file because the format and the programs to fill it in were generally available, and because it offered bidders a free program to send their bids. The book's conclusion: a free, open format is the safest ground a buyer can stand on, and a paid one needs a free road beside it.

## When the bill itself becomes the zombie

The book expects the hand-typed bill to become a zombie in its turn, once bots can count a building model under published rules, and proposes a test on which the list for any kind of work can retire. That argument, with the layered format for building models it rests on, is on [standards near the tender](bp-existing-standards.md#when-the-bill-itself-becomes-the-zombie).

## What none of them has

Germany certifies the programs that write its files, and 16 American states are paying to certify the programs that read and write design models. Nobody checks the bot that reads the tender. No system publishes how far a bot's prices miss, measured the same way for every bot, and that is the number a buyer, a bidder or an insurer would need before relying on one. Measuring it is the job of the proposed [tool test](bp-tool-test.md). The same gap is the book's short answer to [why not use the tools that already exist](bp-why-not-existing-software.md).

The book adds that the checking need not be invented: a standards body could hold the standard and accredited auditors could certify the bots, provided the format and the test stay free and open ([standards near the tender](bp-existing-standards.md#two-ways-standards-get-made)).

For North American buildings all of this starts a step further back. There is no owner's bill to put in a file, and each bidder still measures the drawings for itself, with a bot or without one. The smallest step is an owner's breakdown of the work, generated from the model where there is one and issued for information. The bidder keeps the lump sum and its risk but prices a list instead of a picture. The book says France has bought buildings that way for years, and that this is where the project's tender template begins. In its words: "A highway job doesn't need a second bid file. A building still needs its first."
