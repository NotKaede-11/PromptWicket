[All categories](../../README.md) · [Software engineering](README.md)

# Build the first working feature

**Bring** goal, existing stack, users and constraints.

**Example brief**

> Let members reserve a workshop place, show remaining capacity and handle two people trying for the last seat. Keep the existing stack.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Build the first working feature.

WHAT I NEED
Describe one observable success and one failure. Follow a request from input to persistent state and back. Pick the smallest path that delivers value. Extend existing conventions and avoid adding infrastructure without a specific need. Implement the path including validation, error recovery and visible feedback.

MY MATERIAL
- Starting information — [Goal, existing stack, users and constraints]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Define the observable contract

Write a short acceptance story using a real actor, initial state, action and final state. Include what the actor sees when the action is denied. Identify the authority for every decision. Sketch the smallest end-to-end path through interface, validation, business rule, storage and response. Preserve existing unrelated behavior and list excluded features.

3. Build one complete path

Implement one usable path before adding general abstractions. Identify exact files and public contracts. Use the server as authority for ownership, capacity and derived values. For shared state, explain how concurrent requests are serialized or rejected and how duplicate submissions return a consistent result. Include progress, cancellation, failure and retry where relevant.

4. Prove it works from a clean start

Demonstrate the feature from a clean start with synthetic data. Check one stale view and one failed dependency. Show the final persistent state and what is safe to retry. Include setup, dependency versions, run commands, migration requirements and an isolated rollback. If I can only use chat, give complete minimal files in dependency order.

5. Challenge the result

Test the public behavior, a permission failure and a repeated operation. Run relevant native checks and identify any dependency on external services.

Use the native test runner in a safe workspace when authorized. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

Working changes or complete files with run instructions, test results, data assumptions and a rollback path.

Lead with the working path and how to try it. Include the file tree, changed contracts, prerequisites, exact start and test commands, sample input, visible result and persisted result. Document excluded work separately from actual defects.
```

## What a useful answer looks like

With one seat and two simultaneous requests, exactly one reservation persists. The other user sees a full workshop. Retrying the winning request returns the same reservation without consuming another seat.

Checking the success toast alone cannot establish that capacity is safe.
