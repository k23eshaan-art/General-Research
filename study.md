[General Research](README.md) / Field study

# Did the spread really converge?

**Eshaan Kumar · Research synthesis · October–November 2026**

An estimated price gap appeared to close by 7.861 basis points over two hours. Holding the original regression fixed left only 0.596. Where did the other 7.265 go?

## Abstract

This study asks whether a gap between two related price series predicts its own disappearance. It follows the investigation from a nine-pair statistical screen through simulated controls, a forecast comparison and an audit of three quote streams. The most informative result came from measuring two things separately. A fitted reference moved substantially while the original gap changed little. A simple forecast that carried the current spread forward also produced lower pooled squared error than the fitted mean-reversion model at every horizon examined.

The evidence supports redesigning the hypothesis. It leaves the existence of a profitable opportunity unresolved. The numbers below summarize earlier research reports. The linked lessons use independent synthetic examples so that readers can reproduce the reasoning without access to the original observations.

## 1. What should stay stable?

Imagine two prices quoted in dollars, one for a euro and another for a pound. Dividing dollars per euro by dollars per pound gives pounds per euro. The shared dollar unit cancels. Nothing in that arithmetic forces the resulting exchange rate to return to a constant.

This matters when comparing two log prices. Write them as $x$ and $y$. The difference $x-y$ is the log of their ratio. A fitted spread can be rewritten as

$$
x-\beta y=(x-y)+(1-\beta)y.
$$

When the fitted slope differs from one, the spread contains an additional exposure to the second price. A claim of equilibrium needs a reason why this particular combination should return to its reference. High correlation alone supplies no such reason.

## 2. A search that produced no finalist

The initial study defined nine candidate relationships before testing. It fitted level regressions and examined whether the residuals were consistent with a stable relationship under an Engle–Granger test. The training screen adjusted for multiple comparisons with Holm's method. A later validation period tested whether the evidence persisted.

| Question | Reported result |
|---|---|
| How many candidate relationships were examined? | 9 |
| How many survived the training adjustment? | 1 |
| How many passed the later cointegration criterion? | 0 |

The lone training survivor's adjusted p-value was about 0.042. Its later unadjusted p-value was about 0.977. These are results from separate periods with different adjustments. Their difference is descriptive. It is not a formal test that a structural break occurred.

A separate audit reproduced the numerical decisions. It also found that some screening steps could reject well-behaved data. Both findings matter. A reproduced calculation can still answer the wrong question.

[Work through a four-candidate screen](data/03-screening.md)

## 3. Ask the diagnostic a question with a known answer

The audit generated 100 series with uncorrelated innovations and changing conditional variance. A Ljung–Box test examined serial correlation at a nominal 1% level. The same simulated series were tested three ways.

| Input to the diagnostic | Rejections out of 100 |
|---|---:|
| Raw innovations | 56 |
| Innovations divided by the true conditional standard deviation | 2 |
| Innovations divided by an estimated conditional standard deviation | 2 |

The raw diagnostic rejected far more often than its nominal rate in this design. Volatility clustering can complicate the reference distribution used to judge the statistic. The simulation permits a comparison with the true scale that historical observations alone cannot provide. Two rejections in 100 trials are too few to certify exact calibration.

The full selection procedure also accepted only four of nine deliberately compatible positive controls. That small experiment puts a limit on the interpretation of the failed search. Zero finalists is evidence about the screen and the sample. It cannot establish that no stable relationship exists.

[Design your own controls](data/04-controls.md)

## 4. Compare forecasts against doing very little

The next investigation treated a related pair as a diagnostic case. It did not promote a rejected candidate into a validated strategy. The analysis used 29,987 aligned five-minute observations from previously studied training data. Windows spanning gaps were excluded from the horizon calculations. Each forecast was scored against the later spread using the coefficients fixed at the forecast origin.

The fitted Ornstein–Uhlenbeck model predicted gradual movement toward an estimated equilibrium. The baseline predicted no change. The table shows pooled mean squared errors in squared log-spread basis points, rounded as in the research report. A basis point here means 0.0001 in log units.

| Horizon | Evaluated origins | No change | Fitted decay | Fitted loss / baseline loss |
|---|---:|---:|---:|---:|
| 1 hour | 2,198 | 18.11 | 20.09 | 1.11 |
| 2 hours | 1,089 | 37.45 | 44.20 | 1.18 |
| 4 hours | 535 | 76.92 | 98.99 | 1.29 |
| 8 hours | 258 | 148.05 | 209.21 | 1.41 |
| 12 hours | 165 | 227.31 | 349.44 | 1.54 |

Every point estimate favors no change. At two hours, for example, 44.20 divided by 37.45 is about 1.18, or 18% more squared error. None of these five pooled comparisons met the 5% threshold after the report's broader multiple-testing correction. Sample composition changes across horizons. The ratios cannot isolate a causal effect of waiting longer.

[Fit a decay model](models/09-mean-reversion.md) · [Construct a fair comparison](models/08-validation.md)

## 5. Find the missing 7.265 basis points

A separate decomposition focused on a subset of unusually large initial deviations selected by the original model. These are directional averages for that subset. The forecast table above uses the wider sample.

Consider the same later observation under two regression lines. The first line was fitted at the start. The second line was fitted later. Compare their predictions at the same later input. The difference is the contribution from changing the reference.

| Two-hour accounting | Basis points |
|---|---:|
| Apparent closure measured with a refitted residual | +7.861 |
| Contribution needed to undo the moving reference | −7.265 |
| Closure measured with the original coefficients | **+0.596** |

The arithmetic is 7.861 − 7.265 = 0.596. About 92% of the apparent closure disappears when the old line is retained. This is a ratio of sample averages. It does not describe the percentage of individual cases that converged. Later coefficients enter only this retrospective explanation.

The distinction transfers directly to manufacturing, demand forecasting and anomaly detection. A detector that continually relearns normal behavior can stop flagging a persistent fault. A smaller anomaly score can coexist with an unchanged physical problem.

[Reproduce the decomposition with two factories](data/02-moving-reference.md)

## 6. Look for a different source of evidence

A follow-up study asked a narrower question. Did a direct exchange-rate quote agree with the rate implied by two other quotes at the same instant? This requires observations on both sides of three markets. Timestamp quality and the availability of those prices now become central.

| Stage in eight sampled hours | Count |
|---|---:|
| Recorded updates | 184,060 |
| Distinct timestamp labels | 178,616 |
| States passing the study's freshness and ambiguity checks | 587 |
| Screened states with a positive idealized quoted difference | 103 |
| Of those, states involving at least one equal bid and ask | 97 |
| Positive states remaining when every bid–ask gap was strictly positive | 6 |

An equal bid and ask is called a locked quote. It gives no assurance about available quantity. The 103 positive states formed 90 observed fragments under the study's grouping rule. Repeated observations, interruptions and shared events prevent treating those counts as independent opportunities. The six remaining states carry the same timing limitations.

The investigation stopped before a larger prospective pilot because clock alignment and the contractual meaning of the observed prices remained unresolved. A displayed difference cannot establish simultaneous availability or a realizable payoff.

[Reconstruct a time-aware snapshot](data/01-availability.md) · [Count episodes](algorithms/05-episodes.md) · [Model a conversion graph](algorithms/06-graphs.md)

## 7. What would change the conclusion?

A stronger study would define an independently justified target, preserve the original coefficients at each forecast origin and compare the model with a simple baseline on later observations. It would calibrate the entire selection process on known controls before opening a fresh evaluation period. A quote-based study would additionally need independently verified clocks, documented availability and a defensible definition of an episode.

The reports describe an untouched final holdout. The horizon analysis reused training history and the earlier screening stage had already inspected validation data. The evidence presented here is exploratory. No investment performance is inferred.

## Scope and reproducibility

This synthesis draws on the author's October–November 2026 reports on pair discovery, synthetic calibration, model diagnostics, convergence horizons, economic interpretation and quote feasibility. The numerical tables are reported aggregates. The original raw observations and fitted systems are outside this publication, so the historical estimates cannot be independently regenerated from these pages alone.

The [queue challenge](projects/queue-audit.md) supplies a complete synthetic dataset, a fixed comparison protocol and a separate solution for an independently reproducible experiment.
