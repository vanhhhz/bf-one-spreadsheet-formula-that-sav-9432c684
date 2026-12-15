from pathlib import Path

ENTRY = """Google Sheets: Auto-Updating Ranked Summary

Formula (paste in E1):
=QUERY(A2:C, "SELECT A, COUNT(B), SUM(C) WHERE A <> '' GROUP BY A ORDER BY SUM(C) DESC LABEL A 'Client', COUNT(B) 'Orders', SUM(C) 'Total'", 0)

When to use:
Replaces manual deduping, dragging SUMIF/COUNTIF down hundreds of rows, filtering blanks, and re-sorting on every data update.

Example (A1:C6 -> E1:G3):
A:Client | B:Order | C:Amt || E:Client | F:Orders | G:Total
Acme | #101 | 250 || Beta | 2 | 700
Beta | #102 | 400 || Acme | 2 | 400
Acme | #103 | 150
(blank) | (blank) | (blank)
Beta | #104 | 300

Error checklist:
- #REF! spill: Clear cells below/right of E1.
- Text in C ("$250"): QUERY skips text in number columns; set Format > Number or VALUE().
- Extra spaces in A: Splits duplicates; run Data > Data cleanup > Trim whitespace.
- Wrong range (#VALUE!): A2:C must cover every column used; keep , 0 when skipping row 1.
- Blanks / numeric IDs: WHERE A <> '' skips blanks; swap to WHERE A IS NOT NULL for numeric IDs."""

p = Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(ENTRY, encoding="utf-8", newline="\n")
