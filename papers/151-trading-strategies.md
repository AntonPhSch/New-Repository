# 151 Trading Strategies — Kakushadze & Serur (2018)

SSRN 3247865. A catalogue of more than 150 strategies across options, stocks, ETFs, fixed income,
futures, FX, crypto and more, each with its formulas and literature references. It is a reference
work, not a single study with one result.

## Relevant for this project

| Section | Strategy | Fit |
|---|---|---|
| 3.1 | Price momentum (12-1, skip month) | Our baseline |
| 3.6 | Multifactor portfolio (averaged ranks) | Combine momentum with value |
| 3.7 | Residual momentum (momentum after removing Fama-French factors) | Chosen for week 1 |
| 4.1 | Sector momentum rotation, with MA filter | The pitch baseline |
| 4.1.2 | Dual momentum (market trend filter) | Protection against momentum crashes |
| 4.2 | Alpha rotation (rank by factor alpha) | Sector version of residual momentum |

## What was useful

The formulas for the momentum family and the list of design choices: ranking criterion,
skip period, holding period and weighting. Most strategies in the book are long-short decile
portfolios, so they need adapting to five long-only positions.
