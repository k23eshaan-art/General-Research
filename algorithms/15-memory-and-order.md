[General Research](../README.md) / Algorithms / 15

# Seven jobs, three memory slots

A small machine must assemble a final result G. Four independent jobs produce A, B, C and D from read-only inputs. Job E combines A and B. Job F combines C and D. Job G combines E and F.

```text
A ─┐
   ├─ E ─┐
B ─┘     │
         ├─ G
C ─┐     │
   ├─ F ─┘
D ─┘
```

Every job runs once. Each output occupies one slot until its last use. A combining job can overwrite a consumed input. The initial read-only inputs use no slots in this model. How much working memory is necessary?

## Two valid orders

| Step | Breadth first | Live results | Finish one branch early | Live results |
| ---: | --- | --- | --- | --- |
| 1 | A | A | A | A |
| 2 | B | A B | B | A B |
| 3 | C | A B C | E | E |
| 4 | D | A B C D | C | E C |
| 5 | E | E C D | D | E C D |
| 6 | F | E F | F | E F |
| 7 | G | G | G | G |

Both schedules respect the dependencies. The second needs **three slots**, one fewer than the first. It releases A and B before starting the other branch.

## Why two slots cannot work

Consider the moment just before the second of E and F runs. The first branch result must still be available for G. The second branch needs both of its inputs. That makes at least three distinct live results. The right-hand schedule attains this bound.

## How common is an optimal order?

On each branch the two inputs may be produced in either order. There are two choices per branch. Choose three of the first six positions for the left branch, then fill the other three from the right. G always comes last. The number of valid orders is 2 × 2 × 20 = **80**.

To use three slots, a combining job must occur before the fourth independent output is produced. For a fixed first branch to combine, it can finish on step 3 or step 4. If it finishes on step 3, its inputs occupy the first two positions. If it finishes on step 4, its inputs occupy any two of the first three positions. This gives 1 + 3 patterns. Multiplying by two choices of first branch and four choices of input orders gives 32.

| Peak slots | Valid schedules | Share |
| ---: | ---: | ---: |
| 3 | 32 | 40% |
| 4 | 48 | 60% |

The [offline checker](../projects/verify_examples.py) examines all 5,040 permutations, rejects those with missing inputs and recovers both counts.

## What changes on a real machine?

This example has one consumer per intermediate. A shared intermediate must stay live until its final consumer. Releasing it on first use can make a schedule appear feasible even though a later read will fail. Keeping a count of remaining consumers is one way to enforce the rule.

Memory and instruction count are distinct objectives. The two schedules above run exactly seven jobs. On a three-slot device only one of them fits. On a four-slot device there is no instruction saving from changing the order.

## Try it

Suppose each combining job must first write to a new slot and only then release its inputs. What is the minimum peak?

**Check.** Four. When the second branch combines, its two inputs and the first branch result occupy three slots. The output needs one more. The branch-first schedule achieves four.

[Previous lesson on event matching](14-match-event-logs.md) · [All research notes](../README.md)

*Eshaan Kumar · 22 December 2026 · Synthetic scheduling example inspired by register allocation.*
