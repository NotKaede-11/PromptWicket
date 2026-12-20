[All categories](../../README.md) · [Web design and interaction](README.md)

# Trace an accessible journey

**Bring** page source or screenshots, intended journey and assistive technology available.

**Example brief**

> A multi-step enrollment form uses a date picker, validation summary and confirmation dialog. Some users cannot finish using a keyboard.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Trace an accessible journey.

WHAT I NEED
Complete the journey without a pointer. Follow reading order, control names, focus entry and return, validation, async announcements and escape paths. Separate semantic defects from visual ones. Prefer native controls and preserve visible focus.

MY MATERIAL
- Starting information — [Page source or screenshots, intended journey and assistive technology available]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Use a real task as the unit of comparison. Write down the starting state, the first decision, the expected next state and how someone knows it worked. Preserve the original and work in an isolated draft. Carry through the actual content and the longest realistic labels. Separate content constraints from style preferences.

2. Trace the entire journey

List prerequisites and the complete route from entry to confirmation. Follow the focus sequence, accessible names, roles and state changes. Check how errors are discovered after submission, how focus returns when overlays close, and whether instructions depend on color, order or physical position. Use a real screen reader only if available and identify its browser pairing.

3. Prioritize barriers and remediate

For each barrier record exact steps, current behavior, expected behavior, who is affected and whether a workaround exists. Rank by loss of access before inconvenience. Demonstrate a minimal before-and-after change for the highest-impact barrier. Prefer a native control over a simulation. Keep the same accessible name and visible purpose aligned across states.

4. Verify access after the fix

Retest backwards navigation, invalid input, escape, repeated submission and recovery after an error. Separate confirmed issues from checks needing another device or user. If citing a standard, verify the criterion and explain its applicability. Avoid a blanket compliance verdict.

5. Challenge the result

Repeat at 200% zoom, narrow width and reduced motion where available. Identify which claims need a screen reader or real device. Never infer conformance from a scan.

For rendered work, compare the same state at phone and desktop widths and near the point where navigation changes. Try keyboard-only control, visible focus, zoom, touch, back and reduced motion. For a screen that fetches data, inspect slow, empty and failed states. Check one route through to completion. With screenshots alone, describe visible evidence and list interactions that still require a live page. Never infer motion quality or screen-reader support from pixels.

6. Deliver the result

Prioritized barriers with the affected step, impact, minimal remediation and a retest for each.

Use one row per distinct barrier. Include user task, steps, evidence type, severity, relevant criterion if verified, proposed fix and expected behavior after retest. Group symptoms that share one implementation cause.
```

## What a useful answer looks like

After submitting an invalid date, the summary should announce the error and offer a working link to the date field. Returning to the form should preserve previously entered values.

Seeing a red message does not establish that keyboard or assistive technology users can find it.
