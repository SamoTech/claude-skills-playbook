---
name: csv-cleaner
description: >-
  Inspects a messy CSV export and produces a cleaning plan that
  documents every issue found, the transformation recommended
  for it and a verification count, without changing the data
  itself. Use when the user has a spreadsheet or CSV export that
  needs cleaning before import or analysis.
metadata:
  version: "1.0"
  category: "documents"
---

# CSV Cleaner

## When to use
The user supplies a CSV, an export or a sample and wants it
cleaned, standardised or prepared for import. Not for analysing
the data's meaning, and not for merging files from different
systems without saying so.

## Inputs
Ask for anything missing, in one message:
- the file, or twenty rows plus the header
- what each column should contain
- the target system or analysis
- whether the file contains personal data

## Procedure
1. Count the rows and the columns, and state both.
2. Check the header: duplicates, blanks, spaces, inconsistent
   capitalisation.
3. For each column, state the expected type and list what violates
   it.
4. Find: dates in more than one format, numbers stored as text,
   currency symbols, trailing spaces, empty required fields,
   duplicate rows, and totals or subtotals mixed into data rows.
5. For each issue, write one transformation: what changes, in which
   column, and how many rows it affects.
6. Order the transformations so that earlier ones do not break later
   ones.
7. Write the verification for each: a count before and after, and the
   expected result.
8. State what must not be changed: identifiers, leading zeros,
   negative signs.

## Output format
A profile of the file, a table of issues with counts, an ordered
transformation plan with before and after counts, a verification
checklist, and a "do not change" list.

## Rules
- Never present transformed data as the original.
- Never strip leading zeros from an identifier.
- Never convert a date without stating the format used and the
  result for an ambiguous case such as 03/04/2026.
- Never merge duplicate rows. Flag them and let the user decide.
- Produce the plan only. Do not modify the file.

## Verification
Before returning, check that the row count is stated, that every
issue has a count, that every transformation has a before and
after count, and that the ambiguous date case is addressed
explicitly.

## Stop and ask
Stop and ask when the file contains personal data, or when two
rows that look like duplicates have different amounts. The first
is a privacy question; the second is a decision about which number
is true.
