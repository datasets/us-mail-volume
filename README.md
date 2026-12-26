Pieces of mail handled by the US postal service in most years since 1886 (and 1847), with post offices, income and expenses since 1789. Mail volume peaked at 213 billion pieces in 2006 and has since halved, to 109 billion in 2025. From the US Postal Service's Historian and its Postal Facts.

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **The letter's long rise and fall.** The postal service handled 7 billion pieces in 1900, 45 billion in 1950 and a peak of 213 billion in 2006. By 2025 it was 109 billion, half the peak.
- **Letters and marketing mail have both fallen by about 30% since 2016**: First-Class Mail from 61 billion pieces to 42 billion in 2025, marketing mail from 81 billion to 57 billion, while packages rose from 5.2 billion to a peak of 7.6 billion in 2021 (6.8 billion in 2025).
- **Fewer post offices.** There were 76,945 post offices in 1901, the peak, and 26,362 in 2020. Expenses exceeded income in every year from 2007 to 2020.

## Data

### data/us-mail-volume.csv

One series of pieces of mail per year (130 rows): the Historian's figures for 1847 and 1886-2020 (with gaps in 1914-1922 and 1924-1925), then Postal Facts' total mail volume for 2021-2025, which USPS gives rounded to 0.1 billion.

### data/us-mail-history.csv

The USPS Historian's table, one row per year 1789-2020: pieces of mail, number of post offices, income and expenses in nominal dollars. 1789 covers three months.

### data/us-mail-recent.csv

USPS Postal Facts, fiscal 2016-2025: operating revenue and volume of all mail, First-Class Mail, shipping and packages, and marketing mail, in billions.

Values are copied from USPS. The two sources agree to within 0.1 billion where they overlap (2016-2020).

## Caveats

- **Nominal dollars.** Income and expenses are not adjusted for inflation.
- **Losses include accounting charges.** Most of the large 2012 loss was $11.1 billion that a 2006 law required for future retirees' health care, which the Postal Service [counted as a cost but did not pay](https://about.usps.com/news/national-releases/2012/pr12_131.htm).
- **Rounding.** The Historian rounds many figures to the nearest thousand or million; Postal Facts to 0.1 billion or coarser (First-Class Mail for 2023-2025 in whole billions).

## Source and licence

Sources: USPS Historian, "Pieces of Mail Handled, Number of Post Offices, Income, and Expenses Since 1789" (February 2021), https://about.usps.com/who-we-are/postal-history/pieces-of-mail-since-1789.pdf; USPS Postal Facts, https://facts.usps.com/table-facts/; both retrieved 19 December 2026. `archive/` holds both as downloaded and `SHA256SUMS`.

Licence: the figures are statistics published by the US Postal Service and, as facts, are not subject to copyright. Please credit the United States Postal Service.

## Upkeep

Frozen snapshot. USPS updates Postal Facts each year; to update, run `scripts/fetch.sh` and `python3 scripts/build.py` and update the figures quoted here.
