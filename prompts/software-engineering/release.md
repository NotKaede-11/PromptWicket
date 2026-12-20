[All categories](../../README.md) · [Software engineering](README.md)

# Prepare a release decision

**Bring** candidate revision, target, test evidence and rollback capabilities.

**Example brief**

> A new version changes login state and a database field. I need a go or hold decision before a scheduled release.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Make a release recommendation for the exact artifact under review. A successful build is one piece of evidence. The question is whether the target environment, migration and recovery path are ready together.

My material — [Candidate revision, target, test evidence and rollback capabilities]

This is a decision only. Do not deploy, change production, publish or contact anyone. Separate evidence from the candidate build, earlier revisions and local development. Use the documented release criteria. If none exist, propose a provisional minimum and flag the decisions that need an owner. Leave unobserved health checks pending.

Identify the candidate

Identify the exact candidate build and target. Compare it with the last known good artifact. Inventory dependency, configuration, migration, permission, analytics and public-content changes. Confirm that the artifact tested is the one under consideration. Separate blockers from acceptable residual risks using criteria agreed before seeing results.

Rehearse the change

Write an ordered rehearsal covering startup, one critical journey, rollback, stale clients and a failed dependency. For each gate specify required evidence, owner role and what to do when the signal is missing. Check logs and monitoring for sensitive data and verify that preview content will remain private.

Walk backward from the first failure

Imagine a single signal deteriorates immediately after rollout. Name its source, observation window, threshold and decision owner by role. Trace the last point where the previous application can safely read the data. Include sessions, background workers and delayed events. If rollback would lose writes, specify containment and forward repair. Require evidence for a rehearsal on disposable data before describing recovery as proven.

Consider a change that passes every functional assertion but consumes excessive resources. Define a bounded trial on paper with a comparison group, representative workload, affected resource, observation window, stop signal and safe recovery path. Ask whether recovery remains reachable if the same dependency is saturated. Distinguish an untested plan from a successful rehearsal. Do not deploy.

Decide whether the evidence is current

Match each passing check to its revision, artifact digest or equivalent and environment. Flag configuration changes made after the last test. Distinguish a missing observation from a measured failure and explain which can be resolved inside the release window.

Decision for the release owner

A go, hold or conditional decision with blocking evidence, rollback steps and expected healthy signals.

Name the exact candidate in the first line. Separate hard stops, accepted trade-offs and unknowns. For each unresolved item name the smallest proof needed to close it, and identify who has the authority to accept remaining risk.
```

## What a useful answer looks like

> Hold the release if the previous login service cannot read sessions issued after the schema change. To clear the hold, demonstrate both versions against a synthetic session written by the candidate, then test recovery after reverting the application alone.

Passing unit tests cannot settle the compatibility of a deployed migration.

## Why this check matters

Cloudflare’s 2019 incident exhausted CPU across its network. A release review should ask whether a correct result can still cost too much to serve and how operators would restore service under load. [Cloudflare’s July 2019 incident report](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/)
