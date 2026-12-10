"""Performance metrics recorded for every strategy (see the Research brief).

All functions take monthly data: an equity curve indexed by month-end dates,
or per-trade profit and loss in dollars.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

MONTHS_PER_YEAR = 12


def returns_from_equity(equity: pd.Series) -> pd.Series:
    """Monthly simple returns of an equity curve."""
    return equity.pct_change().dropna()


def cagr(equity: pd.Series) -> float:
    """Compound annual growth rate of a monthly equity curve."""
    years = (len(equity) - 1) / MONTHS_PER_YEAR
    if years <= 0:
        return float("nan")
    return float((equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1)


def sharpe(returns: pd.Series, risk_free: pd.Series | float = 0.0) -> float:
    """Annualised Sharpe ratio of monthly returns in excess of the risk-free rate."""
    excess = returns - risk_free
    std = excess.std(ddof=1)
    if not std or np.isnan(std):
        return float("nan")
    return float(excess.mean() / std * np.sqrt(MONTHS_PER_YEAR))


def max_drawdown(equity: pd.Series) -> float:
    """Worst fall from a running peak, as a negative fraction (e.g. -0.35)."""
    return float((equity / equity.cummax() - 1).min())


def profit_factor(trade_pnl: pd.Series) -> float:
    """Gross profit divided by gross loss over closed trades."""
    gains = trade_pnl[trade_pnl > 0].sum()
    losses = -trade_pnl[trade_pnl < 0].sum()
    if losses == 0:
        return float("inf") if gains > 0 else float("nan")
    return float(gains / losses)


def win_rate(trade_pnl: pd.Series) -> float:
    """Share of closed trades with a positive profit."""
    if len(trade_pnl) == 0:
        return float("nan")
    return float((trade_pnl > 0).mean())


def summary(
    equity: pd.Series,
    trade_pnl: pd.Series,
    risk_free: pd.Series | float = 0.0,
) -> dict[str, float]:
    """The five metrics that go into every results/<week>/<strategy>/metrics.csv."""
    return {
        "profit_factor": profit_factor(trade_pnl),
        "win_rate": win_rate(trade_pnl),
        "sharpe": sharpe(returns_from_equity(equity), risk_free),
        "cagr": cagr(equity),
        "max_drawdown": max_drawdown(equity),
    }
