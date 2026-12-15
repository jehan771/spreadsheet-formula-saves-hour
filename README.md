# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/jehan771/spreadsheet-formula-saves-hour/rank.svg)](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/jehan771/spreadsheet-formula-saves-hour/rank.svg)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/jehan771/spreadsheet-formula-saves-hour/reward.svg)](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/jehan771/spreadsheet-formula-saves-hour/reward.svg)

## The formula

For Google Sheets, with categories in column A, amounts in column B, and
headers in row 1, paste this into D2:

```
=QUERY(A2:B,"select A,sum(B) where A is not null group by A order by sum(B) desc,A label A 'Category',sum(B) 'Total'",0)
```

It spills a two-column summary — each category once, with its total amount,
sorted largest first (ties A–Z) — replacing the build/sort/refresh cycle of a
pivot table. The open-ended `A2:B` range picks up new rows automatically, and
blank-category rows are excluded.

## How to use

1. Put category names in column A and numeric amounts in column B, headers in row 1.
2. Paste the formula into D2, keeping the cells to its right and below empty for the spill.
3. Add new data rows anywhere below row 1; the summary updates itself.

`main.py` writes the full entry text (formula, worked example, when-to-use
line, and error checklist) to `/output/entry.txt`. An optional first argument
overrides the output path for local testing.

## License

MIT — see [LICENSE](LICENSE).
