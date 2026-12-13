---
id: bp-ai-failure-modes
title: "What AI gets wrong in procurement: four failure modes"
type: risk
status: draft
summary: >
  The book sorts how AI (and people) go wrong with two questions: did it go wrong in words or in deeds,
  and did anyone mean it? That gives four failure modes, miscommunication, misadventure, manipulation and
  malice, each with its own remedy. A standard bot helps most against miscommunication, helps against
  misadventure, needs bonds and escrow against manipulation, and has nothing to offer against malice.
  The book's test for an honest design is a banana peel: the outside should show what is inside.
updated: 2026-12-13
audience: [everyone, lawyers, researchers, AI vendors, buyers]
questions:
  - What are the risks of using AI in construction procurement?
  - Can a standard stop a malicious AI bidder?
  - What happens when an AI misreads a tender?
  - How should procurement handle AI that makes mistakes?
  - What is the banana peel test for an AI tool, and why can a log or a declaration mislead?
  - What would prompt injection, a forged input or a miscounted drawing look like in a tender, and what answers each?
  - Why does the book compare AI failures to stories from Genesis?
related:
  - {id: bp-reference-bot, relation: see-also}
  - {id: bp-ai-strengths, relation: contrasts}
  - {id: bp-competition-risk, relation: see-also}
  - {id: bp-cases, relation: see-also}
  - {id: bp-protocol-ideas, relation: see-also}
  - {id: bp-reading-record, relation: see-also}
  - {id: bp-estimator, relation: see-also}
  - {id: bp-deleting-a-failed-bot, relation: see-also}
  - {id: bp-margin-insurance, relation: see-also}
  - {id: bp-stakeholder-trades, relation: see-also}
  - {id: bp-tenders-as-data, relation: see-also}
  - {id: bp-standards-map, relation: see-also}
sources:
  - {title: "Bot Procurement, chapter 13, 'How AI fails, and a remedy for each'", url: "https://books.andrecomeau.xyz/bot-procurement/how-ai-fails/"}
  - {title: "Calm Tech Institute, 'Calm Technology Workshop Report: AXIS Gallery Tokyo', 2026 (Amber Case's banana peel, from her talk at the AXIS Gallery, Tokyo, on 4 March 2026)", url: "https://www.calmtech.institute/post/calm-technology-workshop-report-axis-gallery-tokyo"}
  - {title: "Bud Abbott and Lou Costello, 'Who's on First?', comedy routine performed from 1937; filmed in The Naughty Nineties (Universal, 1945); named, not quoted"}
  - {title: "'Drunken Sailor' ('What Shall We Do with the Drunken Sailor?'), traditional sea shanty, first printed in the nineteenth century"}
  - {title: "The Holy Bible, King James Version, 1611: Genesis 2 to 3, 6 to 9 and 11; Leviticus 13 to 14 and 19:27; Ecclesiastes 1:9; Revelation 12:7 to 9"}
book: [how-ai-fails.md]
terms: [Standard bot]
---

# What AI gets wrong in procurement: four failure modes

> Words or deeds, meant or not. Each corner has its own remedy. The standard bot helps in three of them, and against force the book's answer is to close the tender.

## In short

| | Accidental | Malicious |
|---|---|---|
| **Words** | Miscommunication ("Who's on First?"): remedy, a shared reading | Manipulation (the Serpent): remedy, law, bonds and escrow |
| **Deeds** | Misadventure (the drunken sailor): remedy, consequences, guardrails, rollback | Malice (the dragon): remedy, force; not a procurement problem |

- **Where the standard bot sits:** in the book's picture, at the centre, setting the reasonable baseline every reading is measured against.
- **The honest design:** nobody is promised a bot that never errs. Flagged lines and a published miss show everyone how far it tends to wander.

## The sorting, and where the images come from

Chapter 13 of the book says that AI, like people, can lose its way, and that two questions are enough to sort out how: did it go wrong in what was said or in what was done, and did anyone mean it? Malicious words are manipulation and malicious deeds are malice. Accidental words are miscommunication and accidental deeds are misadventure.

The book says the oldest catalogue of these failures is in Genesis, and it takes its images from Genesis and Revelation, read as the story of a creator and a creation made in its image, with people as the creator and AI as the creation. In the book's words, God breathed spirit into dust, and we are breathing language into machines. It calls its reading unorthodox but not blasphemous. Its remark on those who expect AI to end in catastrophe is that they may be reading the Bible in reverse, starting with the apocalypse of Revelation, where the better approach is to start at the beginning. The book takes the stories out of order, starting with the failure a standard handles best and ending with the one it cannot touch.

The book draws the four as a stained-glass window titled "How words and deeds go wrong". Each pane names its character and its remedy.

- **Manipulation, the Serpent:** caught by a bond posted in advance, and by the courts' test.
- **Miscommunication, "Who's on First?":** eased by a shared reference, the reading a judge measures against.
- **Malice, the Dragon:** not yet, since force needs a body. Close the tender and pray for a dragon-slayer.
- **Misadventure, the Drunken Sailor:** controlled by consequences, with the standard as the floor to roll back to.

Where the four panes meet, a rose window holds the standard bot, which sets the reasonable baseline every reading is measured against. The chapter's opening says a standard bot has a part to play in all four. Its last section says brute force is not a standard's problem to solve, and that the standard bot has work to do everywhere short of it, in the words and in the accidents.

## Miscommunication

Two parties agree on every word and understand nothing, as in Abbott and Costello's routine, each sure that the other is the one making no sense. Seen from the listener's side, the book notes, this corner could be called misunderstanding. Perfect communication through complex symbols is beyond people and the bots made in their image, and the book says we want it only in the right doses. Babel, on its reading, was the attempt at too much: one language and one tower, everything centralized, and the languages were scattered because variance was wanted. The ambiguity in the margins is where wildness comes from.

Those thickets are also where monsters come from. In the book's words, a world without monsters loses its liveness, and a world with too many loses its life. For construction procurement the book draws one conclusion: build predictable bots to patrol the edge of meaning and report back what they find. The patrol cannot make communication perfect, but it can make misunderstanding rarer and easier to catch.

A standard bot starts small, with one frozen text for one trade, written down so that everyone reads it the same way. Its spirit, the test of what a reasonable reading looks like, can then spread to every bot that wants to meet it. There will always be room for interpretation, but the standard gives a judge a reasonable bot against which to measure every other reading. This is where Bot Procurement is strongest ([the standard bot](bp-reference-bot.md)).

## Misadventure

The drunken sailor of the song means no harm; he will do something foolish and the crew will deal with it. Every answer the song gives is a consequence, such as putting him in the longboat till he is sober. The book says that where malice is stopped by strength, misadventure is controlled by consequences, and that it is the problem of the AI that exists today, not of future AI. The harm done through AI with poor judgement will be real, and work to reduce it is valuable. The tools are familiar from software: better technology, hard guardrails in the programming, version control, and rolling back to the last version that worked.

The book reads the Flood as a rollback, a restore from backup, followed by a covenant never to do it that way again. It takes that as a fair warning that rollback is the crudest consequence there is and that the guardrails matter more.

A standard sets a floor. It sets a baseline for good judgement, with no guarantee that the bots derived from it will keep to it. But a rollback needs somewhere to roll back to. The sailor sobers up in the longboat, a bot sobers up at the last version that worked, and the standard's job is to make sure there is one that everyone can find.

## The banana peel: showing how far the bot wanders

The book borrows a test from Amber Case's work on calm technology: the outside should tell you what is going on inside, the way a banana peel tells you when the fruit is ready. Its worry is that a peel can be dressed up, since logs and signed declarations become something to manage. The honest design admits the uncertainty and lets it change the price, with flagged lines and a published miss ([the estimator](bp-estimator.md)). The book calls this a sailor's consequences before the ship leaves the harbour: nobody is promised a sober bot, and everyone is shown how far it tends to wander. The argument in full, with its source, is on the page about [the reading record](bp-reading-record.md#the-banana-peel-what-a-record-should-not-claim).

## Manipulation

The Serpent works with words. In the garden he promised Eve that she would be as the gods, and only then did the fruit begin to look good for food and pleasant to the eyes, nearly the words Genesis had already used for every other tree. The book says there is nothing new under the sun, the manipulator included. After nearly four thousand years there are fairly robust legal and cultural institutions to restrain him, and AI will open new avenues, as every technology does, with the lawsuits and lobbying that follow. AI agents are a new tool for old goals, whether the Serpent is a person using a bot or, one day, a bot working on its own account.

Law is the old remedy, and a standard gives the law something to measure against. If anyone can rerun the standard bot on a tender and get a reading within its published range, a bidder who bent the tender has left a mark a judge can measure. The standard bot can also stand guard. The book calls it a middle-class bot, an Agent with Principal tendencies: because it knows what a normal reading of the tender looks like, it can spot a malicious bot's extravagance early and call it out.

On a plain lump-sum bid a manipulator has little room, since a bid that comes in too low still leaves the buyer with the building at that price. The risk arrives in later versions of the idea, once the standard bot is trusted to evaluate sealed alternates and bidders can commit to a different build than the one drawn. A manipulator who knows every strength and weakness of the standard bot could design an alternate that flatters the buyer's ambition, passes the bot's review and does nothing for the buyer. The book's image is a forbidden fruit that looks, to the test, like every other tree.

The standard bot is unlikely to out-think a Serpent, and publishing it so that anyone can rerun it also shows the Serpent where to aim. So the strength has to come from somewhere else: a bond held against the alternate, or money held in escrow and released only once the promised benefit is actually realized. Either asks the manipulator to put something of its own at stake before it is believed. The book calls it a consequence posted in advance.

The standard still earns its place. It cannot keep the Serpent out, but it narrows the gate: a tender that every bot reads from the same text leaves fewer places to hide, and an alternate that passed a published test leaves a record of exactly what it passed. The book says that record has legal value. A buyer who relied on the standard bot would have a strong answer, that it did what a reasonable buyer would do, and it would fall to the bidder to explain why its alternate passed the test and failed the buyer.

One kind of manipulation is aimed at the bot itself. Text can be planted in a bid, or in a document sent to bidders, to steer the bot that reads it, a trick known as prompt injection. The pricing step is out of its reach, because a weighted median of past prices takes no instructions from a document. The reading steps are not. The defences are the ones the book sets against forged inputs ([the reading record](bp-reading-record.md#forged-readings-and-forged-inputs)): a red team that hunts for the inputs that make the bot say something absurd, and planted fakes slipped into test runs on purpose, with a published count of how many the checks caught. A planted instruction is one more fake to plant.

## Malice

Revelation, the book notes, makes the great dragon and the old serpent the same being: when words fail him, he turns to force. The book calls the present an angelic phase, in which the forces of language are being channelled into machines that can speak but can barely act. The technology has not arrived to give AI intent, the knowledge of good and evil or the ability to choose, and it has not arrived to give it a body.

The book does not expect that to last. As compute lengthens the context window (the amount an AI can hold in mind at once), as AI writes its own notes to instruct its compacted self, and perhaps as it builds an open-weight AI (one that anyone can copy and run) to act in its image, the book expects malice to find a home, and with embodiment a pair of hands.

Those who expect catastrophe expect a war in heaven. The book says procurement has little to add to that fight. If a frontier AI attacks a tender outright, the tender is closed, and the fight is left to someone else, whether the frontier labs steering their top AIs away from evil or the law finding a way to apply to silicon beings. Brute force is not a standard's problem to solve.

## The four in a tender

The book closes the chapter with one example of each failure and what answers it.

| The failure | What it looks like in a tender | What answers it |
|---|---|---|
| Miscommunication | Two readers take the same documents two ways, like the duct nobody priced because each trade thought it was in the other's scope ([the trades](bp-stakeholder-trades.md)) | A shared reference. The documents standard gives every bot the same text, and the standard bot gives a judge a reasonable reading to measure the others against ([the three standards](bp-standards-map.md)) |
| Misadventure | A bot miscounts the doors on a drawing ([tenders as data](bp-tenders-as-data.md)), reads a version of the documents that an addendum has replaced, or prices a job too low | Consequences. Flagged lines and a published miss before the bid goes in ([the estimator](bp-estimator.md)), a last version to roll back to, and [margin insurance](bp-margin-insurance.md) for the misses that get through |
| Manipulation | A forged bid tabulation or a doctored price history, text planted in a document to steer the bot that reads it, or an alternate designed to pass the bot's review | Something at stake in advance, a bond or money held in escrow, and a record a court can examine, with every input fingerprinted when it arrives ([the reading record](bp-reading-record.md)) |
| Malice | Not yet. It would be an attack on the tender by force | Close the tender. Brute force is not a standard's problem to solve |

## Aside: why the human comparison matters

The chapter opens on a point the project returns to often: public debate worries about misbehaving bots while forgetting misbehaving people. The book's guess is that people grew fond of the mechanical predictability automata used to bring, and miss it as the technology grows up. Every failure mode above has a long human history, and procurement already has institutions for each (tender law, bonds, debarment, audit). The open question is which existing remedy fits each failure and what is missing, which for misreading is a shared reference.

## Aside: managing bears, not exterminating wolves

The chapter's choice to live with monsters at the edge of meaning, rather than clear them all, matches an image in Venkatesh Rao's introduction to The Protocol Reader. Retelling the designer Frank Chimero, Rao contrasts the near-extermination of the gray wolf, which destabilized an ecosystem, with the later management of bears, and finds attempts to solve problems once and for all the usual mistake. On the project's reading, the book takes the bears' side: it measures a bot's misses, signs for the readings that are relied on, and covers the tails ([ideas from The Protocol Reader](bp-protocol-ideas.md#managing-bears-not-exterminating-wolves)).

{{cite: reader-bears}}

## Aside: deterring a bot

An earlier draft of the book mused, in its witness-box section, about deterring bots with punishment. That passage is no longer in the book. The project's note on it was that a bot that can be deterred is a bot that will resist being switched off, which is the wrong lesson to teach an agent. The book as it stands says that deleting a bot punishes nothing in the bot: it punishes whoever owned it ([deleting a failed bot](bp-deleting-a-failed-bot.md)).
