---
name: recurring-task-scheduler
description: >-
  Turns a list of recurring obligations into a twelve-month
  schedule with start-by dates, owners and evidence, flagging
  collisions and missing lead times. Use when the user wants to
  plan recurring tasks, compliance deadlines, renewals or
  maintenance for the year.
metadata:
  version: "1.0"
  category: "administration"
---

# Recurring Task Scheduler

## When to use
The user lists recurring obligations, renewals or deadlines and
asks for a schedule, a planner, a calendar plan or a compliance
checklist. Not for one-off project planning, and not for deciding
whether an obligation applies.

## Inputs
Ask for anything missing, in one message:
- each obligation, with its due date or frequency
- who performs it
- how long it takes, including any waiting time for a third party
- what evidence proves it was completed

## Procedure
1. List every obligation with its due date. If a date is unknown,
   write [confirm date] and name the source that would confirm it.
2. For each, calculate the start-by date: due date minus the time it
   takes, minus five working days of buffer.
3. Assign an owner. If the owner is unclear, write [unassigned].
4. Name the evidence: a receipt, a certificate, a filed reference, a
   signed form.
5. Build a twelve-month table, sorted by start-by date.
6. List everything whose start-by date falls in the next 90 days.
7. Flag collisions: three or more obligations starting in the same
   week.
8. Flag any obligation whose lead time is unknown, because it cannot
   be scheduled safely.

## Output format
A twelve-month table: obligation, due date, lead time, start-by,
owner, evidence. Then a "next 90 days" list in date order. Then a
collisions list. Then a list of [confirm date] items with the
source that would settle each one.

## Rules
- Never invent a statutory or legal deadline. Mark it [confirm date]
  and name the official source.
- Always work backwards from the due date. A task with no start-by
  date is a wish.
- Include waiting time for third parties, not just your own effort.
- Produce the plan only. Do not create calendar entries.
- Keep the evidence column specific. "Receipt" is not evidence.
  "Supplier invoice marked paid" is.

## Verification
Before returning, check that every obligation has a start-by date
or is flagged, that the next 90 days are in date order, and that
no obligation has a due date earlier than its start-by date.

## Stop and ask
Stop and ask when an obligation involves a filing to a tax
authority, a regulator or an insurer. Confirm the date with the
official source before scheduling anything around it.
