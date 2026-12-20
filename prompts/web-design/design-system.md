[All categories](../../README.md) · [Web design and interaction](README.md)

# Extract a design system

**Bring** screens, component source, brand rules and platform.

**Example brief**

> Two teams use six different buttons, several spacing scales and inconsistent error colors across checkout and account pages.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Extract a design system.

WHAT I NEED
Group repeated decisions by function. Identify near-duplicate colors, spacing and type styles. Propose a small semantic token set, component states and usage boundaries. Map two real screens onto it before adding exceptions.

MY MATERIAL
- Starting information — [Screens, component source, brand rules and platform]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Use a real task as the unit of comparison. Write down the starting state, the first decision, the expected next state and how someone knows it worked. Preserve the original and work in an isolated draft. Carry through the actual content and the longest realistic labels. Separate content constraints from style preferences.

2. Separate roles from coincidences

Inventory actual repeated values and states. Group by purpose before matching appearance. Distinguish a value reused accidentally from a relationship that should stay synchronized. Identify private component tokens, semantic aliases and base values. For example, a destructive action and an invalid input can share a red today but require separate roles.

3. Define a minimal component contract

Specify a minimal token tree with names, units, defaults and a real use. Define the public API of one component, including content limits, keyboard behavior and supported combinations of loading, disabled and error states. State which combinations are invalid. Apply the system to one dense screen and one sparse screen before freezing it.

4. Migrate and check exceptions

Show the migration of a real instance, the legacy alias period and the point at which an old token can be removed. Provide a small visual regression matrix and a rule for accepting exceptions. Avoid designing unused variants or inventing a dark theme.

5. Challenge the result

Check error, disabled, busy, focus and high-contrast states. Show where the system needs flexibility and which original styles must remain.

For rendered work, compare the same state at phone and desktop widths and near the point where navigation changes. Try keyboard-only control, visible focus, zoom, touch, back and reduced motion. For a screen that fetches data, inspect slow, empty and failed states. Check one route through to completion. With screenshots alone, describe visible evidence and list interactions that still require a live page. Never infer motion quality or screen-reader support from pixels.

6. Deliver the result

Token definitions, reusable component contracts and a migration sequence with the first example.

Show one real migration as old value, new alias, component state and consuming screen. Include a small code sample using the requested platform and name the cases where consumers must retain a custom value.
```

## What a useful answer looks like

A useful entry might tie a field's error border to a semantic danger token and separately define the icon and message. The acceptance check is that the invalid state remains legible without color.

Identical current values are insufficient reason to merge tokens with unrelated future uses.
