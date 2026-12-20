[All categories](../../README.md) · [Software engineering](README.md)

# Find a real performance bottleneck

**Bring** slow task, workload, target environment and existing metrics.

**Example brief**

> A search view becomes slow with 20,000 items. We need faster interaction without changing ranking or raising memory use substantially.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Find which work actually delays the user and improve that path without shifting the cost into startup, memory or wrong results.

My material — [Slow task, workload, target environment and existing metrics]

Name the user action, start and end signals, representative workload, environment and acceptable regression limits before changing code. Separate cold and warm runs. Use a controlled fixture and the existing profiler when available. Without measurements, deliver a benchmark and ranked hypotheses. Keep numerical gains pending.

Freeze a representative benchmark

Turn the complaint into a measurable task. Define start and stop events, workload size, representative distributions, device or server configuration, cold and warm states, target and allowed variability. Record a correctness fingerprint such as an ordered result list. Define a run budget before measuring.

Match build mode, runtime, hardware, power settings and instrumentation across samples. Use a profiler to locate work, then repeat the comparison outside the debugger in a representative build. Report raw sample counts, median, variability, memory and output equality. If the improvement disappears outside the instrumented run, identify it as unconfirmed and keep the baseline.

Profile and change one factor

Break elapsed time into relevant stages such as input handling, transport, query, transformation, layout and paint. Profile before editing. Select the dominant measured contributor and propose a falsifiable mechanism. Change one factor while holding cache state and workload comparable. Include overhead from preprocessing, invalidation and peak memory.

Separate waiting from work

Track one slow example across input, queue, I/O, compute, render and presentation. Watch for nested spans and overlap before adding durations. Alternate baseline and candidate runs to reduce drift. Compare ordered result IDs as well as timing, including after a cache invalidation. If the observed gain is within normal run-to-run noise, repeat or withdraw the claim. Revert an optimization that wins the benchmark by skipping required work.

Assess costs and uncertainty

Alternate old and new runs when possible. Show raw sample counts, median and meaningful spread. Avoid reporting tail percentiles from tiny samples. Check a small case, a realistic heavy case and a case where the optimization should not matter. State the trade-off, uncertainty, threshold to revert and the next experiment if improvement is inconclusive.

What the measurements support

A before/after record, focused change, limitations and a revert criterion.

Give a table of matched samples with units and workload, then calculate the absolute and relative difference. If the baseline is zero, omit the relative figure. Identify the resource cost that increased and which workload should keep the original path.
```

## What a useful answer looks like

> For a 20,000-item search, hold the query sequence and dataset fixed. Replay a rare term after renaming a matching record. A cached response that returns the old rank fails even if its median is lower. Measure memory after cycling through distinct queries as well.

One fast warm run is weak evidence for a startup improvement.

## Why this check matters

BenchmarkDotNet cautions against measuring debug builds and extrapolating between environments. Repeating a measurement without the investigative tools can reveal an apparent gain caused by the measurement setup. [BenchmarkDotNet good practices](https://benchmarkdotnet.org/articles/guides/good-practices.html)
