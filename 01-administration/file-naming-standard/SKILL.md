---
name: file-naming-standard
description: >-
  Builds a consistent file naming convention and produces a
  rename map from existing file names to new ones, flagging
  duplicates and collisions. Use when the user wants to tidy a
  folder, standardise file names, prepare files for handover or
  fix inconsistent document naming.
metadata:
  version: "1.0"
  category: "administration"
---

# File Naming Standard

## When to use
The user has a folder of inconsistently named files and wants a
convention, a rename plan, a tidy-up or a handover-ready set. Not
for renaming files automatically, and not for choosing what to
keep.

## Inputs
Ask for anything missing, in one message:
- the current file names, as a list
- the date format the user prefers
- any reference codes already in use (client code, project number)
- whether the files leave the business

## Procedure
1. Propose one convention and show it as a pattern: date, client,
   document type, short description, version.
2. Use YYYY-MM-DD, because it sorts correctly in every file browser.
3. Use hyphens between words and no spaces, because spaces break
   links and scripts.
4. Keep the extension exactly as it was.
5. Map every existing file to a new name. Show old and new side by
   side.
6. Flag duplicates: files whose content or date suggests they are the
   same document.
7. Flag collisions: two different files that would receive the same
   new name.
8. Flag any file whose date cannot be determined from its name or
   metadata.
9. Keep the new name under 80 characters including the extension.

## Output format
The convention as a single pattern line with an example. Then a
three-column table: old name, new name, note. Then three lists:
duplicates, collisions, unknown dates. End with the count of files
mapped.

## Rules
- Never delete, move or rename anything. Produce the plan only.
- Never invent a date. If the date is unknown, use [unknown-date]
  and flag it.
- Never change a file extension.
- Never produce two identical new names.
- Keep words a human will search for: client name, document type.

## Verification
Before returning, check that every original name appears exactly
once in the table, that no two new names are identical, that every
extension is unchanged, and that no name exceeds 80 characters.

## Stop and ask
Stop and ask when a file name contains the words signed, executed,
final, original or a legal reference. Those files may carry legal
meaning, and renaming them can break a reference held by someone
else.
