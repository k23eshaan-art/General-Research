[General Research](../README.md) / Algorithms / 06

# Which path problem are we solving?

A workshop converts raw material into intermediate units at several stations. The planner can minimize delivery time, maximize output on a one-way trip, or look for a closed route that appears to create material. Each objective gives a different graph problem.

**Thesis.** The units on the edges and the meaning of a vertex determine which algorithm is valid. A cycle with an impossible yield can be a useful data-quality alarm.

## A small network with two objectives

A vertex represents a particular material at a particular location. Each row is a directed operation. Rates are output units per input unit. The times add because the steps occur in sequence.

| Operation | From | To | Rate | Minutes |
|---|---|---|---:|---:|
| Press | A | B | 2.00 | 4 |
| Mill | B | C | 0.60 | 3 |
| Express | A | C | 1.05 | 2 |
| Return | C | A | 0.90 | 2 |

For speed, Express wins with two minutes. For one-way output among simple paths, Press followed by Mill produces 1.20 units of C from one A, compared with 1.05. Taking Return after the longer route gives $2 × 0.60 × 0.90 = 1.08$ units of A. A physical process that cannot create material warrants an audit of units, omitted inputs and measurements.

## Turn products into sums

For a positive rate $r$, give the edge weight $w=-\ln r$. Logarithms turn multiplication into addition. A closed route increases the original quantity precisely when its total weight is negative.

| Edge | Weight, rounded |
|---|---:|
| A → B | −0.69315 |
| B → C | +0.51083 |
| A → C | −0.04879 |
| C → A | +0.10536 |

The three-step cycle sums to roughly −0.07696. The two-step cycle sums to +0.05657. Use unrounded rates to verify close calls.

## Trace Bellman–Ford by hand

Give every vertex distance zero. This is equivalent to making every vertex reachable from a temporary source at zero cost. Scan edges in the table's order. If reaching the destination through the current edge is cheaper, lower its distance and save the exact incoming edge.

| End of scan | A | B | C |
|---|---:|---:|---:|
| Initial | 0 | 0 | 0 |
| 1 | −0.07696 | −0.69315 | −0.18232 |
| 2 | −0.15392 | −0.77011 | −0.25928 |
| 3 | −0.23088 | −0.84707 | −0.33624 |

After $k$ full scans, every route using at most $k$ edges has had a chance to improve its destination. In-place updates may propagate farther. Without a negative cycle, removing cycles leaves an equally good or better simple path of at most $V-1$ edges. An improvement on scan $V$ therefore certifies a negative cycle in exact arithmetic.

Follow predecessor edges backward $V$ times from an improved vertex to enter a cycle. Continue until a vertex repeats, then reverse the collected edges to obtain the forward route. Recording edge identity matters when two machines connect the same pair of stations. The result is one witness. Other cycles can have larger gains.

## Pick the smallest adequate algorithm

| Question | Method | Cost under the stated representation |
|---|---|---|
| Compare two already known rates | Direct comparison | Constant time |
| Fastest path with nonnegative times | Dijkstra with adjacency lists and an indexed binary heap | $O((V+E)\log V)$ |
| Best weighted path in a directed acyclic graph | Topological order, then relax each outgoing edge once | $O(V+E)$ |
| Any negative cycle anywhere | Bellman–Ford with all distances initially zero | $O(VE)$ time and $O(V+E)$ space including the graph |

Keep a time budget in minutes separate from gain in log units. Summing the two requires an explicit trade-off supplied by the decision maker. A source-specific search must also establish that the witness is reachable and that returning to the desired location is possible.

**Try it.** Change Return to 0.80. Which cycles still increase the input?

**Check.** The products become 0.96 and 0.84. Neither does. The fastest route to C remains Express.

Further reading · [Bellman–Ford and cycle retrieval](https://cp-algorithms.com/graph/bellman_ford.html) and [Dijkstra's invariant](https://cp-algorithms.com/graph/dijkstra.html).

---

Previous · [Counting incidents in a stream](../algorithms/05-episodes.md)  
Next · [When a promising route runs out of capacity](../algorithms/07-capacity.md)
