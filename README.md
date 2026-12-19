How many companies go public in the US each year, how much money do they raise, and how much do their shares jump on the first day? This dataset gives the number of US IPOs, the money raised, first-day returns, the money left on the table, the companies' value, age and backers for every year since 1980, from the IPO statistics kept by Jay Ritter of the University of Florida.

## What stands out

- **2026 was the year of the mega-IPO.** US IPOs raised $224 billion in 2026 (to mid-December, in dollars of the day), almost twice the previous high of $119 billion in 2021. Press coverage puts most of it down to a handful of giant listings; the companies were worth $4.2 trillion at their first closing price, nearly ten times the 2025 total.
- **Far fewer deals.** There were 87 IPOs in 2026. In the 1990s there were about 400 a year, with a peak of 677 in 1996.
- **Smaller first-day jumps than in the dot-com years.** Shares in 2026's IPOs rose 21% on their first day on average, against 71% in 1999.

## Data

- `data/ipos-per-year.csv`: one row per year: number of IPOs, money raised, money left on the table, average (equal-weighted and weighted by money raised) and median first-day return, shares of IPOs that fell or stayed flat on the first day, total market value at the first close, median company age and the number of IPOs backed by venture capital or buyout funds and in technology.

The current year runs to the date of Ritter's latest update (14 December 2026 for Tables 1 and 1a and 16 December for Table 4 in this version).

## Method and caveats

Ritter counts operating-company IPOs with an offer price of at least $5 that list on the NYSE, Nasdaq or Amex; he leaves out ADRs, unit offers, SPACs, closed-end funds, REITs, natural resource limited partnerships, banks and savings institutions and small best-efforts offers, so his counts are lower than those that include SPACs or foreign listings. Dollar amounts are not adjusted for inflation, which matters for comparisons with the 1990s: in today's money the IPOs of 1999 and 2000 together raised more than those of 2026 (about $247 billion in 2025 dollars, by Ritter's Table 4f). Money raised excludes over-allotment (greenshoe) shares. The first-day return runs from the offer price to the first closing price. The figures come from Tables 1, 1a and 4 of his PDF; Tables 1 and 1a differ slightly for four years (1991, 2001, 2011 and 2017, by at most $0.05 billion or 0.6 points), and this dataset uses Table 1.

## Source and licence

Jay R. Ritter, [Initial Public Offerings: Updated Statistics](https://site.warrington.ufl.edu/ritter/ipo-data/), University of Florida, Tables 1, 1a and 4 (updated 14 to 16 December 2026), retrieved 19 December 2026 and archived in `archive/`. Ritter states no licence (the site carries a University of Florida copyright notice). The figures are factual statistics, reproduced here with citation; credit Jay R. Ritter, University of Florida.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) downloads Ritter's PDF every Monday (`scripts/fetch.sh`, which extracts its text with pdftotext), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check. The figures quoted above are for 2026 and will change as Ritter updates the year.
