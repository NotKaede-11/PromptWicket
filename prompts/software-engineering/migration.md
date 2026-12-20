[All categories](../../README.md) · [Software engineering](README.md)

# Migrate a shared contract

**Bring** current contract, desired change, consumers and deployment constraints.

**Example brief**

> A shared event currently stores one address string. New clients need structured addresses and old jobs may replay weeks later.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Design a migration that can pause safely while old and new versions coexist. Treat old messages, restored backups, scheduled jobs and rollback builds as active clients until there is evidence they have expired.

My material — [Current contract, desired change, consumers and deployment constraints]

Start from the current schema and actual reader behavior. Define which information must survive a round trip and who may authorize irreversible cleanup. Keep live data untouched. Use a disposable copy or fictional records. If history or volumes are missing, provide a sizing method and leave throughput and completion dates open.

Inventory mixed versions

Inventory production and offline consumers, queues, caches, exports, validators and stored examples. Document old, transitional and target shapes with a concrete payload per version. Define lossless and lossy conversions and what to do with ambiguous records. Identify authoritative fields while versions coexist.

Design a reversible rollout

Sequence expansion, compatible reads, writes, backfill, cutover and retirement. For each stage give preconditions, exact change, owner role, health signal, stop condition and rollback. Make backfill resumable with stable cursors and idempotent writes. Explain concurrent edits, duplicate messages and old readers encountering new data.

Name one consumer that survives application deployment, such as a running worker, cached schema, database view or replica. Show the old process and new process reading during the proposed change, first with a normal record and then a malformed one. Specify which observed condition allows the next stage and which count or mismatch halts it. Keep removal separate until every supported reader has crossed the boundary.

Recover from a cutover that stops halfway

Draw the interruption line immediately after a durable write but before the progress marker advances. Replay the same batch. Show how to distinguish a prior successful conversion from an unrelated concurrent edit. Specify source version, conflict policy, checkpoint, quarantine destination and the reconciliation equation. If down-conversion loses information, describe a forward repair and the point after which rollback needs it.

Retire the old format safely

Pick a record from each conversion class and compare its business meaning in both formats. Track reads of the old representation across consumers and delayed jobs. Name the evidence that must accumulate over the retention period before cleanup is safe. Keep removal as a separate decision.

Rollout and recovery record

A staged migration, representative code or queries, compatibility matrix and rollback runbook.

Supply one row per rollout stage with compatible readers and writers, advance signal, abort condition and recovery procedure. Mark irreversible operations in advance. Include a reconciliation example for one difficult legacy record.
```

## What a useful answer looks like

> In a batch of 100 legacy addresses, 93 parse, 5 need review and 2 changed after the read. Account for all 100. Retry the 2 against current versions, keep the 5 original strings and hold field removal while a replay consumer can still require them.

A backfill count of 100% says nothing about whether the mapping preserved meaning.

## Why this check matters

GitLab describes running processes that still expect a removed column because the schema was cached. A fresh application boot can miss a failure that affects a long-lived process. [GitLab’s guide to migrations without downtime](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/)
