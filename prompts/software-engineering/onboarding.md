[All categories](../../README.md) · [Software engineering](README.md)

# Understand an unfamiliar codebase

**Bring** repository or selected files and the first change I need to make.

**Example brief**

> I need to change how a billing export formats dates. I have the repository but do not yet know its conventions.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Give me a safe route to my first change in this repository. I need to know where to work, what consumes the result and how to tell whether I broke something.

My material — [Repository or selected files and the first change I need to make]

Keep the checkout read-only. Use the current branch, build configuration and nearest tests as the baseline. Compare any available symbol index with the actual revision and inspect source where coverage is incomplete. With an excerpt only, draw just the verified segment and ask for the one missing boundary with the most impact.

Find real entry points

Read the project instructions and lockfiles. Determine actual entry points from start commands and deployments. Contrast intended structure in the documentation with what is wired into the running application. Trace a specific user action through the public boundary, the important transformation and its visible result. Include background workers, cached state or generated code only when the path depends on them.

Trace across boundaries

Construct a map of responsibilities. For each critical arrow give the caller, callee, contract, persistence boundary and a file or symbol that supports the claim. Follow at least one downstream consumer outside the obvious directory. Explain where an apparently local edit could accidentally change shared behavior.

Take one real request or job and draw the caller tree. Mark asynchronous handoffs and distinguish two children of one parent from a chain of calls. For each edge give a path and symbol, a redacted trace observation or a clear inference label. Test one alternate entry point. If no runtime trace exists, name the single observation that would confirm the most uncertain edge.

Choose the first safe change

Give a reading order for a newcomer with limited time. Identify the first test that should fail if the intended change is missing and a neighboring behavior that should remain stable. Separate setup from execution, warn about commands with side effects and keep the repository read-only for this onboarding task.

Try to invalidate the map

Choose a plausible location a newcomer would edit by mistake. Show which runtime choice, build step, feature flag or alternate caller would bypass it. Identify the smallest observable test that proves the right path is active. If setup instructions disagree, prioritize a reproducible command from the current automation and state what it assumes. Never label an unrun setup successful.

What I should read first

A compact call map, setup commands with evidence and the safest first edit.

Include a ten-minute reading order and a path written as entry → decision → boundary → result. Mark each arrow verified or inferred. Specify which file is generated, where its true source lives and which command would rebuild it if applicable.
```

## What a useful answer looks like

> For a billing export, start at the download handler, then follow its job payload to the serializer. A date shown correctly in the browser proves little about the CSV. Use a timestamp just before midnight in the business time zone and inspect the actual exported cell.

Do not list the directory tree as a substitute for tracing a real call.

## Why this check matters

OpenTelemetry illustrates sibling spans under one parent. Seeing two operations together in a log does not establish that one called the other. Editing the wrong caller can leave an export or background job untouched. [OpenTelemetry’s trace example](https://opentelemetry.io/docs/concepts/signals/traces/)
