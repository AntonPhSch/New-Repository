# Systematic Trading Project

Research code for the Systematic Trading Project of the Aachen Investment Club (AIC Quant):
building a systematic, long-only stock strategy that beats the S&P 500 on a small account.

## The challenge

| Constraint | Value |
|---|---|
| Capital | $5,000 |
| Positions | 5, long-only, fractional shares |
| Rebalancing | Monthly; signal on the close, orders at the next open |
| Costs | $3 per trade |
| Universe | S&P 500, point-in-time membership incl. delisted stocks |
| Benchmark | SPY with dividends |

A strategy counts as better than the index if it has a higher Sharpe ratio **and** a higher CAGR,
after costs and out-of-sample; a lower max drawdown is preferred. Testing is walk-forward, the
holdout from 2020 stays untouched until the strategy is frozen, and STOXX 600 is the second
out-of-sample check.

## Repository layout

```
papers/           one summary per paper read
strategies/       one folder per strategy: spec (README.md) and code
src/              shared code: metrics and the results writer
results/
  week_1_tests/
    <strategy>/   equity_curve.png, metrics.csv, notes.md
research_log.md   every idea and combination tested, kept or parked
data/             market data (not committed, see data/README.md)
tests/            unit tests for the shared code
```

## Recorded for every strategy

| Metric | Definition |
|---|---|
| Profit factor | Gross profit ÷ gross loss over closed trades |
| Win rate | Share of trades that make money |
| Sharpe | Annualised mean monthly excess return ÷ its standard deviation |
| CAGR | Average growth per year |
| Max drawdown | Worst fall from a peak |

`src/report.py` writes all of them, plus the equity curve against SPY, into the strategy's
results folder:

```python
from src.report import write_results
write_results("results/week_1_tests", "residual_momentum", equity, trade_pnl, spy_equity)
```

## Setup

```sh
pip install -r requirements.txt
pytest
```

## Strategies

| Strategy | Source | Status |
|---|---|---|
| [Residual momentum](strategies/residual_momentum/README.md) | Kakushadze & Serur (2018) §3.7; Blitz, Huij & Martens (2011) | Spec written, implementation next |

Research and learning project, not investment advice.
