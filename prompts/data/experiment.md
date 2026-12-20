[All categories](../../README.md) · [Data and experiments](README.md)

# Plan a fair comparison

**Bring** hypothesis, alternatives, resources and success threshold.

**Example brief**

> Compare two onboarding flows. Activation within seven days is the primary result, and support requests must not increase materially.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Plan a fair comparison.

WHAT I NEED
Freeze the baseline, unit of comparison, controls, assignment method, metrics and stopping rule before looking at outcomes. Include setup costs and a simple alternative. Define what a meaningful improvement would be.

MY MATERIAL
- Starting information — [Hypothesis, alternatives, resources and success threshold]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Establish the decision this experiment will change, who is eligible, how assignment happens and where the outcome is measured. Separate design choices we can still set in advance from choices already influenced by observed data. Identify who could be harmed and which review or consent requirements apply.

2. Precommit the decision

Define the hypothesis, minimum worthwhile change, decision date and cost ceiling. Choose the assignment unit and explain interference between units. Define the control experience and ensure both arms receive comparable traffic, measurement windows and support. Separate the primary outcome, secondary measures and guardrails.

3. Define exposure and measurement

Specify how eligibility, exposure, repeated participation, dropouts and incomplete follow-up are recorded. State what variance or baseline rate is needed to estimate sample size. Provide a formula or range if inputs are unknown. Set stopping conditions and a treatment for multiple comparisons before reading outcomes.

4. Rehearse interpretation

Draft a blank results table containing effect size, uncertainty, counts and guardrail changes. Describe what would justify adoption, another trial or stopping. Walk through a positive result with a failed guardrail and a null result with inadequate precision. Do not manufacture observations.

5. Challenge the result

Check confounding, leakage, unequal budgets and sensitivity to outliers. Explain how to interpret inconclusive results.

Walk through a hypothetical subject from eligibility to final analysis. Try a no-effect outcome, an apparent win with a worse guardrail metric and a result too imprecise to act on. Specify the decision in each case before observing outcomes. If assignment or missingness could bias the estimate, explain how to detect it. Label any demonstration data as synthetic.

6. Deliver the result

A preregistration-style plan, results table template and a decision rule.

Write the decision rule in observable terms before any analysis. Include eligibility, sample assumptions, analysis window, uncertainty measure, primary threshold, guardrail thresholds and how to handle early termination. Label all hypothetical outcomes as examples.
```

## What a useful answer looks like

A higher activation rate paired with unacceptable support load fails the guardrail. Document which trade-off needs a new decision before another trial.

Do not move the success threshold after learning which group improved.
