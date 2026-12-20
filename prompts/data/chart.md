[All categories](../../README.md) · [Data and experiments](README.md)

# Explain data visually

**Bring** data, audience and key decision.

**Example brief**

> Show a city council how transit reliability changed across routes while service volume also changed.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Make the comparison legible to my audience and hard to misread. State the question a viewer should be able to answer after a brief look, then design the figure around that question.

My material — [Data, audience and key decision]

Inspect the underlying units, coverage, denominator, missing values and comparability over time. Separate a change in the thing being measured from a change in who was counted. If the source supports several stories, sketch two competing encodings and choose the one that makes the most damaging misreading less likely. Without data, ask for the relevant columns and offer a labeled mock specification.

Choose an encoding

State the comparison a reader should be able to make in a few seconds. Identify whether the data represent levels, rates, shares, changes or distributions. Choose a chart type and explain which comparisons become harder with that choice. Try an alternative arrangement before committing.

Specify the visual

Define ordering, axis bounds, baseline, tick spacing, unit labels, grouping, annotation and handling of gaps. Mark provisional values. Avoid using color alone to carry a distinction. Include the denominator or underlying volume if a small group could dominate the story. Write a headline that says only what the chart demonstrates.

Verify the message

Recompute the headline comparison and inspect outliers. Check at presentation size and narrow width. Provide an accessible table or concise equivalent with key values. If plotting is unavailable, give exact field mappings and a runnable recipe using the stated tool.

Try to overturn the headline

Recompute one point by hand and compare the overall trend with the group trends. If weighting reverses the message, show the change in composition explicitly. Test a small-screen or print rendering and an equivalent text summary. Fix overlapping labels and explain how the chart distinguishes missing data from a real zero. If no rendering tool is available, give exact visual checks without claiming to have seen the chart.

Write a short identification and a fuller text alternative that gives the comparison, units, key values, uncertainty and any break in the scale. Hide the figure and answer the original question from the alternative alone. Recalculate one point from the source. If the answers disagree or a missing value looks like zero, revise both representations. Preserve the distinction between association and cause.

Figure and accessible summary

A chart or reproducible specification with caption, accessible summary and caveats.

Include a headline, one-sentence takeaway, field-to-encoding map, source and unit note, chart or code, accessible text and a data excerpt that supports the main comparison. Explain why the rejected chart could have misled the reader.
```

## What a useful answer looks like

> Route A runs 90% on time and route B runs 60%. Switching the trip mix from 50/50 to 80/20 lifts network reliability from 75% to 84% even if neither route improves. Plot route rates beside service shares before crediting an operational change.

Do not infer a trend from a change in the mix of routes alone.

## Why this check matters

W3C illustrates how text and structured detail can carry a chart’s meaning. A text-only reading is also a useful check for a headline that leaves out a denominator or exception. [W3C’s worked examples for complex images](https://www.w3.org/WAI/tutorials/images/complex/)
