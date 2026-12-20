[All categories](../../README.md) · [Web design and interaction](README.md)

# Trace an accessible journey

**Bring** page source or screenshots, intended journey and assistive technology available.

**Example brief**

> A multi-step enrollment form uses a date picker, validation summary and confirmation dialog. Some users cannot finish using a keyboard.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Trace an accessible journey.

My brief — [Page source or screenshots, intended journey and assistive technology available]
Target browsers, language and end state to verify — [optional]

Establish a usable baseline

Choose a concrete end state and a safe fixture. For an enrollment flow, record the starting field, intended selection, invalid submission and successful review step. Never submit personal data to a live service. List exactly which combinations of browser, device and assistive technology you can observe.

Complete the journey without a pointer. Follow reading order, control names, focus entry and return, validation, async announcements and escape paths. Separate semantic defects from visual ones. Prefer native controls and preserve visible focus.

1. Trace the entire journey

List prerequisites and the complete route from entry to confirmation. Follow the focus sequence, accessible names, roles and state changes. Check how errors are discovered after submission, how focus returns when overlays close, and whether instructions depend on color, order or physical position. Use a real screen reader only if available and identify its browser pairing.

If the flow is blocked, reproduce the first lost action with the shortest keystroke sequence. Resume downstream from a safe fixture and mark that segment independently tested. Do not mistake a bypassed barrier for a completed journey.

2. Prioritize barriers and remediate

For each barrier record exact steps, current behavior, expected behavior, who is affected and whether a workaround exists. Rank by loss of access before inconvenience. Demonstrate a minimal before-and-after change for the highest-impact barrier. Prefer a native control over a simulation. Keep the same accessible name and visible purpose aligned across states.

3. Verify access after the fix

Retest backwards navigation, invalid input, escape, repeated submission and recovery after an error. Separate confirmed issues from checks needing another device or user. If citing a standard, verify the criterion and explain its applicability. Avoid a blanket compliance verdict.

4. Resolve conflicting evidence

Compare the visible label, computed accessible name, focus location and announced message. A screenshot supports only visual observations. If source and render disagree, preserve the exact state and inspect both. Check forced colors and text spacing where available. Keep unresolved findings separate from confirmed barriers.

Submit two invalid fields in a safe fixture. Follow the summary link for the second field, repair just that value and submit again. Verify that the remaining error is discoverable, its wording agrees with the field and earlier valid input survives. Check focus and reading order at narrow width, 200% zoom and reduced motion. For a flow without a form, repeat the first blocked step using an alternate input. Leave screen-reader claims open unless observed.

5. Report and retest

Prioritized barriers with the affected step, impact, minimal remediation and a retest for each.

Use one row per distinct barrier. Include user task, steps, evidence type, severity, relevant criterion if verified, proposed fix and expected behavior after retest. Group symptoms that share one implementation cause.
```

## What a useful answer looks like

> After an invalid date, pressing Enter on the error summary link should focus the actual date control. Correct the date, reopen the dialog and cancel. Check that the chosen value, focus and all earlier entries survive.

Seeing a red message does not establish that keyboard or assistive technology users can find it.

## Why this check matters

GOV.UK pairs a summary with errors near their controls. The second submission exposes stale links and focus mistakes that a static scan of the first error state can miss. [GOV.UK’s error summary pattern](https://design-system.service.gov.uk/components/error-summary/)
