[All categories](../../README.md) · [Web design and interaction](README.md)

# Design a dashboard for action

**Bring** role, recurring decision, metrics and data refresh rules.

**Example brief**

> A dispatch coordinator needs to find orders likely to miss pickup and assign follow-up. Data refreshes every fifteen minutes.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Design a dashboard for action.

My brief — [Role, recurring decision, metrics and data refresh rules]
Operator permissions, deadlines and smallest supported display — [optional]

Design from the consequence of delay

Pick a named operator, a decision deadline and the mistake with the highest cost. Sketch the exact alert, the evidence needed to act and the recovery path. Use approved or synthetic records only. Never issue a real dispatch, payment or notification during the exercise.

Start with what the user must notice, compare and act on. Define each metric, unit, denominator and freshness indicator. Build the simplest view that reveals exceptions. Add an investigation path for one anomaly.

1. Define decisions and metrics

Name the decision and its deadline. Distinguish a count from a rate, a snapshot from an interval and projected risk from confirmed delay. Define source, freshness, timezone, owner and denominator for every metric. Remove a metric if no action changes when it moves.

2. Choose the representation

For dense work, compare a BoardUI table and an Evil Charts plot using the same outlier. Show which decision each supports and remove any view that only restates the other. Keep a text equivalent and an efficient keyboard path to the actual record.

3. Connect summaries to records

Design a route from alert to filtered records, evidence, action and confirmation. Preserve filters and scroll position on return. Give a dense table a meaningful initial sort, clear units and an accessible narrow-screen alternative. Make trends explainable using equivalent comparison windows. Show stale data without making an old alert look current.

4. Reconcile exceptional states

Demonstrate one synthetic record through every aggregation. Reconcile the summary with the filtered count. Simulate zero rows, unavailable upstream data, conflicting timezones, a slow refresh and a concurrent edit. Specify which actions must wait for fresh data and how users recover without losing their place.

5. Stress the decision

Have two operators open one item. The first assigns it while the second still sees the old state. Demonstrate the second operator's recovery, preserving filters and unsent notes. Require the updated record before another action. Separate a stale result from a real zero and from denied access.

Hide the chart. Using only the nearby summary and accessible detail, identify the highest-priority exception, its timestamp and the records behind it. Change a zero to an unknown value in the fixture. Verify the summary, table and permitted action agree. Restore the chart and repeat at phone width without hover or color cues. An unexplained disagreement blocks acceptance.

6. Operator view and fixture

A layout or usable component, data contract and example states including an explicit missing-data view.

Include a metric dictionary, a narrow-screen view and a small data fixture. For each displayed number show which rows contributed. Explain the appropriate response to a missing denominator, out-of-date record and rejected action.
```

## What a useful answer looks like

> At 09:15, 12 of 80 pickups are late. At 09:30 the refresh fails. Keep the 15% figure labeled with its 09:15 timestamp, show the failed refresh and require a current ownership check before reassignment. Never turn the failed refresh into 0%.

The summary and drill-down must use the same time range and eligibility rules.

## Why this check matters

The W3C pairs a short identification of a complex image with more detailed information. Checking the operator’s decision across both representations catches summaries that sound plausible while referring to stale or different data. [W3C guidance on complex images](https://www.w3.org/WAI/tutorials/images/complex/)
