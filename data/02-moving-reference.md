[General Research](../README.md) / Data analysis / 02

# Did the gap close or did the baseline move?

A production line starts 10 units above its expected output. An hour later its dashboard shows a deviation of just 2. The engineer celebrates an eight-unit correction. How much did output actually fall?

**Thesis.** A shrinking residual can come entirely from a change in the fitted reference. Define the quantity that must move before measuring recovery.

## Two explanations for the same chart

A residual is the observation minus its reference. The following two factories display the same residual history.

| Factory | Initial output | Initial reference | Later output | Later reference | Later residual |
|---|---:|---:|---:|---:|---:|
| North | 110 | 100 | 102 | 100 | 2 |
| South | 110 | 100 | 110 | 108 | 2 |

At North, output falls by eight. At South, output never moves. Monitoring surprise under a changing model and forecasting a return to the original target answer different questions.

## Account for every unit

Write output as $y$ and its reference as $m$. At the start, $e_0=y_0-m_0$. Later, $e_1=y_1-m_1$. Subtraction gives

$$
y_1-y_0=(e_1-e_0)+(m_1-m_0).
$$

At South the right side is −8 + 8 = 0. If you report convergence as a positive number for an initially positive gap, reverse the signs of **both** terms. Negative starting gaps require the opposite orientation. A zero starting gap has no initial direction.

A two-variable regression needs one more distinction. Suppose expected output depends on input $x$ through a frozen line $a_0+b_0 x$. The old model can predict a different value when input changes. Evaluate the old and new lines at the **same later input** before attributing anything to refitting.

| Quantity | Worked value |
|---|---:|
| Initial input and output | 10 and 35 |
| Old reference at input 10 | 5 + 2 × 10 = 25 |
| Later input and output | 12 and 38 |
| Old reference at input 12 | 5 + 2 × 12 = 29 |
| New reference at input 12 | 6 + 2.5 × 12 = 36 |

The original residual is 10. The later residual is 9 under the old line and 2 under the new one. Only one of the apparent eight units of closure survives freezing the line. Seven units come from updating the coefficients. Raw output actually rose by three.

## Design the experiment

At each forecast origin, save the fitted coefficients and the initial residual. At the chosen horizon compute the residual twice, first under the saved line and then under a newly fitted line. Put refitting in a retrospective column. Keep it out of the forecast. Report signed movement and absolute distance separately because a large overshoot can improve the first while worsening the second.

A currency study in this collection found a large apparent improvement when the fitted line moved. The [field study](../study.md) shows how much of that improvement survived the same accounting.

**Try it.** Replace the later output with 25 and retain both lines. Did the original gap halve?

**Check.** Its frozen residual is −4, so the ending distance is 4 against an initial 10. The observation passed to the other side. Two endpoint readings cannot establish the exact time of crossing.

---

Previous · [Which reading was available?](../data/01-availability.md)  
Next · [The best result in a crowded search](../data/03-screening.md)
