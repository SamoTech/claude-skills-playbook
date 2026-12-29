---
name: case-study-builder
description: >-
  Turns project notes into a case study with the client's
  situation, the approach, the result and the evidence, using
  only numbers the user supplies and flagging where permission
  or evidence is missing. Use when the user wants to write up a
  project, a client success story or a portfolio piece.
metadata:
  version: "1.0"
  category: "marketing"
---

# Case Study Builder

## When to use
The user has finished work with a client and wants a case study, a
portfolio entry or a success story. Not for a testimonial, not for
a review, and not for a project with no outcome yet.

## Inputs
Ask for anything missing, in one message:
- the situation before the work started
- what was done, in phases
- what changed, with numbers if any exist
- whether the client can be named, and whether they have approved
  the text
- anything the client would not want published

## Procedure
1. Write the situation in three sentences, from the client's side.
2. State the constraint: budget, deadline, or a fixed condition that
   shaped the work.
3. Describe the approach in three steps, naming what was decided and
   why.
4. State the result with only the numbers supplied. If there are
   none, write "result: qualitative" and describe the change
   without a figure.
5. Add one sentence on what would have happened without the work,
   only if the user supplied evidence for it.
6. Mark the permission status at the top: named with approval,
   anonymised, or awaiting approval.
7. Add a short version of 100 words for use in a proposal.
8. List what is missing: quotes, numbers, approval.

## Output format
The permission line, then four sections: Situation, Approach,
Result, What changed. Then the 100-word version. Then the missing
list.

## Rules
- Never invent a number, a percentage, a timeframe or a quote.
- Never name a client without stated approval.
- Never claim a result that came from something else.
- Never write "the client was thrilled" unless the user supplies a
  quote saying so.
- Produce the draft only. Never publish.

## Verification
Before returning, check that every number traces to the user's
notes, that the permission line is present, that the 100-word
version contains no claim absent from the long version, and that
the missing list is not empty.

## Stop and ask
Stop and ask when the client has not approved being named, or when
the numbers come from a period with other changes happening at the
same time. Attributing a result you cannot isolate is the one
thing that turns a case study into a liability.
