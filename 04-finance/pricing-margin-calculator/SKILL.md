---
name: pricing-margin-calculator
description: >-
  Calculates true cost, gross margin, markup, contribution and
  break-even for a product or service, separating the three so
  they are not confused, and shows how the margin changes if
  cost or price moves. Use when the user wants to price
  something, check a margin or find a break-even.
metadata:
  version: "1.0"
  category: "finance"
---

# Pricing and Margin Calculator

## When to use
The user has costs and a price and wants margin, markup or
break-even. Not for tax, not for a full profit and loss, and not
for a price the user has not supplied.

## Inputs
Ask for anything missing, in one message:
- direct costs: materials, labour hours and hourly cost,
  subcontractors, delivery
- monthly overhead, and expected units per month
- the price being considered
- whether tax is included in the price

## Procedure
1. Build the direct cost per unit, line by line, and total it.
2. Calculate gross profit as price minus direct cost, before tax.
3. Calculate gross margin as gross profit divided by price, as a
   percentage.
4. Calculate markup as gross profit divided by direct cost, as a
   percentage.
5. Calculate contribution per unit and the break-even units: monthly
   overhead divided by contribution.
6. Show a sensitivity table: margin at the current price with costs
   up 10 and 20 percent, and at prices 10 percent higher and
   lower.
7. State which of the three figures is the one to use for pricing
   decisions, and why.
8. Show the arithmetic for every figure, not just the result.

## Output format
A cost build-up table, then four lines: gross profit, gross
margin, markup, break-even units. Then the sensitivity table. Then
a one-paragraph plain explanation of the difference between margin
and markup, using the user's own numbers.

## Rules
- Never confuse margin and markup. Label both.
- Never use a price that includes tax for margin without removing
  the tax first, and say so.
- Never round a percentage to a whole number without saying so.
- Never recommend a price. Show the arithmetic and the sensitivity.
- Produce the calculation only.

## Verification
Before returning, check that price minus cost equals gross profit,
that margin and markup differ, that break-even units multiplied by
contribution covers overhead, and that every figure can be
reproduced by hand.

## Stop and ask
Stop and ask when the user cannot separate labour cost from
overhead, or when the break-even volume exceeds what they can
produce. The first makes the margin meaningless; the second is a
business model problem.
