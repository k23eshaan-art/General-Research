[General Research](../README.md) / Statistical learning / 10

# Inferring a hidden state in real time

An alarm is noisy. A production line can be quiet or busy, but the dashboard records only whether a vibration spike occurred. How much should one spike change your belief about the line?

**Thesis.** A hidden state is a probability distribution inferred from evidence. To test whether it predicts something useful, reconstruct that belief using only information available at the time.

## Learn the ingredients

A hidden Markov model describes transitions between unseen states and the observations each state tends to emit. Imagine an instrumented training period when a technician supplied state labels. Of 20 transitions out of quiet, 16 stayed quiet. Of 10 transitions out of busy, 7 stayed busy. Separate labeled observations give spike rates of 1 in 10 while quiet and 3 in 5 while busy.

| Current state | Next quiet | Next busy | Spike now |
|---|---:|---:|---:|
| Quiet | 0.80 | 0.20 | 0.10 |
| Busy | 0.30 | 0.70 | 0.60 |

The first two numeric columns sum to one. The last describes a different experiment. With no labeled training states, one common fitting approach is expectation–maximization. Under provisional parameters, estimate expected state and transition counts using the training sequence. Renormalize the counts to update transition and emission probabilities. Repeat and compare several initializations. Keep evaluation observations out of this fitting step.

## Filter the next observation

Yesterday's final probabilities were 75% quiet and 25% busy. Before today's reading, the chance of busy is

$$
0.75(0.20)+0.25(0.70)=0.325.
$$

A spike now arrives. Multiply each prior probability by the chance of seeing that spike in the corresponding state.

| State | Prior | Spike likelihood | Joint weight | Posterior |
|---|---:|---:|---:|---:|
| Quiet | 0.675 | 0.10 | 0.0675 | 0.2571 |
| Busy | 0.325 | 0.60 | 0.1950 | 0.7429 |

Divide by the total weight 0.2625. The updated probabilities sum to one. Propagate them once to get tomorrow's busy probability, approximately 0.5714. Tomorrow's spike probability is therefore about $0.4286(0.10)+0.5714(0.60)=0.3857$.

With $K$ states and a dense transition table, one update evaluates $K$ incoming contributions for each of $K$ destinations. This costs $O(K^2)$ time and $O(K)$ working space beyond the parameter table.

## Detect hindsight

Filtering estimates the state given observations through the present. Smoothing revises an earlier state using later evidence. Smoothing is useful for reconstructing history and fitting on training data. A forecast made yesterday cannot use today's revision.

Take an evaluation sequence and change every reading after a chosen cutoff. With training parameters and preprocessing fixed, all earlier filtered probabilities must remain identical. A change indicates a future dependency. Also check when each observation becomes available. A full-hour average can enter only after that hour is complete.

## Test usefulness

Compare tomorrow's predicted spike probability against a constant training frequency and a simple predictor based on today's observed spike. Use the [same scoring cases](08-validation.md) and a [probability score](12-probabilities.md). Align state labels across fits by a training property such as spike frequency. Swapping label numbers leaves the model unchanged. Even perfectly repeatable states may bring no improvement to the target you care about.

**Try it.** Return to the prior of 0.325 busy. Suppose there was no spike. What is the updated probability of busy?

**Check.** The weights are 0.325 × 0.40 = 0.13 and 0.675 × 0.90 = 0.6075. Busy falls to 0.13/0.7375 ≈ 17.63%.

Further reading · [Carnegie Mellon on hidden Markov models and filtering](https://www.cs.cmu.edu/~15281-s23/coursenotes/hmm_pf/index.html).

---

Previous · [What a half-life predicts](../models/09-mean-reversion.md)  
Next · [Predicting the size of an error](../models/11-variance.md)
