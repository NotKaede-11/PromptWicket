# Refactor without changing behavior

**Bring** code, public contract and maintenance problem.

Copy the block and replace the bracketed line with your context.

```text
Refactor without changing behavior.

My context
[Code, public contract and maintenance problem]

Identify the smallest boundary that causes repeated changes. Capture observed behavior at that boundary. Remove one source of duplication or hidden coupling at a time. Keep public signatures and error behavior stable unless explicitly authorized.

Compare normal, boundary and rejected inputs before and after. Check downstream consumers and remove speculative abstractions.

Deliver the following
A reviewable patch grouped by intent, regression evidence and the trade-off still present.

Scale the effort to the task. Ask only for information that changes the result. Use available, authorized tools and respect privacy. Keep unverified claims separate from observed results. If blocked, provide the best usable partial result and explain the gap.
```
