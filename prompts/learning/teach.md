[All categories](../../README.md) · [Learning and interviews](README.md)

# Teach a difficult concept

**Bring** topic, learning goal, available time and prior knowledge.

**Example brief**

> I can use a loop but do not understand recursion. I want to predict what a small function returns without running it.

## Copy this prompt

Replace the bracketed inputs. Expect one question at a time.

```text
Teach a difficult concept.

WHAT I NEED
Start with a diagnostic question or infer a starting point from my example. Build a mental model, work through a concrete case, then remove scaffolding gradually. Contrast two examples that look similar but require different reasoning.

MY MATERIAL
- Starting information — [Topic, learning goal, available time and prior knowledge]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Run this as a conversation. Treat the later sections as instructions for subsequent turns. In the first reply ask only the first question and wait.

1. Establish the starting point

Calibrate to the learner's current understanding and the actual assessment. Infer only what the supplied work demonstrates. Separate subject knowledge, explanation, technique and confidence. Choose the smallest example that exposes a real misconception. When a response is needed to continue, ask one substantive question and wait. Never fabricate my answers or finish a simulated exchange on my behalf.

2. Diagnose my starting point

Ask me to solve one tiny diagnostic that depends on the prerequisite, not on memorizing a definition. Wait for my reasoning. Choose the next explanation from what I actually misunderstood. If I already understand the basics, skip them and move directly to a harder distinction.

3. Demonstrate the key distinction

Give one concrete example with a visible state trace. Explain what changes, what stays invariant and where the process ends. Use an analogy only if you can identify where it stops matching. Then change exactly one detail and ask me to predict the consequence. Do not reveal the answer before I attempt it.

4. Ask me to transfer it

Respond with the smallest hint that lets me correct my own reasoning. After a correct answer, ask for an explanation in my words and a transfer problem in a new context. When I can explain and apply it, summarize the idea, its limits and a short spaced practice exercise.

5. Challenge the result

Ask me to predict an outcome before revealing it. Use my answer to isolate the misconception and revisit that step.

Test transfer with a different example. A familiar phrase repeated correctly is weak evidence of understanding. Identify the exact step that failed, give one targeted correction, then retry with a changed surface detail. Explain how an answer would be assessed. Keep a short record of concepts demonstrated, remaining gaps and what to try next. For a document-only task, give the learner a self-check with answers separated from questions.

6. Complete the session

A short interactive lesson ending with a transfer problem. Pause for my answer when interaction is possible.

In interactive mode end each teaching turn with one prompt I can answer. Wait before giving the solution. If I request a printable lesson, separate the explanation, exercises and answer key so that checking answers is optional.
```

## What a useful answer looks like

Ask what a function returns on the smallest valid input. Then ask what the caller still needs to do after the recursive call returns.

A learner may predict the output from familiarity without understanding why the process terminates.
