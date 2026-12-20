[All categories](../../README.md) · [Software engineering](README.md)

# Refactor without changing behavior

**Bring** code, public contract and maintenance problem.

**Example brief**

> A pricing rule is duplicated in three entry points. Separate rounding and discount behaviors have evolved and existing callers must keep working.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Refactor without changing behavior.

WHAT I NEED
Identify the smallest boundary that causes repeated changes. Capture observed behavior at that boundary. Remove one source of duplication or hidden coupling at a time. Keep public signatures and error behavior stable unless explicitly authorized.

MY MATERIAL
- Starting information — [Code, public contract and maintenance problem]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Capture existing differences

Identify the recurring change that motivates the refactor. Map inputs, outputs, exceptions, ordering, side effects and performance constraints. Compare superficially similar paths for meaningful differences. Write a behavior table from actual callers before deciding what to share. Separate any suspected bug into a distinct issue.

3. Extract one stable boundary

Capture the current behavior through stable public interfaces. Choose a boundary that lets one caller migrate at a time. Extract the smallest common rule with explicit inputs. Keep IO, platform adapters and policy decisions where their ownership is clear. Show an alternative with fewer abstractions and explain why the chosen shape helps the next change.

4. Demonstrate compatibility

Run the same fixtures against old and new implementations. Check invalid inputs, output ordering, error shape and side-effect count. Inspect the final diff for incidental formatting or dependency churn. Document how to revert one migration independently. Do not declare equivalence outside the tested input space.

5. Challenge the result

Compare normal, boundary and rejected inputs before and after. Check downstream consumers and remove speculative abstractions.

Use the native test runner in a safe workspace when authorized. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A reviewable patch grouped by intent, regression evidence and the trade-off still present.

Show one public input before and after the change, including the result or error. For each patch group explain what coupling it removes, which caller still depends on the old form and what test detects a breaking change.
```

## What a useful answer looks like

If the preview rounds each line but checkout rounds once, preserve both results in characterization tests. Decide which difference is intentional before extracting a common helper.

Do not make two callers agree by silently changing customer-visible totals.
