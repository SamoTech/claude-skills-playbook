---
name: raci-builder
description: >-
  Builds a responsibility matrix for a project, assigning one
  accountable person per activity and flagging gaps, double
  ownership and roles that are consulted about everything. Use
  when the user needs to clarify who decides, who does and who
  is informed on a project.
metadata:
  version: "1.0"
  category: "project-management"
---

# RACI Builder

## When to use
The user has a list of project activities and a team and needs
roles clarified. Not for an org chart, not for a performance
review, and not for a team of two.

## Inputs
Ask for anything missing, in one message:
- the activities or deliverables, as a list
- the people or roles involved
- who has final authority for each area
- who must be informed, and of what

## Procedure
1. List the activities as rows, one per deliverable or decision.
2. Assign exactly one Accountable person per row. Never two.
3. Assign Responsible people: those who do the work. One or more is
   fine.
4. Assign Consulted: those whose input is required before the
   decision.
5. Assign Informed: those told afterwards. Keep this list short.
6. Flag every row with no Accountable person.
7. Flag every row with more than one Accountable person.
8. Flag every person who is Consulted on more than half the rows,
   because they have become a bottleneck.
9. Add a note on what happens when a Consulted person does not
   respond in time.

## Output format
The matrix with activities as rows and roles as columns, using A,
R, C and I. Then the three flag lists. Then the note on
non-response.

## Rules
- Never assign two Accountable people to one activity.
- Never assign a person as Accountable for something they cannot
  decide.
- Never mark someone Informed if they will discover it anyway.
- Every person and role in the matrix must be one the user named.
- Produce the matrix only.

## Verification
Before returning, check that every row has exactly one A, that
every row has at least one R, and that no person is C on more than
half the rows without a flag.

## Stop and ask
Stop and ask when the user cannot name who decides. A matrix that
assigns accountability to a committee hides the problem rather
than solving it.
