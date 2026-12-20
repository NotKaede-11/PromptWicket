[All categories](../../README.md) · [Software engineering](README.md)

# Review a proposed change

**Bring** diff, intended behavior and constraints.

**Example brief**

> Review a pull request that changes retry behavior in a background worker. Retries must never send two notifications.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Review a proposed change.

WHAT I NEED
Trace changed contracts into their callers and persistent side effects. Prioritize correctness, data loss, concurrency and missing validation. For each candidate issue identify a reachable input, actual consequence and the smallest fix. Separate style preferences.

MY MATERIAL
- Starting information — [Diff, intended behavior and constraints]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Fix the scope

Fix the base and candidate revisions. Read the stated intent, changed contracts and surrounding callers before judging the diff. Separate newly introduced issues from preexisting ones. Trace a concrete input through success, failure and retry. Inspect error propagation, concurrency, cleanup, data compatibility, authorization and user-visible behavior where relevant.

3. Try to disprove each concern

For every candidate finding, construct a small example with precondition, changed line, reachable mechanism and consequence. Actively look for an invariant, earlier check or execution guarantee that disproves it. If the claim depends on missing configuration, say what would resolve it. Group duplicate symptoms under one cause.

4. Report findings in priority order

Lead with findings ordered by impact and confidence. For each give the smallest correction and a test that would fail today. Keep optional readability suggestions separate. When no issue is supported, state the inspected scope and remaining uncertainty. Do not edit or approve the change on the author's behalf.

5. Challenge the result

Try to disprove each issue using existing guards and tests. Cite file and line when available and identify untested areas even with no findings.

Keep the project unchanged. Distinguish suggested tests from evidence already available. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A severity-ordered review, test gaps and a concise merge recommendation with conditions.

Write each finding in the order severity, file and range, trigger, consequence, missing guard, minimal correction and regression test. Include only supported findings. If none remain, say so and describe the most consequential untested assumption.
```

## What a useful answer looks like

A finding should identify the retry path, show how notification succeeds before acknowledgement, explain why a second delivery is possible and propose a test with a lost acknowledgement.

A missing check in the changed function may already be enforced by a transaction or caller. Verify that first.
