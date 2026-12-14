[General Research](../README.md) / Statistical learning / 08

# A fair contest between forecasts

Two teams forecast tomorrow's waiting time. One makes a prediction every day. The other stays silent when the queue becomes unusually long. Comparing their average errors can reward silence.

**Thesis.** A forecast comparison requires the same information cutoff, target and scoring cases for both contestants. Availability remains a separate outcome.

## First set the clock

At the end of day $t$, forecast the reading at the end of day $t+2$. A training example that starts on day 5 needs the day 7 outcome. At the end of day 6 its inputs exist, but its label is still unknown.

| Decision after day | Latest training origin with known two-day outcome | Forecast target day |
|---:|---:|---:|
| 6 | 4 | 8 |
| 7 | 5 | 9 |
| 8 | 6 | 10 |

If outcomes arrive a day late, shift that middle column back one more day. Always use actual release times when available. Compute averages, scaling constants, feature rankings and missing-value replacements inside each training period. A full-history standard deviation can disclose the size of a future shock.

## Then compare paired errors

Here are four invented forecasts. A predicts the last known value. B is a fitted model that can fail to return a prediction. Squared error is the square of forecast minus outcome. Smaller is better.

| Origin | Outcome | A | B | A squared error | B squared error |
|---|---:|---:|---:|---:|---:|
| Mon | 10 | 9 | 8 | 1 | 4 |
| Tue | 12 | 11 | 12 | 1 | 0 |
| Wed | 11 | 10 | 9 | 1 | 4 |
| Thu | 30 | 12 | Missing | 324 | — |

A averages 81.75 over four cases. B averages about 2.67 over three. On the same three cases A averages 1 and B averages 2.67. The ranking reverses. The paired differences B minus A are 3, −1 and 3. Their mean is 5/3.

If the intended system uses A whenever B fails, that combined policy has mean loss $(4+0+4+324)/4=83$. Report both the matched comparison and this full-coverage score. A fallback chosen after seeing the failures needs a new evaluation.

## Build a rolling evaluation

1. Reserve a final chronological block. Use earlier data for training and model selection.
2. Choose an expanding history or a fixed-length trailing window. At each origin train using only labels known by the cutoff. Save the prediction and any failure reason before seeing the outcome.
3. Attach outcomes when they become available. Preserve a shared row identifier for each origin, horizon and target definition.
4. Publish availability, paired mean loss, the distribution of paired differences and performance of the declared fallback. Report missing outcomes separately from missing predictions.
5. Freeze the selected method and evaluate once on the final block. If that result changes the design, call it development evidence and seek another untouched period.

Adjacent two-day forecasts can share future shocks. A count of rows alone overstates how much independent evidence you may have. Compare results across time blocks and check sensitivity to non-overlapping origins. For interval estimates, choose a dependence-aware method and justify its assumptions.

**Try it.** If B produced 14 on Thursday, what would its four-day score be?

**Check.** Thursday contributes 256. The updated mean is 66, now lower than A's 81.75. One extreme day determines the ranking. Report that sensitivity alongside the mean.

Further reading · [Hyndman and Athanasopoulos on rolling forecast origins](https://otexts.com/fpp3/tscv.html).

---

Previous · [When a promising route runs out of capacity](../algorithms/07-capacity.md)  
Next · [What a half-life predicts](../models/09-mean-reversion.md)
