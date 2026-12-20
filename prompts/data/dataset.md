[All categories](../../README.md) · [Data and experiments](README.md)

# Audit a dataset before modeling

**Bring** schema, representative sample and intended decision.

**Example brief**

> Each row is a subscription event. I need a training table that predicts cancellation using only information known before renewal.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Determine whether the supplied data can support the intended decision. Build a reviewable path from raw records to eligible examples, preserving the ability to explain why any row changed or disappeared.

My material — [Schema, representative sample and intended decision]

Define one row, its stable key, the decision time and the time each field became available. Preserve raw data and use redacted identifiers in examples. Start with the schema and a small sample when storage or time is limited. Never extrapolate sample defect rates to the full dataset without a sampling argument. If execution is unavailable, provide checks and expected invariants.

Profile keys and time

Profile row counts, keys, date ranges, types, missingness and duplicate patterns. Establish the grain of every table. Before joining, state the expected cardinality and inspect unmatched keys on both sides. Trace one entity with multiple events and identify fields recorded after the decision point.

Classify and repair

Classify anomalies as impossible, suspicious or valid exceptions. Propose an explicit action for each, including when to leave a value untouched. Preserve original values and a reason for each correction. Inspect group coverage, sampling bias, time drift and whether the same entity can cross evaluation splits.

Follow one record through time

Select one ordinary entity and one with late updates, corrections or multiple events. Reconstruct the values an operator could see at the cutoff. Challenge the result with a record that happened before the cutoff but arrived later. Detect joins that multiply rows. Reconcile retained, rejected, merged and deliberately expanded records at each step, using the right unit for each count.

Build the split before fitting any imputation, encoding, feature selection or scaling. Change an extreme value only in a held-out fixture and rerun preparation. The fitted training parameters and training rows should remain unchanged. If they move, trace the first shared statistic. For a non-modeling audit, repeat the test with an excluded or future record. Preserve the original input and reconcile row counts.

Reconcile the transformation

Produce a reconciliation from raw to eligible rows with exclusions by reason. Check that a second run yields the same result. Provide assertions for schema, key uniqueness, time boundaries and joins. Separate issues blocking the analysis from improvements that can wait.

Data readiness decision

An audit summary, reproducible checks and a list of acceptable and unsupported uses.

Give a before-and-after audit table with counts and percentages, stable checks that can be automated and a reversible cleaning sequence. Identify records that require quarantine and human review.
```

## What a useful answer looks like

> A cancellation dated Monday but received Wednesday cannot inform a Tuesday renewal prediction. Keep it in the history for later uses. For the Tuesday snapshot, assert that its cancellation flag is unavailable and that an account with two matching events still contributes one eligible row.

A clean-looking table can still encode information that was unavailable on the forecast date.

## Why this check matters

Scikit-learn shows how preprocessing can leak information across a split. A deliberately changed held-out value gives you a way to test whether the boundary actually holds. [Scikit-learn on common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)
