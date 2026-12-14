[General Research](../README.md) / Data analysis / 04

# Can the test recognize a known answer?

A research group screens nine candidates and accepts none. That could reflect weak candidates. It could also reflect a test that rejects almost everything. To distinguish these explanations, manufacture data where the answer is known.

**Thesis.** A selection procedure needs a measured false-alarm rate and a measured ability to detect the effect of interest. Reproducing the same arithmetic is only the beginning.

## Start with the simplest possible audit

Suppose an alarm should fire when a machine develops a persistent offset. Construct 100 healthy runs and 100 faulty runs. Apply exactly the same rule to every run.

| Synthetic truth | Alarm | No alarm | Total |
|---|---:|---:|---:|
| Healthy | 7 | 93 | 100 |
| Faulty | 62 | 38 | 100 |

The false-alarm rate is 7/100. Detection power for this fault is 62/100. Among alerts, 62/69 ≈ 90% identify a fault. That last number depends on how frequently faults occur.

If only 1% of 10,000 runs are faulty and these rates carry over, expect 62 correct alerts and 693 false alarms. Only about 8.2% of alerts would indicate faults. A balanced simulation is useful for measuring sensitivity but gives a very optimistic impression of what the operator will see.

## Design controls for a drifting pair

Build four families. Start both series at zero and use fresh, independent, mean-zero, unit-variance normal shocks at every step unless a shared component is specified.

1. **Independent drift.** Each series adds its own shock to its previous level. Count the fraction of runs where the screen accepts a relationship.
2. **Shared drift.** Let the first series be a random walk. Make the second twice the first plus a disturbance that retains half its previous value and adds a fresh shock. Subtract twice the first series and the remaining disturbance has a stable long-run distribution after warm-up.
3. **A break.** Repeat the shared case, changing the multiplier from two to three halfway through. Ask whether a fixed relationship survives. Decide beforehand what should count as a warning.
4. **Changing noise.** Keep the multiplier fixed. Multiply each new disturbance shock by a positive scale determined by past observations. The shock still has conditional mean zero. Its squared magnitude can now be predictable.

For a concrete experiment, discard 200 warm-up observations, retain 400 and repeat each design 500 times. These are teaching choices. Record the random seeds, sample lengths, failed fits and decisions at every stage. The experimental unit is one run. At a measured rejection rate of 5%, the approximate Monte Carlo standard error across 500 independent runs is $\sqrt{0.05(0.95)/500}$, about one percentage point.

## Audit the diagnostic itself

In the underlying audit, a test for serial correlation often rejected uncorrelated shocks whose variance changed over time. Dividing each shock by its simulated conditional standard deviation greatly reduced those rejections. The true scale is visible only in simulation. Repeat with an estimated scale to expose estimation error.

A joint screen can lose power even when each component seems reasonable. If three independent checks each retain 90% of correct examples, only $0.9^3=72.9\%$ pass all three. With dependent checks, measure the joint rate directly.

**Try it.** An alarm never fires on either set of 100 runs. What are its false-alarm rate, power and fraction of correct alerts?

**Check.** The first two are zero. The last is undefined because there are no alerts. Report the empty denominator explicitly.

---

Previous · [The best result in a crowded search](../data/03-screening.md)  
Next · [Counting incidents in a stream](../algorithms/05-episodes.md)
