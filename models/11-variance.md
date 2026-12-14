[General Research](../README.md) / Statistical learning / 11

# Predicting the size of an error

Two weather stations both forecast zero average error. One has typical errors of one degree and the other often misses by five. A useful forecast of uncertainty should tell them apart even if it cannot predict the sign of tomorrow's error.

**Thesis.** A variance model has its own target and its own scoring rule. A better uncertainty forecast does not establish a better forecast of direction.

## Build a model that remembers shocks

An innovation is the observed value minus the mean forecast made before it arrived. Write it as $e_t$. Let $h_t$ be the variance forecast made for that innovation. In a simple GARCH model,

$$
h_{t+1}=\omega+\alpha e_t^2+\beta h_t.
$$

Take synthetic coefficients 0.2, 0.3 and 0.5 respectively. With a previous variance of 4 and a surprise of −3 degrees, the next variance is $0.2+0.3(9)+0.5(4)=4.9$ square degrees. Its standard deviation is about 2.21 degrees. A +3 surprise gives the same result.

An exponential GARCH model updates log variance. It can include a signed standardized shock alongside the shock magnitude. That lets opposite signs have different effects while exponentiation keeps the forecast positive. Estimate whether the extra flexibility helps on later data.

## Why penalize both overconfidence and excess caution?

For a positive forecast $h$ and a realized innovation $e$, use the loss

$$
L(h,e)=\ln h+e^2/h.
$$

The logarithm charges for inflated uncertainty. The ratio charges for a large surprise relative to the predicted scale. If the true conditional second moment is $v>0$, expected loss is $\ln h+v/h$. Its derivative is $(h-v)/h^2$, negative below $v$ and positive above it. The minimum occurs at $v$. This second moment equals conditional variance when the conditional mean error is zero.

| Innovation | Forecast A | Forecast B | Loss A | Loss B |
|---:|---:|---:|---:|---:|
| 1 | 1 | 4 | 1.000 | 1.636 |
| −1 | 1 | 4 | 1.000 | 1.636 |
| 4 | 1 | 4 | 16.000 | 5.386 |
| Mean loss | | | 6.000 | 2.886 |

A wins on two of three days. B has the better average because it handles the large miss. The three observations illustrate the scoring rule. They provide weak evidence for future performance.

## Build an uncertainty audit

First freeze a common mean model so every variance model receives the same errors. Compare a trailing mean of squared errors, a GARCH model and an asymmetric model. Score each forecast before updating it with the newly observed error. Report how often each fit succeeded and calculate paired losses on common dates.

Divide each error by the square root of its predicted variance. Check whether large standardized errors cluster. Examine coverage separately on calm and busy days. An interval that covers 99 of 100 calm days and 1 of 5 busy days has 100/105 ≈ 95.2% overall coverage. Its apparent accuracy hides a severe problem precisely when uncertainty is greatest.

In the underlying audit, the asymmetric model improved on a trailing benchmark. Against ordinary GARCH, the interval for the paired loss difference included zero. The evidence for the extra complexity depended on which comparison was made.

**Try it.** Convert all errors from degrees to tenths of a degree. How should variance forecasts change?

**Check.** Multiply variances by 100. Each loss increases by the same $\ln 100$, so paired loss differences stay unchanged.

Further reading · [EGARCH equation](https://arch.readthedocs.io/en/latest/univariate/generated/arch.univariate.EGARCH.html) and [Patton on evaluating volatility forecasts with noisy observations](https://public.econ.duke.edu/~ap172/Patton_robust_forecast_eval_11dec08.pdf).

---

Previous · [Inferring a hidden state in real time](../models/10-hidden-states.md)  
Next · [What does a 70% forecast promise?](../models/12-probabilities.md)
