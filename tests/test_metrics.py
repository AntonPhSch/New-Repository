import math

import pandas as pd

from src.metrics import cagr, max_drawdown, profit_factor, sharpe, win_rate


def test_cagr_doubling_over_one_year():
    equity = pd.Series([100.0] + [None] * 11 + [200.0]).interpolate()
    assert math.isclose(cagr(equity), 1.0)


def test_max_drawdown():
    equity = pd.Series([100.0, 120.0, 90.0, 130.0])
    assert math.isclose(max_drawdown(equity), -0.25)


def test_profit_factor_and_win_rate():
    pnl = pd.Series([30.0, -10.0, 20.0, -10.0])
    assert math.isclose(profit_factor(pnl), 2.5)
    assert math.isclose(win_rate(pnl), 0.5)


def test_sharpe_is_annualised():
    returns = pd.Series([0.02, 0.00, 0.02, 0.00])
    expected = 0.01 / pd.Series([0.02, 0.00, 0.02, 0.00]).std() * math.sqrt(12)
    assert math.isclose(sharpe(returns), expected)
