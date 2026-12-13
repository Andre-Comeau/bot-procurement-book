---
id: bp-insurance-any-ai-product
title: "Insuring any AI product: seven questions to ask, three examples, the argument in ten lines and the helmet"
type: overview
status: draft
summary: >
  The book's insurance primer ends by turning its worked example into a method for any AI product
  whose mistakes cost money. It gives seven questions, from naming the task to who sells the policy,
  runs a customer-service chatbot, a loan-approval model and a construction estimator through them,
  sums up its whole argument in ten lines, and closes with a picture: checking every answer is riding
  with training wheels, insurance is the helmet, and standards and test records are the lanes.
updated: 2026-12-13
audience: [AI vendors, insurers, buyers of AI tools, researchers, AI assistants]
questions:
  - What questions should be asked before insuring any AI product?
  - How would insurance for a chatbot or a loan-approval model differ from insurance for an AI estimator?
  - What is the argument of the AI insurance primer in brief?
  - Why does the book call insurance the helmet?
  - What does an insurer need before it will sell a policy on an AI product?
related:
  - {id: bp-insuring-an-ai-estimator, relation: part-of}
  - {id: bp-insurance-how-it-prices, relation: see-also}
  - {id: bp-insurance-measuring-error, relation: see-also}
  - {id: bp-insurance-shared-errors, relation: see-also}
  - {id: bp-insurance-who-insures-ai, relation: see-also}
  - {id: bp-future, relation: see-also}
sources:
  - {title: "Bot Procurement, companion primer, 'AI insurance: a primer', version 0.7, 29 November 2026, Part 4, sections 'A recipe for any AI product', 'The whole argument in ten lines' and 'The helmet'", url: "https://books.andrecomeau.xyz/bot-procurement/ai-insurance-primer/"}
  - {title: "Venkatesh Rao, 'On Learning to Ride Your Brain', Contraptions (newsletter), 24 October 2026. Not read for the primer, which uses the bicycle image as chapter 18 of the book uses it", url: "https://contraptions.venkateshrao.com/p/on-learning-to-ride-your-brain"}
book: [ai-insurance-primer.md]
terms: [Tolerance band, Deductible, Capital, Reinsurer, Basis risk, Typical miss, Gross miss, Lean]
---

# Insuring any AI product: seven questions to ask, three examples, the argument in ten lines and the helmet

> From the book's insurance primer. The figures for the estimator come from the project's own analysis, a simulation on stated assumptions, and none is a quote from an insurer.

## In short

- **Seven questions** apply to any AI product whose mistakes cost money: the task, the cost of a miss, the benchmark, the test record, the tolerance band, what the customers' losses have in common, and who sells the policy.
- **Three products** show how the answers differ: a chatbot's truth arrives at once, a loan model's years later, and an estimator's on award day.
- **Ten lines** hold the primer's whole argument, from the swap at the heart of insurance to where the project's own prototype stands.
- **The helmet:** insurance does not prevent a fall. It makes the fall survivable, and insurers will not sell it until standards and test records are in place.

## Seven questions for any AI product

The estimator is one case. The primer says the same seven questions apply to any AI product whose mistakes cost money.

1. **What is the task?** Name one job the AI does, as narrowly as you can.
2. **What does a miss cost, and who pays today?** If nobody loses money, there is nothing to insure.
3. **What is the benchmark?** Either the truth arrives later, or both sides accept a reference in its place.
4. **What is the test record?** How many cases, how close to real use, measured against what, and who ran the test.
5. **Where is the tolerance band?** The size of miss that users can live with becomes the deductible.
6. **What do the customers' losses have in common?** The answer sets the cap, the capital and the case for a reinsurer.
7. **Who sells the policy, and what does selling it cost?** The cheapest seller is usually whoever already has the customer.

| | A customer-service chatbot | A loan-approval model | The estimator |
|---|---|---|---|
| The task | Answer questions about one company's rules | Approve or decline one kind of loan | Price one kind of construction job |
| A miss | A wrong promise to a customer | A loan that is not repaid | A bid that is too low |
| The benchmark | The company's written rules | Whether the loan defaults | A published reference price |
| When the truth arrives | At once | Years later | On award day |
| What customers share | The model, and the company's own documents | The model, and the economy | The model, and its price data |

## The whole argument in ten lines

The primer ends its fourth part with its argument in ten lines, for readers in a hurry.

1. Insurance swaps a small certain cost for protection from a large uncertain one. People pay more than the average loss because the worst case hurts more than the average says.
2. A pool is predictable only when its losses arrive separately. One AI model serving every customer is one coastline. In the worked example that shared risk is about a third of the price.
3. A premium pays the claims, the costs and a return on the capital held against the worst year. Where the bad year is shared, capital can be the largest part of what is added to the claims.
4. Crop insurance shows how to insure a business result that the customer partly controls: fix what is expected in advance, pay on published numbers, and leave the first slice of a loss with the customer.
5. The price of paying on published numbers is basis risk. Farmers seem to accept it for the top slice of a loss and not for the bulk of it.
6. AI insurance exists, and most of it is less than two years old. It pays when a measured error rate is passed, or when an outsider makes a claim. Ordinary policies are starting to exclude AI.
7. An insurer prices a test record. It wants the lean, the typical miss, the rate of gross misses, proof that the same input gives the same answer, and a version that stays put.
8. A short record gets partial weight. A hundred clean test cases cannot rule out a failure every 34 tries.
9. In the worked example the policy costs about $3,000 on an $8 million job once the estimator reaches a typical miss of 4.5 percent. On the insurer's own capital the policy is only just worth that price to the contractor, and below a typical miss of about 4 percent it is not. With a yearly cap, or a reinsurer at the price assumed, it costs a fifth to a third less and is worth buying. Above about 8 percent the estimator no longer beats estimating by hand.
10. The project's prototype is at about 17 percent on its own account, and about 18 percent as measured against winning bids. The published reference price and the independent test record that the design needs do not exist yet, and they come first.

## The helmet

The primer closes with a picture. Steve Jobs called the computer a bicycle for the mind, and the writer Venkatesh Rao has carried the image over to AI. A person who checks every answer the machine gives is riding with training wheels. The primer calls that the right way to start, and also slow, and not what a bicycle is for.

Insurance is the helmet. A helmet does not prevent a fall. It makes the fall survivable, and it makes a careful rider willing to set off. The places where cycling is safest did not get there with helmets alone: they built lanes, wrote rules, and grew a habit of watching for riders. For AI products the lanes are standards and test records, and the primer's third part shows that insurers will not sell the helmet until the lanes are there ([where this leads](bp-future.md)).

The primer says that may be the most useful thing the insurance view offers. An insurer is a party with money at stake and no reason to be polite about the machine. Before it will sell a policy, the product's error has to be measured on a fair test, its versions locked, its outputs logged, and its worst day given a size. In the primer's last words, a product that can be insured is one whose risks somebody has taken the trouble to count.
