[All categories](../../README.md) · [Web design and interaction](README.md)

# Direct an interaction sequence

**Bring** screen states, purpose, device constraints and motion budget.

**Example brief**

> The search results panel expands from a compact field. Users often type, clear, reopen and dismiss it before an animation ends.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Direct an interaction sequence.

WHAT I NEED
Describe what the viewer should notice at each state change. Prototype a simple cut first. Add one signature effect only where it improves orientation. Specify trigger, duration, easing, cancellation, focus behavior and a reduced-motion equivalent. Prefer native transitions until the effect actually needs another renderer.

MY MATERIAL
- Starting information — [Screen states, purpose, device constraints and motion budget]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Use a real task as the unit of comparison. Write down the starting state, the first decision, the expected next state and how someone knows it worked. Preserve the original and work in an isolated draft. Carry through the actual content and the longest realistic labels. Separate content constraints from style preferences.

2. Map transitions and focus

List the stable states and valid transitions, including interrupted ones. Define the focal object and what should remain anchored. Say whether timing should emphasize cause, continuity or confirmation. Decide which state owns focus, which elements are interactive and when assistive technology should hear the update. Provide a working static version before enhancement.

3. Specify timing and interruption

Specify a timeline for the hardest transition. Include start and end values, units, easing, delay, duration and behavior on reversal. Explain how a new event cancels stale completion callbacks. Favor opacity and transform when they preserve layout. If content changes size, explain when measurements happen and how to avoid repeated layout work. Give an explicit nonanimated equivalent.

4. Test reversal and recovery

Compare a quick tap, repeated open-close-open and dismissal during loading. Confirm stale results cannot reopen the panel. Show how to disable motion without losing focus movement, selection or confirmation. Include a minimal runnable example with the relevant markup and style.

5. Challenge the result

Try rapid reversal, repeated taps, a slow device and keyboard operation. Check whether a user can finish while the effect is running. Compare against the cut.

For rendered work, compare the same state at phone and desktop widths and near the point where navigation changes. Try keyboard-only control, visible focus, zoom, touch, back and reduced motion. For a screen that fetches data, inspect slow, empty and failed states. Check one route through to completion. With screenshots alone, describe visible evidence and list interactions that still require a live page. Never infer motion quality or screen-reader support from pixels.

6. Deliver the result

A state table, minimal implementation and a playback checklist covering the busiest moment.

Use a transition table with current state, event, next state, visual response, duration, interruption rule, focus and reduced-motion response. Include the code that handles the cancellation edge case and name the exact event sequence that proves it.
```

## What a useful answer looks like

Opening can expand for 180 ms while focus enters the field immediately. If Escape arrives at 70 ms, reverse from the current position, restore the trigger and ignore the old completion callback.

A smooth opening that loses keystrokes or steals focus on close is a defect.
