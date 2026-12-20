[All categories](../../README.md) · [Data and experiments](README.md)

# Audit a dataset before modeling

**Bring** schema, representative sample and intended decision.

**Example brief**

> Each row is a subscription event. I need a training table that predicts cancellation using only information known before renewal.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Audit a dataset before modeling.

WHAT I NEED
Establish what one row represents. Inspect types, units, duplicates, missingness, impossible combinations and group coverage. Map when each feature becomes available relative to prediction. Propose reversible cleaning rules.

MY MATERIAL
- Starting information — [Schema, representative sample and intended decision]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Define what one record means, what the relevant time stamp represents and which decisions this analysis will inform. Preserve raw inputs. Describe units, inclusion rules and what missing or suppressed values mean. If the requested measure cannot be identified from available columns, name the missing evidence. Use clearly labeled synthetic examples for demonstrations only.

2. Profile keys and time

Profile row counts, keys, date ranges, types, missingness and duplicate patterns. Establish the grain of every table. Before joining, state the expected cardinality and inspect unmatched keys on both sides. Trace one entity with multiple events and identify fields recorded after the decision point.

3. Classify and repair

Classify anomalies as impossible, suspicious or valid exceptions. Propose an explicit action for each, including when to leave a value untouched. Preserve original values and a reason for each correction. Inspect group coverage, sampling bias, time drift and whether the same entity can cross evaluation splits.

4. Reconcile the transformation

Produce a reconciliation from raw to eligible rows with exclusions by reason. Check that a second run yields the same result. Provide assertions for schema, key uniqueness, time boundaries and joins. Separate issues blocking the analysis from improvements that can wait.

5. Challenge the result

Check counts before and after each rule. Look for target leakage, selection bias and train/test overlap. Never overwrite raw data.

Trace one ordinary record and one awkward boundary case by hand. Reconcile totals before and after transformations. Check whether averaging across groups changes the interpretation. Challenge the most consequential assumption by changing it and following the effect through the result. Report rounding choices, uncertainty and what cannot be inferred from a sample. Keep formulas, seeds and transformation order reproducible.

6. Deliver the result

An audit summary, reproducible checks and a list of acceptable and unsupported uses.

Give a before-and-after audit table with counts and percentages, stable checks that can be automated and a reversible cleaning sequence. Identify records that should be quarantined rather than changed automatically.
```

## What a useful answer looks like

Joining one subscriber to three event rows can triple an account total. Compare unique accounts and the sum before and after the join, then aggregate events to the intended grain.

A clean-looking table can still encode information that was unavailable on the forecast date.
