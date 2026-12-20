[All categories](../../README.md) · [Software engineering](README.md)

# Build the first working feature

**Bring** goal, existing stack, users and constraints.

**Example brief**

> Let members reserve a workshop place, show remaining capacity and handle two people trying for the last seat. Keep the existing stack.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Build the smallest release of my feature that someone can use from entry to a durable result. A screen wired only to sample data is useful as a sketch, but it cannot establish that the feature works.

My material — [Goal, existing stack, users and constraints]

Read the existing conventions, public interfaces, migrations and closest end-to-end test. Write one sentence describing what the user will be able to do and list the work you will deliberately leave out. Keep changes inside the approved project. Without file access, supply complete files and explicit integration points. Use disposable records and mock any external service that can charge or notify someone.

Define the observable contract

Write a short acceptance story using a real actor, initial state, action and final state. Include what the actor sees when the action is denied. Identify the authority for every decision. Sketch the smallest end-to-end path through interface, validation, business rule, storage and response. Preserve existing unrelated behavior and list excluded features.

Build one complete path

Implement one usable path before adding general abstractions. Identify exact files and public contracts. Use the server as authority for ownership, capacity and derived values. For shared state, explain how concurrent requests are serialized or rejected and how duplicate submissions return a consistent result. Include progress, cancellation, failure and retry where relevant.

In a disposable fixture distinguish three outcomes. Reject invalid input before work starts, lose the response after a successful write, then reuse the same operation identifier with changed input. Define which calls may be retried and what happens to each stored record. Check that a different user cannot reuse someone else’s result. For a read-only feature substitute an expired version and verify that stale data is identified.

Rehearse the first launch

From a clean local start, check one stale view and one failed dependency. Trace the error back to the user-visible recovery action. Include dependency versions, migration order and how to roll back an isolated installation. Mark steps that depend on services you could not run.

Make a promise the UI cannot break

Choose the one invariant that must survive concurrent use. Write a failing behavior test first. Hold two requests at the point where each believes it can proceed, release both and check the final records. Repeat the winner after losing its response. For read-only features, substitute a changed underlying record between requests and test consistency. If the fix relies on timing, redesign the boundary that owns the invariant and rerun.

A user can finish the journey

Working changes or complete files with run instructions, test results, data assumptions and a rollback path.

Lead with the working path and how to try it. Include the file tree, changed contracts, prerequisites, exact start and test commands, sample input, visible result and persisted result. Document excluded work separately from actual defects.
```

## What a useful answer looks like

> Fixture W starts with capacity 1. Release requests A and B together. Accept either winner. The stored reservation count must be 1 and capacity 0. Replay the winner’s request with the same operation ID. Expect its original reservation ID and no second confirmation event.

Checking the success toast alone cannot establish that capacity is safe.

## Why this check matters

Stripe’s API distinguishes failures before endpoint execution from retries after it starts. That distinction is useful when specifying a reservation system, though the application must define its own replay and expiry rules. [Stripe’s idempotent request documentation](https://docs.stripe.com/api/idempotent_requests)
