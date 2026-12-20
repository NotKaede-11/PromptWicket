[All categories](../../README.md) · [Data and experiments](README.md)

# Evaluate a predictive model

**Bring** prediction task, data split, deployment setting and error costs.

**Example brief**

> Predict late deliveries at dispatch time. False alerts consume staff time, missed delays frustrate customers and regional volumes differ.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Evaluate a predictive model.

WHAT I NEED
Build a simple baseline. Choose a split that mirrors future use and preserve an untouched test set. Select metrics that reflect actual error costs. Inspect calibration and subgroup behavior where relevant.

MY MATERIAL
- Starting information — [Prediction task, data split, deployment setting and error costs]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Define what one record means, what the relevant time stamp represents and which decisions this analysis will inform. Preserve raw inputs. Describe units, inclusion rules and what missing or suppressed values mean. If the requested measure cannot be identified from available columns, name the missing evidence. Use clearly labeled synthetic examples for demonstrations only.

2. Freeze the baseline and split

Define the prediction moment, label horizon, available features, deployment population and action triggered by the score. Choose a trivial baseline and a meaningful operational baseline. Decide whether to split by time, group or both. Keep a final test partition untouched until all thresholds are frozen.

3. Evaluate decisions

Evaluate discrimination, calibration and business impact separately. State the cost assumptions and show how threshold changes affect false alerts, missed cases and capacity. Inspect a sample of errors across meaningful subgroups. Use uncertainty intervals only when the design supports them. Do not tune on the final report.

4. Challenge the deployment case

Check temporal leakage, duplicated entities, preprocessing fitted outside training and underrepresented groups. Compare against the same baseline on identical cases. Provide a monitoring signal, drift response, safe fallback and a reason to decline deployment even if the headline metric improves.

5. Challenge the result

Check duplicates across splits, future information, threshold tuning and performance against the baseline. Report uncertainty and important failure examples.

Trace one ordinary record and one awkward boundary case by hand. Reconcile totals before and after transformations. Check whether averaging across groups changes the interpretation. Challenge the most consequential assumption by changing it and following the effect through the result. Report rounding choices, uncertainty and what cannot be inferred from a sample. Keep formulas, seeds and transformation order reproducible.

6. Deliver the result

A reproducible evaluation procedure, comparison table and deployment conditions.

Use an evaluation table with split dates or group boundaries, sample sizes, baseline, candidate, metric definition, uncertainty and decision threshold. Report operational costs in the units a decision-maker understands. Keep any proposed deployment explicitly conditional.
```

## What a useful answer looks like

At a capacity of 40 follow-ups per day, compare the value of the 40 highest-ranked alerts against the current selection rule on the same days.

A good ranking score can coexist with a threshold that overwhelms the team.
