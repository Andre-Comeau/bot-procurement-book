---
id: bp-tenders-as-data-sources
title: "Where bids already travel as data: the source behind each fact"
type: evidence
status: draft
summary: >
  The sources behind chapter 4 of the book, fact by fact: Germany's GAEB format and the contract rules
  around it, the bid file used by 44 United States highway agencies, Austria's ÖNORM A 2063 and the
  ministry's free item texts, the standards of Norway, Switzerland, Britain and France, the 2026 test of
  AI on drawings, the German rulings on bids that shift money between items, and the two rules of
  copyright law that let a design be copied. Each source was read again on 13 December 2026 unless the
  page says otherwise. Bot Procurement is a proposal.
updated: 2026-12-13
audience: [researchers, standard writers, lawyers, reviewers, AI assistants]
questions:
  - What is the source for the claim that 44 state agencies take highway bids as a data file?
  - Where does GAEB's documentation say that its schema files may not be changed?
  - What do Germany's VOB rules say about unit prices and about describing the work?
  - What does ÖNORM A 2063 cost, and who publishes Austria's free item texts?
  - Which German court rulings let a buyer exclude a bid that shifts money between items?
  - Is the format of a data file protected by copyright?
  - How well do AI systems read construction drawings, and what is the source?
  - When was the German committee GAEB founded, and how sure is the date?
related:
  - {id: bp-tenders-as-data, relation: supports}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-why-not-change-contract-type, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 4, 'Where bids already travel as data'", url: "https://books.andrecomeau.xyz/bot-procurement/where-bids-already-travel-as-data/"}
  - {title: "Wilhelm Veenhuis, Das Freie GAEB Buch: Informationen zum Thema GAEB, Datenaustausch im Bauwesen, version 4.0, MWM Software & Beratung, 2022, page 61. Not read: the file could not be opened. Known through the German Wikipedia article 'Gemeinsamer Ausschuss Elektronik im Bauwesen'", url: "https://www.mwm.de/download/ftp/docs/Das_freie_GAEB_Buch.pdf"}
  - {title: "Austrian Standards, ÖNORM A 2063-1:2021-03-15 and ÖNORM A 2063-2:2021-03-15, Austausch von Daten in elektronischer Form für die Phasen Ausschreibung, Vergabe und Abrechnung (AVA), parts 1 and 2. A paid standard, not read"}
  - {title: "Germany, Vergabe- und Vertragshandbuch für die Baumaßnahmen des Bundes (VHB), 2017 edition, form 223, 'Aufgliederung der Einheitspreise'. Read through the Bauprofessor lexicon"}
  - {title: "Germany, Vergabe- und Vertragsordnung für Bauleistungen (VOB), part B, section 2(3). Read through the Bauprofessor lexicon"}
  - {title: "Bundesgerichtshof (Federal Court of Justice, Germany), judgment of 19 June 2018, X ZR 100/16. Known through Oskar Maria Geitel's note on Vergabeblog"}
  - {title: "Institution of Civil Engineers, Civil Engineering Standard Method of Measurement (CESMM), first edition 1976, fourth edition 2012. A paid method, not read"}
  - {title: "SAS Institute Inc. v World Programming Ltd, Case C-406/10, EU:C:2012:259, Court of Justice of the European Union, Grand Chamber, judgment of 2 May 2012. Read as quoted by the High Court of England and Wales", url: "https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX:62010CJ0406"}
  - {title: "Anglo-American Council on Productivity, Building: Report of a Visit to the U.S.A. in 1949 of a Productivity Team Representing the Building Industry, London, 1950. Not read"}
  - {title: "Texas Department of Transportation, 'Bid Tabulations', open dataset de7b-7dna, Texas Open Data Portal; full export downloaded 3 October 2026 (lettings September 2024 to October 2026)", url: "https://data.texas.gov/"}
book: [where-bids-already-travel-as-data.md]
terms: [Bill of quantities, Unit price, Lump sum]
---

# Where bids already travel as data: the source behind each fact

> Chapter 4 of the book states facts about Germany, United States highways, Austria and four other countries. This page names the source for each one and says what the source says. Every source was read again on 13 December 2026 unless the page says otherwise. Bot Procurement is a proposal.

## In short

- **What this page adds.** [Where bids already travel as data](bp-tenders-as-data.md) restates the chapter. This page gives the source behind each fact, in the chapter's order, with the words that were checked.
- **How the sources were read.** Most are the keeper's own page or document, in German or in English. Standards that are sold were not read. Their facts rest on public pages that describe them, and this page says so each time.
- **Where the sourcing is thin.** The founding year of Germany's committee rests on an encyclopedia article. The British report of 1949 was not read. The Texas comparison is the project's own work.
- **Sources kept on other pages.** The court case that opens the chapter, the trade-law rule and the studies of lump sums are on [the chapter's main page](bp-tenders-as-data.md) and on [why not change the contract type?](bp-why-not-change-contract-type.md). The sources on building models and on ISO's licence are on [standards near the tender](bp-existing-standards.md).

## Germany: the committee, the format and the contract rules

**The committee and its founding year.** The book says the committee that keeps the format, the Gemeinsamer Ausschuss Elektronik im Bauwesen (GAEB), was founded in 1966. The committee's own site gives no founding year and says only that it has worked for more than 50 years. The year comes from the German Wikipedia article on the committee, which says it has had its task since 1966 and cites page 61 of Wilhelm Veenhuis, *Das Freie GAEB Buch* (version 4.0, 2022). The file of that book could not be opened for this edition, so the year rests on the encyclopedia's reading of it.

**A file for each step, and which text binds.** The source is GAEB's own documentation of the format, the Fachdokumentation for GAEB DA XML version 3.3 (edition 2023-01). It lists an exchange phase for each step of a tender, from the quantities and the description of the work to the bid, the award and the invoice. It calls the short text of an item optional and not legally binding, and says the long text alone governs how the work is carried out. Every blank left in an item's text must carry a number of its own.

{{cite: asdata-gaeb-phases}}

{{cite: asdata-gaeb-texts}}

{{cite: asdata-gaeb-blanks}}

**Who certifies the programs.** GAEB's page on certification says a software association, the BVBS, certifies the programs that exchange the files, one software version at a time and for five years.

{{cite: standards-gaeb-cert}}

**Unit prices, and the buyer's duty to be clear.** Germany's contract rules for building work are the Vergabe- und Vertragsordnung für Bauleistungen, the VOB. Section 4 of its part A says building work is to be awarded as a rule at unit prices, and at a lump sum only in suitable cases. Section 7 says the work must be described so clearly and fully that every firm must read the description the same way and can work out its price without extensive preliminary work.

{{cite: asdata-vob-unit-prices}}

{{cite: asdata-vob-clear-description}}

## United States highways

**The 44 state agencies.** The figure is Infotech's. Infotech is the company that builds and hosts the bidding program, and its page for state agencies says its bidding service is used by 44 states.

{{cite: asdata-infotech-44-states}}

**The states' program and its retirement.** The program is AASHTOWare Project Bids. Its page carries the copyright of AASHTO, the association of the state transportation departments. The page says a bidder opens the bid file that the agency issues and enters its prices, and that the desktop component will be discontinued on 30 June 2027.

{{cite: asdata-aashtoware-retirement}}

**North Carolina.** A memorandum of 19 May 2026 from the North Carolina Department of Transportation tells bidders they can bid in a web browser, with nothing to download, starting with the letting of 1 July 2026.

{{cite: asdata-ncdot-web-bidding}}

## Austria

**The format and its price.** ÖNORM A 2063 is sold in two parts, and the standard itself was not read for this edition. In December 2026 part 1 was listed at €244.78 before tax and part 2 at €185.09, which is where the book's figure of about €430 comes from.

{{cite: asdata-onorm-price-part-1}}

{{cite: asdata-onorm-price-part-2}}

**Buying it gives no right to copy it.** Austrian Standards, which publishes the format, says on its page about rights of use that buying a standard gives no right to reproduce it, and that copies need a licence.

{{cite: asdata-austrian-standards-rights}}

**The ministry's free item texts.** The ministry is Austria's federal ministry for the economy, energy and tourism, the BMWET. Its page of standard texts offers them to the public as a free download, for building and for building services. Its page for the building texts says they are protected by copyright, that all rights lie with the ministry, and that the text may not be changed in content or sold as one's own.

{{cite: asdata-bmwet-free-texts}}

{{cite: asdata-bmwet-conditions}}

**Two price parts, and a ranking of texts.** Both points are in group 00 of the ministry's building texts, the general provisions (version 023 of 31 December 2025). Its item on variable prices sets one basis for price part 1, labour, and another for price part 2, everything else. Its second preliminary remark ranks the texts of a bill for the case where two of them contradict each other.

{{cite: asdata-bmwet-two-parts}}

{{cite: asdata-bmwet-ranking}}

## Norway, Switzerland, Britain and France

**Norway.** Standards Norway describes NS 3459:2023 as a standard for moving descriptions, price information and settlement data between programs. The standard itself was not read.

{{cite: asdata-ns-3459}}

**Switzerland.** CRB, the Swiss centre for rationalizing building, publishes the catalogue of standard items that Swiss bills are written from. Its factsheet counts about 200 chapters and more than 1.3 million standard items in three languages.

{{cite: asdata-crb-npk}}

**Britain since the 1820s.** The source is a blog post of 2016 by Gerard de Valence on the history of building procurement. It reports that a committee of Parliament found the practice of the bill of quantities well established in 1828. The post does not say who prepared the bills.

{{cite: asdata-de-valence-1828}}

**France.** The book says France has bought buildings for years from an owner's breakdown of the work. The French name for it is the décomposition du prix global et forfaitaire, the DPGF. The site marche-public.fr, by Frederic Makowski, says the buyer generally supplies its frame in the tender documents, and that it has no contractual value unless the contract says otherwise.

{{cite: asdata-makowski-dpgf}}

## Reading drawings

**The 2026 test.** The test is AECV-Bench, by Aleksei Kondratenko, Mussie Birhane, Houssame E. Hsain and Guido Maciocci (arXiv:2601.04819, 8 January 2026). Its abstract puts reading text and answering questions about documents at up to 0.95 accuracy, and counting symbols at 0.40 to 0.55. In its first table one of the systems scores 0.89 on bedrooms and 0.82 on toilets, which are usually labelled in words, and 0.39 on doors and 0.34 on windows.

{{cite: asdata-aecv-text}}

{{cite: asdata-aecv-counting}}

## Who measures

**The 1870s, and the British team of 1949.** These two facts and their sources are on [why not change the contract type?](bp-why-not-change-contract-type.md). The sources are a paper by Sara Wermiel on the rise of the general contractor, and the account of a meeting of the Royal Institution of Chartered Surveyors on 15 June 1950. The team's own report, published by the Anglo-American Council on Productivity in 1950, was not read.

## What a bill costs, and who carries its mistakes

**A tenth of the fee.** Germany's fee scale is the HOAI, the regulation on the fees of architects and engineers. Its section 34 values the work phase of preparing the award at 10 percent of the fee for a building.

{{cite: asdata-hoai-tender-share}}

**Texas.** The comparison of the quantities Texas tendered with the quantities it later paid is the project's own work, and the book prints no figures from it. The book's bibliography names the two publications it rests on, both from the Texas Department of Transportation. The quantities come from the department's Monthly Estimate Reports, one report for each contract, which give for each line the quantity bid and the quantity paid to date. The bibliography says the reports of 3,162 contracts let from September 2024 to April 2026 were downloaded on 16 October 2026. The bids come from the department's open dataset of bid tabulations on the Texas Open Data Portal, which chapter 15 of the book describes as holding every bidder's price for every line alongside the state engineers' own estimate. The comparison has not been published, and nobody outside the project has checked it.

{{cite: asdata-txdot-estimate-reports}}

**The 10 percent rule.** The rule is section 2(3) of part B of the VOB, read here through the Bauprofessor construction lexicon. The unit price holds while the quantity carried out stays within 10 percent of the quantity in the contract, and beyond that a new price is set when a party asks for one. In a judgment of 8 August 2019 (VII ZR 34/18) the Federal Court of Justice held that, unless the contract says otherwise, the new price follows the costs actually needed plus reasonable markups.

{{cite: asdata-vob-b-ten-percent}}

{{cite: asdata-bgh-2019-actual-cost}}

**The rulings back to 2004.** In a decision of 18 May 2004 (X ZB 7/04) the Federal Court of Justice held that a bidder who moves part of the price of some items onto others has not stated the prices asked for, and that such a bid is as a rule excluded. In a judgment of 19 June 2018 (X ZR 100/16) it held that a bid priced to exploit the buyer cannot be awarded the contract. The second judgment is known here through a note by Oskar Maria Geitel on Vergabeblog.

{{cite: asdata-bgh-2004-shifted-prices}}

{{cite: asdata-bgh-2018-speculation}}

**Formwork.** Germany's rules for concrete work are DIN 18331, which belongs to part C of the VOB. It is a standard that is sold, so it is not quoted here. Its section 0.5.2 lists formwork among the work measured by the square metre, and its section 3.3 leaves the choice of formwork to the contractor.

{{cite: asdata-din-18331-formwork}}

**Britain: methods priced apart.** Britain's method is the Civil Engineering Standard Method of Measurement, CESMM. The Institution of Civil Engineers says it was first introduced in 1976. The method itself was not read. That it has let tenderers add items for their own methods since that first edition comes from a teaching page of Glasgow Caledonian University.

{{cite: asdata-cesmm-1976}}

{{cite: asdata-cesmm-method-charges}}

**Germany: the confidential breakdown.** Federal buyers use form 223 of their building handbook, the VHB. The form itself was not read. The Bauprofessor lexicon says it is asked only of bidders on the shortlist, that it is not part of the contract, that its details are to be treated as confidential, and that it helps the buyer to check claims for changes.

{{cite: asdata-efb-223}}

**Austria: two parts in the bill.** The source is group 00 of the ministry's building texts, given under Austria on this page.

## Copy the design, not the file

**GAEB's documentation.** The Fachdokumentation carries the copyright notice of DIN, dated 2023, and no licence in the part that was read. It describes itself as a basis and uniform specification for developing specialist software, and its section 3.1 says the schema files may not be changed.

{{cite: asdata-gaeb-schema-rule}}

**File formats and copyright in Europe.** The case is *SAS Institute Inc. v World Programming Ltd* (C-406/10), decided by the Court of Justice of the European Union on 2 May 2012. It held that neither the functions of a computer program nor the format of its data files are protected by the copyright in the program. The judgment could not be opened for this edition. The holding is given here as the High Court of England and Wales quoted it in 2013, when the same case came back before it.

{{cite: asdata-sas-file-formats}}

**Systems and methods in the United States.** Section 102(b) of the Copyright Act says copyright in a work does not extend to any idea, procedure, process, system or method of operation.

{{cite: asdata-usc-102b}}

## What this page does not cover

The chapter's own conclusions are the book's: that several countries reaching one design is the shape of a standard waiting to be written, that the project should copy the design and not any one file, and that nobody yet publishes how far a bot that reads a tender misses. They are restated on [the chapter's main page](bp-tenders-as-data.md), and they are arguments, not facts with a source.
