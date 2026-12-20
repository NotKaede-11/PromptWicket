[All categories](../../README.md) · [Product decisions and operations](README.md)

# Cut a product down to a useful first release

**Bring** outcome, capacity, constraints and feature wishlist.

**Example brief**

> Two people have three weeks to build a local equipment lending tool. The wish list includes reservations, reminders, payment, reports and mobile apps.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Turn my wish list into a first release that a real person can complete a useful task with. Preserve the outcome when you cut features. Make the cut lines specific enough for a team to start work.

My material — [Outcome, capacity, constraints and feature wishlist]

Use the real deadline, team availability, external dependencies and existing infrastructure. Treat estimates as ranges tied to assumptions. Reserve capacity for integration, testing and release. If the budget cannot cover a safe end-to-end path, say so and propose a smaller pilot with a named manual step. Do not silently assume extra staff or unpaid support.

Map the full journey

Write one end-to-end scenario with an identifiable actor and meaningful outcome. Map the sequence from entry through completion to confirmation. Mark the smallest data, permissions, recovery and support requirements needed at each step. Separate irreversible obligations from conveniences that can be performed manually.

Draw a release boundary

Create a release cut line. For every included item name the user failure it prevents. Compare two viable cuts, one minimizing implementation and one maximizing learning. Estimate using ranges and state what is unknown. Protect time for integration, review, accessibility and deployment preparation.

Write a time budget based on how much this outcome is worth to the team, then compare it with the evidence-based effort range. If the two disagree, shrink the solution before rewriting the estimate. Walk through success, failure and recovery within the smaller boundary. Identify the remaining risk that could still prevent a useful release and the cheapest early way to test it.

Stress-test capacity

Walk through an abandoned operation, a duplicate attempt and a dependency outage. Identify where a human fallback is realistic and what it costs. If capacity shrinks by a quarter, say what to defer while preserving the outcome. End with a first demonstrable slice and acceptance criteria a teammate can verify.

Remove a week from the schedule

Rebuild the plan with less time or with the slowest dependency unavailable. Identify what survives, what a human must do temporarily and what would become unsafe to ship. Spell out the trigger for abandoning that workaround. Give the first demo a concrete dataset, an action and a visible outcome another person can verify. Keep essential access checks, data recovery and accessibility attached to that demo.

The first release

An ordered release backlog with acceptance criteria, exclusions and the first demonstrable slice.

Group the backlog into first demonstrable slice, required before release, deferred and deliberately excluded. Give a testable end condition and main dependency for every included item. Summarize the cost of the largest scope cut.
```

## What a useful answer looks like

> A staff member checks out drill D7 to an eligible borrower, sees the due date and records its return. A second checkout while D7 is away must fail. Start with an overdue list reviewed by staff. Defer reminders, payments and mobile apps until the return path works.

Deferring every error path leaves a demo that cannot support even one complete real transaction.

## Why this check matters

Shape Up uses an appetite to express how much time a problem warrants. Keeping it separate from an estimate exposes a plan that quietly assumes every dependency will go well. [Basecamp’s Shape Up chapter on setting boundaries](https://basecamp.com/shapeup/1.2-chapter-03)
