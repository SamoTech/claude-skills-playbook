---
name: subscription-audit
description: >-
  Builds an inventory of recurring charges with annual cost,
  renewal dates and usage, sorts them into keep, review and
  cancel, and flags the ones that renew automatically. Use when
  the user wants to find forgotten subscriptions, cut costs or
  review recurring software and service charges.
metadata:
  version: "1.0"
  category: "finance"
---

# Subscription Audit

## When to use
The user supplies statements or a list of recurring charges and
wants to find waste. Not for cancelling anything, and not for
contract review of an enterprise agreement.

## Inputs
Ask for anything missing, in one message:
- the recurring charges, with amounts and billing frequency
- what each service does, and who uses it
- any annual or multi-year commitments
- whether any charge is business-critical

## Procedure
1. Build one row per subscription: name, amount, frequency,
   annualised cost, first seen, last seen.
2. Flag any charge whose amount changed in the period.
3. Flag any charge seen only once, which may be a trial that
   converted.
4. Calculate the annual total, and the annual total of everything
   marked review or cancel.
5. Ask the user, for each service, one question: who would notice if
   this stopped tomorrow?
6. Sort into keep, review and cancel using that answer.
7. Flag anything with an annual renewal in the next 60 days, because
   that is where the money is.
8. Note the cancellation terms where the user knows them, and mark
   the rest as unknown.

## Output format
A table: service, amount, frequency, annual cost, last used,
verdict, note. Then the annual total, the potential saving, and
the renewals in the next 60 days. Then the unknown cancellation
terms.

## Rules
- Never cancel or contact a provider.
- Never assume a charge is unused because the user did not mention
  it. Ask.
- Never annualise a one-off charge.
- Never recommend cancelling something marked business-critical.
- Produce the audit only.

## Verification
Before returning, check that every charge appears once, that
annualised figures are correct for their frequency, that the
potential saving equals the sum of review and cancel rows, and
that renewals in the next 60 days are listed.

## Stop and ask
Stop and ask when a charge is for insurance, a licence to operate,
or anything with a regulatory function. Cancelling those to save
money is a decision with consequences far beyond the subscription.
