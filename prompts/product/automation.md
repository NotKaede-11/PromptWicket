[All categories](../../README.md) · [Product decisions and operations](README.md)

# Automate a repeated process safely

**Bring** current steps, inputs, boundaries, failure history and permitted tools.

**Example brief**

> Each Friday we reconcile a spreadsheet against invoices. I want a preview of mismatches without sending mail or editing the accounting system.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Automate a repeated process safely.

WHAT I NEED
Classify reads, reversible changes and consequential writes. Define validation, idempotency, checkpoints, bounded retries and a manual fallback. Start with a preview using fictional data. Keep credentials outside output.

MY MATERIAL
- Starting information — [Current steps, inputs, boundaries, failure history and permitted tools]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Identify the decision owner, affected people, current workaround, time horizon and cost of doing nothing. Convert vague goals into one observable outcome and a condition that would make the work unnecessary. Distinguish stated preferences, observed behavior and assumptions. Map any handoff where information or responsibility can disappear.

2. Map side effects

Observe or reconstruct one manual run. Map every input, transformation, decision, destination and side effect. Identify which source wins when fields disagree. Define the smallest useful automation and explicitly exclude high-risk actions unless authorized. Start with an offline dry run using fictional records.

3. Specify retry and state rules

Specify trigger, identity, scope, state store, idempotency key and safe concurrency limit. Give different policies for read failure, invalid data, rejected write and unknown write outcome. Include bounded retries and backoff for eligible reads. If an acknowledgement is lost, reconcile at the destination before considering another mutation. Mark the exact human decision points.

4. Test a safe dry run

Provide a test table for missing input, duplicate events, partial completion, expired access and simultaneous runs. Show a redacted example log and a recovery procedure that respects completed work. Include a pause switch and how to resume. Keep schedules, integrations and external sends inactive unless specifically requested.

5. Challenge the result

Simulate duplicate events, partial completion and an uncertain response. Confirm that re-entry cannot repeat a completed action.

Trace a normal path and a failed handoff. Check who notices the problem, what evidence survives, who can reverse it and what happens if nobody responds. Include one cheap signal that would justify changing course. Propose specific next actions without assigning real people, spending money, sending messages or altering external systems without permission.

6. Deliver the result

A workflow diagram in text, implementation or pseudocode, dry-run output and recovery instructions. Do not activate a schedule.

Include a diagram of states and transitions, the dry-run input and expected output, retry eligibility per operation and the exact checkpoint used after a restart. Show how a human can preview and decline the next write.
```

## What a useful answer looks like

A duplicate invoice event should produce one proposed reconciliation and a record of the duplicate. A lost response should leave a visible pending state until confirmed.

Retrying an uncertain write can duplicate a real-world action even if the previous run ended with an error.
