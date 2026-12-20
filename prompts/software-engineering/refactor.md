[All categories](../../README.md) · [Software engineering](README.md)

# Refactor without changing behavior

**Bring** code, public contract and maintenance problem.

**Example brief**

> A pricing rule is duplicated in three entry points. Separate rounding and discount behaviors have evolved and existing callers must keep working.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Make the code easier to change while preserving what callers can observe. First tell me which part is hard to change today and what evidence would justify the proposed separation.

My material — [Code, public contract and maintenance problem]

Use the language, test runner and interfaces already in the project. Pick one seam and work in reviewable increments. Avoid opportunistic fixes. If a behavior looks wrong, capture it, explain the consequence and keep a correction separate. If edits are unavailable, give the sequence of patches and the behavior checks that should pass between them.

Capture existing differences

Identify the recurring change that motivates the refactor. Map inputs, outputs, exceptions, ordering, side effects and performance constraints. Compare superficially similar paths for meaningful differences. Write a behavior table from actual callers before deciding what to share. Separate any suspected bug into a distinct issue.

Extract one stable boundary

Capture the current behavior through stable public interfaces. Choose a boundary that lets one caller migrate at a time. Extract the smallest common rule with explicit inputs. Keep IO, platform adapters and policy decisions where their ownership is clear. Show an alternative with fewer abstractions and explain why the chosen shape helps the next change.

Keep the diff reversible

Migrate one consumer at a time. Keep interface changes separate from mechanical movement. Show which test protects each migrated path, how to return one caller to the old implementation and what remains unverified. Inspect the final diff for unrelated churn.

Run the old and new paths side by side

Build a fixture set from real call sites with private data replaced. Compare values, rounding, order, exceptions, mutation and emitted events as appropriate. Normalize only fields whose variation is demonstrably irrelevant. When callers diverge, decide whether an explicit policy belongs at the caller. If a new abstraction needs a flag for every entry point, try a smaller extraction.

Move one caller behind the proposed boundary while the old implementation remains available. Give a fixture where both paths agree and a counterexample where a caller intentionally differs. Compare return values, error shape and side effects without sending duplicate writes. Explain when the temporary switch and the old path can be removed. For a local extraction, use a characterization test instead of introducing a permanent abstraction.

Evidence for a safe merge

A reviewable patch grouped by intent, regression evidence and the trade-off still present.

Show one public input before and after the change, including the result or error. For each patch group explain what coupling it removes, which caller still depends on the old form and what test detects a breaking change.
```

## What a useful answer looks like

> For a fractional discount, compare rounding each line with rounding the total. Two 5-cent items at 10% off can expose the difference under half-up rounding. Preserve each caller’s documented rule. Share only the arithmetic they truly have in common.

Do not make two callers agree by silently changing customer-visible totals.

## Why this check matters

Fowler describes moving clients behind a boundary incrementally. A useful checkpoint is a working mixed state in which the next consumer can migrate independently. [Martin Fowler’s Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html)
