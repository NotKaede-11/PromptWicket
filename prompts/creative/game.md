[All categories](../../README.md) · [Creative production](README.md)

# Prototype a distinctive playable loop

**Bring** player fantasy, input device, session length and constraints.

**Example brief**

> Make a one-minute browser game about guiding a paper boat through changing currents. It should work with one hand and restart instantly.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Build one original playable loop with a choice the player can learn from within a minute. Get input, feedback, consequence and restart working together before expanding the world.

My material — [Player fantasy, input device, session length and constraints]

State the player’s goal, what makes a choice difficult and the smallest proof that better play changes the outcome. Work in an isolated project. Use original or supplied assets, local inputs and a deterministic fixture. Prefer the requested platform’s native tools. Without an execution surface, deliver complete source and a short local test route. Keep unobserved performance and playability claims pending.

Design a readable challenge

Define the player's goal, moment-to-moment input, visible rule, success threshold, failure condition and restart action in one paragraph. The core decision should create a trade-off, such as a fast route with less steering room. Give immediate feedback for player input. Use original or cleared visuals. Defer menus, account systems and extra levels until a complete round works.

Implement a complete round

Build a small playable implementation. Prefer a single self-contained HTML file when the user has no engine preference. Include initialization, time-based updates, collision or rule evaluation, feedback, pause, finish and reset. Support keyboard and touch, handle focus loss and prevent background time jumps. Explain how a new player learns the rule in the first few seconds.

Test the rules independently of presentation

Compare the same recorded inputs at two frame rates. For movement, use elapsed simulation time with bounded steps, consistent units and collision handling at the fastest legal speed. Check pause, lost focus, a held input during restart and re-entry after a background tab. Verify that restarting clears state, timers and duplicate listeners. Tune one variable at a time and replay the same starting conditions before changing another.

Introduce a long frame or resume after a pause. Set a maximum amount of simulation work for one render and explain what happens to excess elapsed time. Replay the same timed inputs on a fast and slow display. Compare position, collisions, scoring and loss conditions within stated tolerances. If the game is turn-based, test one action arriving twice before the next turn. Confirm restart removes all pending input and simulation debt.

Test reset and balance

Run or specify a win, a loss, two consecutive resets, a slow frame and a boundary input. Check for unavoidable losses, dominant strategies and state that leaks across rounds. Give a fixed-seed or reproducible test where helpful. Offer one tuning change with a predicted effect. With chat only, supply the complete runnable file before expansion ideas.

Playable build

A runnable prototype or complete minimal source with controls, a playtest script and the next balancing experiment.

Provide the run method and controls before the playable source. Avoid missing dependencies or placeholder assets. Include the win, loss and reset rules, a deterministic test route and a parameter table for movement, difficulty and round length.
```

## What a useful answer looks like

> Start the boat just upstream of a fork with a fixed current. Do nothing on the first run, steer early on the second and repeat the steering after restart. Compare final positions at 30 and 60 fps within a declared tolerance. If steering changes with frame rate, fix the simulation before adjusting difficulty.

A player who resets should never inherit speed, score or active timers from a previous attempt.

## Why this check matters

Fiedler shows why falling behind can create still more catch-up work. A short stall can reveal failure modes that a steady frame-rate comparison misses. [Glenn Fiedler on simulation time steps](https://gafferongames.com/post/fix_your_timestep/)
