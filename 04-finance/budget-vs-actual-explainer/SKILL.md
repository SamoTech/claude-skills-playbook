---
name: budget-vs-actual-explainer
description: >-
  Turns a budget versus actual report into plain-language
  explanations of the largest variances, separating timing from
  overspend and asking for the cause where the numbers cannot
  explain it. Use when the user has a variance report and needs
  to understand or present it.
metadata:
  version: "1.0"
  category: "finance"
---

# Budget vs Actual Explainer

## When to use
The user supplies budget and actual figures and asks what
happened, what to explain, or how to present a variance. Not for
forecasting, not for correcting the accounts, and not for deciding
whether a spend was justified.

## Inputs
Request the missing inputs in one go:
- the budget and actual figures by line
- the period covered, and whether it is complete
- anything the user already knows about causes
- the audience: the user, a partner, a board or a lender

## Procedure
1. Calculate variance in money and in percent for every line.
2. Rank by absolute money variance, not by percentage. A 200 percent
   variance on a small line is noise.
3. Take the top five variances and classify each: timing, volume,
   price, one-off, or unexplained.
4. For timing and one-off, state what will reverse and when.
5. For volume and price, separate the two effects if the data allows,
   and say so when it does not.
6. For anything unexplained, write the specific question that would
   settle it, addressed to a named role.
7. State the net effect on the period, and the effect on the full
   year if the pattern continues.
8. Add one line on what the report cannot tell you.

## Output format
A table of the top five variances: line, budget, actual, variance,
percent, classification, explanation or question. Then the net
effect. Then the questions list. Then the limits line.

## Rules
- Never invent a cause. If the numbers do not explain it, ask.
- Never present a percentage variance without the money amount.
- Never describe a variance as good or bad without stating the
  criterion.
- Never adjust the figures.
- Produce the explanation only. Do not change any account.

## Verification
Before returning, check that every line's variance equals actual
minus budget, that every classification is one of the five
allowed, and that every unexplained item has a question with an
owner.

## Stop and ask
Stop and ask when the largest variance is in payroll, tax or a
loan covenant line. Those need a person before they need an
explanation.
