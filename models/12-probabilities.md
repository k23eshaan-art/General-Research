[General Research](../README.md) / Statistical learning / 12

# What does a 70% forecast promise?

A courier predicts a 70% chance of late delivery. The parcel arrives on time. How much does that outcome tell you about the forecast?

**Thesis.** One outcome contributes to a probability score. Calibration describes what happens across many comparable predictions. Acting on a prediction also requires a cost model.

## Score the forecast before choosing a threshold

Give a late parcel outcome 1 and an on-time parcel outcome 0. For a forecast probability $p$ and outcome $y$, the binary Brier loss is $(p-y)^2$. The opening prediction scores 0.49 if on time and 0.09 if late. Lower is better.

If the real chance of delay is $q$, the expected loss is

$$
q(1-p)^2+(1-q)p^2=q(1-q)+(p-q)^2.
$$

The first term is uncertainty in the outcome. The second is minimized by reporting the true probability. A forecast of 0.70 can be entirely appropriate on a day when the parcel arrives on time.

## Audit ten synthetic deliveries

| Forecast | Deliveries | Late | On time | Observed late fraction | Total squared loss |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 5 | 1 | 4 | 0.20 | 0.80 |
| 0.70 | 5 | 3 | 2 | 0.60 | 1.25 |

The second row contributes $3(0.3)^2+2(0.7)^2=1.25$. Across ten deliveries the average is 0.205. Suppose a prior training period supplied a constant forecast of 0.40. It scores $[4(0.6)^2+6(0.4)^2]/10=0.24$ here.

The richer forecast separates groups with different observed frequencies. Its upper group overpredicts by ten percentage points in this small sample. Moving one parcel from on time to late changes that group's observed fraction by twenty points. Avoid drawing a firm calibration conclusion from five observations.

## Turn a probability into an action

A delay costs ten service credits. Rerouting costs three credits and, for this example, completely prevents the delay. Expected cost without action is $10p$. Reroute when $10p>3$. The implied cutoff is 0.30.

On the invented table, rerouting the five high-risk deliveries would cost 15 credits. The one remaining delay would cost 10. Total cost is 25, compared with 40 for doing nothing or 30 for rerouting everything. This comparison assumes known original outcomes and perfectly effective intervention. Once a system actively reroutes parcels, observed outcomes change. An on-time rerouted parcel cannot tell you by itself whether it would have been late.

## Build an evaluation readers can inspect

Keep a chronological training period, a later calibration period and a separate test period. Define the deadline for each outcome and exclude unresolved deliveries from scoring until their labels mature. Report how many remain unresolved. Publish group sizes, average forecast, observed frequency, Brier loss and cost under a fixed action rule. If the model issues continuous probabilities, choose bins before reading test outcomes.

The same design applies to predictions that a process will hit a threshold by a deadline. A path observed for the full duration without a hit has binary outcome zero. A path lost halfway through may have an unknown outcome. Its missing endpoint deserves a separate count.

**Try it.** Suppose rerouting prevents only half the delays that would otherwise occur. What changes?

**Check.** The expected benefit becomes $5p$. Rerouting pays when $p>0.60$. The probability forecasts can remain unchanged while the preferred action changes.

Further reading · [Probability calibration and the limitations of a single score](https://scikit-learn.org/stable/modules/calibration.html).

---

Previous · [Predicting the size of an error](../models/11-variance.md)  
Next · [The queue forecast challenge](../projects/queue-audit.md)
