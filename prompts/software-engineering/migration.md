[All categories](../../README.md) · [Software engineering](README.md)

# Migrate a shared contract

**Bring** current contract, desired change, consumers and deployment constraints.

**Example brief**

> A shared event currently stores one address string. New clients need structured addresses and old jobs may replay weeks later.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Migrate a shared contract.

WHAT I NEED
Enumerate real producers, readers, caches and queued payloads. Plan a compatible expansion, a resumable migration and eventual cleanup. Keep old readers working until migration evidence supports removal. Show where rollback stops being safe.

MY MATERIAL
- Starting information — [Current contract, desired change, consumers and deployment constraints]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Inventory mixed versions

Inventory production and offline consumers, queues, caches, exports, validators and stored examples. Document old, transitional and target shapes with a concrete payload per version. Define lossless and lossy conversions and what to do with ambiguous records. Identify authoritative fields while versions coexist.

3. Design a reversible rollout

Sequence expansion, compatible reads, writes, backfill, cutover and retirement. For each stage give preconditions, exact change, owner role, health signal, stop condition and rollback. Make backfill resumable with stable cursors and idempotent writes. Explain concurrent edits, duplicate messages and old readers encountering new data.

4. Reconcile interruptions

Walk through interruption after partial progress, replay, malformed records and rollback after new-only writes. Reconcile counts and a sample of business-level values. State when a restore or forward repair becomes necessary. Withhold destructive cleanup until all readers and retention windows are accounted for.

5. Challenge the result

Simulate mixed versions, interruption halfway through, repeat execution and invalid legacy records. Define reconciliation counts and a stop threshold.

Use the native test runner in a safe workspace when authorized. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A staged migration, representative code or queries, compatibility matrix and rollback runbook.

Supply one row per rollout stage with compatible readers and writers, advance signal, abort condition and recovery procedure. Mark irreversible operations in advance. Include a reconciliation example for one difficult legacy record.
```

## What a useful answer looks like

An address without a postal code may require a review state. Preserve the original string and record the reason rather than inventing a placeholder that later systems treat as valid.

A backfill count of 100% says nothing about whether the mapping preserved meaning.
