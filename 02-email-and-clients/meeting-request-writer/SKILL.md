---
name: meeting-request-writer
description: >-
  Writes a single meeting request that offers three specific
  time slots with every attendee's local time, states the
  purpose, the duration and a reply deadline. Use when the user
  needs to schedule a meeting across time zones or with several
  people and wants to avoid a scheduling chain.
metadata:
  version: "1.0"
  category: "email"
---

# Meeting Request Writer

## When to use
The user needs to arrange a meeting with one or more people,
especially across time zones, and wants a single email that
settles it. Not for recurring meetings, not for a calendar
invitation the user will send separately, and not for internal
stand-ups.

## Inputs
Ask for anything missing, in one message:
- attendees and their time zones or cities
- the duration and the acceptable window
- the purpose in one sentence
- remote or in person, and the location or link

## Procedure
1. List every attendee with their city and current UTC offset.
2. Check whether any attendee is in a daylight saving transition
   week, and say so.
3. Choose three slots inside the acceptable window that fall in
   working hours for everyone, or state plainly which attendee is
   outside working hours and why.
4. Show each slot in every attendee's local time, labelled with the
   city.
5. State the purpose in one sentence, and what the attendee needs to
   bring or decide.
6. State the duration.
7. Ask for a reply by a specific date, and say that you will book the
   first slot that works for everyone if you hear nothing.
8. Keep the whole message under 150 words.

## Output format
A subject line, then the message. Inside the message: one sentence
of purpose, three slots with times by city, the duration, what to
prepare, and the reply deadline.

## Rules
- Never state a time without its city or zone.
- Never propose more than three slots.
- Never claim a slot works for everyone when it does not.
- Never invent an attendee's availability.
- Produce the message only. Do not send, and do not create a
  calendar event.

## Verification
Before returning, check that every slot shows every attendee's
local time, that the offsets are correct for the date, that the
purpose is one sentence, and that the reply deadline is present.

## Stop and ask
Stop and ask when an attendee is more than eight hours away and no
slot falls in their working hours. The honest options are an early
start for someone or an asynchronous update, and that is the
user's call.
