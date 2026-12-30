# Wedding venue software: what happens when the guest list changes?

A couple tells you they expect 140 to 160 people. The garden seats 180. The room you use when it rains seats 150.

When you open the tour notes on Saturday morning, which number do you see?

[Download the Excel worksheet](https://raw.githubusercontent.com/saschawitaseck/wedding-venue-software-research/main/scorecard.xlsx) · [Read all ten checks](scorecard.csv) · [Reproduce the research](#reproduce-the-research)

This is a fictional example, but it grew out of a question we could measure. How often does a venue website show a guest figure **and** give the couple a clear place to enter theirs?

[Check the Carver payment preview against three fictional jobs](walkthrough.md) · [Report an observation](https://github.com/saschawitaseck/wedding-venue-software-research/issues/new?template=observation.md)

## What a couple can tell you before the tour

In a study of 15,888 US wedding venue websites, Carver identified 2,567 sites where the selected event form mentioned weddings. Among those, 1,293 sites showed at least one “up to” guest figure. On **543 of those 1,293 sites**, the scan couldn't identify a guest-count field from its label or input hints.

| Guest figures found on the site | Selected forms mentioning weddings | Identifiable guest field | Broader wording match |
|---|---:|---:|---:|
| None | 1,274 | 646 | 805 |
| One | 701 | 407 | 482 |
| Two or more | 592 | 343 | 429 |

The distinction matters. A free-text box might let someone type “140 to 160.” A field labeled “Guests” might accept only one number. We did not submit the forms or check how a CRM handled a range. That is the part to try in a demo.

[Original study and sampling rules](https://meetcarver.com/wedding-venue-industry-index) · [Breakdown](results/guest-count.csv)

## Is that the Saturday price or just the deposit?

[Read the December 29 analysis and try the two-minute exercise](saturday.md). We found a four-digit or larger dollar amount on 384 sites. On 266 of those we couldn't confirm a Saturday rental or package price in the sampled pages.

## Can we afford a Saturday here?

In a separate study, we read up to four pages each on 1,000 venue sites across ten states. We found a Saturday rental or package price on 118 sites. A starting price or range could qualify. Here’s what else appeared in the text on those 118 sites.

| Wording found alongside a Saturday price, anywhere on the scanned pages | Sites |
|---|---:|
| Both fees and availability | 19 |
| Fees only | 25 |
| Availability only | 23 |
| Neither | 51 |

“Check availability” counted even if the couple still had to call. A mention of a cleaning fee counted without a dollar amount. The scan could miss PDFs, photos and booking widgets. These counts describe the samples. They cannot tell us which Saturdays were open, what couples paid or how many bookings a venue won.

[Original study and definitions](https://meetcarver.com/wedding-venue-pricing-study) · [All eight combinations](results/saturday.csv)

## A practical test for a wedding venue CRM

Start with the rain room. Then follow one booking from a price change to a supplier declining a new date. Ask the person running the demo to show the record on screen. Use fictional names and a sandbox, with outgoing messages and real payments disabled.

| Moment | Change to make | Where to look |
|---|---|---|
| First inquiry | Enter 140–160 guests | Both numbers should reach the tour notes. The indoor limit matters. |
| Quote | Lower outside catering from $275 to $150 on a $10,000 rental | With $3,000 paid and no tax, the contract should show $10,150 and the balance should be $7,150. |
| Payment | Record the same payment reference again | Count receipts and look for the old balance reminder. |
| Reschedule | The venue and photographer can move. The caterer cannot. | Look up the original date, deposit and each supplier’s commitment before anyone accepts a change. |

The [workbook](scorecard.xlsx) has three identical product sheets. Use **Observed** for behavior demonstrated in the test. Record retyping as **Manual**. Leave a claim **Untested** until you see it. Use **Out of scope** for a feature the product doesn't offer. A single issue that could double-book your room deserves attention even if every other test passes.

These checks also work outside weddings. A florist can try moving a delivery after the driver has accepted it. A repair shop can change an estimate after the customer has approved the first version. In both cases the useful question is what happens to the original agreement.

## Reproduce the research

Download the repository and run the following command with Python 3.9 or later. The script needs only the Python standard library and runs offline.

```sh
python3 reproduce.py
```

The script verifies the two included CSV snapshots, reconciles the geographic totals and regenerates the tables in [results](results/). It reproduces the calculations from published classifications. It does not repeat the underlying website visits. See [methods and limitations](METHODS.md).

## Who made this?

[Carver](https://meetcarver.com/what-is-carver) is the all-in-one platform local businesses run on, starting with wedding venues. It answers customer inquiries with AI drafts the owner approves, tracks bookings, dates and payments, and writes follow-ups, and it is building a way for local owners to work together. Carver funded the research and created the worksheet. No vendor, including Carver, has been scored here. The scenarios describe things to check, not claims about a product.

Suggested citation: Carver, *Wedding venue software: what happens when the guest list changes?* December 29, 2026. Cite the [versioned snapshot](https://github.com/saschawitaseck/wedding-venue-software-research/tree/v1.0.0) and the study used. For corrections, identify the table and calculation without including any customer information.

## License

Apache-2.0. See [LICENSE](LICENSE).
