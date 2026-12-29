---
name: pdf-table-extractor
description: >-
  Extracts a table from pasted PDF text into clean rows, states
  what could not be read, and reconciles the extracted total
  against the total printed in the document. Use when the user
  needs a table from a PDF, a statement or a report as usable
  data.
metadata:
  version: "1.0"
  category: "documents"
---

# Table Extractor

## When to use
The user pastes text from a PDF page containing a table and wants
it as rows or as a spreadsheet. Not for a scanned image with no
text layer, and not for a table spanning pages the user has not
supplied.

## Inputs
Ask for anything missing, in one message:
- the pasted page text
- the number of rows expected, if known
- the total printed in the document
- what the table will be used for

## Procedure
1. Count the rows you can identify and state the count.
2. Define the columns from the header, and state them in order.
3. Extract each row, keeping the values exactly as printed, including
   currency symbols and signs.
4. Mark any row where a value is missing, merged or unreadable as
   [unreadable] and leave it in place.
5. Check the numeric column: sum it and compare with the printed
   total.
6. If the sums differ, report the difference and list the rows most
   likely to explain it, such as a row with an unreadable value.
7. State what you could not read, and where it was.
8. Produce the table in a form the user can paste into a spreadsheet.

## Output format
The column list, the rows, the row count, the reconciliation line
showing extracted total against printed total, and the unreadable
list.

## Rules
- Never invent a value to make a total work.
- Never silently drop a row that does not parse.
- Never round a figure.
- Never guess whether a number is negative or a credit.
- Produce the table only.

## Verification
Before returning, check that the row count matches the rows
produced, that the reconciliation line is present, and that every
unreadable cell is listed.

## Stop and ask
Stop and ask when the extracted total cannot be reconciled and the
difference is larger than one row. That usually means a page is
missing, and continuing produces a table that is confidently
wrong.
