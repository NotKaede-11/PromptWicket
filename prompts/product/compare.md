[All categories](../../README.md) · [Product decisions and operations](README.md)

# Choose between competing products

**Bring** candidates, budget, use case and deal breakers.

**Example brief**

> Choose a project tracker for a small team with intermittent internet. We need exports, low maintenance and predictable costs over two years.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Help me choose between competing products using a trial that could change the recommendation. Start from the task that would make a bad purchase obvious after the first week.

My material — [Candidates, budget, use case and deal breakers]

Use the same user count, currency, location, billing horizon and workload for every option. Check current vendor documentation and dated prices when available. Mark missing data as unknown. Without browsing, use the supplied material and list the exact terms to verify. Do not create accounts, start trials, contact sales or authorize payment.

Define the same trial

Define a realistic trial using the same sample project in every option. Separate deal breakers from preferences. Set weights before reviewing brands, and explain which stakeholders benefit from each criterion. Include the current process as a baseline. Exclude an option only with evidence that it fails a requirement.

Verify costs and capability

Verify current features and pricing against dated primary sources where available. Record plan tier, currency, region, user count, usage assumptions, setup, support, migration and exit costs. Treat an undocumented feature as unknown. Show the calculation for one candidate in detail. Do not convert marketing language into measured performance.

Check the decision boundary

Vary user count, the least certain cost and the highest subjective weight. Identify the point at which another option wins. Provide a concrete export or recovery test that could change the recommendation. Return a conditional answer if a critical unknown remains.

Price the exit

Create a small reversible trial with fictional data, including a difficult record, a permission rule and one offline or interrupted action. Export the result and describe how to check it in a neutral format. Identify lost fields, attachments, history and rework. Separate one-time migration costs from recurring charges. A hard requirement that fails rules out the option regardless of its weighted score.

Price a departure at the end of the trial and again after two years of growth. Include data extraction, reimplementation of integrations, retraining and any overlap in subscriptions. Model an adverse but plausible change to one dependency. Re-run the comparison against staying put and report the smallest change that alters your recommendation. Leave missing exit terms visibly unverified.

Buying recommendation

A comparison table, conditional recommendation and short trial that could reverse it.

Show deal breakers before numerical rankings. Provide comparable costs over the stated period with source dates, one worked formula, sensitivity results and a trial script. Explain which option wins under each plausible constraint.
```

## What a useful answer looks like

> Trial task — edit one issue offline while a teammate changes its owner, reconnect, then export it. Check that the edit and owner both survive. If exports with attachments require a higher plan, use that plan for the two-year estimate and account for the transition out.

An unreachable low advertised price should never drive a recommendation.

## Why this check matters

GOV.UK guidance on cloud lock-in discusses switching costs that grow as a system develops. Measuring only the introductory price misses the cost of leaving after the team depends on a service. [GOV.UK on managing technical lock-in](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud)
