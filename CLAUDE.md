# Instructions for AI assistants

- Log every idea and every combination you test as a new row in `research_log.md`, including
  failed ones and parameter changes. Never delete rows.
- Signals may only use data available at the close of the rebalance date. Orders are filled at
  the next open. Flag any code that could look ahead.
- Use point-in-time S&P 500 membership, never today's constituents.
- Charge $3 on every buy and every sell.
- Never run anything on the holdout period (2020 onward) unless explicitly asked.
- Write results with `src/report.py` into `results/week_<n>_tests/<strategy>/`.
