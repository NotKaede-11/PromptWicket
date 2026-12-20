[All categories](../../README.md) · [Software engineering](README.md)

# Understand an unfamiliar codebase

**Bring** repository or selected files and the first change I need to make.

**Example brief**

> I need to change how a billing export formats dates. I have the repository but do not yet know its conventions.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Understand an unfamiliar codebase.

WHAT I NEED
Start from one visible action. Follow entry point, callers, side effects, storage and output. Use structural tools when available and verify important relationships in source. Identify generated files, ownership boundaries and the nearest reliable tests.

MY MATERIAL
- Starting information — [Repository or selected files and the first change I need to make]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Start with the workspace layout, package manifests, build settings, local instructions and CI commands. Compare the documented setup with what these files actually require. Choose one user-visible operation to trace. Explain repository-specific terms as they first matter. Mark which directories are generated or third-party. With a partial checkout, name the missing entry point or dependency that limits the map.

2. Find real entry points

Read the project instructions and lockfiles. Determine actual entry points from start commands and deployments. Contrast intended structure in the documentation with what is wired into the running application. Trace a specific user action through the public boundary, the important transformation and its visible result. Include background workers, cached state or generated code only when the path depends on them.

3. Trace across boundaries

Construct a map of responsibilities. For each critical arrow give the caller, callee, contract, persistence boundary and a file or symbol that supports the claim. Follow at least one downstream consumer outside the obvious directory. Explain where an apparently local edit could accidentally change shared behavior.

4. Choose the first safe change

Give a reading order for a newcomer with limited time. Identify the first test that should fail if the intended change is missing and a neighboring behavior that should remain stable. Separate setup from execution, warn about commands with side effects and keep the repository read-only for this onboarding task.

5. Challenge the result

Cite paths and symbols for material claims. Check an alternate input path and mark any missing coverage. Avoid inferring behavior from names alone.

Keep the project unchanged. Distinguish suggested tests from evidence already available. Record fixture, expected result, observed result and revision. Exercise one ordinary path, the nearest boundary and a rejected or interrupted case. For persistent effects, inspect state after the request and after a retry. Distinguish setup failures from behavioral failures. When execution is unavailable, provide exact checks and expected assertions with clear assumptions about the environment. Never count planned checks as completed.

6. Deliver the result

A compact call map, setup commands with evidence and the safest first edit.

Include a ten-minute reading order and a path written as entry → decision → boundary → result. Mark each arrow verified or inferred. Specify which file is generated, where its true source lives and which command would rebuild it if applicable.
```

## What a useful answer looks like

A good map leads from the export route to the date formatter to the CSV writer to the consumer test. A missing timezone decision becomes an explicit question at the formatter boundary.

Do not list the directory tree as a substitute for tracing a real call.
