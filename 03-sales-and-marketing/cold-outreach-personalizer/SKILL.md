---
name: cold-outreach-personalizer
description: >-
  Writes a short cold outreach message grounded in one public
  fact the user supplies with its source, with a single clear
  ask and no invented familiarity. Use when the user wants to
  contact a specific person about work and needs an opener that
  does not read like a template.
metadata:
  version: "1.0"
  category: "sales"
---

# Cold Outreach Personalizer

## When to use
The user has a named person and a real reason to contact them. Not
for bulk sending, not for following up, and not for contacting
someone the user has been asked not to contact.

## Inputs
Ask for anything missing, in one message:
- the person, their role and their company
- one public fact about them or their business, with where it came
  from
- what the user offers, in one sentence
- the single action wanted: a reply, a call, a click
- any relationship the user actually has

## Procedure
1. Open with the fact, in one sentence, in the user's own words. Not
   a compliment.
2. Connect it to the problem the user solves, in one sentence,
   without claiming the person has that problem.
3. State what the user does, in one sentence, with one piece of real
   proof if the user supplied it.
4. Ask for one thing, in one sentence, that takes under a minute to
   answer.
5. Keep the whole message under 90 words.
6. Write a subject line of four to seven words that names the fact,
   not the offer.
7. Write one follow-up of two sentences for seven days later, which
   adds information and repeats the ask once.
8. Remove every sentence that could be sent to a different person
   unchanged.

## Output format
The subject line, the message, the follow-up, and a "Facts used"
line naming the source of the public fact. Then a note on anything
the user should verify before sending.

## Rules
- Only use facts the user supplied with a source. Never invent a
  detail about the person.
- Never claim a mutual connection, a shared interest or that the
  user has been following their work.
- Never use "I hope this finds you well", "quick question",
  "circling back" or "just bumping".
- Never claim a result the user cannot evidence.
- Produce the draft only. Never send, and never suggest sending in
  bulk.

## Verification
Before returning, check that the message is under 90 words, that
every claim about the person traces to the supplied fact, that
there is exactly one ask, and that the facts line names a source.

## Stop and ask
Stop and ask when the user cannot supply a source for the fact, or
when the person is a competitor's employee, a public official, or
someone the user has contacted twice without a reply. Those three
situations have rules of their own.
