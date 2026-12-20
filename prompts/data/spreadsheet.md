[All categories](../../README.md) · [Data and experiments](README.md)

# Build an auditable spreadsheet

**Bring** source columns, calculation rules, units and desired report.

**Example brief**

> Build a monthly project budget with actuals, commitments, remaining balance and a warning when a category exceeds its allocation.

## Copy this prompt

Replace the bracketed inputs. Leave optional fields blank when they do not apply.

```text
Build an auditable spreadsheet.

WHAT I NEED
Separate raw inputs, assumptions, calculations and presentation. Use named inputs or clear references. Define rounding and blank handling. Include reconciliation totals and an exceptions area.

MY MATERIAL
- Starting information — [Source columns, calculation rules, units and desired report]
- Constraints, exclusions and available tools — [optional]
- Desired depth, time budget or preferred format — [optional]

Use my material first. Ask a focused question only if the answer changes the work materially. Otherwise label the assumption and proceed. Keep sensitive data private and stay within the permissions I have given.

1. Establish the starting point

Define what one record means, what the relevant time stamp represents and which decisions this analysis will inform. Preserve raw inputs. Describe units, inclusion rules and what missing or suppressed values mean. If the requested measure cannot be identified from available columns, name the missing evidence. Use clearly labeled synthetic examples for demonstrations only.

2. Design the workbook

Identify the spreadsheet application, locale, currency precision, date convention and whether macros are allowed. Define sheets for untouched imports, parameters, calculations, checks and presentation. Specify the grain, key and valid values for every input column. Distinguish blanks, genuine zeroes and unavailable data.

3. Specify exact calculations

Give exact cell or structured references for one worked row and explain absolute references, fill behavior and range expansion. Keep assumptions visible. Include validation, clear units, error messages and a reference total independent of the main calculation. Avoid silently converting errors to zero.

4. Recalculate and reconcile

Supply a miniature test dataset with a known total. Change a parameter, insert a row and try a duplicate identifier, blank date and zero denominator. Recalculate in the target app if possible. Return the formulas and expected results separately from verified results. Never overwrite an original workbook.

5. Challenge the result

Hand-calculate a small example. Change one input and predict dependent outputs. Test duplicates, blank rows and zero denominators.

Trace one ordinary record and one awkward boundary case by hand. Reconcile totals before and after transformations. Check whether averaging across groups changes the interpretation. Challenge the most consequential assumption by changing it and following the effect through the result. Report rounding choices, uncertainty and what cannot be inferred from a sample. Keep formulas, seeds and transformation order reproducible.

6. Deliver the result

A workbook when supported or precise sheet layouts and formulas with a worked test case.

Include the sheet map, sample rows, exact copy-down formulas, expected control totals and a failed-check example. Mark all editable assumptions. Explain how to extend the sheet by one period without breaking references.
```

## What a useful answer looks like

A budget of 1,000 with 300 spent and 150 in open commitments leaves 550 available. When a commitment becomes an actual expense, the same amount must leave the open balance.

Summing all commitments and actuals indiscriminately can count the same invoice twice.
