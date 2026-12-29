# Methods and limits

Both source files are frozen copies of public Carver research. The samples may overlap. Never add their site counts or try to join their rows.

## Guest count · December 23, 2026

[Source report](https://meetcarver.com/wedding-venue-industry-index) · [Original CSV](https://meetcarver.com/wedding-venue-industry-index.csv) · [Snapshot](data/wedding-venue-industry-index.csv)

The study examined 91,549 saved page texts from 15,888 selected US venue websites. A website is the unit. One operator can have multiple websites. The sample was not random. One event form per site was selected where possible. The question here concerns the 2,567 selected forms that mentioned weddings. Guest figures could appear elsewhere on the site and may describe different rooms or layouts.

The US row includes the other geographic rows. The last nine columns give the form breakdown for the US only. Blank geographic cells are unavailable, never zero. The first seven count columns after the area name describe sites, guest wording, multiple guest figures, parking wording, parking plus access wording, event forms and wedding forms.

For the US row, group forms by zero, one or several guest figures on the site. Add the single and several groups to obtain 1,293. Within those groups, 407 + 343 = 750 had a strict guest field. Subtracting gives 543 without a strict match. Of all 2,567 selected wedding forms, 750 (29.2%) met both criteria. Broadening the field search gives 911 (35.5%). Looser wording can include guest rooms or invitations. The scan did not test submission, measure accessibility or establish what any software stored.

## Saturday pricing · December 22, 2026

[Source report](https://meetcarver.com/wedding-venue-pricing-study) · [Original definitions](https://meetcarver.com/wedding-venue-study.txt) · [Original CSV](https://meetcarver.com/wedding-venue-study.csv) · [Snapshot](data/wedding-venue-study.csv)

The original study selected the first 100 qualifying sites per state in the source order for CA, FL, GA, MI, NC, NY, OH, PA, TX and VA. The scan covered 2,565 HTML pages across 1,000 websites. It started at the listed address and followed up to three links. The original classification used AI assistance. The anonymous site codes cannot be used to verify an individual venue here.

| Field | Meaning |
|---|---|
| site, state, pages | Anonymous row code, state and pages read |
| amount, home | Dollar amount of at least four digits found anywhere scanned or on the initial page, respectively |
| pricing, saturday | Pricing or Saturday wording |
| dates | Availability wording such as “open dates” or “check availability” |
| fees | Wording about fees such as cleaning, service or cake cutting |
| sat_amount | Saturday wording within 80 intervening characters of a qualifying amount on the same page |
| quote | Saturday rental or package price confirmed in context, including ranges and explicit Saturday weekend rates. Deposits alone and minimum spend alone were excluded. |
| pricing_only | Pricing wording without a qualifying amount |

For each site the script counts its combination of quote, dates and fees. A flag of 1 means a match, 0 means no match in the sampled text. Filter to quote = 1 to reproduce the four rows in the article. The method can miss smaller prices, documents, images and interactive calendars. It does not estimate affordability, conversions or national prevalence.

## Software evaluation

The worksheet contains hypothetical exercises. It has no connection to a venue, a bank, a calendar or a customer. Record the plan, product version and date before comparing software. Do not equate an unanswered question with a failed test. Keep completed worksheets private if they contain commercial details.
