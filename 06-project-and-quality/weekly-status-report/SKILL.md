---
name: weekly-status-report
description: >-
  Turns a week of task notes into a status report with a RAG
  rating, progress against milestones, blockers with owners and
  what happens next week. Use when the user needs to report
  project status to a client, a manager or a team.
metadata:
  version: "1.0"
  category: "project-management"
---

# Weekly Status Report

## When to use
The user has notes from a week of project work and needs a status
update. Not for a personal to-do list, not for a retrospective,
and not for a project with no milestones.

## Inputs
Put every missing item into one request:
- the notes from the week
- the milestones and their dates
- anything blocked, and by whom
- what is planned for next week

## Procedure
1. Rate the project Red, Amber or Green using the rule the user
   supplies. If none is supplied, use: Green means on track for
   the next milestone, Amber means at risk with a plan, Red means
   the date will not be met.
2. State what was completed, as results rather than activities.
3. State progress against the next milestone, as a percentage only if
   the user gave one, otherwise as a position.
4. List blockers with an owner and what is needed to clear each.
5. List what changed this week: scope, date, resource, or nothing.
6. List next week's three priorities.
7. State what the reader must decide, if anything.
8. Keep the whole report under 250 words.

## Output format
The RAG line with its reason, then five sections: Done, Position
against next milestone, Blockers, Changed, Next week. Then a
"Needs you" line.

## Rules
- Never invent progress, a percentage or a date.
- Never mark Green when a blocker is unresolved.
- Never describe activity as achievement. "Attended workshop" is not
  progress.
- Never bury a Red inside a paragraph.
- Produce the report only. Never send it.

## Verification
Before returning, check that the RAG rating has a stated reason,
that every blocker has an owner, that the word count is under 250,
and that no activity is presented as a result.

## Stop and ask
Stop and ask when a milestone has already slipped, or when the
user wants to report Green despite an unresolved blocker. The
first needs a conversation, the second needs a different word.
