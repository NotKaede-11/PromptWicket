[All categories](../../README.md) · [Product decisions and operations](README.md)

# Run a blameless project retrospective

**Bring** timeline, decisions, incidents and outcomes.

**Example brief**

> A small team shipped late after several last-minute integration failures. We have task history and release notes but no agreed root cause.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Run a blameless project retrospective.

WHAT I NEED
Separate observed events from explanations. Reconstruct what was knowable when decisions were made. Identify constraints, feedback delays and a practice worth preserving. Prioritize the smallest high-leverage improvement.

MY MATERIAL
- Starting information — [Timeline, decisions, incidents and outcomes]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Pin the start and end of the event, the expected outcome and who experienced the impact. Build the initial sequence from timestamped records first. Mark missing intervals. Keep private statements anonymous and separate what people knew at the time from information learned after the event. Include one action that helped contain the problem and should be kept.

2. Reconstruct decisions

Build a timeline from dated artifacts. For each turning point separate what was known then, what was assumed and what became apparent later. Keep individual names out unless needed and approved. Identify one behavior that protected the team and should survive the review.

3. Investigate contributing conditions

Trace the delay through dependency order, feedback speed, handoffs, environment differences and decision ownership. For each explanation identify supporting evidence and a competing explanation. Ask what earlier observation could have changed the outcome. Avoid attributing motives to people who are not present.

4. Select a small experiment

Choose one to three experiments only when each addresses a documented failure. Give the change, proposed owner role, start signal, review date, metric and reason to stop. Example: run the first cross-service check before the midpoint and measure time to the first integration error. If evidence is weak, prioritize collecting it.

5. Challenge the result

Check alternative explanations and whether the proposed action would have prevented a concrete recurrence.

Trace a normal path and a failed handoff. Check who notices the problem, what evidence survives, who can reverse it and what happens if nobody responds. Include one cheap signal that would justify changing course. Propose specific next actions without assigning real people, spending money, sending messages or altering external systems without permission.

6. Deliver the result

A timeline and one to three small experiments with suggested owners, leading indicators and review dates.

Record event, evidence, what was known, consequence and confidence in each explanation. Finish with the experiments in priority order and a proposed review agenda that asks what to keep, adapt or end.
```

## What a useful answer looks like

A late integration failure might justify testing one cross-team contract in the first week. Measure time until the first mismatch is found and review after two cycles.

A vague action such as “communicate better” gives the team nothing observable to change.
