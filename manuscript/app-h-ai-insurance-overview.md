# Appendix H. AI insurance: an overview

*Can an AI product be insured? A short guide*

A short guide for readers who have never looked at insurance from the insurer's side. It applies to any AI product that makes decisions with money riding on them: pricing a job, approving a loan, reading a scan, answering a customer. The two figures come from a simple illustrative model, not from any real product. Dollar figures are US dollars. [Appendix I, the full primer](app-i-ai-insurance-full-primer.md), works the same ideas through one example from start to finish: an AI estimator pricing an $8 million construction bid.

**The short answer.** An AI product's mistakes can be insured when four things hold. Its error has been measured on a fair test. The policy pays on numbers that neither side can move. The customer keeps the first part of any loss. And the insurer can survive the day the AI is wrong for every customer at once. Insurers already sell policies of this kind for some AI products, and the market is less than two years old.

## 1. How insurance works

**A swap.** The customer trades a small, certain cost for protection from a large, uncertain one. People pay more than the average loss because the worst case hurts more than the average says.

**A pool.** An insurer can promise to pay because it holds many policies whose losses arrive separately. One house burns; the street does not. The pool's total is easy to predict even when no single policy is.

**The shared bad year.** A pool stops being predictable when its losses arrive together, as a hurricane hits a whole coastline. An AI model that serves every customer is one coastline: when it is wrong, it can be wrong for all of them at once. This is the central problem in insuring AI.

**What a premium pays for.** The expected claims, the cost of handling them, the cost of selling and running the policy, and a return on the capital the insurer holds against its worst year. Where the bad year is shared, that capital can be the largest thing added to the claims.

**Passing the bad year on.** An insurer can buy insurance of its own (reinsurance) for its worst years, or write a yearly cap into the policy so its total payout is limited.

## 2. What crop insurance teaches

Crop insurance is the closest working model. It insures a business result, a farm's revenue or margin, that the farmer partly controls. In the United States from 2014 to 2023, farmers paid about $46 billion in premiums and were paid about $99 billion in claims; the government pays part of the premium. Three habits make it work, and each carries over to AI.

1. **Fix what is expected in advance.** The guarantee is set before planting, from the farm's own history.
2. **Pay on published numbers.** Some policies pay on county yields and published prices, not on the farmer's own word. Neither side can move them.
3. **Leave the first slice with the customer.** The farmer keeps the first part of any loss, so it still pays to farm well.

The price of paying on published numbers is **basis risk**: the farm can lose when the county does not, and get nothing. Farmers seem to accept that for the top slice of a loss and not for the bulk of it. County-only policies cover under 3 million acres, against about 215 million for policies built on the farm's own revenue.

## 3. Who insures AI today

As of late 2026 the market comes in four kinds.

- **Guarantees** that pay when an AI's measured error rate passes an agreed level: Munich Re and Armilla.
- **Liability policies** that pay when an outsider makes a claim against the AI's user: Armilla, Testudo, Relm and HSB, among others.
- **Clauses and standards.** Clauses added to ordinary policies, and standards such as AIUC-1 that set what a product must show before it is covered.
- **Exclusions.** Ordinary policies are starting to leave AI out.

Outside the guarantees, little covers a customer's own loss from a wrong answer.

## 4. How the four numbers fit together

Four numbers set the price of insuring an AI product.

- **The spread of its outputs.** How far an ordinary answer misses the right value. This guide calls it the typical miss.
- **The anticipated loss.** What the policy can expect to pay, on average, for each output.
- **The deductible.** The part of any miss the customer keeps.
- **The premium.** What the customer pays for the policy.

The two figures show how they connect in a simple model. Each output misses by an amount that follows a bell curve. The policy pays the part of a miss beyond the deductible. One year in 15 is a shared bad year, when every output leans 6% the wrong way at once. The figures are illustrations of the mechanism, not prices for any product.

![Figure 1. Top: three bell curves of misses, with typical misses of 2%, 4% and 8%, and dashed lines at 5% either side marking the deductible; the tails beyond the lines, which the policy pays, are shaded blue and grow with the spread. Bottom: the anticipated loss per output, in % of the value at stake, rising with the typical miss from 1% to 10%, one line for each deductible of 0%, 2.5%, 5% and 10%. With no deductible it rises steadily to about 8%; with a 10% deductible it stays near zero until a typical miss of about 5% and reaches about 1.7% at 10%.](../images/ai-insurance/anticipated-losses.png)

**Figure 1: spread and deductible set the anticipated loss.** The wider the bell curve, the more of it lies beyond the deductible, and the more the policy pays. The deductible takes the small misses, which are the common ones. Take a product with a typical miss of 4%, on a decision worth $1 million. With no deductible, the policy expects to pay about $34,000 (3.4% of the value). With a 5% deductible it expects to pay about $5,200 (0.52%).

![Figure 2. Top: the premium per output, in % of the value at stake, against the typical miss from 1% to 10%, one line for each deductible; at a 4% typical miss it is about 4.5% with no deductible, 2.1% at 2.5%, 0.8% at 5% and 0.08% at 10%. Bottom: with a 5% deductible, the share of the premium that goes to claims in ordinary years, claims in the shared bad year, the insurer's costs, and the return on capital held for the bad year. At a typical miss of 2% close to nine tenths of the premium is the shared bad year, in claims and capital; at 8% it is about one eighth.](../images/ai-insurance/premium-build.png)

**Figure 2: from anticipated loss to premium.** The premium is the anticipated loss, plus the insurer's costs, plus a return on the capital it holds for the shared bad year. In the same example, with a 5% deductible, the premium is about $8,100 (0.81% of the value) against an anticipated loss of $5,200. A bigger deductible cuts the premium sharply: at 10% it falls to about $760.

The lower panel holds the surprise. A deductible removes the ordinary misses, but not the shared bad year, because in that year every output leans the same way. So the more reliable the product, the more of its premium pays for the bad year. At a typical miss of 2%, close to nine tenths of the premium is the shared bad year. At 8%, it is about one eighth. For a very accurate product, the price of insurance is set less by its everyday accuracy than by how badly, and how often, it can go wrong for everyone at once. That is why a yearly cap, a reinsurer, or customers spread across several versions and vendors can matter more than another point of accuracy.

## 5. What an insurer needs to see

An insurer prices a test record, not a promise. It wants five things from it.

1. **The lean.** Does the AI run high or low on average?
2. **The typical miss.** How far off is it on an ordinary case? This is the spread in the figures.
3. **The wild misses.** How often is it very far off?
4. **Repeatability.** Does the same input give the same answer?
5. **A version that stays put.** The product tested is the product insured.

A short record gets only partial weight. A hundred clean test cases cannot rule out a failure every 34 tries, so rare, large misses take thousands of cases to count.

**Say what the miss is measured against.** A miss against the right answer for this customer is not the same as a miss against a market average or another tool's answer. A record measured against the wrong yardstick can make a product look better or worse than it is.

**Before it can be insured,** a product needs four things in place:

| The condition | What it takes |
| --- | --- |
| The error is measured on a fair test | An independent test, large enough to count the rare misses, on the version being sold |
| The policy pays on numbers neither side can move | A published reference or an agreed measurement, fixed before the loss |
| The customer keeps the first part of any loss | A deductible, and a share of the loss beyond it |
| The insurer survives the shared bad day | Capital, a reinsurer or a yearly cap, and a fault caught and fixed quickly |

**The helmet.** If AI is a bicycle for the mind, a person checking every answer is riding with training wheels. Insurance is the helmet. It does not prevent a fall; it makes the fall survivable, and makes a careful rider willing to set off. But insurers will not sell the helmet until the lanes are built: standards, test records and a worst day given a size. A product that can be insured is one whose risks somebody has taken the trouble to count.

*The figures are drawn by `images/ai-insurance/generic_figures.py`. The model's assumptions: misses follow a bell curve; one shared bad year in 15, when every output is 6% off the same way; the insurer's costs are 25% of claims; and it charges 10% a year on capital equal to the bad year's claims less the average claims. They are illustrations, not measurements of any product.*
