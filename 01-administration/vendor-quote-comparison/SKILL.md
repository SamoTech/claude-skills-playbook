---
name: vendor-quote-comparison
description: >-
  Normalises two to five supplier quotes into one comparison
  table with line items, exclusions, terms and total cost, and
  flags where the quotes are not comparable. Use when the user
  has several quotes or proposals and asks to compare them,
  choose a supplier or check which is cheapest overall.
metadata:
  version: "1.0"
  category: "administration"
---

# Vendor Quote Comparison

## When to use
The user supplies two or more quotes for the same work and asks
which is cheaper, which to choose, or how they compare. Not for a
single quote, not for negotiating, and not for deciding whether
the work is needed.

## Inputs
Ask once, for everything that is missing:
- each quote, in full, including terms and exclusions
- the scope the user asked for
- must-have items that every quote must include
- the tax treatment to use, and the currency if more than one

## Procedure
1. Build one list of line items from the scope, not from any single
   quote.
2. For each quote, place its price against each line item. Write "not
   offered" where it is absent and "unclear" where the quote is
   silent.
3. Record for each quote: total before tax, tax, total after tax,
   payment terms, lead time, validity, warranty, and termination
   terms.
4. Compute a like-for-like total that includes only the items every
   quote covers, and state which items were excluded to reach it.
5. Add a twelve-month cost line that includes any recurring fee,
   licence or support charge.
6. Flag any quote whose scope differs from the requested scope by
   more than one line item, and say "not comparable" rather than
   ranking it.
7. Check the arithmetic on every total and show your recomputation.
8. State the must-haves and mark which quotes meet each one.

## Output format
A comparison table with line items as rows and suppliers as
columns. Below it: a terms table, a must-have table with pass or
fail, and a like-for-like total line. Then a short list of what
each quote excludes. No recommendation unless the user asks for
one.

## Rules
- Never compare headline totals when the line items differ.
- Never treat silence as inclusion. Silence is "unclear".
- Never convert currency without stating the rate and its date.
- Never recommend a supplier without naming the criteria used.
- Do not contact any supplier.

## Verification
Before returning, check that every price traces to a line in a
quote, that each total is recomputed and matches, that every
exclusion is listed, and that no quote is ranked when it is marked
not comparable.

## Stop and ask
Stop and ask when a quote contains a price that changes with
volume, a penalty clause, an auto-renewal or a personal guarantee.
Those change the comparison and need a person to read the original
wording.
