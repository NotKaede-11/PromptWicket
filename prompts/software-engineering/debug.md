[All categories](../../README.md) · [Software engineering](README.md)

# Diagnose a stubborn defect

**Bring** expected behavior, symptoms, reproduction steps and recent changes.

**Example brief**

> A save sometimes creates two records when a slow request finishes after the user retries. Logs are incomplete. I want a durable fix.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Find the earliest point where the failing case behaves differently from a comparable working case. I want a causal explanation that predicts an observation we have yet to make.

My material — [Expected behavior, symptoms, reproduction steps and recent changes]

Distinguish a diagnosis request from permission to edit. Use local fixtures, preserve unrelated changes and redact identifying values. If you cannot run the software, trace the supplied code and give a minimal observation I can collect. Keep hypotheses open until evidence rules them out. Start with one high-information comparison instead of a broad rewrite.

Reproduce and isolate

Pin the observed version, environment, inputs, state and timing. Write the smallest reliable reproduction or a bounded plan for intermittent failures. Identify a nearby successful case. Find the earliest point where the two paths differ. Separate the symptom, contributing conditions and root mechanism. Keep an evidence table with hypothesis, discriminating check, predicted result and actual observation.

Separate competing explanations

Test the hypothesis that would eliminate the most uncertainty first. Instrument one boundary at a time with redacted output. A click count, request count, transaction count and persisted row count answer different questions. Avoid simultaneous fixes that obscure causality. If repeated attempts return the same error, change the hypothesis or inspect a different boundary. Preserve a failing fixture before patching.

When there is a known good revision and a reproducible failure, define how a revision is classified as good, bad or untestable. Keep the active checkout untouched. If authorized, use a disposable copy. If an untestable revision borders the apparent change, report the candidate range and a way to narrow it. For intermittent failures, report trial counts before and after. Distinguish the introducing change from the causal mechanism.

Run a counterfactual

Before applying the fix, state what should happen when the suspected cause is removed while the rest stays fixed. Try the converse when safe. If a second explanation predicts the same result, add a second observation at a different boundary. With timing failures, prefer a controlled barrier or fake clock to a longer sleep. Record the condition that would make you abandon the diagnosis.

Protect the behavior

For a requested fix, add a regression that fails for the observed reason before changing the responsible layer. Verify the patch in the original sequence, then try an adjacent valid case and a rejected or interrupted action. Remove temporary instrumentation. For diagnosis only, stop at evidence and a proposed change.

Diagnosis and confidence

A causal explanation, patch, regression check and one remaining alternative if evidence is incomplete.

Start with a one-sentence diagnosis and confidence. Show the smallest failing steps and why the selected fix also prevents recurrence. Separate a proposed patch from applied changes. If unresolved, name the single next observation most likely to discriminate the remaining causes.
```

## What a useful answer looks like

> Two clicks and two requests still do not explain two rows. Give both requests the same operation identity and pause the first response after commit. If replay creates another row, the durable boundary failed. If storage has one row but the list shows two, inspect reconciliation instead.

Disabling the button can hide a duplicate write that still occurs after a network retry.

## Why this check matters

Git documents an ambiguity when a skipped commit sits beside the failure boundary. A build failure at the wrong point in history can hide the actual regression. [Git’s bisect documentation](https://git-scm.com/docs/git-bisect)
