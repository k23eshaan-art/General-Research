[General Research](../README.md) / Data analysis / 03

# The best result in a crowded search

Imagine testing four pairs of temperature probes. One pair gives a p-value of 0.012. Another gives 0.019. Which results justify a follow-up if you promised to limit the chance of even one false rejection across the family to 5%?

**Thesis.** The search procedure changes the evidence needed to select a candidate. Later observations answer a second question about stability.

## What relationship are we testing?

Two readings can drift upward together and still drift apart. Consider daily levels for two probes.

| Day | A | B | A − B |
|---|---:|---:|---:|
| 1 | 10 | 9 | 1 |
| 2 | 12 | 10 | 2 |
| 3 | 14 | 11 | 3 |
| 4 | 16 | 12 | 4 |

The level correlation is exactly one. An engineer relying on a stable one-for-one difference would be disappointed. A different slope fits these four points perfectly. Four deterministic values cannot settle a statistical question about long-run stability.

For two processes whose levels have a unit root and whose first differences are stationary, cointegration asks whether some nontrivial linear combination is stationary. Stationarity here means a stable mean, variance and lag-dependent covariance. In the two-step Engle–Granger approach, fit a line in levels and test the residual for a unit root using the appropriate cointegration reference distribution. Fitting the line changes that distribution. An ordinary unit-root p-value for a directly observed series is an unsafe substitute.

Specify which variable goes on the left, whether to include a trend and how to choose lags before looking at the results. A failure to reject gives limited evidence when the sample is short.

## Work through Holm's procedure

These four p-values are invented. Assume each is valid under its null. Sort them from smallest to largest. Compare rank $i$ with $0.05/(4-i+1)$ and stop at the first failure.

| Rank | Raw p | Threshold | Multiplied p | Adjusted p |
|---:|---:|---:|---:|---:|
| 1 | 0.012 | 0.01250 | 0.048 | 0.048 |
| 2 | 0.019 | 0.01667 | 0.057 | 0.057 |
| 3 | 0.021 | 0.02500 | 0.042 | 0.057 |
| 4 | 0.400 | 0.05000 | 0.400 | 0.400 |

Only the first null is rejected. Rank three cannot restart the procedure. The adjusted column takes the running maximum of the multiplied values, capped at one. Restore the original candidate order when presenting the table.

Why does this work even with overlapping probe pairs? If there are $k$ true nulls, the first true null encountered has at least $k$ hypotheses remaining. Rejecting it requires some true p-value to be at most $0.05/k$. The union bound limits the probability of that event to $k$ times $0.05/k$. This argument depends on valid input p-values and a properly defined family.

## Build a search record

List every candidate and every orientation you intend to test. Keep failed fits visible. Freeze the candidate list and selection rule. On a later interval evaluate the original relationship and its forecast errors. A fresh fit on the later interval asks whether *some* relationship exists there. It can conceal a change in the original slope.

**Try it.** Make the first p-value 0.013 and repeat.

**Check.** The first threshold fails. No candidate advances. In the [field study](../study.md), one candidate survived the initial family adjustment and none survived the later screen.

Further reading · [Engle–Granger assumptions and null hypothesis](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html) and [Holm adjustment](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html).

---

Previous · [Did the gap close or did the baseline move?](../data/02-moving-reference.md)  
Next · [Can the test recognize a known answer?](../data/04-controls.md)
