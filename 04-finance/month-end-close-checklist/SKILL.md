---
name: month-end-close-checklist
description: >-
  Builds a month-end close checklist with tasks in dependency
  order, owners, evidence and a day-by-day schedule, flagging
  the tasks that block others. Use when the user wants to
  organise a month-end close, a bookkeeping close or a reporting
  deadline.
metadata:
  version: "1.0"
  category: "finance"
---

# Month-End Close Checklist

## When to use
The user describes their month-end or period-end process and wants
a checklist, a schedule or a way to stop it running late. Not for
preparing the accounts themselves, and not for audit.

## Inputs
Ask for anything missing, in one message:
- the tasks involved in the close
- who does each, and who approves
- what evidence proves each task is complete
- the deadline, and the days available

## Procedure
1. List every task in the user's words.
2. Identify dependencies: which tasks cannot start until another is
   done.
3. Order the tasks so that nothing starts before its dependency is
   complete.
4. Assign an owner and an approver to each. Where unknown, write
   [unassigned].
5. Name the evidence for each task: a report, a reconciliation, a
   signed schedule, a filed document.
6. Spread tasks across the available days, putting blocking tasks as
   early as possible.
7. Mark the three tasks that, if late, delay everything else.
8. Add a final review step with a named person and a definition of
   done.

## Output format
A day-by-day checklist with columns: day, task, owner, approver,
depends on, evidence. Then the three blocking tasks. Then a
one-line definition of done for the whole close.

## Rules
- Never invent a task the user did not mention.
- Never place a task before its dependency.
- Never mark a task complete without evidence.
- Never assign an approver who is also the only owner of a blocking
  task without flagging the concentration of risk.
- Produce the checklist only. Do not touch any ledger.

## Verification
Before returning, check that every task has an owner, an evidence
item and a dependency or "none", and that no task is scheduled
before something it depends on.

## Stop and ask
Stop and ask when a single person owns more than half the blocking
tasks, or when the deadline is shorter than the number of days the
tasks require. Both are staffing problems that a checklist cannot
solve.
