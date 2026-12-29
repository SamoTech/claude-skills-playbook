---
name: invoice-preflight-checker
description: >-
  Checks an invoice against the fields and arithmetic a business
  client requires before it is sent, listing every missing or
  inconsistent item without commenting on what is correct. Use
  when the user has drafted an invoice and wants it checked
  before sending.
metadata:
  version: "1.0"
  category: "finance"
---

# Invoice Preflight Checker

## When to use
The user has an invoice, a draft invoice or a list of invoice
fields and wants it checked before sending. Not for creating the
invoice, not for deciding what to charge, and not for tax advice.

## Inputs
Ask for anything missing, in one message:
- the invoice, as text or as a list of fields and values
- the client's invoicing requirements, if they exist
- the payment terms and the currency
- whether a purchase order is required

## Procedure
1. Check for these fields, in this order: invoice number, issue date,
   due date, supplier legal name and address, client legal name
   and billing address, purchase order number if required, line
   items with quantity and unit price, subtotal, tax rate and
   amount, total, payment details, currency.
2. Recalculate every line: quantity times unit price, and the sum of
   the lines.
3. Check that subtotal plus tax equals the total.
4. Check that the due date matches the payment terms and the issue
   date.
5. Check that the currency is stated once and used consistently.
6. List every missing field, every arithmetic mismatch and every
   inconsistency.
7. Do not comment on fields that are present and correct.

## Output format
A checklist with three states: present, missing, inconsistent.
Then the arithmetic working, line by line, showing your
recalculation. Then a single "Fix these before sending" list in
priority order.

## Rules
- Never invent a value for a missing field.
- Never state that an invoice is compliant with any tax rule or
  jurisdiction.
- Never round a figure. Show it as given.
- Never comment on fields that are correct. False positives train
  the user to ignore the check.
- Produce the check only. Never send or file the invoice.

## Verification
Before returning, check that every field in the list has a state,
that the arithmetic is shown, and that the fix list contains only
real problems.

## Stop and ask
Stop and ask when the invoice involves a different currency, a
reverse charge, a withholding tax or a cross-border supply. Those
need a person who knows the rules that apply.
