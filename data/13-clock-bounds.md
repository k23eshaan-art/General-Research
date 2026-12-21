[General Research](../README.md) / Data analysis / 13

# How far apart could two clocks be?

At local time 100 ms a computer asks a sensor for the time. The sensor replies “111 ms.” The reply reaches the computer at 108 ms. How far ahead is the sensor?

Subtracting the round-trip midpoint gives 7 ms. That is one possible answer. A 3 ms offset also fits, as does an 11 ms offset. You can narrow the range without assuming that the request and response took equally long.

## What one exchange establishes

Suppose the sensor took its reading between the request leaving and the reply arriving. Both clocks advance at the same rate during this short experiment. Treat the timestamps as exact and write the offset as remote time minus local time.

The local time of the reading falls between send and receipt. Subtracting the two endpoints from the remote reading gives the following bound.

**Remote reading − receipt ≤ offset ≤ remote reading − send**

| Probe | Local send | Remote reading | Local receipt | Possible offset |
| --- | ---: | ---: | ---: | ---: |
| A | 100 | 111 | 108 | 3 to 11 |
| B | 200 | 210 | 205 | 5 to 10 |
| C | 300 | 307 | 303 | 4 to 7 |

All quantities are in milliseconds. If the offset stayed fixed, take the greatest lower bound and the smallest upper bound. Together the probes leave **5 to 7 ms**. The fastest probe alone would have left 4 to 7 ms. The slower probe B contributes the tighter lower bound.

## A decision that changes inside the interval

A later sensor event carries timestamp 507. Subtracting the admissible offsets gives a local event time from 500 through 502. Assume the offset remained stable.

| Local decision time | Had the event occurred by then? |
| ---: | --- |
| 499 | No |
| 501 | Unresolved |
| 502 | Yes |

This tells us when the event could have happened. A separate receipt record is needed to establish when an observer could have acted on it. See [Which reading was available?](01-availability.md).

## When the interval disappears

A fourth probe leaves at 400, records 412 and arrives at 404. Its offset interval is 8 to 12. It has no overlap with 5 to 7.

An empty intersection means the observations and assumptions cannot all hold together. Check for a clock adjustment, a delayed cached reading or timestamp rounding. The calculation alone cannot identify the cause. A short experiment today also cannot certify a historical offset.

## Try it

If every remote reading may be wrong by up to 1 ms in either direction and local times are exact, can all four probes agree?

**Check.** Expand each interval by 1 ms at both ends. The first three now give 4 to 8. The fourth gives 7 to 13. The common interval is 7 to 8 ms.

[Offline checker](../projects/verify_examples.py) · [Next lesson on matching two event logs](../algorithms/14-match-event-logs.md)

*Eshaan Kumar · 22 December 2026 · Synthetic teaching example inspired by a timestamp audit.*
