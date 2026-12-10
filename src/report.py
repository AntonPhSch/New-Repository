"""Write a strategy's results folder in the format every strategy uses.

    results/<week>/<strategy>/
        equity_curve.png   strategy vs. SPY with dividends
        metrics.csv        strategy and benchmark side by side
        notes.md           what was tested and why
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from src.metrics import cagr, max_drawdown, returns_from_equity, sharpe, summary

NOTES_TEMPLATE = """# {strategy}

## What
<!-- signal, universe, rebalancing, parameters -->

## Why it should work
<!-- the economic idea, paper it comes from -->

## Result
<!-- beats SPY on Sharpe and CAGR? keep / park, and why -->
"""


def write_results(
    out_dir: str | Path,
    strategy: str,
    equity: pd.Series,
    trade_pnl: pd.Series,
    benchmark: pd.Series,
    risk_free: pd.Series | float = 0.0,
) -> Path:
    """Save plot, metrics and a notes template; return the folder path.

    equity and benchmark are monthly equity curves on the same dates.
    An existing notes.md is never overwritten.
    """
    folder = Path(out_dir) / strategy
    folder.mkdir(parents=True, exist_ok=True)

    bench = benchmark / benchmark.iloc[0] * equity.iloc[0]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(equity.index, equity.values, label=strategy)
    ax.plot(bench.index, bench.values, label="SPY (with dividends)", alpha=0.8)
    ax.set_ylabel("Account value ($)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(folder / "equity_curve.png", dpi=150)
    plt.close(fig)

    bench_metrics = {
        "profit_factor": float("nan"),
        "win_rate": float("nan"),
        "sharpe": sharpe(returns_from_equity(bench), risk_free),
        "cagr": cagr(bench),
        "max_drawdown": max_drawdown(bench),
    }
    table = pd.DataFrame(
        {strategy: summary(equity, trade_pnl, risk_free), "SPY": bench_metrics}
    )
    table.to_csv(folder / "metrics.csv", float_format="%.4f")

    notes = folder / "notes.md"
    if not notes.exists():
        notes.write_text(NOTES_TEMPLATE.format(strategy=strategy), encoding="utf-8")
    return folder
