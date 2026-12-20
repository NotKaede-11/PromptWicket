[All categories](../../README.md) · [Data and experiments](README.md)

# Build an auditable spreadsheet

**Bring** source columns, calculation rules, units and desired report.

**Example brief**

> Build a monthly project budget with actuals, commitments, remaining balance and a warning when a category exceeds its allocation.

## Copy this prompt

Replace the bracketed brief with your material and any limits on time, access or output.

```text
Build a workbook another person can update, reconcile and audit without asking which cells are safe to edit. Follow the flow of money or units from the original records to the decision.

My material — [Source columns, calculation rules, units and desired report]

Identify currency or units, reporting period, source grain, sign convention and rounding policy. Preserve imported data separately from manual assumptions and formulas. Use the target spreadsheet program’s syntax. If file creation is unavailable, provide tab names, column letters, exact formulas and paste-ready sample rows. Never imply a formula was evaluated unless you actually recalculated it.

Design the workbook

Identify the spreadsheet application, locale, currency precision, date convention and whether macros are allowed. Define sheets for untouched imports, parameters, calculations, checks and presentation. Specify the grain, key and valid values for every input column. Distinguish blanks, genuine zeroes and unavailable data.

Specify exact calculations

Give exact cell or structured references for one worked row and explain absolute references, fill behavior and range expansion. Keep assumptions visible. Include validation, clear units, error messages and a reference total independent of the main calculation. Avoid silently converting errors to zero.

Prove the totals with a control sheet

Create independent checks for duplicate keys, missing categories, unmatched records and totals by period. Choose one source amount and predict every total it should change and one it must leave unchanged. Recalculate after editing, inserting a row and crossing a month boundary. When a commitment becomes an actual charge, verify the outstanding balance declines by the amount recognized.

Recalculate and reconcile

Supply a miniature test dataset with a known total. Change a parameter, insert a row and try a duplicate identifier, blank date and zero denominator. Recalculate in the target app if possible. Return the formulas and expected results separately from verified results. Never overwrite an original workbook.

Append a record beyond the original last row, insert a blank row and add a category with no spending. Predict which formulas, summaries and warnings should change. Verify every reference expands as intended and a new calculated row inherits the right formula. Use a separate hand total to catch omitted rows. Check a duplicate key and a zero denominator too. If the workbook cannot be recalculated, show the expected values and leave the result pending.

Workbook handover

A workbook when supported or precise sheet layouts and formulas with a worked test case.

Include the sheet map, sample rows, exact copy-down formulas, expected control totals and a failed-check example. Mark all editable assumptions. Explain how to extend the sheet by one period without breaking references.
```

## What a useful answer looks like

> A budget of 1,000 with 300 paid and 200 still committed has 500 free. Recognizing 80 of that commitment changes paid to 380 and outstanding to 120. Free funds must stay at 500. A result of 420 signals the same amount was counted twice.

Summing all commitments and actuals indiscriminately can count the same invoice twice.

## Why this check matters

Excel tables can refer to named columns instead of fixed cell addresses. A report can still mix dynamic and fixed ranges. Adding a row at the old boundary exposes an inconsistent total. [Microsoft’s guide to Excel table references](https://support.microsoft.com/en-us/excel/using-structured-references-with-excel-tables)
