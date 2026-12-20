[All categories](../../README.md) · [Product decisions and operations](README.md)

# Run a blameless project retrospective

**Bring** timeline, decisions, incidents and outcomes.

**Example brief**

> A small team shipped late after several last-minute integration failures. We have task history and release notes but no agreed root cause.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Facilitate a blameless retrospective that explains how the outcome became possible and produces a small, measurable change to the way we work.

My material — [Timeline, decisions, incidents and outcomes]

Use dated records and supplied accounts. Keep sensitive statements anonymous. Give the team a way to disagree with the timeline. Record what information was available at each decision point and what emerged later. Never fill a gap with a motive or treat the most senior account as authoritative by default. If the record is thin, provide the minimum questions needed to distinguish the competing accounts.

Reconstruct decisions

Build a timeline from dated artifacts. For each turning point separate what was known then, what was assumed and what became apparent later. Keep individual names out unless needed and approved. Identify one behavior that protected the team and should survive the review.

Investigate contributing conditions

Trace the delay through dependency order, feedback speed, handoffs, environment differences and decision ownership. For each explanation identify supporting evidence and a competing explanation. Ask what earlier observation could have changed the outcome. Avoid attributing motives to people who are not present.

Select a small experiment

Choose one to three experiments only when each addresses a documented failure. Give the change, proposed owner role, start signal, review date, metric and reason to stop. For example, run the first cross-service check before the midpoint and measure time to the first integration error. If evidence is weak, prioritize collecting it.

Replay one decision

Choose the earliest point at which a different signal could realistically have changed the outcome. Replay the decision using only information available then. Ask who would have seen the signal, what they could have changed and how often the proposed intervention would interrupt normal work. Preserve at least one response that reduced harm. Drop an action if nobody can state what would falsify it.

Write down the objective event that should have prompted review, then check whether a person with the information available at the time could have recognized it. For the strongest proposed action, replay the incident with that action in place. Identify the first observable difference and the cost of false alarms. If the event should still be reviewable without crossing a threshold, give people a route to request a review.

Follow-up for the team

A timeline and one to three small experiments with suggested owners, leading indicators and review dates.

Record event, evidence, what was known, consequence and confidence in each explanation. Finish with the experiments in priority order and a proposed review agenda that asks what to keep, adapt or end.
```

## What a useful answer looks like

> Two branches passed in isolation and failed on the final merge. For the next two integrations, run one shared contract fixture before merge. Record detection time, false alarms and time spent waiting. If the fixture misses the original mismatch, replace the test before adding another approval step.

A vague action such as “communicate better” gives the team nothing observable to change.

## Why this check matters

Google SRE describes both predefined review triggers and requests from affected stakeholders. This helps a team recognize events worth learning from even when no formal threshold was crossed. [Google SRE on postmortem culture](https://sre.google/sre-book/postmortem-culture/)
