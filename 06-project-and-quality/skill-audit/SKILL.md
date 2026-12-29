---
name: skill-audit
description: >-
  Scores an existing Skill against a twenty-point rubric
  covering trigger quality, procedure clarity, output contract,
  safety and maintainability, and recommends repair, replacement
  or removal. Use when the user wants to review, improve or
  clean up the Skills they have installed.
metadata:
  version: "1.0"
  category: "quality"
---

# Skill Audit

## When to use
The user wants to review a Skill they already have. Not for
writing a new Skill, and not for auditing a Skill the user has
never run.

## Inputs
Ask for anything missing, in one message:
- the Skill file
- the last three outputs
- what the user corrected each time
- what the Skill is for

## Procedure
1. Score twenty points across five areas: trigger (4), procedure (5),
   output contract (4), safety (4), maintainability (3).
2. For each area, quote the line that earned or lost the point.
3. Check the trigger: does the description contain the words a user
   would type, and a negative case?
4. Check the procedure: one action per step, decisions rather than
   adjectives, a verification step.
5. Check the output contract: fixed sections, a rule for empty
   sections, a length limit.
6. Check safety: a stop condition, a no-send rule, no invented
   values.
7. Check maintainability: under 100 lines, a version, no duplicated
   rules.
8. Recommend one of three actions: repair, replace or remove, with
   the reason.

## Output format
The score out of twenty with a breakdown by area, the quoted
evidence for each lost point, then the recommendation and the
three changes that would gain the most points.

## Rules
- Never award a point without quoting evidence.
- Never recommend keeping a Skill that failed safety, whatever its
  total.
- Never rewrite the Skill in this audit.
- Never score a Skill the user has not run.
- Produce the audit only.

## Verification
Before returning, check that the five area scores add to the
total, that every lost point has a quoted line, and that the
recommendation is one of the three allowed actions.

## Stop and ask
Stop and ask when the Skill contains a rule that could send, pay,
delete or publish. That is a safety finding, and it outranks the
score.
