# Algorithms, event data and statistical forecasting

**Eshaan Kumar** · [Quantitative research](https://github.com/k23eshaan-art/quant-research) · [PlainForth compiler](https://github.com/k23eshaan-art/PLAINFORTH-v2.0) · [Research portfolio](https://k23eshaan-art.github.io/quant-research/)

I use small, checkable examples to study how systems handle incomplete information and limited resources. The collection has **15 lessons**, a market-data field study and a forecasting challenge.

## Three results you can verify offline

| Problem | Method | Result |
| --- | --- | --- |
| [Match two event logs](algorithms/14-match-event-logs.md) | Dynamic programming checked against exhaustive assignment | Nearest-timestamp matching lost valid pairs in 728 of 7,056 synthetic cases. |
| [Schedule seven jobs](algorithms/15-memory-and-order.md) | Enumerate all 5,040 permutations and track live values | Of 80 valid schedules, 32 attain the minimum of three slots. |
| [Bound the clock offset](data/13-clock-bounds.md) | Intersect timing intervals without assuming equal network delays | Three probes constrain the offset to 5–7 ms. A fourth exposes inconsistent assumptions. |

Run the [reference checker](projects/verify_examples.py) from the repository root with Python 3.10 or newer. It uses only the standard library and invented inputs.

```sh
python projects/verify_examples.py
```

The checker prints the clock interval, the matching counts and the peak-slot distribution. It checks each optimum against a separate enumeration for the two-log experiment. The three lessons and checker were prepared with AI assistance.

## From examples to market data

### [Did the spread really converge?](study.md)

A price gap appeared to close by 7.861 basis points. Holding the original regression fixed left 0.596. Follow the investigation through nine candidate relationships, simulated controls, five forecast horizons and an audit of 184,060 quote updates. See why a simpler forecast held up better and where the evidence ran out.

## How to use this collection

Each research note develops a claim, works through a small example and ends with a question you can check by hand. The examples use invented data and ordinary mathematics. A spreadsheet is enough to start. The tables give you expected results for testing an implementation in any language.

- **First visit.** Begin with [sensor readings](data/01-availability.md), then try [counting incidents](algorithms/05-episodes.md) and [scoring forecasts](models/08-validation.md).
- **Building a model.** Start with the [queue forecast challenge](projects/queue-audit.md). Record your prediction before revealing the final observations.
- **Evaluating research.** Read the [field study](study.md), then design [controls with known answers](data/04-controls.md).

## Data analysis

| Research note | What you will build |
|---|---|
| [01 · Which reading was available?](data/01-availability.md) | Build a time-aware join and handle late revisions. |
| [02 · Did the gap close or did the baseline move?](data/02-moving-reference.md) | Separate movement in a measurement from movement in its fitted target. |
| [03 · The best result in a crowded search](data/03-screening.md) | Test a family of hypotheses and check a relationship on later data. |
| [04 · Can the test recognize a known answer?](data/04-controls.md) | Measure false alarms and missed detections with synthetic controls. |

## Algorithms

| Research note | What you will build |
|---|---|
| [05 · Counting incidents in a stream](algorithms/05-episodes.md) | Turn repeated observations into episodes and preserve uncertainty across gaps. |
| [06 · Which path problem are we solving?](algorithms/06-graphs.md) | Find a negative cycle and distinguish it from a fastest route. |
| [07 · When a promising route runs out of capacity](algorithms/07-capacity.md) | Derive a size limit and an optimum for a nonlinear conversion. |

## Machine learning and statistical forecasting

| Research note | What you will build |
|---|---|
| [08 · A fair contest between forecasts](models/08-validation.md) | Build rolling evaluations, prevent leakage and compare identical cases. |
| [09 · What a half-life predicts](models/09-mean-reversion.md) | Fit a one-step model and compare expected decay with first passage. |
| [10 · Inferring a hidden state in real time](models/10-hidden-states.md) | Update probabilities by hand and test whether a state helps a forecast. |
| [11 · Predicting the size of an error](models/11-variance.md) | Compare variance forecasts and check coverage on difficult days. |
| [12 · What does a 70% forecast promise?](models/12-probabilities.md) | Score probabilities, examine calibration and choose a decision rule. |

## Independent project

[**The queue forecast challenge**](projects/queue-audit.md) gives you twenty daily observations, three competing forecasts and a rule for selecting a winner. Produce a one-page study and compare your calculations with the [worked solution](projects/queue-solution.md).

## Evidence and scope

The field study reports aggregate findings from earlier research. The lessons and project supply separate teaching examples. Where a lesson refers to an audit result, it identifies that result in the text. The collection includes worked examples, numerical tables and a small reference implementation for lessons 13–15.

[Repository license](LICENSE)
