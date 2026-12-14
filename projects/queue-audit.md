[General Research](../README.md) / Independent project / 13

# The queue forecast challenge

A service desk wants tomorrow's opening queue length. The supervisor expects long queues to shrink toward ten people. A colleague says to use today's count. A third suggests always forecasting ten. Settle the disagreement with an audit a second person can repeat.

**Deliverable.** Produce a one-page research note and a table of forecasts. A spreadsheet, a notebook or pencil and paper will work. The observations are invented. The rules are fixed so independent implementations can be compared.

## The complete dataset

Each number is the opening queue length on one consecutive day. A forecast is issued immediately after today's opening count is known. Fractional forecasts represent expected counts.

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Training | 8 | 9 | 11 | 12 | 12 | 11 | 9 | 8 |

| Day | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|
| Validation | 9 | 10 | 11 | 10 | 9 | 10 |

<details>
<summary>Final evaluation days 15–20. Open after recording your choice.</summary>

| Day | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| Final | 12 | 14 | 16 | 16 | 15 | 14 |

</details>

## Specify the three forecasts

- **Carry forward.** Use today's opening count.
- **Fixed level.** Use the average of the eight training counts.
- **Partial return.** Subtract the training average from each training count. Call the resulting deviations $x_1$ through $x_8$. Estimate a slope from the seven adjacent pairs as $\sum_{i=1}^{7}x_i x_{i+1}/\sum_{i=1}^{7}x_i^2$. Forecast the training average plus that slope times today's deviation.

Keep the training average and slope fixed after day 8. Use the latest observed queue as input every day, even in the final period. This is a sequence of one-day forecasts. Predicting all six days at once would be a different experiment.

## Run the comparison

1. Compute the three forecasts for day 9 using information available through day 8. Save them before scoring.
2. For each target day through 14, record the previous count, prediction, actual count and squared error for each method. Keep full precision.
3. Select the lowest mean squared error over the six validation days. Break exact ties in favor of carry forward, then fixed level. Record the choice and a reason it might fail.
4. Reveal the final period. Score all three methods for comparison and report the preselected method first. Never substitute the final winner for the original selection.
5. Change only the day 20 count to 100. Verify that every forecast through day 20 stays unchanged. Restore the original series afterward.

## Write the conclusion

Which method did validation select? Which performed best later? Decompose the selected method's total squared error into contributions by day. Explain what changed in the observations without claiming to know its cause. State what new evidence you would collect before recommending a permanent forecasting rule.

**Extension.** Design a rolling reference that uses only the previous four days. Explain which decisions were influenced by the first experiment. Collect or create a fresh series before treating the extension as a new test.

[Open the worked solution](queue-solution.md) · [Review time-aware validation](../models/08-validation.md) · [Review the slope derivation](../models/09-mean-reversion.md)

---

Previous · [What does a 70% forecast promise?](../models/12-probabilities.md)  
Return to the [research index](../README.md)
