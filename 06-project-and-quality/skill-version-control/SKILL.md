---
name: skill-version-control
description: >-
  Maintains a changelog and version number for a Skill, records
  what changed and why, and defines a rollback rule so a bad
  change can be undone. Use when the user edits a Skill, wants
  to track changes to prompts or instructions, or needs to
  revert a change that made things worse.
metadata:
  version: "1.0"
  category: "quality"
---

# Skill Version Control

## When to use
The user is changing a Skill they rely on, or wants a record of
what changed. Not for a brand new Skill, which starts at 1.0, and
not for a Skill nobody uses.

## Inputs
Ask for anything missing, in one message:
- the current Skill and its version
- what is changing and why
- the last version that worked well
- how the user will know the change helped

## Procedure
1. Decide the version change: patch for wording, minor for a new
   rule, major for a new output format.
2. Write the changelog entry: date, version, what changed, why, and
   what should improve.
3. Keep the previous version in a folder named with its version
   number, unchanged.
4. Write the rollback rule: the specific observation that means
   revert, such as two outputs needing the same correction.
5. Add a "known good" marker to the last version that passed the
   user's own test.
6. Write the test to run before keeping the change: the same five
   inputs each time.
7. Keep the changelog at the bottom of the Skill body, newest first,
   one line per change.

## Output format
The version decision, the changelog entry, the folder structure,
the rollback rule, and the test to run before keeping the change.

## Rules
- Never overwrite a version that worked. Copy it.
- Never change a version number without a changelog line.
- Never roll back without recording why.
- Never keep more than five versions; archive the rest.
- Produce the record only.

## Verification
Before returning, check that the version change matches the type
of edit, that the changelog entry names what should improve, and
that the rollback rule is an observation rather than a feeling.

## Stop and ask
Stop and ask when a Skill is shared with other people. A change to
a shared Skill affects their work, and they need to know before it
lands.
