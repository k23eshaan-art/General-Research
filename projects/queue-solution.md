[General Research](../README.md) / [Queue challenge](queue-audit.md)

# Worked solution · The queue forecast challenge

**The fixed level wins validation. It finishes last on the final six days.** A short stable period made a constant prediction look particularly good.

## Fit once

The eight training counts add to 80. Their mean is 10. Subtracting ten gives −2, −1, 1, 2, 2, 1, −1, −2.

| Pair starting day | Current deviation | Next deviation | Product | Current squared |
|---:|---:|---:|---:|---:|
| 1 | −2 | −1 | 2 | 4 |
| 2 | −1 | 1 | −1 | 1 |
| 3 | 1 | 2 | 2 | 1 |
| 4 | 2 | 2 | 4 | 4 |
| 5 | 2 | 1 | 2 | 4 |
| 6 | 1 | −1 | −1 | 1 |
| 7 | −1 | −2 | 2 | 1 |
| Total | | | 10 | 16 |

The fitted slope is 10/16 = 0.625. The eighth deviation contributes as an outcome only. Including its square in the denominator would require a ninth training observation.

## Reconstruct every forecast

The fixed forecast is 10 throughout. On day 9 the partial-return forecast is 10 + 0.625 × (8 − 10) = 8.75. The error is −0.25 and its square is 0.0625.

| Target day | Actual | Carry forecast | Partial forecast | Fixed loss | Carry loss | Partial loss |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | 9 | 8 | 8.75 | 1 | 1 | 0.0625 |
| 10 | 10 | 9 | 9.375 | 0 | 1 | 0.390625 |
| 11 | 11 | 10 | 10 | 1 | 1 | 1 |
| 12 | 10 | 11 | 10.625 | 0 | 1 | 0.390625 |
| 13 | 9 | 10 | 10 | 1 | 1 | 1 |
| 14 | 10 | 9 | 9.375 | 0 | 1 | 0.390625 |
| 15 | 12 | 10 | 10 | 4 | 4 | 4 |
| 16 | 14 | 12 | 11.25 | 16 | 4 | 7.5625 |
| 17 | 16 | 14 | 12.5 | 36 | 4 | 12.25 |
| 18 | 16 | 16 | 13.75 | 36 | 0 | 5.0625 |
| 19 | 15 | 16 | 13.75 | 25 | 1 | 1.5625 |
| 20 | 14 | 15 | 13.125 | 16 | 1 | 0.765625 |

## Compare the two periods

Each mean divides the corresponding sum by six. The first row follows the precommitted selection.

| Forecast | Validation sum | Validation mean | Final sum | Final mean |
|---|---:|---:|---:|---:|
| Fixed level | 3 | 0.5000 | 133 | 22.1667 |
| Partial return | 3.234375 | 0.5391 | 31.203125 | 5.2005 |
| Carry forward | 6 | 1.0000 | 14 | 2.3333 |

On days 17 and 18 alone the fixed forecast incurs 72 of its 133 final squared-error units, about 54%. Even dropping those days leaves 61/4 = 15.25 on the remaining four. This sensitivity calculation suggests that a single unusual day cannot explain the reversal. Keep all days in the primary result.

The average observed count rose from 59/6 ≈ 9.83 in validation to 87/6 = 14.5 in the final period. Carrying the latest count forward follows a changed level after a one-day delay. The fitted predictor keeps pulling the estimate back toward ten. These observations alone do not identify a permanent change or its cause.

## Check the timeline

Replacing day 20's outcome changes the last row's losses. The three forecasts for that row still use day 19's count of 15 and the original training estimates. Any change in an earlier forecast reveals a dependence on future information.

## Example conclusion

> We selected a constant forecast of ten after it narrowly beat partial return on six validation days. Its mean squared error rose from 0.50 to 22.17 over the following six days. Carry forward scored 2.33 there. The queue stayed above the training average throughout the final period. Another evaluation spanning several busy and quiet periods would help establish whether a responsive forecast consistently improves accuracy.

[Return to the project](queue-audit.md) · [Read the field study](../study.md)
