[All categories](../../README.md) · [Web design and interaction](README.md)

# Design a dashboard for action

**Bring** role, recurring decision, metrics and data refresh rules.

**Example brief**

> A dispatch coordinator needs to find orders likely to miss pickup and assign follow-up. Data refreshes every fifteen minutes.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Design a dashboard for action.

WHAT I NEED
Start with what the user must notice, compare and act on. Define each metric, unit, denominator and freshness indicator. Build the simplest view that reveals exceptions. Add an investigation path for one anomaly.

MY MATERIAL
- Starting information — [Role, recurring decision, metrics and data refresh rules]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Use a real task as the unit of comparison. Write down the starting state, the first decision, the expected next state and how someone knows it worked. Preserve the original and work in an isolated draft. Carry through the actual content and the longest realistic labels. Separate content constraints from style preferences.

2. Define decisions and metrics

Name the decision and its deadline. Distinguish a count from a rate, a snapshot from an interval and projected risk from confirmed delay. Define source, freshness, timezone, owner and denominator for every metric. Remove a metric if no action changes when it moves.

3. Connect summaries to records

Design a route from alert to filtered records, evidence, action and confirmation. Preserve filters and scroll position on return. Give a dense table a meaningful initial sort, clear units and an accessible narrow-screen alternative. Make trends explainable using equivalent comparison windows. Show stale data without making an old alert look current.

4. Reconcile exceptional states

Demonstrate one synthetic record through every aggregation. Reconcile the summary with the filtered count. Simulate zero rows, unavailable upstream data, conflicting timezones, a slow refresh and a concurrent edit. Specify which actions must wait for fresh data and how users recover without losing their place.

5. Challenge the result

Simulate missing, stale, extreme and contradictory values. Check table navigation, compact screens and non-color cues.

For rendered work, compare the same state at phone and desktop widths and near the point where navigation changes. Try keyboard-only control, visible focus, zoom, touch, back and reduced motion. For a screen that fetches data, inspect slow, empty and failed states. Check one route through to completion. With screenshots alone, describe visible evidence and list interactions that still require a live page. Never infer motion quality or screen-reader support from pixels.

6. Deliver the result

A layout or usable component, data contract and example states including an explicit missing-data view.

Include a metric dictionary, a narrow-screen view and a small data fixture. For each displayed number show which rows contributed. Explain the appropriate response to a missing denominator, out-of-date record and rejected action.
```

## What a useful answer looks like

Suppose 12 pickups are delayed among 80 scheduled. Show 15%, the denominator, last refresh and a link to the 12 rows. A missing feed should show unavailable rather than zero.

The summary and drill-down must use the same time range and eligibility rules.
