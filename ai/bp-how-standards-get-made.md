---
id: bp-how-standards-get-made
title: "How standards get made: Dudley's rails, two paths, and why the project builds its tool first"
type: history
status: draft
summary: >
  Chapter 16 of the book grounds its plan in the history of standards. A railroad chemist, Charles
  Dudley, measured what his company was buying, met the sellers' resistance, and helped found the body
  now called ASTM, where buyers and sellers write the test together. David Lang's essay "Standards Make
  the World" describes two paths to a standard, the formal committee and "rough consensus and running
  code". The book takes the second: working parts first, an existing standards body after.
updated: 2026-12-13
audience: [everyone, standards bodies, buyers, researchers, AI vendors]
questions:
  - How do standards actually get made, and who makes them?
  - Who was Charles Dudley, and what does ASTM's founding have to do with AI in construction bidding?
  - Why is the project building an estimator before it writes a standard?
  - What does "rough consensus and running code" mean for a construction standard?
  - How long does a new standard take to be adopted?
related:
  - {id: bp-standards-map, relation: supports}
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-existing-standards, relation: see-also}
  - {id: bp-tool-test, relation: see-also}
  - {id: bp-sign-off, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-pdf-zombie, relation: see-also}
  - {id: bp-reading-list, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 16, 'Three standards, and how they could stick'", url: "https://books.andrecomeau.xyz/bot-procurement/three-standards/"}
  - {title: "ASTM International, 'The History of ASTM International'. The page at https://about.astm.org/ABOUT/history_book.html is retired; the link is the archived copy the book's bibliography gives", url: "https://webarchive.library.unt.edu/web/20170125133247/https://www.astm.org/ABOUT/history_book.html"}
  - {title: "ASTM Standardization News, January/February 2012, article on the Pennsylvania Railroad's test department at Altoona", url: "https://www.astm.org/news/altoona-world-jf12"}
  - {title: "ASTM International, '125 Years of ASTM International' (timeline)", url: "https://www.astm.org/get-involved/125th-anniversary/125-years-of-astm-international.html"}
  - {title: "David Lang, 'Standards Make the World', Summer of Protocols, Ethereum Foundation, December 2023; also in The Protocol Reader (sections 'Scope and Scale', 'Disruptive Standards Making' and 'How Standardization Efforts Fail'). Archived copy: https://web.archive.org/web/20251115202328/https://summerofprotocols.com/standards-make-the-world-web", url: "https://summerofprotocols.com/standards-make-the-world-web"}
  - {title: "David Lang, opening talk and roundtable on field building, with Timber Stinson-Schroff and Venkatesh Rao, Protocol Symposium 2026, 23 September 2026", url: "https://www.youtube.com/watch?v=nx-3L5Apbgw"}
  - {title: "Timber Stinson-Schroff, 'Introducing the Protocol Institute', Protocolized, 27 April 2026", url: "https://protocolized.summerofprotocols.com/p/introducing-the-protocol-institute"}
  - {title: "Debra Werner, 'Cubesat co-inventor Jordi Puig-Suari sails into the sunset', interview, SpaceNews, 2018", url: "https://spacenews.com/cubesat-co-inventor-jordi-puig-suari-sails-into-the-sunset/"}
  - {title: "R. B. Watermeyer, 'A Generic and Systemic Approach to Procurement: The Case for an International Standard', Public Procurement Law Review, no. 1 (2005): 39 to 61"}
  - {title: "Nadia Eghbal (now Nadia Asparouhova), Working in Public: The Making and Maintenance of Open Source Software, Stripe Press, San Francisco, 2020"}
  - {title: "Andrew L. Russell, 'OSI: The Internet That Wasn't', IEEE Spectrum, 29 July 2013", url: "https://spectrum.ieee.org/osi-the-internet-that-wasnt"}
book: [three-standards.md]
terms: [Three standards, Tool test, Sign-off]
---
# How standards get made: Dudley's rails, two paths, and why the project builds its tool first

> History, and the book's reading of it. Bot Procurement is a proposal; no standards body has been approached, and its test has not been run.

## In short

- **The plan the book gave up:** build a tool that is good enough, publish it, and let the field gather around it on its own. The book says that is not how standards get made.
- **Dudley's lesson:** a buyer measured what it was being sold, published the result, met the sellers' resistance, and then built a place where both sides write the test.
- **Two paths:** the formal one, with numbered steps from proposal to publication, and the Internet's, "rough consensus and running code". The second does not skip the committee. It arrives with something already running.
- **The project's choice:** an estimator and a Model first, a fixed standard later, carried by bodies that already meet ([where the standards could attach](bp-standards-map.md)).
- **How long it takes:** about ten years for the CubeSat standard to take off, and about thirty for the building-model format IFC to become an ISO standard for roads and bridges.

## The railroad chemist

Chapter 16 of the book opens its history in 1875, when the Pennsylvania Railroad hired a chemist. Charles Dudley was fresh from a doctorate at Yale, and the railroad put him in charge of a new laboratory in Altoona. His job was to find out what the company was buying, which was mostly steel rails. Dudley studied how different rails held up in service, and in 1878 he published the result: rails of milder steel lasted longer than rails of hard steel. He proposed a better recipe, and the railroad turned it into specifications for its suppliers.

The steel makers did not take it well. The book quotes ASTM's own history, which says the report "raised a firestorm among steel masters", who saw a customer's specification as meddling in their trade. Some told the railroads that if they did not take the rails on offer, they would not get any.

Dudley's answer, the book says, was not a louder specification. He came to think that a good one needs two kinds of knowledge: how a product behaves in the mill, which the seller has, and how it behaves in service, which the buyer has. In 1898 he was among the seventy people who met in Philadelphia to start the American section of an international testing association. In 1902 it became the American Society for Testing Materials, with Dudley as its first president. Its committees were built so that sellers could not outnumber buyers and could not take the chair. The test was written together, and nobody had to take anyone's word for it.

Two of ASTM's own pages were read again for this edition. An article in ASTM's magazine on the railroad's test department at Altoona says the department ran from 1874 to 1968 and gained a chemical laboratory under Dudley the following year.

{{cite: standards-astm-altoona}}

ASTM's anniversary timeline gives the 1898 meeting in one line.

{{cite: standards-astm-seventy}}

The history page the book quotes for the firestorm has been retired, and its archived copy could not be opened when this page was written, so that quotation rests on the book.

## What the book takes from Dudley

The book calls this the project's own story, more than a century early: a buyer measured what it was being sold, published the result, met the sellers' resistance, and then built a place where both sides write the test. In its words, rails came first, and the project would like prices to follow.

Two of the book's three standards come out of the story. The tool test is what the book calls Dudley's half of the problem: measure what is being sold, in a way the seller cannot argue with ([the tool test](bp-tool-test.md)). The sign-off is the half a testing body leaves alone. ASTM tests the rail, the book says, and does not tell the railroad's engineer what to sign before laying it. That takes the kind of standard a profession writes for its own members ([the sign-off](bp-sign-off.md)).

## The man who needed a connector

The book's guide to how standards are made is David Lang, who came to them the way Dudley did, by needing one. His open-source underwater robot, OpenROV, taught its team that the bottleneck in ocean technology was the connector, not the robot. His essay "Standards Make the World" was written for the Summer of Protocols, the program that became the Protocol Institute, and the book calls it the history he went looking for. Lang's answer to who makes a standard is that anyone can.

{{cite: standards-lang-anyone}}

## Two paths

Lang describes two paths, as the book tells it. The formal one has numbered steps: a proposal, a draft by experts, public comment, a revision, a vote and publication. The other is the Internet's, summed up in David Clark's line about the group that writes its standards, the IETF: "rough consensus and running code". Build something that works, get people using it, and govern it afterwards. MIDI, USB and the CubeSat each began with a small group saying, in Lang's words, "we're doing this—are you coming?", and nearly all ended up in a consortium or a standards body. The book's conclusion is that the disruptive path does not skip the committee. It arrives with something already running.

{{cite: standards-lang-are-you-coming}}

The formal path has a famous failure, the Open Systems Interconnection plan of 1977, which was complete on paper and was overtaken by the Internet's own protocols, free and already running ([the standard bot](bp-reference-bot.md#how-a-standard-like-this-gets-made)).

Construction procurement has walked both paths before. Ron Watermeyer built ISO 10845 (2010), the international standard for construction procurement, on South Africa's working national standards, and the book's bibliography lists Watermeyer's 2005 article making the case for an international standard. The Open Contracting Data Standard grew from a small team's data format that governments picked up one at a time. The book notes that neither computes anything: one fixes the procedure and the other the record of the contract, and both stop at the edge of the question the book asks ([existing standards](bp-existing-standards.md)).

## Why the project builds first

The book says the failure of the formal path is why the project is building its estimator, and the Model behind it, before it fixes the standard. A standard written first, by committee, for everyone, can be complete and still never run. The project would rather arrive with working parts: a tool already checked against public bids, a draft of the documents it reads, and a test written so that anyone can run it. The estimator and the Model are private while they are being built, and a public version is expected in spring 2027 ([the estimator](bp-estimator.md)).

The book is frank that this replaced an earlier plan. Until chapter 16 was written, the plan was to build a tool that is good enough, publish it, and let the field gather around it on its own: the estimator would be the seed and the rest would grow. The chapter ends by saying the estimator was never going to generate the field. What it can do is give a small group of people a template to issue, a reading to sign and a test to argue about. That is how a standard starts, the book says, and the people who run tenders are the ones who decide whether it sticks ([who has to retire the PDF](bp-pdf-zombie.md#who-has-to-do-it)).

## How long it takes

The book expects the standard to take ten to fifteen years, on the evidence of the CubeSat, the small standard satellite. It quotes one of the CubeSat's inventors, Jordi Puig-Suari: "People needed to gain some comfort that these standards are going to be around for a while." Lang's essay carries the same words, and the interview they come from, by Debra Werner for SpaceNews, was read again for this edition.

{{cite: standards-cubesat-ten-years}}

The other measure is IFC, the open format for building models, which took about thirty years to go from a club of twelve companies to an ISO standard for roads and bridges. The book takes both as reasons to join bodies that already meet, and it names the upkeep that follows adoption with a term from Nadia Eghbal's book Working in Public: a project with many users and few maintainers is a stadium ([what would make the standards stick](bp-standards-map.md#what-would-make-the-standards-stick)).
