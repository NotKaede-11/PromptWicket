[All categories](../../README.md) · [Research and evidence](README.md)

# Reproduce a published result

**Bring** paper, available code, data access and compute budget.

**Example brief**

> A paper reports faster inference at similar accuracy. We have an older accelerator, a small dataset sample and a two-hour local budget.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Reproduce a published result.

WHAT I NEED
Extract exact claim, preprocessing, version, seed, metric and evaluation protocol. Identify missing choices. Start with a cheap sanity check and define a stopping point before expensive work.

MY MATERIAL
- Starting information — [Paper, available code, data access and compute budget]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Write the question as a claim someone could disagree with. Define scope, dates, unit of analysis, population and exclusions. Keep an evidence ledger with source, stable identifier, publication or revision date, exact location, supported statement and limitation. Identify which sources share an underlying study or dataset. Do not turn several retellings into independent confirmation.

2. Pin the claim

Pin the exact claim, table row, artifact version, data split, preprocessing, hardware, metric and tolerance. Distinguish reproduction using original artifacts from an independent reimplementation. Inventory access rights and missing inputs. If a dependency or dataset is unavailable, define a smaller sanity check with an explicitly different claim.

3. Start with a sanity check

Trace one sample through preprocessing. Match intermediate dimensions, counts, labels and score interpretation. Run the original baseline first when permitted. Use a tiny controlled trial to estimate runtime before committing compute. Keep version, seed, configuration, command and output identity together. Do not start a paid or remote job without explicit authorization.

4. Account for discrepancies

Compare like for like. Report observed differences, uncertainty and any deliberate departures from the paper. Rank plausible causes of disagreement and change one factor at a time. Distinguish inability to reproduce, resource limits and contradictory evidence. Give another reader the shortest path to repeat the verified portion.

5. Challenge the result

Match intermediate counts, tolerances and baseline output. Record deviations and distinguish failed replication from insufficient access.

Examine a plausible competing explanation. Reopen the passage or table behind each decisive number when possible. Check units, denominators, inclusion rules and the distinction between association and causation. Use stable direct links for sources actually read. Mark abstract-only access and unavailable supplements. If the evidence is missing, restrict conclusions to the supplied material and offer a reproducible acquisition plan without inventing references.

6. Deliver the result

A runnable plan or scripts, environment manifest and a discrepancy log.

Give a version manifest, minimal launch recipe and discrepancy table with expected value, observed value, tolerance and first divergence. Identify which differences are tolerable for a smoke test but invalidate a direct comparison.
```

## What a useful answer looks like

Matching input shapes but differing token counts suggests checking preprocessing before rerunning the full training pipeline. Record the first point of divergence.

A smaller model run can test the pipeline but cannot establish reproduction of the published score.
