[All categories](../../README.md) · [AI prompts and evaluation](README.md)

# Evaluate an AI workflow fairly

**Bring** two approaches, representative tasks, tool access and constraints.

**Example brief**

> Compare two assistants for reviewing code changes. One is faster but appears to miss errors involving background tasks. I have a few past outputs and no budget for new calls.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Decide whether a candidate workflow deserves to replace the current one. A faster answer that fails an important requirement must be visible in the decision, even when the average score improves.

My material — [Two approaches, representative tasks, tool access and constraints]

Start from available outputs, logs and task definitions. Record revision, tools, time budget and evaluation conditions. If I supplied only historical outputs, evaluate those without making new calls. Do not send private material to an outside evaluator. If outputs are absent, give the test protocol and leave the winner undecided. Define unacceptable failures before reading the labels.

Freeze the comparison

Define the unit of comparison and select representative task families, including cheap routine cases, difficult boundary cases and at least one situation where the right response is restraint. State what must be true for a case to pass before seeing the candidate labels. Reserve independent cases for the final decision. Avoid tuning against known answers.

Record disjoint observations

Prepare an observation schema with anonymous case ID, revision, available tools, task result, evidence, missed issues, false alarms, elapsed time, input and output tokens, retries and reviewer work. Use total tokens or disjoint counters, never both. Preserve unknowns. Include model and configuration differences as possible confounders. Compare matched tasks using the same judging criteria and blind the reviewer to identity when possible.

Check whether the verdict survives blinding

Remove system names and shuffle the presentation order. Keep the task, constraints and original evidence with each answer. Have reviewers score independently when authorized, or label your assessment as a single review. Record disagreements and revisit the deciding cases. Change a plausible weight, exclude the largest timing outlier and inspect which individual failures remain. Reserve unseen cases for confirmation before recommending a broad replacement.

For an important paired comparison, hide the labels and judge it again with the order reversed. If the winner flips, mark the pair unstable. Check whether extra length supplied useful evidence or merely looked thorough. Apply the same pass criteria to both answers. Report individual regressions before aggregate savings. Keep missing telemetry unknown. Do not launch new calls without authorization.

Decide from paired results

Show each new failure before reporting aggregate gains. Check whether one slow or unusually easy case drives the result. Separate ties, regressions, credible improvements and insufficient evidence. State a decision rule that protects mandatory behavior and explain which additional observation would change the recommendation. If I supply no outputs, return a protocol and blank table without a verdict.

What warrants a switch

A reusable evaluation sheet and decision rule. With observations, return a supported verdict and limitations.

Provide a blank case form, judging guide, acceptable trade-offs, holdout policy and explicit stop criteria. When evidence exists, show every paired regression, totals, uncertainty and the smallest remaining test needed for a decision.
```

## What a useful answer looks like

> In a review set, a candidate may save 40 seconds on an ordinary diff and still miss a duplicated background notification. If repeated external effects were a predeclared blocker, retain the baseline for that task class. Record the time benefit separately and leave missing token counts unknown.

Averages can hide regressions on infrequent but consequential tasks.

## Why this check matters

The guide identifies position and verbosity bias in automated judging. An order reversal is a low-cost diagnostic when assessing existing outputs, although stable preferences alone cannot prove correctness. [OpenAI’s evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
