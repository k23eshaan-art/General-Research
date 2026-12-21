[General Research](../README.md) / Algorithms / 14

# When the nearest timestamp steals the next match

Two counters record items passing through a machine. The records have no shared IDs. The clocks have already been aligned. A pair is eligible if the timestamps differ by at most two milliseconds. Each record may be used once.

| Counter | First record | Second record |
| --- | ---: | ---: |
| A | 4 | 6 |
| B | 2 | 5 |

Process A in order. The closest unused record to 4 is 5. Now 6 has only 2 left, too far away. The greedy rule reports one match. Pairing 4 with 2 and 6 with 5 gives two.

## Decide what counts as a better answer

First maximize the number of pairs. Among answers with that count, minimize total absolute time difference. For a record at time 3 and candidates at 1 and 4, both choices produce one pair, but 4 gives the smaller error.

For this example we expect order to be preserved. A different application might need identifiers, event types or additional constraints. Timestamp proximity alone cannot prove identity.

## Solve the prefixes

Let each table entry contain a pair of numbers, **matches / total lag**, for the prefixes ending at its row and column. Empty prefixes have score 0 / 0. For every other cell, compare three choices.

1. Skip the final A record and copy the cell above.
2. Skip the final B record and copy the cell to the left.
3. If eligible, pair both final records. Take the diagonal predecessor, add one match and add the absolute gap to its lag.

Keep the higher count, breaking ties in favor of the lower lag.

| A through ↓ / B through → | Empty | 2 | 5 |
| --- | ---: | ---: | ---: |
| Empty | 0 / 0 | 0 / 0 | 0 / 0 |
| 4 | 0 / 0 | 1 / 2 | 1 / 1 |
| 6 | 0 / 0 | 1 / 2 | **2 / 3** |

If the two final records are both used in an ordered matching, they must be paired together. Otherwise at least one is skipped. Those possibilities exhaust the ordered solutions. The score takes O(mn) time for lengths m and n. Retaining only two rows uses O(n) storage. To show the pairs, keep predecessor choices or reconstruct them separately.

## What if crossing pairs are allowed?

For sorted times a ≤ b and x ≤ y, suppose the crossing pairs (a,y) and (b,x) both satisfy the same absolute tolerance. Uncrossing them to (a,x) and (b,y) keeps both eligible. For instance, a − x ≤ b − x and x − a ≤ y − a. The other pair follows symmetrically.

The total absolute lag cannot increase either. The function |t − x| − |t − y| is nondecreasing in t, so its value at a is at most its value at b. Rearranging gives the required inequality. Repeated uncrossing leaves an ordered optimum for this cost and tolerance rule. Different compatibility constraints can break the argument.

## An exhaustive small experiment

Take every strictly increasing three-record log from integer times 0 through 8. There are 84 logs and 7,056 ordered pairs of logs. For each pair, use tolerance 2 inclusive. The greedy rule processes A from earliest to latest and prefers the earlier B timestamp on a tie.

| Greedy result relative to optimum | Pairs of logs | Share |
| --- | ---: | ---: |
| Same count and total lag | 5,312 | 75.28% |
| Same count, greater total lag | 1,016 | 14.40% |
| Fewer matches | 728 | 10.32% |

The [checker](../projects/verify_examples.py) independently enumerates even crossing assignments. Its optimum agreed with the ordered table on all 7,056 examples. The percentages describe this finite grid. They are not estimates of failure rates on real equipment.

## Try it

Keep A = [4, 6] and B = [2, 5]. Increase tolerance to 4. Does the nearest-unused rule now achieve the best score?

**Check.** It finds two pairs with total lag 1 + 4 = 5. The ordered optimum still costs 2 + 1 = 3. A count-only audit would miss the difference.

[Clock bounds](../data/13-clock-bounds.md) · [Next lesson on scheduling](15-memory-and-order.md)

*Eshaan Kumar · 22 December 2026 · Original finite enumeration using synthetic logs.*
