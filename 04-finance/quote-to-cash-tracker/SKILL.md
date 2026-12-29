---
name: quote-to-cash-tracker
description: >-
  Builds one table showing every quote and invoice from sent to
  paid, with its stage, age, value and next action, and totals
  by stage. Use when the user wants to track quotes, invoices,
  pipeline or outstanding payments in one view.
metadata:
  version: "1.0"
  category: "finance"
---

# Quote to Cash Tracker

## When to use
The user supplies quotes, invoices and payments and wants a single
view of what is outstanding. Not for chasing, which is a separate
Skill, and not for accounting reconciliation.

## Inputs
Ask for anything missing, in one message:
- every open quote, with date sent, value and status
- every issued invoice, with date, due date and value
- payments received, with dates
- any quote the user knows is lost

## Procedure
1. Build one list of every item, whether quote or invoice.
2. Assign a stage: quoted, accepted, invoiced, part paid, paid, lost.
3. Calculate age in days from the relevant date: sent for quotes, due
   for invoices.
4. Calculate days overdue for anything unpaid past its due date.
5. For each item, write one next action and a date.
6. Total by stage: quoted, accepted not invoiced, invoiced not paid,
   overdue, paid this period, lost.
7. Flag anything quoted more than thirty days ago with no movement.
8. Flag any invoice part paid for more than fourteen days.

## Output format
A table: reference, client, value, stage, age, days overdue, next
action, action date. Then totals by stage. Then a short list of
items needing action this week, in order of value.

## Rules
- Every stage, status and date must come from a supplied document.
- Never change a stage without a supplied fact.
- Never merge a quote and its invoice into one row. Show both.
- Never state a total without showing what it includes.
- Produce the tracker only. Do not contact a client.

## Verification
Before returning, check that every item appears once, that stage
totals equal the sum of their rows, and that every overdue item
has an action and a date.

## Stop and ask
Stop and ask when a client is both a debtor and a prospect, or
when an invoice is disputed. The first needs a decision about
whether to keep selling; the second needs a conversation, not a
tracker.
