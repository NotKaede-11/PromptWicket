[All categories](../../README.md) · [Software engineering](README.md)

# Design tests that catch regressions

**Bring** feature contract, risk tolerance and current suite.

**Example brief**

> A shopping cart recalculates discounts when quantity changes. Orders must preserve the final quoted amount across retries.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Design the fewest tests that would catch the failures users would actually notice. Start by identifying the promises we could accidentally break and the cost of discovering each one late.

My material — [Feature contract, risk tolerance and current suite]

Use the current framework and test conventions. Treat this as test design unless I authorize file edits. Separate required pre-merge checks from expensive scheduled runs and exploratory sessions. If the contract is ambiguous, show two candidate outcomes and the decision that distinguishes them. Do not silently encode a preference as a requirement.

Identify credible regressions

List observable invariants and credible regressions, not internal functions. Partition inputs into equivalence classes and choose the values immediately below, on and above important boundaries. Identify states reachable only through sequences, time changes, concurrent use or partial failure. Rank risks by consequence and likelihood.

Assign the cheapest reliable test

Assign each risk to one primary test layer. Use a unit test for a pure rule, an integration test where persistence or serialization matters and one end-to-end path for the real journey. Specify setup, action, expected output, persistent result, teardown and the error each test catches. Build one example in the native runner.

Check discrimination and repeatability

Check that a realistic incorrect implementation would fail. Replace sleeps with observable readiness. Isolate data, control time and fix random seeds. Run in a different order where feasible. Separate a fast local subset from broader final checks and justify any expensive suite that remains.

Prove the tests can fail

For the two highest-risk cases, describe one plausible wrong implementation each. Predict which exact assertion fails. In an isolated copy, if authorized, try the change and restore the original before rerunning. An import error, stale fixture or timeout does not demonstrate discrimination. If you cannot run the experiment, mark it as a prediction. Keep the oracle independent of the production calculation.

For each deliberately wrong behavior, distinguish a failure at the intended assertion from code never reached, code reached with a passing assertion, a timeout or a setup error. State what you would change in the fixture or oracle for each outcome. If the candidate is behaviorally equivalent, explain why no new assertion is warranted. Label predicted outcomes separately from executed ones.

Coverage we can defend

A risk-to-test matrix, executable examples and a small fast development subset.

Present the smallest suite that can distinguish the correct contract from identified regressions. Include a test name, setup, stimulus, oracle, cleanup, failure it catches and where it should run. State why each additional test pays for its runtime.
```

## What a useful answer looks like

> Freeze a cart at a quoted total of 18.00, then change the active discount before retrying checkout. Assert the recorded amount is 18.00 and one order exists. A test that recalculates the expected total with the live pricing function could silently accept the wrong answer.

An assertion that the discount helper was called can pass even when the order total is wrong.

## Why this check matters

Stryker distinguishes surviving changes, lack of coverage and timeouts. Those results point to different next steps. A timeout in a deliberately changed program is not proof that the expected behavior was checked. [Stryker’s mutation test outcomes](https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/)
