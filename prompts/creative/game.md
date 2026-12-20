[All categories](../../README.md) · [Creative production](README.md)

# Prototype a distinctive playable loop

**Bring** player fantasy, input device, session length and constraints.

**Example brief**

> Make a one-minute browser game about guiding a paper boat through changing currents. It should work with one hand and restart instantly.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Prototype a distinctive playable loop.

WHAT I NEED
Design an original interaction with a readable goal, meaningful decision and quick restart. Build one playable round with feedback before adding content. Use original visuals and a simple difficulty curve.

MY MATERIAL
- Starting information — [Player fantasy, input device, session length and constraints]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Start from the audience, desired reaction, delivery surface and available rights. Name a constraint that can become a creative feature. Show two competing choices for the central moment, choose one against the brief and explain the loss. Preserve approved source material. Create original work and credit meaningful influences. Avoid importing the identity of another brand or artist.

2. Design a readable challenge

Define the player's goal, moment-to-moment input, visible rule, success threshold, failure condition and restart action in one paragraph. The core decision should create a trade-off, such as a fast route with less steering room. Give immediate feedback for player input. Use original or cleared visuals. Defer menus, account systems and extra levels until a complete round works.

3. Implement a complete round

Build a small playable implementation. Prefer a single self-contained HTML file when the user has no engine preference. Include initialization, time-based updates, collision or rule evaluation, feedback, pause, finish and reset. Support keyboard and touch, handle focus loss and prevent background time jumps. Explain how a new player learns the rule in the first few seconds.

4. Test reset and balance

Run or specify a win, a loss, two consecutive resets, a slow frame and a boundary input. Check for unavoidable losses, dominant strategies and state that leaks across rounds. Give a fixed-seed or reproducible test where helpful. Offer one tuning change with a predicted effect. With chat only, supply the complete runnable file before expansion ideas.

5. Challenge the result

Test failure, restart, input boundaries and an unexpected player strategy. Check whether skill changes the outcome more than luck.

Judge the artifact in the intended medium. Check legibility at the smallest intended size, timing under realistic use, and what remains clear with sound or decorative motion removed. Compare a simplified version to the original idea. Make one structural revision and one detail revision where warranted. If rendering or playback is unavailable, provide the exact rehearsal and mark any unobserved behavior.

6. Deliver the result

A runnable prototype or complete minimal source with controls, a playtest script and the next balancing experiment.

Provide the run method and controls before the playable source. Avoid missing dependencies or placeholder assets. Include the win, loss and reset rules, a deterministic test route and a parameter table for movement, difficulty and round length.
```

## What a useful answer looks like

A short press nudges left, holding steers right and releasing returns to drift. A round ends at the harbor or after losing the last repair. Restart restores all state.

A player who resets should never inherit speed, score or active timers from a previous attempt.
