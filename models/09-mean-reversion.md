[General Research](../README.md) / Statistical learning / 09

# What a half-life predicts

A machine is running eight degrees above its long-run temperature. A model says the excess has a half-life of one hour. Does that mean half of all machines will have cooled by four degrees after an hour?

**Thesis.** A fitted half-life describes decay in a conditional mean. The chance of reaching a threshold depends on the distribution of entire paths.

## Estimate a simple model

Measure deviation from a known reference once per hour. Suppose the next deviation equals a fraction $\phi$ of the current deviation plus an unpredictable shock with conditional mean zero. These synthetic pairs come from separate one-hour trials.

| Current deviation $x$ | Next deviation $y$ | $xy$ | $x^2$ |
|---:|---:|---:|---:|
| −4 | −3 | 12 | 16 |
| −2 | 1 | −2 | 4 |
| 2 | −1 | −2 | 4 |
| 4 | 3 | 12 | 16 |

With the reference fixed at zero, minimize the sum of squared residuals $\sum(y-\phi x)^2$. Setting its derivative to zero yields $\hat\phi=\sum xy/\sum x^2=20/40=0.5$. Four trials are enough to show the arithmetic. They give little precision.

For a nonzero equilibrium $\mu$, use $X_{t+1}=\mu+\phi(X_t-\mu)+\epsilon_{t+1}$. If you fit an intercept $c$ instead, the implied equilibrium is $c/(1-\phi)$. Near one, a small error in the slope can move that equilibrium a great distance.

## From one step to a half-life

Repeated conditional expectation gives $E[X_{t+h}-\mu\mid X_t]=\phi^h(X_t-\mu)$. For $0<\phi<1$, solve $\phi^h=1/2$.

$$
h_{1/2}=\frac{\ln(1/2)}{\ln\phi}.
$$

At 0.5 the answer is one step. At 0.98 it is about 34.31 steps. A negative slope alternates signs. A unit slope gives no decay. Equal spacing matters when turning steps into hours. The continuous-time Ornstein–Uhlenbeck model has this exponential conditional mean when observed at regular intervals. An autoregressive fit alone cannot establish the full continuous-time model.

## Same mean, different chance of a hit

Start at 8 with equilibrium zero and slope 0.5. The next expected deviation is 4.

| Possible one-hour outcomes | Expected value | Probability of reaching 4 or lower at the checkpoint |
|---|---:|---:|
| Always 4 | 4 | 100% |
| 2 or 6 with equal probability | 4 | 50% |
| 1 with probability 0.25, otherwise 5 | 4 | 25% |

For several checkpoints, record the first observation at or below 4. A path of 8, 3, 7 hits at hour one even though it ends above the threshold. A path of 8, 7, 6 has no observed hit by hour two. Its waiting time is right-censored at two hours. Assigning it an observed hit at two biases the result.

## Check against a stubborn baseline

For an observed next value of 7, the model forecast of 4 has squared error 9. Simply carrying 8 forward has squared error 1. Repeat this comparison across the same later origins before trusting the fitted decay. In the [field study](../study.md), the carry-forward forecast had lower pooled squared error across all five examined horizons.

**Try it.** If the sampling interval is 15 minutes and the slope is 0.8, how long is the fitted half-life?

**Check.** About 3.106 steps or 46.6 minutes. The first scheduled checkpoint with expected deviation below half is minute 60.

Further reading · [Autoregressive models](https://otexts.com/fpp3/AR.html) and [censoring](https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm).

---

Previous · [A fair contest between forecasts](../models/08-validation.md)  
Next · [Inferring a hidden state in real time](../models/10-hidden-states.md)
