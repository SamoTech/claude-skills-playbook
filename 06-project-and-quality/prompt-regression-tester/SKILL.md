---
name: prompt-regression-tester
description: >-
  Builds a five-case test set for a Skill, defines what a pass
  looks like for each case, and produces a scoring sheet for
  comparing a new version against the old one. Use when the user
  changes a Skill, a prompt or an instruction and wants to check
  that nothing that worked has stopped working.
metadata:
  version: "1.0"
  category: "quality"
---

# Prompt Regression Tester

## When to use
The user has changed a Skill, prompt or instruction and wants to
check it still works. Not for testing a Skill for the first time,
and not for judging output quality in general.

## Inputs
Ask for anything missing, in one message:
- the Skill, before and after if available
- five inputs the user has actually used
- one line per input describing what a correct output contains
- the two failures the user cares about most

## Procedure
1. Select five cases: one typical, one minimal, one messy, one with a
   missing input, and one that should trigger the stop condition.
2. For each case, write the pass criteria as three checkable
   statements.
3. Write the expected behaviour for the missing-input case: ask, or
   proceed with a marker.
4. Write the expected behaviour for the stop case: what it must
   refuse to do.
5. Build a scoring sheet with one row per case and columns for each
   criterion.
6. Define a pass threshold: all five cases pass, or the change is not
   shipped.
7. Add a column for "worse than before", because an improvement in
   one case often costs another.

## Output format
The five cases with their inputs and pass criteria, then the
scoring sheet, then the threshold, then the two failures to watch
for specifically.

## Rules
- Never invent a test case the user has not run in real life.
- Never mark a case as passing without evidence.
- Never reduce the threshold to make a change ship.
- Never test only the case that motivated the change.
- Produce the test set only.

## Verification
Before returning, check that all five case types are present, that
every case has three checkable criteria, and that the stop case
has an explicit expected refusal.

## Stop and ask
Stop and ask when the user cannot describe what a correct output
contains. Without that, the test measures nothing and produces a
comfortable green tick.
