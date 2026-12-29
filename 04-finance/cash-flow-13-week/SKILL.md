---
name: cash-flow-13-week
description: >-
  Builds a thirteen-week cash flow forecast from the user's
  receivables, payables and opening balance, showing the closing
  balance each week and flagging the weeks that go negative. Use
  when the user wants a short-term cash forecast, a cash flow
  projection or to check whether they can cover the next
  quarter.
metadata:
  version: "1.0"
  category: "finance"
---

# Cash Flow 13-Week Forecast

## When to use
The user supplies opening cash, expected receipts and expected
payments and asks for a forecast. Not for a full financial model,
not for a profit and loss, and not for investment advice.

## Inputs
Ask for anything missing, in one message:
- opening cash balance, with the date
- expected receipts: amount, expected date, and how likely
- expected payments: amount, due date, and whether committed
- any tax, loan or payroll amounts already known

## Procedure
1. State the opening balance and its date.
2. Build thirteen weekly columns, starting from the week containing
   the opening date.
3. Place each receipt in the week it is expected, and mark it
   confirmed, likely or uncertain.
4. Place each payment in the week it is due, and mark it committed or
   discretionary.
5. Calculate the closing balance for each week: opening plus receipts
   minus payments.
6. Flag every week where the closing balance is negative, and every
   week where it falls below one week of committed payments.
7. Show a second version that includes only confirmed receipts, and
   name it as the downside case.
8. List every assumption in one place, each as a line the user can
   change.

## Output format
A table with thirteen columns: week ending, opening, receipts
confirmed, receipts likely, payments committed, payments
discretionary, closing. Then the downside table. Then the
assumptions list. Then the weeks flagged, in order.

## Rules
- Never invent a receipt, a payment or a date.
- Never average receipts across weeks. Place each one where it is
  expected.
- Never present a single number as the forecast. Always show the
  assumptions.
- Never give advice about borrowing or investment.
- Produce the forecast only. Do not move money or contact anyone.

## Verification
Before returning, check that every week's closing balance equals
the previous week's closing plus receipts minus payments, that the
assumptions list covers every uncertain item, and that the flagged
weeks match the table.

## Stop and ask
Stop and ask when the user cannot date their receipts, or when the
forecast shows a negative week within four weeks. The first makes
the forecast fiction; the second is a decision that needs to
happen today, with a person.
