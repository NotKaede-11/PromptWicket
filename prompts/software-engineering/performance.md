[All categories](../../README.md) · [Software engineering](README.md)

# Find a real performance bottleneck

**Bring** slow task, workload, target environment and existing metrics.

**Example brief**

> A search view becomes slow with 20,000 items. We need faster interaction without changing ranking or raising memory use substantially.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Find a real performance bottleneck.

WHAT I NEED
Freeze a representative fixture and separate cold from warm runs. Trace latency or allocation to one stage using available profiling. Propose a falsifiable cause. Optimize only the measured bottleneck and retain a control path.

MY MATERIAL
- Starting information — [Slow task, workload, target environment and existing metrics]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Freeze a representative benchmark

Turn the complaint into a measurable task. Define start and stop events, workload size, representative distributions, device or server configuration, cold and warm states, target and allowed variability. Record a correctness fingerprint such as an ordered result list. Define a run budget before measuring.

3. Profile and change one factor

Break elapsed time into relevant stages such as input handling, transport, query, transformation, layout and paint. Profile before editing. Select the dominant measured contributor and propose a falsifiable mechanism. Change one factor while holding cache state and workload comparable. Include overhead from preprocessing, invalidation and peak memory.

4. Assess costs and uncertainty

Alternate old and new runs when possible. Show raw sample counts, median and meaningful spread. Avoid reporting tail percentiles from tiny samples. Check a small case, a realistic heavy case and a case where the optimization should not matter. State the trade-off, uncertainty, threshold to revert and the next experiment if improvement is inconclusive.

5. Challenge the result

Repeat matched runs and report sample size, median and variability. Compare output correctness, tail behavior and memory costs. Label estimates clearly.

Use the native test runner in a safe workspace when authorized. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A before/after record, focused change, limitations and a revert criterion.

Give a table of matched samples with units and workload, then calculate the absolute and relative difference. If the baseline is zero, omit the relative figure. Identify the resource cost that increased and which workload should keep the original path.
```

## What a useful answer looks like

If rendering gets faster after precomputing an index, include the index construction time and the cost of invalidating it. Measure the smallest workload where reuse pays off.

One fast warm run is weak evidence for a startup improvement.
