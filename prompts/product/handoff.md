[All categories](../../README.md) · [Product decisions and operations](README.md)

# Prepare a reliable project handoff

**Bring** project goal, files, decisions, status and next owner.

**Example brief**

> A teammate will take over a partially finished internal dashboard next week. They have repository access but no context about the unfinished export.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Prepare a handoff a teammate can use for the first hour without being able to ask me questions. Put the first useful action ahead of the project history.

My material — [Project goal, files, decisions, status and next owner]

Write for the next person’s role and actual access. Ground the handoff in the current revision and observable artifacts. Distinguish completed, partial, blocked and unverified work. Explain the minimum access required without embedding credentials, private paths or personal conversations. Keep the handoff as a draft unless I separately authorize sending it.

Identify the starting point

Define what the new owner must accomplish in the first hour and in the first week. Identify the correct branch or artifact, known working revision, environment requirements and a safe local start. Point to current source material instead of copying long histories. Mark stale notes and distinguish agreed decisions from tentative ideas.

Transfer the critical decisions

Map the critical workflow from user action to output. Explain the least obvious design decision, the rejected alternative and the consequence of revisiting it. Separate completed work, work in progress and blocked items. For each unfinished item include reason, dependency, impact, next action and evidence of completion.

Define a safe contribution

Give the incoming owner one small change with a clear completion signal. Identify the behavior to preserve, the narrowest check and the point at which another person must make a decision. Include one known failure signature and where to look first.

Rehearse the first hour

Read the handoff from a fresh checkout or simulate one explicitly. Identify an implicit dependency, a stale note and an operation that could affect shared state if those risks exist. For each command state where to run it, what success looks like and when to stop. Give a read-only alternative if setup cannot be completed. Revise any step that requires undocumented knowledge.

Check that a new contributor could locate each artifact and reproduce one result. Remove credentials, personal details and stale instructions.

What the new owner sees first

A concise handoff document, verification commands and explicit unresolved decisions.

Open with the current state and first safe command. Then list evidence links, ownership boundaries, unresolved risks and the next three actions in dependency order. Mark any unverified prerequisites and access requirements explicitly.
```

## What a useful answer looks like

> Begin with the sample report in the local dashboard. Compare its visible row count with the exported fixture. If the download contains the right rows but omits the selected date range, inspect the export serializer before changing the filter. Leave the live reporting job disabled.

A list of tickets without current artifact identities forces the next person to repeat discovery.
