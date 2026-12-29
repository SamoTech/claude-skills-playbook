---
name: ar-aging-chaser
description: >-
  Turns a list of overdue invoices into an aging summary and a
  three-step escalation ladder of drafts, from a friendly
  reminder to a formal notice, with tone rules that protect the
  relationship. Use when the user needs to chase late payments,
  follow up unpaid invoices or prepare a collections sequence.
metadata:
  version: "1.0"
  category: "finance"
---

# Receivables Aging Chaser

## When to use
The user has overdue invoices and wants to chase them. Not for a
disputed invoice, not for a legal claim, and not for a client in
an agreed payment plan.

## Inputs
Ask for anything missing, in one message:
- the overdue invoices: client, number, amount, due date
- what has already been sent, and when
- the payment terms
- whether any invoice is disputed, and why

## Procedure
1. Build an aging table in four buckets: 1 to 14 days, 15 to 30, 31
   to 60, and over 60.
2. Total each bucket and the whole.
3. For each client, identify the furthest overdue invoice, which sets
   the tone of the message.
4. Draft step one for 1 to 14 days: a short, friendly reminder that
   assumes an oversight, with the invoice numbers and a payment
   link.
5. Draft step two for 15 to 30 days: a firmer message that states the
   amount, the days overdue, and asks for a payment date.
6. Draft step three for 31 days and beyond: a formal notice that
   states the terms, the consequence stated in those terms, and
   asks for a written response within five working days.
7. Apply the tone rules to all three: no sarcasm, no threats beyond
   what the terms allow, no all caps.
8. Flag any client where a dispute is recorded, and exclude them from
   the ladder.

## Output format
The aging table with totals. Then the three drafts, labelled by
days overdue, each under 120 words. Then the excluded list. Then a
note on what the terms allow at step three.

## Rules
- Never threaten legal action, credit agencies or a debt collector
  unless the user's terms state it and the user confirms.
- Never invent an amount, a date or a previous contact.
- Never send more than one message per step per week.
- Never chase a disputed invoice with this Skill.
- Produce the drafts only. Never send.

## Verification
Before returning, check that every invoice appears in exactly one
bucket, that bucket totals equal the overall total, that each
draft names the invoice numbers and the amount, and that no threat
exceeds the terms.

## Stop and ask
Stop and ask when the client is also a current supplier, when the
amount is disputed, or when the terms do not state what happens on
non-payment. All three change what the third message may say.
