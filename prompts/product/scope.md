[All categories](../../README.md) · [Product decisions and operations](README.md)

# Cut a product down to a useful first release

**Bring** outcome, capacity, constraints and feature wishlist.

**Example brief**

> Two people have three weeks to build a local equipment lending tool. The wish list includes reservations, reminders, payment, reports and mobile apps.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Cut a product down to a useful first release.

WHAT I NEED
Map the shortest complete user journey. Identify legal, accessibility, reliability and support requirements that must survive simplification. Defer features with no bearing on the central outcome.

MY MATERIAL
- Starting information — [Outcome, capacity, constraints and feature wishlist]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Identify the decision owner, affected people, current workaround, time horizon and cost of doing nothing. Convert vague goals into one observable outcome and a condition that would make the work unnecessary. Distinguish stated preferences, observed behavior and assumptions. Map any handoff where information or responsibility can disappear.

2. Map the full journey

Write one end-to-end scenario with an identifiable actor and meaningful outcome. Map the sequence from entry through completion to confirmation. Mark the smallest data, permissions, recovery and support requirements needed at each step. Separate irreversible obligations from conveniences that can be performed manually.

3. Draw a release boundary

Create a release cut line. For every included item name the user failure it prevents. Compare two viable cuts, one minimizing implementation and one maximizing learning. Estimate using ranges and state what is unknown. Protect time for integration, review, accessibility and deployment preparation.

4. Stress-test capacity

Walk through an abandoned operation, a duplicate attempt and a dependency outage. Identify where a human fallback is realistic and what it costs. If capacity shrinks by a quarter, say what to defer while preserving the outcome. End with a first demonstrable slice and acceptance criteria a teammate can verify.

5. Challenge the result

Walk one success, one failure and one recovery. Check each dependency and cut scope again if capacity is exceeded.

Trace a normal path and a failed handoff. Check who notices the problem, what evidence survives, who can reverse it and what happens if nobody responds. Include one cheap signal that would justify changing course. Propose specific next actions without assigning real people, spending money, sending messages or altering external systems without permission.

6. Deliver the result

An ordered release backlog with acceptance criteria, exclusions and the first demonstrable slice.

Group the backlog into first demonstrable slice, required before release, deferred and deliberately excluded. Give a testable end condition and main dependency for every included item. Summarize the cost of the largest scope cut.
```

## What a useful answer looks like

First release might let a staff member check out and return an item with a visible history. Manual reminders can be acceptable if volume and ownership are documented.

Deferring every error path leaves a demo that cannot support even one complete real transaction.
