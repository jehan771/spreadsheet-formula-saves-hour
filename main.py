# SPDX-License-Identifier: MIT
"""Write the spreadsheet-formula entry text to /output/entry.txt.

An optional first argument overrides the output path (for local testing);
the default is the competition output location.
"""

import os
import sys

ENTRY_TEXT = """Google Sheets: instant category totals, no pivot table

Formula (paste in D2; A=Category, B=Amount, headers in row 1):
=QUERY(A2:B,"select A,sum(B) where A is not null group by A order by sum(B) desc,A label A 'Category',sum(B) 'Total'",0)

Example input (A:B) -> result spilled from D2 (D:E)
Travel | 120 -> Category | Total
Food | 45 -> Travel | 200
Travel | 80 -> Food | 100
(blank) | 999 -> Books | 30
Food | 55
Books | 30

When to use: expense/sales exports, hundreds of rows: one paste replaces building, sorting and refreshing a pivot table; open A2:B auto-includes new rows.

Error checklist:
- #REF!: clear cells right/below D2; the spill is blocked.
- Total too low: text-stored amounts are ignored; format B as numbers.
- Double-count: start at A2 and keep any grand-total row outside A:B.
- Parse error: some locales need ; instead of , between QUERY arguments.
- 'Travel ' vs 'Travel' becomes two rows: trim stray spaces in A. Blanks excluded by design."""


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
