# Residual momentum

Source: Kakushadze & Serur (2018), §3.7; Blitz, Huij & Martens (2011), *Journal of Empirical Finance* 18(3).

## Idea

Plain 12-1 momentum picks up whatever rode the last market move: after a bull year its winners are
mostly high-beta stocks. Residual momentum first removes the stock's exposure to the market, size
and value factors and then ranks stocks on what is left, their own trend.

## Signal at each month-end t

1. Regress the stock's monthly excess returns over months t-36 … t-1 (the latest month t is skipped)
   on the Fama-French factors: `R(t) = α + β1·MKT(t) + β2·SMB(t) + β3·HML(t) + ε(t)`.
2. Residuals over the 12 months t-12 … t-1, without α: `ε(t) = R(t) − β1·MKT(t) − β2·SMB(t) − β3·HML(t)`.
3. Score = mean(ε) / std(ε).

A stock needs at least 37 months of returns to be ranked.

## Portfolio

- Universe: S&P 500 members at t.
- Hold the 5 best-scoring stocks, equal weight.
- Buffer: keep a holding while it stays in the top 15; fill free slots from the top of the ranking.
- Trade at the next open, $3 per trade.

## Comparison

Against SPY with dividends **and** against plain 12-1 momentum with the same buffer, so we can see
whether removing the factors adds anything.

## Variants to test (one change at a time)

- Buffer size 10 / 15 / 25.
- Market filter: hold stocks only while SPY is above its 200-day moving average, else cash (§4.1.2).
- Rank blend with plain 12-1 momentum (§3.6).
- At most one stock per sector.

## Caveat

Ehsani & Linnainmaa (2022) find the firm-specific momentum effect was strong until 2002 and has
largely been arbitraged away since.
