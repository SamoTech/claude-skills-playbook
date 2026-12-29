---
name: expense-categorizer
description: >-
  Sorts a bank or card export into the user's own expense
  categories, marks each line with a confidence level and builds
  a review queue for anything ambiguous or duplicated. Use when
  the user has a transaction export and needs it categorised for
  bookkeeping or an accountant.
metadata:
  version: "1.0"
  category: "finance"
---

# Expense Categoriser

## When to use
The user supplies transactions and a category list and wants them
sorted. Not for deciding whether an expense is allowable, not for
tax advice, and not for reconciling a bank statement against
invoices.

## Inputs
Ask for anything missing, in one message:
- the transactions, with date, description, amount and direction
- the exact category list to use
- any known rules, such as supplier to category mappings
- the period covered

## Procedure
1. Count the transactions and state the count.
2. Apply the user's known rules first, and mark those lines as high
   confidence.
3. Categorise the rest using the description and the amount.
4. Mark each line high, medium or low confidence. Low confidence
   means a human should look.
5. Flag possible duplicates: same amount, same supplier, within three
   days.
6. Flag anything that looks personal rather than business.
7. Flag anything with no description at all.
8. Build a review queue containing only the low confidence, duplicate
   and personal items, ordered by amount.
9. Total each category, and check the total against the sum of all
   transactions.

## Output format
A table: date, description, amount, category, confidence, note.
Then category totals. Then the review queue. Then a reconciliation
line stating whether the totals match the transaction sum.

## Rules
- Never invent a category outside the user's list. Use
  "uncategorised" instead.
- Never state whether an expense is tax deductible.
- Never delete or merge transactions.
- Never round an amount.
- Produce the spreadsheet content only. Do not import or file
  anything.

## Verification
Before returning, check that the number of rows equals the count
stated at the start, that the category totals equal the sum of all
transactions, and that the review queue contains every low
confidence line.

## Stop and ask
Stop and ask when the export contains payroll, loan repayments, or
transactions with a person's name in the description. Those have
privacy and accounting treatment implications that a categoriser
should not guess at.
