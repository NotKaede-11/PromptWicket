[All categories](../../README.md) · [Writing and documentation](README.md)

# Write documentation someone can follow

**Bring** tool or process, actual interface, audience and target outcome.

**Example brief**

> Write a first-run guide for a local command-line importer. A developer should load a fictional CSV, inspect the output and undo the import.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Write documentation someone can follow.

WHAT I NEED
Start with a minimal success path. Specify prerequisites, working directory, inputs, expected output and how to undo local changes. Put optional setup after the first result. Explain failure recovery next to the step that can fail.

MY MATERIAL
- Starting information — [Tool or process, actual interface, audience and target outcome]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Read the source once for intent and once for commitments. Make a short ledger of facts, attribution, deadlines, degree of certainty and terms that must stay intact. Identify the reader, what they already know and what they should understand or do afterward. Use the source language and level of formality unless requested otherwise. Leave sensitive examples out of public drafts.

2. Set up the first successful run

Identify the supported version, environment, installation method and working directory. Start with the smallest useful observable result. Use one coherent fictional dataset throughout. Keep optional features out of the critical path. Include a glossary only for terms a newcomer actually needs to finish.

3. Explain each consequential step

For each step give the command or action, where it runs, required prior state and a recognizable success signal. Label placeholders and show a safe concrete example. Keep shell syntax consistent. Explain what files or services will change before any write. Provide a reversible test destination and a precise recovery step.

4. Rehearse failure and recovery

Review as someone starting with a clean environment. Include three likely failure symptoms, their distinguishing checks and the smallest corrective action. Verify every documented flag against the actual interface when possible. Separate tested output from illustrative output and record the version verified.

5. Challenge the result

Trace the instructions as a new user without implicit state. Verify commands in a disposable environment when permitted. Mark untested commands.

Read the revision as the intended recipient. Check the first sentence, the point where evidence appears and the final action. Compare dates, quantities, names, qualifications, ownership and promises with the original. Remove filler that could fit any subject. If an edit changes the meaning or makes an unsupported claim sound certain, undo it. Deliver clean copy separately from editorial notes.

6. Deliver the result

A quickstart, a troubleshooting table based on observable symptoms and a maintenance checklist.

Write the page as users will see it. Separate copyable commands from expected output, label the execution directory and provide a safe cleanup path. Include a version note and a check that future maintainers can repeat after a release.
```

## What a useful answer looks like

After importing three fictional rows, name where to see three records and how to distinguish them from existing records. Explain how to remove only that fixture.

A successful command exit can still leave the user looking in the wrong workspace.
