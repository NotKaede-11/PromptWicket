# Audit a dataset before modeling

**Bring** schema, representative sample and intended decision.

Copy the block and replace the bracketed line with your context.

```text
Audit a dataset before modeling.

My context
[Schema, representative sample and intended decision]

Establish what one row represents. Inspect types, units, duplicates, missingness, impossible combinations and group coverage. Map when each feature becomes available relative to prediction. Propose reversible cleaning rules.

Check counts before and after each rule. Look for target leakage, selection bias and train/test overlap. Never overwrite raw data.

Deliver the following
An audit summary, reproducible checks and a list of acceptable and unsupported uses.

Scale the effort to the task. Ask only for information that changes the result. Use available, authorized tools and respect privacy. Keep unverified claims separate from observed results. If blocked, provide the best usable partial result and explain the gap.
```
