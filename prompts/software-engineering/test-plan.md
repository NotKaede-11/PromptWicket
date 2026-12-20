[All categories](../../README.md) · [Software engineering](README.md)

# Design tests that catch regressions

**Bring** feature contract, risk tolerance and current suite.

**Example brief**

> A shopping cart recalculates discounts when quantity changes. Orders must preserve the final quoted amount across retries.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Design tests that catch regressions.

WHAT I NEED
Map user-visible invariants to failure modes. Choose the cheapest reliable layer for each. Include state transitions, boundaries and recovery. Implement a high-value example using the project's own runner. Mock external boundaries only when needed.

MY MATERIAL
- Starting information — [Feature contract, risk tolerance and current suite]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Identify credible regressions

List observable invariants and credible regressions, not internal functions. Partition inputs into equivalence classes and choose the values immediately below, on and above important boundaries. Identify states reachable only through sequences, time changes, concurrent use or partial failure. Rank risks by consequence and likelihood.

3. Assign the cheapest reliable test

Assign each risk to one primary test layer. Use a unit test for a pure rule, an integration test where persistence or serialization matters and one end-to-end path for the real journey. Specify setup, action, expected output, persistent result, teardown and the error each test catches. Build one example in the native runner.

4. Check discrimination and repeatability

Check that a realistic incorrect implementation would fail. Replace sleeps with observable readiness. Isolate data, control time and fix random seeds. Run in a different order where feasible. Separate a fast local subset from broader final checks and justify any expensive suite that remains.

5. Challenge the result

Explain what broken implementation each test rejects. Remove duplicate assertions and detect order, clock and environment dependencies.

Take the two most consequential tests and describe a plausible broken implementation that each must catch. Point to the exact assertion that would fail. Remove tests with duplicate coverage unless they protect a different boundary. Separate deterministic checks suitable for every change from longer integration and exploratory checks. Keep the repository unchanged and label unexecuted tests clearly.

6. Deliver the result

A risk-to-test matrix, executable examples and a small fast development subset.

Present the smallest suite that can distinguish the correct contract from identified regressions. Include a test name, setup, stimulus, oracle, cleanup, failure it catches and where it should run. State why each additional test pays for its runtime.
```

## What a useful answer looks like

For a threshold of 100, test 99.99, 100 and 100.01. State the expected result at equality. A strict greater-than mutation should be caught by the equality case.

An assertion that the discount helper was called can pass even when the order total is wrong.
