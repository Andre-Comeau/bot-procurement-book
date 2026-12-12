# What a legal department needs before relying on a bot

## The deck builder and the legal department

A deck builder can already price a job with an off-the-shelf chatbot. He photographs the yard, types in the size, and gets a materials list and a number before the coffee cools. If the number is wrong, he eats the difference on one deck, and he learns. Nobody calls a lawyer. A lawyer would cost more than the mistake.

For a long time that builder was the picture behind this project. Build a working model, let people use it, let rough consensus form around it, and deal with the legal questions as they appear. It is how a lot of good software spreads, and it works when each mistake is small and the person who makes it is the person who pays.

Writing this book changed the picture. The buyers this book is about do not price decks. They let contracts worth millions, sometimes billions, and every number they sign may one day be read aloud by someone who is paid to find it wrong. Their estimators and project managers may well use a bot, and many will, for their own work. But the company will keep what it already has for the decisions that matter: a paper trail of human judgment that its legal department knows how to defend.

So the tool, however good, arrives second. The record of who decided, on what, and why, arrives first.

That flips the order of the road. Legal questions cannot wait for adoption, because for this audience they are the gate to adoption. A legal department blesses a method only when it can see how the method will hold up in front of a tribunal, under today's law, not the law the project hopes for. That means three things have to hold up together: the documents the bot reads, the test that says what a conforming bot must do, and the sign-off of the person who relies on it.

The path is clearer than it was. It is also longer, and steeper.

## What a legal department is protecting

It helps to ask what a legal department is for. It is not there to stop things. It is there to make sure that, when a decision is challenged, the organization can show the decision was made properly, by someone entitled to make it, for reasons that were recorded at the time.

The courts have been teaching that lesson with machines for a few years now. In 2023 a Federal Court judge reviewed an immigration refusal made with the help of a tool called Chinook. The applicant argued that a machine had decided the case. The court disagreed: an officer had made the decision, and the reasons were the officer's, so how the tool was used did not change the outcome. A later refusal that the court did set aside turned on reasons that did not fit the applicant's evidence. The tool was never the problem. Thin reasons were.

An older Supreme Court case shows the other side. Prison officials used a scoring matrix to reclassify inmates and move them to higher security, and did not disclose it. The transfers fell, not because the matrix was wrong, but because the people affected could not see how they had been scored. Hidden method, void decision.

Put those together and a legal department's checklist writes itself. A person must decide, and be seen to decide. The reasons must be the person's own and must make sense without the tool. And whatever the tool contributed must be disclosed, because a court can order it into the record anyway. In 2026 an American court did exactly that with the Army contract of chapter 1, once the agency admitted its AI evaluations had been sent to two board members and the contracting officer.

This is good news for the keyholder, the named person who signs the number and gives a reason, whom chapter 16 shows at work. The keyholder is not a courtesy. It is the part of the design a legal department will look for first.

It is less good news for the idea that a bot's number could stand alone today. For this audience, it won't until a standard exists that a court already trusts. The signature is today's step, not the destination (chapter 19). The bot's job is to make the person's reasons better and faster, and to leave a trail that shows it.

A bidder's counsel will read this chapter with other questions, and most of the answers are further on. Whether the bid binds, and what a proven slip changes, is under "Who is liable when the standard is wrong". Whether the firm has to report what its bot finds, and what its own record can then prove, is under "Who answers for the reading". What a vendor's terms leave the firm with is in chapter 11. What the law makes of a bid that nobody signed is under "When the bot bids on its own". The decisions, statutes and rules behind this chapter are listed in Appendix D, each with the point it supports.

## Admissible is not the same as reliable

A legal department asks two questions about any method, and it is easy to answer the first and believe you have answered both.

The first is whether the method's record would survive a challenge. Was it kept at the time, by whom, and can anyone show it has not been changed since? Most of this chapter is about that question, and it has good, cheap answers.

The second is whether the method was a reasonable thing to rely on in the first place. A record can be perfectly authentic and still record a bad decision. A signature can prove that a named person approved a number, and prove nothing about whether a careful person should have. If the tool behind the number can be wrong by an amount nobody has measured, the signature does not show care. It shows that someone signed something they could not quantify.

The rules of evidence are being reviewed for machines now, and the drafts point the same way. They ask whether a machine's output rests on enough data and a reliable method, reliably applied, and whether it has been shown to be valid: how often it is wrong, and by how much. That is a question about reliability, not about records, and the answer is a set of test results.

So the project needs both halves, and in the right order. The record makes the decision defensible. The test makes it reasonable. A legal department will not bless the first without the second.

## Getting through the door

Before anyone argues about whether a bot read a tender correctly, someone has to get a dispute heard. That part of the law is mostly about procedure, and the windows are short.

A supplier who thinks a federal tender in Canada was run unfairly has ten working days from the day it learned of the problem to complain to the trade tribunal. The tribunal then takes about a week to decide whether there is a reasonable sign that the complainant could have supplied the work, that the contract is covered by the trade agreements, and that the rules were broken. Only then does the argument about the merits begin. Someone suing the Ontario government for damages has to give sixty days' written notice first, and a claim started without it is a nullity, as if it had never been filed. In Texas, where the estimator's data comes from, the prime contractor on a highway job, if unhappy with a decision, files a certified claim with the department, which has its own claim committee. Only after that can the dispute go to an administrative law judge.

None of those doors asks for the bot. They ask whether the claimant is the right person, in the right place, on time, having done the steps the rules require. The bot's record matters at the next stage, when the other side asks to see it, and later still, when its reliability is fought over.

Two things follow for the design. First, the record has to be ready on the first day of a dispute, not assembled after it, because ten working days is not long enough to reconstruct anything. Second, its first reader will probably not be a judge. Most construction disputes end inside the contract's own claim process, in adjudication or in arbitration. The Texas claim committee is a better picture of the record's first audience than a courtroom: a few experienced people with a deadline, reading a file.

A record that only a computer scientist can read fails that audience.

## Proving the record

Suppose the dispute is heard, and the buyer produces the bot's reading of the tender. The other side's first question is simple: is this the reading you made at the time, or one you made last week?

Rerunning the bot does not settle it. Part of the estimator is an ordinary statistical model: with the same code, the same data and the same settings, it gives the same answer every time, and its errors are a measured rate, not noise. But any step that uses a language model, to read a tender or draft a memo, can give a slightly different answer each time, even with every setting fixed, because of how the servers that run it group their work. So one rerun proves little either way. The test is whether many runs, like the trials of a Monte Carlo simulation, fall within the range the standard publishes.

A witness who tells two different stories on the stand risks impeachment, and a machine should expect the same treatment. It does not need to repeat itself word for word; people do not either. But the chance that it says opposite things about the same tender has to be dealt with. If that chance cannot be removed, and with software that works in probabilities it often cannot, it has to be controlled: measured, kept under a tolerance written down in advance, and reported.

So the record of the run that was actually used is the evidence, and a rerun is only a check, against that tolerance.

Proving that a record is the one made at the time is an old problem with cheap answers. Take a fingerprint of every file, a short code that changes completely if a single character changes. Chain the records, so each one carries the fingerprint of the one before it, and a deleted or reordered record breaks the chain. Once a day, publish the latest fingerprint somewhere nobody controls alone, or have a timestamp service vouch for when it existed. Keep at least two copies, and give one of them to someone who is not the buyer.

That is most of what a blockchain offers, without the blockchain. The law agrees about what it proves. Vermont passed a statute that presumes a record verified on a blockchain is authentic, and dated, and added by whoever the chain says added it. The same statute says the presumption "does not extend to the truthfulness" of what the record contains. Canada's evidence law makes the same split in different words: for an electronic document, it asks whether the records system kept its integrity, not whether the record is right. A chain of fingerprints proves when something was written down. It cannot prove that what was written down was true.

Which is the earlier point again, from the other side. The chain handles admissibility. Reliability needs a test.

## How a record can be faked

Here the open standard creates its own problem.

The point of a public standard is that anyone can build to it. A second vendor, a university or a contractor's own team should be able to build a model from scratch, run it against the public test, and produce readings that look exactly like the reference implementation's. That is how the standard escapes its author.

It is also how a forgery is born. If anyone can produce a reading in the standard's format, anyone can produce a fake one: a record that looks compatible, carries plausible numbers and fingerprints, and was made after the fact to tell a convenient story. A forged bid tabulation, a doctored set of past prices fed in as "history", a reading record for a run that never happened. The deep fake of construction will not be a video. It will be a spreadsheet.

A chain of fingerprints does not stop this. It faithfully preserves whatever it is given, fakes included. The defences have to sit earlier, at the point where data comes in.

The first is to fingerprint every input when it arrives, before any bot touches it: the bids at the moment of opening, the public tabulations at the moment of download, with the address they came from and the time. A later dispute can then fetch the source again and compare. The second is to check each input against a second source, since award minutes, published low bids and contract totals should all agree with the line items. The third is to check for the impossible: quantities no job could have, prices outside anything ever bid, the same bid appearing twice.

The last idea comes from an unexpected place. A generative adversarial network, or GAN, is a pair of programs trained against each other: one makes fakes, the other tries to catch them, and each gets better because of the other. It is one of the main ways deepfakes are made. The estimator does not need a GAN, and training it on synthetic prices would weaken the one claim it can make, that it learned from real ones. But it needs the habit of mind. A second, independently built model that prices the same lines and flags the ones where the two disagree badly. A red team that hunts for the inputs that make the model say something absurd. Tests that change something that should not matter, the order of the lines, the wording of a description, and check that the price does not move. And planted fakes, doctored bids slipped into test runs on purpose, with a published count of how many the checks caught.

None of this has to be finished before the project's version 1.0, the first of the stages in chapter 17. All of it should be planned for now, because a standard that ignores forgery invites it.

## A bot's reasoning in court

The model at the centre of a mature standard bot will probably be a black box: a system whose reasoning cannot be read off its code. A glass box, where every step can be read, is the thing to aim for, and the project's estimator is being built to be one: each price it gives will show the past prices it came from and the corrections applied, beside the number. The models that come later may not be. The honest promise is translucence, not transparency: enough can be seen to test the box, if not to read it.

That does not keep it out of court. Courts accept black boxes all the time, from breathalysers to laboratory instruments. What they ask for first, and often instead of the code, is evidence that the box works: it has been tested, its error rate is known, the test can be repeated, and people in the field accept the method.

In New Jersey in 2023, a man identified by a facial-recognition search asked how the search worked. The appeal court sided with him and ordered the state to hand over the name of the software, its error rates, the analyst's report and qualifications, and even its source code, because the technology's reliability "has obvious implications for the accuracy of the identification process." Ontario's civil rules committee has drafted a rule for evidence generated by AI that points the same way: a court may require the party using it to name the system, disclose the data and prompts behind it, and show that its outputs are valid and reliable. That list is close to a specification for a bot's test, and, as the New Jersey court showed, the code may be asked for too.

It also answers a worry that sounds fatal: with only one working model, what is there to test it against? The answer is the same as for the breathalyser. A court does not need a second machine. It needs the first one's test results, a test it could repeat, and a reference to measure against. Today that reference is the engineer's estimate and the bids themselves. Later it is the standard. The validation process carries more weight than any expert who speaks for it.

So the validation scaffold is not paperwork around the evidence. It is the evidence.

## What a test has to show

A legal department will not ask whether the bot is good. It will ask what the bot was compared against, how often it was badly wrong, and in which direction.

The answers come from a test record. Chapter 3 lists what an insurer needs from one, which is what a legal department needs too, including whether the test was run on contracts nobody had looked at. Chapter 16 shows the estimator's own record, and why its scores so far are a rehearsal.

None of that is a reason to hide the numbers when they come. It is the reason every version of the bot should report its middle, its ends and its lean together, and say plainly which kind of test produced them. The details of how that is done are in the AI edition that accompanies this book.

## Who answers for the reading

Liability for what a bot reads will likely sit with the bot's user, not with the owner of the bot that supplied the information. That matches how contract law already works. An AI vendor can tell its own customer to use the tool at their own risk. A company whose bot answers strangers cannot so easily, because a bot's answer can bind its owner when someone reasonably relies on it. Drawings and specifications already work this way for human estimators: the buyer answers for the documents, and each bidder answers for its own reading of them.

Two statements are true at once. The bidder's bot's reading of the requirements is the bidder's responsibility, and when the reading is wrong, the bidder eats the cost. The buyer and its designers are still responsible for documents free of errors. Those documents are written for people today, and that is why a move to documents written for bots needs a standard. Until one limits what a designer answers for, few designers will write for machines.

It also explains why the buyer should not run a bot that answers bidders' questions. Bidders would each ask differently, a bot answers from probabilities, and the answers would differ from one bidder to the next. In Canada the buyer has to treat bidders equally, and a bidder who lost could say it relied on what it was told. A shared bot would turn every answer into a liability. The Listener of chapter 17 is a different thing: the buyer's bot that collects bidders' questions, so that each one is answered once, to every bidder, by a new version of the template.

So each bidder brings its own bot, and the bidder decides whether to raise what the bot finds. Compelling it to report would not work, for five reasons. Bidders are not the designers, and a duty to find errors hands them a licensed professional's liability. Nobody pays them for the review, and paying for it invites bidders who bid for the fee. A flood of minor issues would hide the major one and push tenders into the building season. Anyone can be made to ask a question, but nobody can be made to ask a useful one. And designers would have less reason to get the drawings right if the bidders were made to check them. Chapter 14 adds a sixth: a scrupulous bidder's tidy log would be read as a sign that the documents had no defects.

Critics call this a guild protecting its habits, and the point is fair: the honest bidder who asks can lose to the strategic one who stays quiet. The best reason to raise an error is to stop a rival from exploiting it, and that works for a firm that would rather win on its location, its crew or its capital than on the buyer's mistakes. A bot does not create that motive. As chapter 2 put it, the bot makes acting on it cheap.

Some duties to speak already exist, and the book proposes no new one. A standard American form of instructions to bidders, the American Institute of Architects' A701, has the bidder notify the architect of the errors, inconsistencies or ambiguities it discovers. On American federal contracts, a patent ambiguity, one a reasonable bidder should have seen, is read against a contractor who did not ask about it before bidding. A bot changes how both rules bite. Its record can show what the bidder discovered. And once a reasonable bidder's bot would have found an error, the error is patent (chapter 17). That is the weight behind chapter 8's condition, that a bidder will keep a record only if it is its own and sealed. How a sealed record sits with a duty to report what was discovered is a question for the bidder's counsel, and the book does not settle it.

## Who is liable when the standard is wrong

A legal department will ask one more question: when the bot is wrong, who is liable? Who pays comes after.

The courts already have answers for standards, and they are not comfortable ones. In Canada, following a regulation, or the usual practice of your trade, is evidence that you took reasonable care, not a defence; you can follow the standard and still be negligent. In the United States, an owner who hands a contractor a specification generally carries the risk that the specification is wrong. In England, a contractor who promised a working result paid for the failure even though the industry standard it followed was itself wrong, by a factor of about ten. In Canada, the engineering firm that prepares tender documents can owe a duty to the bidders who rely on them.

The bidder's own loss is a harder case. Some legal scholars argue that the developer of an AI agent should pay for the harm it causes, with insurance alongside, as Maarten Herbosch does in a 2025 law review article. That argument is built for injury and damaged property. A bot that prices a job too low causes neither. It causes what lawyers call pure economic loss, which products liability does not cover and negligence rarely reaches. Meanwhile the bid binds. In Canada a bidder is held to a price it did not mean, even when it tells the owner about the error before award. American law is often kinder to a proven clerical slip, and where it lets the bidder withdraw, the bonding company is released from the bid bond too (chapter 13). A price that is plausible but wrong is not a slip, and "When the bot bids on its own", below, says why it binds. So under today's law, the bidder carries its own loss, and the realistic routes are contract terms and insurance, not a lawsuit against the vendor.

A lawyer will add a twist. The better informed a user is about a tool's risks, the more of the loss it is expected to carry, and a published test with known error rates makes the bidder very well informed. The test moves the loss onto the bidder. That is not an argument against the test. It is the reason the bidder buys cover, and it will buy it for as long as cover costs less than paying an estimator to check every line. Who carries the loss in law and who is best placed to sell the cover are separate questions. The vendor knows its own bot's error record better than anyone, which makes it the natural seller of the cover even when the bidder carries the loss.

Nor does the book need anyone to make the cover mandatory. The case for mandatory insurance rests on benefits that spill over to everyone, such as safer roads. In bidding, most of the benefit goes to the bidder and the buyer, and they can price it between themselves. Voluntary cover, priced per job, is enough.

The insurers have their own answer, and it is moving fast. Liability policies, and some professional ones, are now being written with exclusions for generative AI. Cover that does exist is priced the way a scientist would test a model: the insurer wants to know where the model is valid, how its errors are distributed, and whether the tests behind those numbers are sound.

That leaves a question for the person who signs. The third standard puts a name on each reading (chapter 17). Whether the signer's own professional cover answers for a signature on a bot's reading, and whether an employee who signs stands differently from a consultant, depends on policies that are being rewritten now. The book cannot answer it. Each signer would have to ask their own insurer, and a professional body would want it answered before writing the sign-off into its practice standard. The Royal Institution of Chartered Surveyors takes a narrower step. Its standard on AI, mandatory since March 2026, asks a firm to state in its terms of engagement, if the cover is available, how far its professional indemnity insurance extends to its use of AI (chapter 17).

A survey of who is liable under today's law is useful, but it is not what a legal department needs to start. It needs two clauses. The first is a scope written as a contract term: which kinds of contract, which sizes and which kinds of line the method applies to, in words the buyer's procurement policy can adopt and a tribunal can read. "This is what the model is not for" in a manual is a description. In a policy, it is a limit. The second is a clause that says, for a trial run, who carries the risk when the method is wrong. Without it, a pilot is a liability nobody has priced, sitting on the buyer's books.

None of this is a reason to stop. It is a list of what the standard must do so that a legal department, and its insurer, can live with it. It must say clearly who is relying on what. It must make the human decision visible. It must come with tests good enough to price, tails included. And it must be written so that following it is strong evidence of care, even though it can never be a shield.

## One reference, many bidders

A lawyer will also ask about competition. A reference that many bidders check their prices against could pull their bids toward one number, and prices that move together can look like coordination when nobody agreed to anything (chapter 8).

The design answers in four ways. The check flags a line for the firm's own review and never sets a price. Each firm runs it privately on its own bid, and nobody else sees the result before the bids are in (chapter 3). The price history behind it is drawn only from bids opened in public, and a firm's own costs are never shown to another bidder. And the book's defence against one program pulling the market one way is several programs, scored against the same public baseline.

The nearest evidence cuts both ways. When Oklahoma began releasing its engineer's estimate before the bids were opened, the bids drew closer together and the average bid fell, while the winning bids did not clearly move (chapter 3). The book does not claim the question is settled. It is a question for competition counsel, and one to put to a competition authority before any part of the standard goes beyond trial use.

## When the bot bids on its own

The goal of this book is a bot that bids with nobody checking each line. The rungs between today's signer and that bot are set out in the proposal in brief, at the front of the book, and at the end of chapter 17. Three strands of legal writing say what happens when it does, and at first they seem to pull against each other.

The first says the bid binds. Matthew Oliver argues that a firm running a program that makes contracts has made an open offer to contract on whatever terms the program agrees. It takes the unprofitable deals with the profitable ones, and a mistake made by the program is not the kind of mistake that lets it walk away. Singapore's highest court reached a similar result in *Quoine v B2C2* in 2020. After a glitch, two trading programs dealt at about 250 times the going rate, and the platform reversed the trades. The court held that the trades stood. Whether anyone knew of the mistake was judged by what the programmer had in mind when writing the program, and the programmer had meant no trick. For autonomous bidding that is good news, because a bid with no signer still counts. It is also the risk, because every error the bot makes is the bidder's.

The second says the user carries the loss, with a narrow exit. Maarten Herbosch, in his 2023 doctoral thesis on contracting with AI, finds that today's AI makes errors a user can foresee, so the harm traces back to whoever chose to deploy it. A declaration that is manifestly wrong may still be escaped, because the other side could not in good faith believe the user meant it, much as Canadian law makes room for an error apparent on the face of a tender. A plausible but wrong price binds.

The third asks what care looks like. Herbosch finds that a user who meets a published standard or certificate is in principle careful. A user who keeps no record of the system's outputs and settings cannot later prove that it was fit for the job. And a duty to check every output would, in his words, hollow out the benefits of using the system at all.

Read together, the three strands describe the job the standard and the margin cover were built for. The published test and the record are what a court would look to for care, and they show what the bot read and which line went wrong, so a clerical slip can be told from a pricing judgement. Where the law lets a bidder withdraw for a proven slip, as American law often does, that record is the evidence both sides would turn to. The floor in the tool test catches the manifest errors, the ones the buyer could not rely on anyway, before the bid goes in. The plausible errors, the ones that bind, are what margin insurance is for: the bid stands, and the insurer carries part of the shortfall. The vendor, which knows its bot's record best, can sell that cover, which gives the bidder what Herbosch wanted developer liability to give without asking tort law to reach economic loss. And because the cover pays for errors nobody checked, nobody has to check every line. Lauren Henry Scholz made the same point about trading programs in 2017: a firm can show it meant to be bound by what its program does either by having a person approve each deal or by insuring the program against its own uncertainty. The person who signs today is a step on the way, not something the law requires.

In the legal scholar Carol Rose's terms, the bid that binds is a crystal, a hard-edged rule that says in advance where everyone stands. Her word for the opposite is mud, a standard such as "reasonable" that is settled after the fact. In a 1988 essay on property law, she showed the law swinging between the two. The early mortgage was a crystal. A borrower who missed the repayment day lost the land for good. By the eighteenth century, courts of equity were giving borrowers as many as three or four extensions to pay, "even when the excuse was lame". Rose found that the move to mud tends to follow a forfeiture, a loss far out of proportion to the lapse that caused it. In 2016 a system run on code swung the same way. A flaw let an attacker take about a third of the money in the DAO, an investment fund run by code on the Ethereum network. A month later most of the network's miners ran new software that let the investors take their money back. A small firm held to a loss far larger than its bot's lapse is the kind of case that could soften the bid that binds.

Rose also showed insurance pushing the other way. Courts muddied land records by asking what a buyer should have known. Title insurance then "once again makes crystals out of the recording system's mud", as she put it. Margin insurance is meant to do the same for a bot's bid. The bid still binds, and the insurer carries part of the loss that might otherwise move a court, at a price fixed in advance.

None of these writers looked at construction tenders. The fit is this book's reading of their work, not theirs.

## Three standards, not one

The road to the legal department's blessing runs through the three standards of chapter 17, and each has to hold up under the law as it stands.

The documents standard, the machine-readable tender that replaces the PDF as the copy the bot reads, has to settle which copy wins when the two disagree. Courts often treat the meaning of a standard-form contract as a question of law, and a court will want to know which words the parties agreed to. The tool test has to be one any vendor's bot can pass, not a mandate to use one particular bot, because Canada's trade agreements bar a buyer from naming one brand without accepting equivalents. The bot that sits it has to be frozen, fingerprinted, tested in public and scoped, with what it is not for written down so the scope can go into a contract. And the sign-off has to name the person who relied on the reading and record what they checked, because that is the decision a tribunal will review.

That is more steps than the old plan.

## Rebuilding the road

The old order was model, consensus, adoption, law. The new order puts the law beside the model from the start.

None of this makes the model more accurate. All of it makes the model's accuracy something a legal department can point to.

The deck builder can keep his chatbot. The legal department needs a witness.
