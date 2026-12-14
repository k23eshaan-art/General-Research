[General Research](../README.md) / Algorithms / 05

# Counting incidents in a stream

A server monitor sends ten alerts in a minute. A second monitor samples twice as often and sends twenty. Did reliability deteriorate?

**Thesis.** An observation count depends on the sampling process. To count incidents, define what starts an incident, what ends it and what a missing interval allows you to conclude.

## Write the rules before counting

In this synthetic example the monitor samples every second. A delay above 8 milliseconds opens an incident. Two consecutive observations at or below 6 close it at the second observation. Values in between preserve the active incident and clear any pending recovery count. A missing sample interrupts observation. After a gap, an already high value starts a fragment with an unknown onset.

| Second | Delay in ms | What the monitor can say |
|---:|---:|---|
| 0 | 4 | Healthy |
| 1 | 9 | Incident begins |
| 2 | 10 | Same incident |
| 3 | 6 | First recovery reading |
| 4 | 7 | Recovery interrupted |
| 5 | 9 | Same incident |
| 6 | 5 | First recovery reading |
| 7 | 4 | Closure confirmed |
| 8 | 11 | Second observed onset |
| 9 | Missing | Observation interrupted |
| 10 | 12 | High on return, onset unknown |
| 11 | 4 | First recovery reading |
| 12 | 5 | Closure confirmed |

Five samples exceed 8. There are three recorded fragments, two observed onsets and one fully observed incident. The first incident spans six seconds from onset to confirmation. The fragments at 8 and 10 might belong to a single incident. A gap provides no evidence of recovery.

## Turn the rule into a streaming algorithm

Keep the current status, the start time if known, a recovery counter and the last timestamp. For each ordered record, check for elapsed gaps even when the source omits a missing row entirely. Resolve duplicates before feeding records to the monitor.

While active, the recovery counter equals the number of consecutive qualifying readings since the most recent interruption. Each qualifying reading extends that suffix by one. Every other observed value clears it. This invariant explains why the 6 at second 3 cannot combine with the 5 at second 6 to close an incident early.

The work is constant per ordered observation, so *n* observations take $O(n)$ time. The monitor uses $O(1)$ working memory per server when it writes completed fragments to an external record. Storing every fragment in memory adds space proportional to their count. Late arrivals require a separate ordering or revision policy.

## Choose a defensible denominator

For a sampling diagnostic report 5 high readings among 12 observed readings. For an incident report give the onset count, exposure time, missing time and censored fragments. A censored end means the observation window closed before the incident's end was seen. Several incidents may share the same underlying cause. For uncertainty estimates consider whole days or outages as groups when that better represents dependence.

A quote study motivated this distinction. Repeated updates produced many apparent discrepancies. A freshness rule could end an eligible fragment simply because one input stopped updating. Treating that moment as a recovery would have invented an outcome.

**Try it.** Replace the missing value at second 9 with a 5. How many incidents now have both boundaries observed?

**Check.** Two. Second 10 interrupts the recovery that started at 9. The second incident closes at 12.

Further reading · [NIST on censored observations](https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm).

---

Previous · [Can the test recognize a known answer?](../data/04-controls.md)  
Next · [Which path problem are we solving?](../algorithms/06-graphs.md)
