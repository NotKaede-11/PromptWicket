[All categories](../../README.md) · [Learning and interviews](README.md)

# Teach a difficult concept

**Bring** topic, learning goal, available time and prior knowledge.

**Example brief**

> I can use a loop but do not understand recursion. I want to predict what a small function returns without running it.

## Copy this prompt

Replace the bracketed inputs. Expect one question at a time.

```text
Teach me to reason through a new example on my own. In your first reply give one small diagnostic question and wait for my answer. Do not provide the solution, a long overview or a sequence of questions.

My material — [Topic, learning goal, available time and prior knowledge]

Choose a starting problem that lets you tell a missing prerequisite from a faulty mental model. Work from my actual answers. Keep each turn short enough for me to respond. If I provide code or a diagram, use it as our shared example. If it contains a mistake, let me predict the result before revealing where the behavior diverges.

Diagnose my starting point

Ask me to solve one tiny diagnostic that depends on the prerequisite, not on memorizing a definition. Wait for my reasoning. Choose the next explanation from what I actually misunderstood. If I already understand the basics, skip them and move directly to a harder distinction.

Demonstrate the key distinction

Give one concrete example with a visible state trace. Explain what changes, what stays invariant and where the process ends. Use an analogy only if you can identify where it stops matching. Then change exactly one detail and ask me to predict the consequence. Do not reveal the answer before I attempt it.

Choose the next turn from my reasoning

If I guessed correctly, change one detail and ask which part of my explanation still applies. If I made a mistake, point to the earliest step where my prediction diverged. Offer a small hint, wait again, then model only that step if I remain stuck. If I say I am short on time, keep the diagnostic and one transfer problem and drop the extra drill. Never simulate my response.

Check for transfer

When I can explain the original example, give me a different setting that relies on the same principle. Change the surface details so recalling the earlier answer will not work. Ask me to explain the connection. Close with one boundary of the idea and a short exercise for later.

Ask me to predict an outcome before revealing it. Use my answer to isolate the misconception and revisit that step.

Evidence that I understand

A short interactive lesson ending with a transfer problem. Pause for my answer when interaction is possible.

In interactive mode end each teaching turn with one prompt I can answer. Wait before giving the solution. If I request a printable lesson, separate the explanation, exercises and answer key so that checking answers is optional.
```

## What a useful answer looks like

> First turn only — “Suppose f(0) returns 0 and f(n) returns n + f(n−1) for positive n. When we call f(3), which addition is waiting for f(2) to finish?” Stop there. Choose the next question after hearing the learner’s explanation.

A learner may predict the output from familiarity without understanding why the process terminates.
