[All categories](../../README.md) · [Data and experiments](README.md)

# Evaluate a predictive model

**Bring** prediction task, data split, deployment setting and error costs.

**Example brief**

> Predict late deliveries at dispatch time. False alerts consume staff time, missed delays frustrate customers and regional volumes differ.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Evaluate whether acting on the predictions improves the real decision under the available capacity. Compare against what people do today and a simple reproducible alternative.

My material — [Prediction task, data split, deployment setting and error costs]

Fix the prediction time, outcome horizon, consequences of each error and the number of actions operators can take. Exclude information learned after the decision. Use validation data for selection and keep the final test period untouched. Where labels have not matured, state how they are treated. With only summary metrics, explain which decisions cannot be assessed without record-level scores.

Freeze the baseline and split

Define the prediction moment, label horizon, available features, deployment population and action triggered by the score. Choose a trivial baseline and a meaningful operational baseline. Decide whether to split by time, group or both. Keep a final test partition untouched until all thresholds are frozen.

Evaluate decisions

Evaluate discrimination, calibration and business impact separately. State the cost assumptions and show how threshold changes affect false alerts, missed cases and capacity. Inspect a sample of errors across meaningful subgroups. Use uncertainty intervals only when the design supports them. Do not tune on the final report.

Hold predicted scores fixed. On validation data compare the current decision rule, a plausible alternate threshold and the action-capacity limit. Show which cases switch decisions, with the cost of each added false alarm or missed event. Lock the rule before using final test data. Report uncertainty and avoid crediting the model for a gain that came entirely from a policy change.

Replay a working day

Order predictions as they would arrive. Apply the actual intervention limit and count useful actions, missed opportunities, false alarms and time spent. Compare the same workload under the current policy. Repeat for a peak day and a low-volume group. If costs are uncertain, show where the preferred policy changes. Compare probability calibration when the score is interpreted as risk.

Challenge the deployment case

Check temporal leakage, duplicated entities, preprocessing fitted outside training and underrepresented groups. Compare against the same baseline on identical cases. Provide a monitoring signal, drift response, safe fallback and a reason to decline deployment even if the headline metric improves.

Deployment recommendation

A reproducible evaluation procedure, comparison table and deployment conditions.

Use an evaluation table with split dates or group boundaries, sample sizes, baseline, candidate, metric definition, uncertainty and decision threshold. Report operational costs in the units a decision-maker understands. Keep any proposed deployment explicitly conditional.
```

## What a useful answer looks like

> With 30 review slots, a dispatch team can act on only the top 30 alerts. Compare how many later delays each approach captured in those slots, then review missed rural cases separately. A better overall ranking can still make this queue worse.

A good ranking score can coexist with a threshold that overwhelms the team.

## Why this check matters

Scikit-learn distinguishes producing scores from choosing actions based on them. An organization may change its operating point without retraining the predictor. [Scikit-learn on decision thresholds](https://scikit-learn.org/stable/modules/classification_threshold.html)
