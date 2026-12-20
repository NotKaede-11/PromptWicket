[All categories](../../README.md) · [Product decisions and operations](README.md)

# Prepare a reliable project handoff

**Bring** project goal, files, decisions, status and next owner.

**Example brief**

> A teammate will take over a partially finished internal dashboard next week. They have repository access but no context about the unfinished export.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Prepare a reliable project handoff.

WHAT I NEED
Separate durable facts from temporary state. Summarize what changed, why alternatives were rejected and which evidence supports completion. List prerequisites, critical paths, open risks and the smallest next action.

MY MATERIAL
- Starting information — [Project goal, files, decisions, status and next owner]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Identify the next reader, their actual access and the first decision or action they must take. Establish the exact revision, environment and status of outstanding work. Separate verified state from the author's recollection. Keep credentials, sensitive logs and private machine paths out of the handoff. Name the required permissions and describe how access is normally requested.

2. Identify the starting point

Define what the new owner must accomplish in the first hour and in the first week. Identify the correct branch or artifact, known working revision, environment requirements and a safe local start. Point to current source material instead of copying long histories. Mark stale notes and distinguish agreed decisions from tentative ideas.

3. Transfer the critical decisions

Map the critical workflow from user action to output. Explain the least obvious design decision, the rejected alternative and the consequence of revisiting it. Separate completed work, work in progress and blocked items. For each unfinished item include reason, dependency, impact, next action and evidence of completion.

4. Rehearse the first contribution

Rehearse a cold start on a safe fixture or provide explicit unverified steps. Check links and commands. Include a known failure signature and what to inspect first. Keep passwords, private URLs and sensitive output out of shared notes. End with one small first contribution a new owner could make and verify independently.

5. Challenge the result

Check that a new contributor could locate each artifact and reproduce one result. Remove credentials, personal details and stale instructions.

Read the handoff as a teammate starting in a clean workspace. Can they locate the artifact, identify the expected result and distinguish a setup issue from a real regression? Check paths and commands where possible. Give a fallback for one missing dependency and a safe stopping point before any external write.

6. Deliver the result

A concise handoff document, verification commands and explicit unresolved decisions.

Open with the current state and first safe command. Then list evidence links, ownership boundaries, unresolved risks and the next three actions in dependency order. Mark unknown prerequisites explicitly rather than silently assuming access.
```

## What a useful answer looks like

A useful first task might be running a single export from a fictional record and confirming the date column matches the expected format. Name the fixture and expected location.

A list of tickets without current artifact identities forces the next person to repeat discovery.
