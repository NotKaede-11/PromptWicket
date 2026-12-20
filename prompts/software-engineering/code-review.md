[All categories](../../README.md) · [Software engineering](README.md)

# Review a proposed change

**Bring** diff, intended behavior and constraints.

**Example brief**

> Review a pull request that changes retry behavior in a background worker. Retries must never send two notifications.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Review the proposed change as the person who will maintain the affected behavior. Lead with consequential findings. Keep the repository unchanged.

My material — [Diff, intended behavior and constraints]

Establish the intended behavior, base revision and proposed revision. Separate pre-existing problems from new ones. Follow each changed public contract to one real consumer and its tests. Read only related code unless a finding depends on a wider path. With a partial diff, mark assumptions and avoid asserting what unseen callers do.

Fix the scope

Fix the base and candidate revisions. Read the stated intent, changed contracts and surrounding callers before judging the diff. Separate newly introduced issues from preexisting ones. Trace a concrete input through success, failure and retry. Inspect error propagation, concurrency, cleanup, data compatibility, authorization and user-visible behavior where relevant.

Try to disprove each concern

For every candidate finding, construct a small example with precondition, changed line, reachable mechanism and consequence. Actively look for an invariant, earlier check or execution guarantee that disproves it. If the claim depends on missing configuration, say what would resolve it. Group duplicate symptoms under one cause.

Check the reach of the change

Trace a shared change to both a direct caller and a less obvious consumer such as a queued task, a cached result or a serialized record. Show which behavior each consumer assumes. If no defect holds up, report scope and residual uncertainty. Do not edit the files or approve the change on the author's behalf.

Make each finding survive a rebuttal

Before recommending a change, identify the strongest reason the author might already be safe. Check transaction boundaries, validation order, feature flags and underlying library guarantees where relevant. Reduce the issue to the smallest input that distinguishes the old and new behavior. If the risk cannot be reproduced or supported by source, convert it to a bounded question. Keep optional cleanup out of the blocking list.

Review the most consequential new test as carefully as the implementation. Describe a plausible broken change that its assertion must reject. Check whether the expected value comes from the same function under review, whether the fixture reaches the changed branch and whether an existing guard defeats your concern. Cite the line and residual gap. If the test is sound, do not manufacture a finding.

Review for the author

A severity-ordered review, test gaps and a concise merge recommendation with conditions.

Write each finding in the order severity, file and range, trigger, consequence, missing guard, minimal correction and regression test. Include only supported findings. If none remain, say so and describe the most consequential untested assumption.
```

## What a useful answer looks like

> A worker can send a notification and then lose its acknowledgement. Before calling this a duplicate-send defect, check whether the provider deduplicates a stable message ID. If the retry creates a fresh ID, propose a fixture that fails after acceptance and verifies exactly one receipt.

A missing check in the changed function may already be enforced by a transaction or caller. Verify that first.

## Why this check matters

Google’s review guidance asks whether tests would fail against broken behavior. An assertion can execute the changed lines yet agree with a defect because it repeats the production calculation. [Google’s engineering review guidance](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
