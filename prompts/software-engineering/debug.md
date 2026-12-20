[All categories](../../README.md) · [Software engineering](README.md)

# Diagnose a stubborn defect

**Bring** expected behavior, symptoms, reproduction steps and recent changes.

**Example brief**

> A save sometimes creates two records when a slow request finishes after the user retries. Logs are incomplete. I want a durable fix.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Diagnose a stubborn defect.

WHAT I NEED
Reduce the problem to one failing observable case. Rank plausible causes and choose a check that separates the top two. Record what the result rules out. Change one variable at a time. Once the cause is supported, add a regression test and make the smallest corrective edit.

MY MATERIAL
- Starting information — [Expected behavior, symptoms, reproduction steps and recent changes]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Reproduce and isolate

Pin the observed version, environment, inputs, state and timing. Write the smallest reliable reproduction or a bounded plan for intermittent failures. Identify a nearby successful case. Find the earliest point where the two paths differ. Separate the symptom, contributing conditions and root mechanism. Keep an evidence table with hypothesis, discriminating check, predicted result and actual observation.

3. Separate competing explanations

Test the hypothesis that would eliminate the most uncertainty first. Instrument one boundary at a time with redacted output. A click count, request count, transaction count and persisted row count answer different questions. Avoid simultaneous fixes that obscure causality. If repeated attempts return the same error, change the hypothesis or inspect a different boundary. Preserve a failing fixture before patching.

4. Prove the fix

Prove the test failed for the behavior under investigation. Apply the smallest change at the responsible layer, then remove temporary instrumentation. Test the original sequence, normal use, a duplicate action, cancellation and a failure path as relevant. For nondeterminism give trials, failures and seed. If diagnosis was requested without edits, stop at evidence and a proposed change.

5. Challenge the result

Show failure before and success after when executable. Test a nearby input and the original environment. If the defect is intermittent, report frequency and uncertainty.

Use the native test runner in a safe workspace when authorized. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A causal explanation, patch, regression check and one remaining alternative if evidence is incomplete.

Start with a one-sentence diagnosis and confidence. Show the smallest failing steps and why the selected fix also prevents recurrence. Separate a proposed patch from applied changes. If unresolved, name the single next observation most likely to discriminate the remaining causes.
```

## What a useful answer looks like

One click, two requests and one database row indicate a different failure from one request and two rows. Capture those counts before deciding which layer to change.

Disabling the button can hide a duplicate write that still occurs after a network retry.
