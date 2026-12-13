---
id: bp-deleting-a-failed-bot
title: "Should a bot that causes harm be deleted? The deletion remedy and why the book does not rely on it"
type: alternative
status: draft
summary: >
  One answer to a bot that causes harm is to switch it off, and for a branded bot to delete its code,
  files and weights. US authorities have used a version of it: in 2021 the Federal Trade Commission
  finalized an order requiring a photo-app maker to delete models built from its users' photos and
  videos, and in 2022 a court approved an order requiring the companies behind a children's weight-loss
  app to destroy algorithms derived from children's data that the FTC said had been collected illegally. The book keeps the rule as
  a possible place to start but does not rely on it, because deleting a bot punishes its owner and not the
  bot, a brand can be rebuilt overnight as a twin, and deleting the weights would delete the rerun a
  court needs. It proposes a good death instead: notice, the record kept, and the retired version left
  runnable until the last claim on its readings is closed.
updated: 2026-12-13
audience: [lawyers, regulators, vendors, insurers, researchers]
questions:
  - Should a bot that causes harm be deleted?
  - Can a regulator or a court order an AI model to be deleted?
  - What did the FTC order in the Everalbum and Kurbo cases?
  - Why does the book not rely on deleting a failed bot?
  - How should a failed AI model be retired?
  - Who should be able to switch off a bot used in tenders?
related:
  - {id: bp-liability-gap, relation: see-also}
  - {id: bp-set-aside-ideas, relation: see-also}
  - {id: bp-future, relation: see-also}
  - {id: bp-ai-failure-modes, relation: see-also}
  - {id: bp-reading-list, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 18, 'The goal: more autonomy for the people who build', section 'Deleting a bot that fails'", url: "https://books.andrecomeau.xyz/bot-procurement/the-goal/"}
  - {title: "Federal Trade Commission, press release of 7 May 2021 on the Everalbum settlement", url: "https://www.ftc.gov/news-events/news/press-releases/2021/05/ftc-finalizes-settlement-photo-app-developer-related-misuse-facial-recognition-technology"}
  - {title: "Federal Trade Commission, press release of 4 March 2022 on WW International and Kurbo", url: "https://www.ftc.gov/news-events/news/press-releases/2022/03/ftc-takes-action-against-company-formerly-known-weight-watchers-illegally-collecting-kids-sensitive"}
  - {title: "Alice Noujaim, 'The Death and the Death of Orkut', in The Protocol Reader (2025)"}
  - {title: "Eric Alston, Seth Killian and Garrette David, 'Killswitch Protocols, or On Engineering Recursive Safety', in The Protocol Reader (2025)"}
  - {title: "In the Matter of Everalbum, Inc., US Federal Trade Commission, File No. 192-3172, decision and order, 2021"}
  - {title: "United States v. Kurbo, Inc. and WW International, Inc., US District Court, Northern District of California, stipulated order, 2022"}
book: [the-goal.md]
terms: [Liability]
---

# Should a bot that causes harm be deleted? The deletion remedy and why the book does not rely on it

> The book keeps this rule as a working idea and does not rest its proposal on it. The two cases below concern personal data, not prices.

## In short

- **The idea:** when a bot causes harm, switch it off, and for a branded bot let the sentence fall on the brand: its code, its files and its weights, the numbers it learned in training. The book's prologue opens in Babylon, where the builder answered with his life, and the book says it is tempting to bring that rule back for bots.
- **A version exists:** in 2021 the US Federal Trade Commission finalized an order requiring Everalbum, the maker of the Ever photo app, to delete the models and algorithms it had built from users' photos and videos. In 2022 a federal court approved an order requiring WW International and its subsidiary Kurbo, a weight-loss app for children, to destroy algorithms derived from children's data that the FTC said had been collected illegally.
- **Why the book does not rely on it:** deleting a bot punishes nothing in the bot. It punishes whoever owned it, and a brand can be rebuilt overnight as a twin.
- **A second worry:** a rule that makes the destruction of intelligence routine may leak into how people treat each other.
- **Deletion also deletes evidence:** a court needs a version of the bot that anyone can run again. The book proposes a good death instead: notice, the record kept, and the retired version left runnable until the last claim on its readings is closed.
- **What the book chooses:** a standard. It says that keeping no standards and no consequences would teach the machines the fastest, and that choosing a standard means choosing to learn more slowly and more safely.

## The rule and its precedents

The book calls the rule a working one and says it may even be where to start. It points to two cases in which American authorities ordered a company to delete what it had built from data that, the authorities alleged, the company had collected or used improperly.

The first is Everalbum, whose Ever app stored users' photos and videos. The Federal Trade Commission's press release of 7 May 2021, headed as a settlement over misuse of facial recognition technology, says the order requires the company to delete the models and algorithms it developed from its users' uploaded photos and videos, and that the Commission voted 4-0 to finalize the settlement.

{{cite: deleting-everalbum}}

The second is Kurbo, the children's weight-loss app made by a subsidiary of WW International, formerly Weight Watchers. The FTC's press release of 4 March 2022 says the order requires the companies to delete personal information collected illegally from children under 13, to destroy any algorithms derived from that data and to pay a $1.5 million penalty. The court approved the order on 3 March 2022.

{{cite: deleting-kurbo}}

Both cases concerned data collected from people, and neither concerned a price. The book's bibliography cites the orders themselves and not the press releases: *In the Matter of Everalbum, Inc.*, Federal Trade Commission File No. 192-3172, decision and order, 2021, and *United States v. Kurbo, Inc. and WW International, Inc.*, United States District Court for the Northern District of California, stipulated order, 2022. The notes on this page were read from the press releases.

## Why the book does not rely on it

The book gives three reasons. Deleting a bot punishes nothing in the bot: it punishes whoever owned it. A brand can be rebuilt overnight as a twin, so a sentence passed on the brand can be avoided. And a rule that makes the destruction of intelligence routine may leak into how people treat each other.

The book's own choice is the other road. It says that keeping no standards and no consequences would teach the machines the fastest, and that choosing a standard means choosing to learn more slowly and more safely. For a wrong price, the book's route is a published measure of what a reasonable bot would have read, and insurance for the bot's misses ([the liability gap](bp-liability-gap.md), [margin insurance](bp-margin-insurance.md)).

## Deletion also deletes the evidence

The book adds a fourth reason. The witness-box case in chapter 16 needs a version of the bot that anyone can run again ([the standard bot](bp-reference-bot.md)), and once the weights are gone, the rerun goes with them. The book takes its contrast from Alice Noujaim's essay on Orkut in The Protocol Reader. Google gave the social network's users two years to export their data, but shut the archive of its communities, which it had said was for eternity, on two weeks' notice. In Noujaim's words, Orkut had a good death and its archive had a bad one.

{{cite: reader-orkut-death}}

A good death for a bot, in the book's words, would be notice, the record kept, and the retired version left runnable until the last claim on its readings is closed ([the reading record](bp-reading-record.md)).

## Aside: switches by reach, and who holds them

The project's reading, not the book's. The killswitch essay in The Protocol Reader, by Eric Alston, Seth Killian and Garrette David, notes that killswitches can be nested, so that specific functions or the whole system can be overridden, depending on the trigger. Its example is a stock exchange that halts trading and a government that closes the markets.

{{cite: reader-nested-killswitch}}

A standard for bots could name three switches of different reach: withdraw one version of one bot, suspend reliance on bots in one tender, or suspend the standard itself. For each, the standard would have to say who holds it, because, as the killswitch essay puts it bluntly, whoever controls the killswitch also controls the system's survival.

{{cite: reader-killswitch-control}}
