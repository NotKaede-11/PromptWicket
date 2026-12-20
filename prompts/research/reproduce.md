[All categories](../../README.md) · [Research and evidence](README.md)

# Reproduce a published result

**Bring** paper, available code, data access and compute budget.

**Example brief**

> A paper reports faster inference at similar accuracy. We have an older accelerator, a small dataset sample and a two-hour local budget.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Attempt a bounded reproduction of one published result. Keep a record that lets someone else resume at the first point where our run and the published procedure diverge.

My material — [Paper, available code, data access and compute budget]

Set the claim, metric, comparator, tolerance, cost ceiling and hard stop before launching work. Inspect supplied scripts and environment requirements first. Use only approved compute and data. Preserve the reference implementation and write results separately. When execution is unavailable, produce the smallest runnable recipe and list what remains unmeasured.

Pin the claim

Pin the exact claim, table row, artifact version, data split, preprocessing, hardware, metric and tolerance. Distinguish reproduction using original artifacts from an independent reimplementation. Inventory access rights and missing inputs. If a dependency or dataset is unavailable, define a smaller sanity check with an explicitly different claim.

Start with a sanity check

Trace one sample through preprocessing. Match intermediate dimensions, counts, labels and score interpretation. Run the original baseline first when permitted. Use a tiny controlled trial to estimate runtime before committing compute. Keep version, seed, configuration, command and output identity together. Do not start a paid or remote job without explicit authorization.

Spend the budget in stages

Reserve time for a baseline, candidate and one repeat. Check data counts, preprocessing and a single expected output before timing anything. Record code revision, seed, hardware, precision, warmup, synchronization and what the clock includes. If the smoke test diverges, investigate the earliest discrepancy before scaling. Resume from verified artifacts and save incomplete measurements separately.

Account for discrepancies

Compare like for like. Report observed differences, uncertainty and any deliberate departures from the paper. Rank plausible causes of disagreement and change one factor at a time. Distinguish inability to reproduce, resource limits and contradictory evidence. Give another reader the shortest path to repeat the verified portion.

Separate finding the artifacts, running them successfully and independently confirming the result. For each stage record inputs, environment, observed output and a stop condition. A successful launch with a different dataset may establish that the code works. Name the matched baseline, tolerance and intermediate check required before claiming the reported result holds.

Reproduction record

A runnable plan or scripts, environment manifest and a discrepancy log.

Give a version manifest, minimal launch recipe and discrepancy table with expected value, observed value, tolerance and first divergence. Identify which differences are tolerable for a smoke test but invalidate a direct comparison.
```

## What a useful answer looks like

> A smaller accelerator can test whether the speed ordering survives under a matched local workload. Measure both implementations there, with identical batch size and precision. Label that a local comparison. The paper’s absolute throughput remains unverified.

A smaller model run can test the pipeline but cannot establish reproduction of the published score.

## Why this check matters

ACM separates artifact availability, evaluation and validation of results. This distinction keeps a working installation from being mistaken for a reproduced result. [ACM’s artifact review and badging policy](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
