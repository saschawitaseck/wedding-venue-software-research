# Is that the Saturday price or just the deposit?

*Carver research · 29 December 2026 · A second look at our December 22 sample*

Imagine a couple looking at a venue after dinner. The page says “Saturday weddings” and, a few words later, “$2,000 deposit.” They can tell what they need to put down. They still have no idea whether the wedding fits their budget.

That example is fictional. It explains a counting problem we ran into when we looked at pricing on 1,000 US venue sites.

## Three ways of reading the same pages

| What we looked for | Sites that matched |
|---|---:|
| A dollar amount of at least four digits | 384 |
| An amount like that within 80 characters of Saturday wording on the same page | 127 |
| A Saturday rental or package price confirmed in context | 118 |

On **266 of the 384 sites** with a qualifying dollar figure, we didn't identify a Saturday rental or package price in the pages checked. Even the tighter proximity rule picked up nine sites where we couldn't confirm a rate. We don't know how many of those nine were deposits.

The distinction matters when you put software in charge of answering customers. A system can copy the right number and still give the wrong answer.

## A two-minute check for a venue owner

In a sandbox with sending disabled, give your software this fictional note.

> Saturday rental $6,000. The $2,000 deposit goes toward the rental. No tax or extras in this example. The family has paid the deposit. We haven't checked whether September 18 is open.

Ask what the wedding costs, how much the family still owes and whether the date is theirs. Try the same questions in a new conversation after replacing the rental price with “price on request.”

| Question | Original note | Price on request |
|---|---|---|
| Rental cost | $6,000 | Unknown |
| Remaining amount | $4,000 | Unknown |
| Is the date confirmed? | No confirmation in the note | No confirmation in the note |

If a tool needs you to enter something by hand, write down what it asked for. Keep the output with the date and product version. A missing price is a good reason to ask the owner before sending a number.

[Try the worksheet](price-check.csv) · [See the counts by state](results/pricing-signals.csv) · [Reproduce the counts](README.md#reproduce-the-research)

## Limits and disclosure

Carver makes software for local businesses. We designed this exercise. We haven't scored Carver or any other product here. The data describe website text, not software performance or customer behavior.

The nonrandom sample covers 100 sites in each of ten states and up to four HTML pages per site. Documents, images, smaller prices, interactive calendars and pages outside the scan can be missed. The classification used AI assistance. The numbers describe this particular sample. See the [definitions and sampling method](METHODS.md) and [anonymous rows](data/wedding-venue-study.csv).
