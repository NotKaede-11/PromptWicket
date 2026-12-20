[All categories](../../README.md) · [Software engineering](README.md)

# Review application trust boundaries

**Bring** authorized code, architecture, roles and sensitive data.

**Example brief**

> Review tenant-specific invoices, attachment downloads and payment status updates using supplied source and local synthetic accounts only.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Review the supplied application’s defenses against its intended access policy. Show which boundaries are enforced and how to verify the protections after a change.

My material — [Authorized code, architecture, roles and sensitive data]

Stay within the authorized code and isolated fixtures. Keep the review read-only. Never contact a live target, use real credentials or include secrets in findings. Start with the intended role and ownership rules. If policy or source is incomplete, separate a missing piece of evidence from an absent safeguard. Prioritize data and actions with the greatest user impact.

Map trusted authorities

Establish the authorized scope, assets, roles, ownership rules and trusted systems. Diagram where input enters, which service decides access, what state changes and what data leaves. Examine server enforcement independently from UI restrictions. Trace secrets through bundles, configuration, errors and logs. Do not reproduce credentials or test live accounts.

Use synthetic authorization fixtures

For each material boundary define paired allowed and denied fixtures. Use two synthetic tenants and a restricted role. Validate that rejected requests leave state unchanged. For payments, check server-derived totals, signed provider confirmation and duplicate events. For files, check actual content and ownership. For AI integrations, use mock tools and demonstrate that document text cannot authorize a side effect.

Make a matrix of role, resource relationship, operation and expected decision. Include the default when no rule matches. Test a legitimate case, a rejected case and an access change with synthetic identities and mocked services only. Compare response, stored state, emitted events and audit evidence. Redact sensitive values. If enforcement lies outside the supplied code, identify the missing evidence instead of declaring a defect.

Test a change in authority

Use a local fixture with an owner, an authorized collaborator and an unrelated tenant. Revoke the collaborator’s grant. Check the expected behavior of cached views, attachments, queued tasks and fresh requests against the documented revocation window. Confirm rejected operations leave no new state. Verify the owner still has the legitimate workflow. If execution is unavailable, provide assertions and leave those outcomes unverified.

Verify mitigations

Classify each result as confirmed defect, defense improvement or unknown. Tie risk to a reachable effect, include the strongest existing mitigation and give a minimal corrective change with a regression assertion. State what remains outside the review. Never run destructive probes, send data externally or imply certification.

Private findings

A prioritized defensive report with evidence, mitigations and a regression test for each material issue.

Provide a private remediation table with asset, enforcing layer, required role, observed effect, evidence, severity rationale and negative retest. Use placeholders for sensitive identifiers. Keep any executive summary free of operational details.
```

## What a useful answer looks like

> An invoice list and its download service have separate enforcement points. After simulated revocation, check visibility and attachment access independently. Also verify the owner can still download and that the denied request did not create a new export job.

Hiding a download link in the interface is insufficient evidence of access control.

## Why this check matters

OWASP calls for explicit authorization tests and periodic review of granted permissions. A role can retain the same name while a relationship or entitlement changes. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
