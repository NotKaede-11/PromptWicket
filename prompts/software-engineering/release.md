[All categories](../../README.md) · [Software engineering](README.md)

# Prepare a release decision

**Bring** candidate revision, target, test evidence and rollback capabilities.

**Example brief**

> A new version changes login state and a database field. I need a go or hold decision before a scheduled release.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Prepare a release decision.

WHAT I NEED
Inventory the exact artifact, configuration changes, migrations and dependencies. Match risks to checks and identify missing owners. Inspect privacy boundaries, preview indexing and post-release monitoring. Rehearse recovery on disposable data if possible.

MY MATERIAL
- Starting information — [Candidate revision, target, test evidence and rollback capabilities]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Identify the exact revision, build artifact, target environment and decision deadline. List the agreed release conditions, change window, rollback owner by role and recent changes since the last known good deployment. Treat stale test evidence, configuration differences and unreviewed changes after the build as explicit unknowns. This is a readiness assessment. Do not deploy or change live configuration.

2. Identify the candidate

Identify the exact candidate build and target. Compare it with the last known good artifact. Inventory dependency, configuration, migration, permission, analytics and public-content changes. Confirm that the artifact tested is the one under consideration. Separate blockers from acceptable residual risks using criteria agreed before seeing results.

3. Rehearse the change

Write an ordered rehearsal covering startup, one critical journey, rollback, stale clients and a failed dependency. For each gate specify required evidence, owner role and what to do when the signal is missing. Check logs and monitoring for sensitive data and verify that preview content will remain private.

4. Decide whether to proceed

Simulate a failed rollout after the first irreversible step. Explain whether old binaries can read new data and when a forward fix is safer. Include a monitoring window, measurable stop signal and customer impact. End with a decision and unmet conditions. Do not publish, tag, merge or deploy.

5. Challenge the result

Check the built output against source expectations. Treat missing evidence as unknown. Separate release approval from release execution.

Rehearse a rollback on paper for the highest-risk change. Identify the first signal, decision threshold, observation period, who can act and which state may be irreversible. Check whether the recovery procedure works with the new data format. Keep each finding tied to this artifact and distinguish checks actually observed from checks awaiting the release team.

6. Deliver the result

A go, hold or conditional decision with blocking evidence, rollback steps and expected healthy signals.

Name the exact candidate in the first line. Separate hard stops, accepted trade-offs and unknowns. For each unresolved item name the smallest proof needed to close it, and identify who has the authority to accept remaining risk.
```

## What a useful answer looks like

A hold decision can be justified by a passing build with no verified way to restore the last readable database shape. State the precise rehearsal that would lift the hold.

Passing unit tests cannot settle the compatibility of a deployed migration.
