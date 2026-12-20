[All categories](../../README.md) · [Data and experiments](README.md)

# Explain data visually

**Bring** data, audience and key decision.

**Example brief**

> Show a city council how transit reliability changed across routes while service volume also changed.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Explain data visually.

WHAT I NEED
Choose a visual encoding for the comparison that matters. Justify units, scale, grouping and annotation. Sketch an alternative that exposes a different pattern. Provide a text equivalent and a readable small-screen version.

MY MATERIAL
- Starting information — [Data, audience and key decision]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Define what one record means, what the relevant time stamp represents and which decisions this analysis will inform. Preserve raw inputs. Describe units, inclusion rules and what missing or suppressed values mean. If the requested measure cannot be identified from available columns, name the missing evidence. Use clearly labeled synthetic examples for demonstrations only.

2. Choose an encoding

State the comparison a reader should be able to make in a few seconds. Identify whether the data represent levels, rates, shares, changes or distributions. Choose a chart type and explain which comparisons become harder with that choice. Try an alternative arrangement before committing.

3. Specify the visual

Define ordering, axis bounds, baseline, tick spacing, unit labels, grouping, annotation and handling of gaps. Mark provisional values. Avoid using color alone to carry a distinction. Include the denominator or underlying volume if a small group could dominate the story. Write a headline that says only what the chart demonstrates.

4. Verify the message

Recompute the headline comparison and inspect outliers. Check at presentation size and narrow width. Provide an accessible table or concise equivalent with key values. If plotting is unavailable, give exact field mappings and a runnable recipe using the stated tool.

5. Challenge the result

Recalculate important values and check denominators, axis truncation, color dependence and uncertainty. Avoid causal language for associations.

Trace one ordinary record and one awkward boundary case by hand. Reconcile totals before and after transformations. Check whether averaging across groups changes the interpretation. Challenge the most consequential assumption by changing it and following the effect through the result. Report rounding choices, uncertainty and what cannot be inferred from a sample. Keep formulas, seeds and transformation order reproducible.

6. Deliver the result

A chart or reproducible specification with caption, accessible summary and caveats.

Include a headline, one-sentence takeaway, field-to-encoding map, source and unit note, chart or code, accessible text and a data excerpt that supports the main comparison. Explain why the rejected chart could have misled the reader.
```

## What a useful answer looks like

A route with one late bus out of two and another with twenty out of two hundred need both rate and volume visible. A single percentage hides the difference in reliability of the estimate.

Do not infer a trend from a change in the mix of routes alone.
