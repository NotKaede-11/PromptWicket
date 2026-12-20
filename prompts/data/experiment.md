[All categories](../../README.md) · [Data and experiments](README.md)

# Plan a fair comparison

**Bring** hypothesis, alternatives, resources and success threshold.

**Example brief**

> Compare two onboarding flows. Activation within seven days is the primary result, and support requests must not increase materially.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Help me design a comparison whose decision rule I would accept before knowing which version wins. Keep proposed choices separate from choices already influenced by observed data.

My material — [Hypothesis, alternatives, resources and success threshold]

Define who qualifies, what receives the intervention, when exposure begins and whose outcome is counted. Name the smallest worthwhile benefit and largest tolerable harm in units the decision owner understands. If either is missing, show how the choice changes over plausible values. State the inputs needed for a sample-size calculation. Planning alone never authorizes a live experiment.

Precommit the decision

Define the hypothesis, minimum worthwhile change, decision date and cost ceiling. Choose the assignment unit and explain interference between units. Define the control experience and ensure both arms receive comparable traffic, measurement windows and support. Separate the primary outcome, secondary measures and guardrails.

Define exposure and measurement

Specify how eligibility, exposure, repeated participation, dropouts and incomplete follow-up are recorded. State what variance or baseline rate is needed to estimate sample size. Provide a formula or range if inputs are unknown. Set stopping conditions and a treatment for multiple comparisons before reading outcomes.

Before interpreting an effect, compare expected and observed group counts at assignment, exposure, logging and final analysis. Where random allocation applies, distinguish normal variation from a meaningful imbalance using a declared diagnostic. For an unexpected discrepancy, locate the first step where participants disappear and pause the winner decision. Explain how a filter affected by treatment could reverse the conclusion.

Rehearse interpretation

Draft a blank results table containing effect size, uncertainty, counts and guardrail changes. Describe what would justify adoption, another trial or stopping. Walk through a positive result with a failed guardrail and a null result with inadequate precision. Do not manufacture observations.

Stress the decision before launch

Write a mock results table for four cases. Cover a meaningful gain, a gain paired with unacceptable harm, an inconclusive interval and an apparent win caused by uneven exposure. For each give the action, the reason and the diagnostic to run first. Address early stopping, repeated observations and missing follow-up. If random assignment is unavailable, narrow the causal claim and explain the remaining confounding.

Before anyone sees the results

A preregistration-style plan, results table template and a decision rule.

Write the decision rule in observable terms before any analysis. Include eligibility, sample assumptions, analysis window, uncertainty measure, primary threshold, guardrail thresholds and how to handle early termination. Label all hypothetical outcomes as examples.
```

## What a useful answer looks like

> For seven-day activation, users who joined yesterday have incomplete follow-up. Define the mature cohort before analysis. If activation improves but support contacts exceed the agreed limit, hold expansion and examine where the extra work comes from.

Do not move the success threshold after learning which group improved.

## Why this check matters

Microsoft describes an MSN carousel experiment in which missing observations disproportionately affected engaged users. Diagnosing the missing data changed the direction of the result. [Microsoft Research on sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/)
