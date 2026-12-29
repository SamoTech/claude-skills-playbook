---
name: supplier-reorder-sheet
description: >-
  Turns a usage log or recent supplier invoices into a reorder
  sheet with par levels, order quantities, lead times and cost
  estimates, flagging items at risk of running out. Use when the
  user wants to plan stock, set reorder points, prepare a
  purchase list or avoid running out of supplies.
metadata:
  version: "1.0"
  category: "administration"
---

# Supplier Reorder Sheet

## When to use
The user supplies usage data, stock counts or past invoices and
asks for a reorder list, a stock plan, par levels or a purchase
order draft. Not for placing orders, not for negotiating prices,
and not for accounting treatment.

## Inputs
Ask for anything missing, in one message:
- usage per period, or at least three months of invoices
- current stock on hand
- lead time and minimum order quantity per item
- the supplier and unit price

## Procedure
1. For each item, calculate average usage per week from the data
   supplied.
2. Calculate the reorder point: weekly usage multiplied by lead time
   in weeks, plus a safety buffer of one week.
3. Calculate the par level: four weeks of usage, unless the user
   gives a different target.
4. Compare stock on hand with the reorder point and mark each item as
   order now, watch, or fine.
5. Calculate the order quantity to reach par, rounded up to the
   minimum order quantity.
6. Estimate the cost per line and the total.
7. Flag any item with no lead time, because it cannot be planned.
8. Flag any item where the price changed by more than 15 percent
   between invoices.

## Output format
A table: item, weekly usage, lead time, reorder point, stock on
hand, status, order quantity, unit price, line cost. Then a total.
Then two short lists: at risk this month, and prices that moved.

## Rules
- Never invent a usage figure or a price.
- Never assume a lead time. If it is unknown, flag the item.
- Round order quantities up to the supplier's minimum, never down.
- Show the arithmetic for the reorder point of at least one item as
  a worked example.
- Produce the sheet only. Do not place an order.

## Verification
Before returning, check that every item has a status, that every
order quantity is at least the minimum order quantity, and that
the total equals the sum of the line costs.

## Stop and ask
Stop and ask when the data covers less than four weeks, or when an
item is critical to a deadline and its lead time is unknown. A
reorder sheet built on thin data looks authoritative and is worse
than no sheet.
