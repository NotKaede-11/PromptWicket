[All categories](../../README.md) · [Software engineering](README.md)

# Review application trust boundaries

**Bring** authorized code, architecture, roles and sensitive data.

**Example brief**

> Review tenant-specific invoices, attachment downloads and payment status updates using supplied source and local synthetic accounts only.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Review application trust boundaries.

WHAT I NEED
Map where identity, ownership and prices become authoritative. Review tenant isolation, server validation, secrets, session handling, uploads and logging. For relevant payments verify signatures and replay controls. For AI features separate model suggestions from tool authorization.

MY MATERIAL
- Starting information — [Authorized code, architecture, roles and sensitive data]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Inspect the stack, project conventions, entry point and nearest trustworthy test before recommending tools. Trace one representative input through validation, state and output. Name the behavior that must remain stable, the consumers that rely on it and any side effect that would be expensive to repeat. Use a factual file or symbol reference for each important claim. If only excerpts are available, distinguish observed behavior from the missing parts of the call chain.

2. Map trusted authorities

Establish the authorized scope, assets, roles, ownership rules and trusted systems. Diagram where input enters, which service decides access, what state changes and what data leaves. Examine server enforcement independently from UI restrictions. Trace secrets through bundles, configuration, errors and logs. Do not reproduce credentials or test live accounts.

3. Use synthetic authorization fixtures

For each material boundary define paired allowed and denied fixtures. Use two synthetic tenants and a restricted role. Validate that rejected requests leave state unchanged. For payments, check server-derived totals, signed provider confirmation and duplicate events. For files, check actual content and ownership. For AI integrations, use mock tools and demonstrate that document text cannot authorize a side effect.

4. Verify mitigations

Classify each result as confirmed defect, defense improvement or unknown. Tie risk to a reachable effect, include the strongest existing mitigation and give a minimal corrective change with a regression assertion. State what remains outside the review. Never run destructive probes, send data externally or imply certification.

5. Challenge the result

Use only local synthetic fixtures and mock external services. Confirm allowed and denied outcomes, including stored state. Redact sensitive values and avoid live probing.

Keep the review read-only. Use only isolated, approved test environments and synthetic records. Pair each denied scenario with a legitimate action that should still work. Verify status, persisted state and redacted audit output where observable. Distinguish a missing control from a control that may exist outside the supplied code. When execution is unavailable, give expected assertions and leave the result pending.

6. Deliver the result

A prioritized defensive report with evidence, mitigations and a regression test for each material issue.

Provide a private remediation table with asset, enforcing layer, required role, observed effect, evidence, severity rationale and negative retest. Use placeholders for sensitive identifiers. Keep any executive summary free of operational details.
```

## What a useful answer looks like

A synthetic tenant can download its own invoice. Another tenant receives the expected denial and no file data. The audit log identifies the event without sensitive payloads.

Hiding a download link in the interface is insufficient evidence of access control.
