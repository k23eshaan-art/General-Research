[General Research](../README.md) / Algorithms / 07

# When a promising route runs out of capacity

A route appears to return 1.21 units for every unit sent through it. A ten-unit batch gains a little. A thirty-unit batch loses material. What changed?

**Thesis.** A rate measured at an infinitesimal input can identify a promising route. Its value for a finite batch depends on how each step responds to size.

## Derive the curve from a constraint

Consider an invented exchange of colored counters. A dispenser holds 100 blue counters and 200 amber counters. Fractional counters are allowed. After a swap the product of the two balances must stay at 20,000. Send in $q$ blue and receive $y$ amber.

$$
(100+q)(200-y)=20{,}000
$$

Solving gives $y=200q/(100+q)$. A separate desk converts each amber back into 0.605 blue at a constant rate. It charges a fixed set-up cost of 0.5 blue per batch. For a positive batch the net change in blue is

$$
G(q)=\frac{121q}{100+q}-q-0.5.
$$

Skipping the batch gives zero. That choice incurs no fee. The initial conversion slope before the fixed cost is $121/100=1.21$. The average gross return per unit falls as the batch grows.

| Blue sent | Amber received | Blue returned before cost | Net change in blue |
|---:|---:|---:|---:|
| 1 | 1.9802 | 1.1980 | −0.3020 |
| 5 | 9.5238 | 5.7619 | +0.2619 |
| 10 | 18.1818 | 11.0000 | +0.5000 |
| 20 | 33.3333 | 20.1667 | −0.3333 |
| 30 | 46.1538 | 27.9231 | −2.5769 |

Small batches struggle to cover the fixed cost. Large batches push the dispenser too far from its starting balances.

## Find the best feasible batch

The derivative is $12{,}100/(100+q)^2-1$. It decreases strictly for positive inputs and vanishes at $q=10$. That establishes the unique maximum among positive batches in this continuous model. The gain there is 0.5, so it also beats doing nothing.

Now suppose the second desk accepts at most 12 amber. Its constraint applies to the **intermediate output**. Solve $200q/(100+q)\leq12$ to obtain $q\leq1200/188$, approximately 6.383 blue. The unconstrained choice of ten is infeasible. Because the gain curve is still increasing, the best feasible continuous input is the boundary. At that point the gain is about 0.377 blue.

## Build a route evaluator

For each proposed size, carry the actual output and its unit to the next edge. Check each input limit before converting. Charge each cost once in its stated unit. If a dispenser appears twice, update both balances after the first visit. Reusing its original state creates a fictitious second opportunity.

A grid of $m$ sizes over a fixed route of $k$ edges costs $O(mk)$ evaluations of individual edges. It gives the best sampled feasible size. It can miss a narrow feasible interval. Use the analytic solution here to check a grid evaluator, then try rounding every intermediate output down to whole counters and compare again.

**Try it.** Raise the set-up cost from 0.5 to 1.2. Which batch should the planner choose?

**Check.** The best positive size stays at ten, but its gain becomes −0.2. Skipping the batch wins. A negative cycle based on marginal rates would still have been detected.

Further reading · [Constant-product pricing and price impact](https://developers.uniswap.org/docs/protocols/v2/concepts/pricing).

---

Previous · [Which path problem are we solving?](../algorithms/06-graphs.md)  
Next · [A fair contest between forecasts](../models/08-validation.md)
