[All categories](../../README.md) · [Writing and documentation](README.md)

# Write documentation someone can follow

**Bring** tool or process, actual interface, audience and target outcome.

**Example brief**

> Write a first-run guide for a local command-line importer. A developer should load a fictional CSV, inspect the output and undo the import.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Write the shortest dependable route from a clean environment to the first result the reader can verify. The reader should recognize success, find the output and recover from the most likely mistake without consulting the author.

My material — [Tool or process, actual interface, audience and target outcome]

Find the supported version, command help, current runnable example and expected output location. Use the actual product vocabulary. Preserve user data and use a small fictional fixture. If the command syntax is unavailable, request the relevant help output and draft the supported portions. Never fill a missing flag with a guess.

Set up the first successful run

Identify the supported version, environment, installation method and working directory. Start with the smallest useful observable result. Use one coherent fictional dataset throughout. Keep optional features out of the critical path. Include a glossary only for terms a newcomer actually needs to finish.

Explain each consequential step

For each step give the command or action, where it runs, required prior state and a recognizable success signal. Label placeholders and show a safe concrete example. Keep shell syntax consistent. Explain what files or services will change before any write. Provide a reversible test destination and a precise recovery step.

After the first consequential action, give an observable checkpoint before another command can mask a mistake. Name the file, record, screen or output the reader should see, what to do if it is absent and where to rejoin the guide after recovery. Run in a disposable environment if authorized. Otherwise label expected output as illustrative. Move optional theory out of the path to first success.

Try the guide with no remembered state

Open a clean session in an isolated directory when authorized. Reproduce the path using only the page, including the working directory and prerequisites it names. Deliberately omit one required input in the fixture. Write the recovery beside the error a reader would recognize. Run the corrected command twice and explain whether the result is replaced, duplicated or skipped. Verify cleanup touches only the example.

Diagnose from the reader’s symptom

For each likely failure give the visible symptom, one check that distinguishes it from another cause and the smallest corrective action. Include an observed error message only if available. Document where a successful run writes its result so a user can find it even after closing the terminal.

The published wording

A quickstart, a troubleshooting table based on observable symptoms and a maintenance checklist.

Write the page as users will see it. Separate copyable commands from expected output, label the execution directory and provide a safe cleanup path. Include a version note and a check that future maintainers can repeat after a release.
```

## What a useful answer looks like

> A three-row CSV contains two distinct IDs. If the importer updates existing IDs, the first run should leave two records. Repeat the import and inspect the record count, then undo the fixture and verify a pre-existing unrelated record is unchanged.

A successful command exit can still leave the user looking in the wrong workspace.

## Why this check matters

Diátaxis treats a tutorial as an experience built around actions the learner performs. An intermediate checkpoint gives a newcomer a way to notice a wrong directory or missing prerequisite before the final step. [Diátaxis on tutorials](https://diataxis.fr/tutorials/)
