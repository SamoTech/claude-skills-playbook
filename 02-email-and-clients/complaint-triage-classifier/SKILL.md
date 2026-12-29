---
name: complaint-triage-classifier
description: >-
  Sorts a batch of customer complaints by severity, theme and
  required response time, with a suggested owner and the
  specific risk in each one. Use when the user has several
  complaints or negative reviews and needs to prioritise them
  and spot the pattern.
metadata:
  version: "1.0"
  category: "email"
---

# Complaint Triage Classifier

## When to use
The user supplies several complaints, reviews or negative messages
and asks what to deal with first, what the pattern is, or who
should handle what. Not for a single complaint, and not for
writing the replies.

## Inputs
Ask for anything missing, in one message:
- the complaints, with dates
- the user's severity definitions, or permission to propose three
- who handles what
- any complaint that has already escalated

## Procedure
1. Read every complaint and summarise each in one sentence, in
   neutral words.
2. Assign a theme from a fixed list of no more than six, such as
   delivery, quality, communication, billing, staff, or product.
3. Assign a severity using three levels: safety or legal risk, money
   or relationship at risk, and inconvenience.
4. Assign a first-response time per severity: same day, two working
   days, or one week.
5. Name the specific risk in each complaint, in one clause.
6. Suggest an owner from the list the user supplied.
7. Group by theme and count. The theme with the most complaints is
   the finding.
8. Flag any complaint that mentions injury, a regulator, a lawyer, a
   refund demand or a data issue.

## Output format
A table: reference, one-line summary, theme, severity, response
time, owner, specific risk. Then a theme count. Then a short list
of escalated items. Then one paragraph naming the single change
that would remove the largest theme.

## Rules
- Never diagnose a customer's mental state or motives.
- Never draft replies in this Skill.
- Never downgrade a complaint that mentions safety, a regulator or a
  lawyer.
- One row per complaint, even two from the same customer.
- Do not include customer names in the summary column if the user
  will share the table.

## Verification
Before returning, check that every complaint appears once, that
every severity has a response time, that the theme count adds up
to the total, and that every escalated item is listed separately.

## Stop and ask
Stop and ask when a complaint mentions injury, a regulator, a
lawyer, a refund demand or a data issue. Those are not triage
decisions. List them, stop, and tell the user they need a person
today.
