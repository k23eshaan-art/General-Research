[General Research](../README.md) / Data analysis / 01

# Which reading was available?

At 09:03 a factory dashboard says the pressure difference across a filter is 3 units. One minute later it says 13. Both calculations use genuine measurements. Did the filter really change that quickly?

**Thesis.** To reconstruct a decision, record when a reading became available as well as when it was measured. Revisions give the same measurement several possible histories.

## Reconstruct the screen

These are invented readings. Both sensors use the same clock and units. A revision replaces an earlier value for the same sensor and measurement minute.

| Sensor | Measured | Received | Version | Pressure |
|---|---|---|---:|---:|
| Inlet | 09:00 | 09:00 | 1 | 103 |
| Outlet | 09:00 | 09:01 | 1 | 100 |
| Inlet | 09:02 | 09:04 | 1 | 113 |
| Outlet | 09:02 | 09:05 | 1 | 101 |
| Inlet | 09:02 | 09:06 | 2 | 111 |

At 09:03 the newest available readings are 103 and 100. A lookup using only the measurement time would bring in data that had yet to arrive. A second mistake is possible if the export retains only the corrected inlet reading. The value 113 would disappear even from the history of decisions made at 09:04.

| Decision time | Latest known inlet | Latest known outlet | Difference | Measurement times match? |
|---|---:|---:|---:|---|
| 09:03 | 103 | 100 | 3 | Yes |
| 09:04 | 113 | 100 | 13 | No |
| 09:05 | 113 | 101 | 12 | Yes |
| 09:06 | 111 | 101 | 10 | Yes |

The 13 in the opening example combines readings two minutes apart. The available records cannot establish a sudden ten-unit jump. A dashboard showing the last known values can legitimately display it. A study requiring simultaneous observations should flag it. A study requiring the newest complete pair would still report 3 at 09:04, subject to an age limit.

## Build a reproducible join

1. Retain every arrival. Record sensor, unit, measurement time, receipt time, version and a stable sequence number when available.
2. For a decision at time *t*, keep only records received by *t*. If the order of events at the same timestamp is unknown, use a strict earlier-than rule or flag ambiguity. The table assumes arrivals occur before decisions in the same minute.
3. Within each sensor and measurement time, keep the highest version then known. Select the latest eligible measurement. An old correction must never push a newer measurement off the screen.
4. Record both ages and their time difference. Apply a declared freshness rule. Preserve the exclusion reason alongside every rejected decision.
5. Rebuild the table once with the full archive and once with everything after 09:05 removed. All decisions through 09:05 must agree.

With records and decisions already ordered by arrival, a single forward pass can maintain each sensor's latest value in constant work per update for the latest-value policy above. Reconstructing all matched historical pairs requires additional history. Sorting arbitrary arrivals first costs order *n* log *n* comparisons.

## What the field study exposed

Three price streams shared plausible timestamp labels. That supported analysis of their order. It left the delay between a source event and its arrival unresolved. A current clock offset could not establish clock behavior in earlier months. Keep relative ordering, clock alignment and actual availability as three separate claims.

**Try it.** Suppose either reading older than three minutes invalidates the pair. Which rows in the decision table survive?

**Check.** At 09:03 both readings are exactly three minutes old. At 09:04 the outlet is four minutes old. At 09:05 both are three minutes old. At 09:06 both are four minutes old, even though a correction just arrived. Only the first and third rows survive.

---

Next · [Did the gap close or did the baseline move?](../data/02-moving-reference.md)
