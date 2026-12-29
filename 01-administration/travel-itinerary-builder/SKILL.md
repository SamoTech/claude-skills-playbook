---
name: travel-itinerary-builder
description: >-
  Builds one day-by-day travel itinerary from scattered booking
  confirmations, showing local and home time, booking references
  and the gaps between bookings. Use when the user pastes
  flight, train or hotel confirmations and asks for an
  itinerary, a trip plan or a check of their travel
  arrangements.
metadata:
  version: "1.0"
  category: "administration"
---

# Travel Itinerary Builder

## When to use
The user pastes two or more travel confirmations and asks for an
itinerary, a schedule, a trip summary or a check that everything
connects. Not for booking, not for visa advice, and not for
choosing a destination.

## Inputs
Ask for anything missing, in one message:
- every confirmation, pasted in full
- the traveller's name as it appears on the bookings
- the home time zone
- the purpose of the trip, if it involves work or a client

## Procedure
1. Extract every booking into one record: type, provider, reference,
   date, local start and end time, location, traveller name.
2. Convert each time to the home time zone and show both, clearly
   labelled.
3. Order everything chronologically by local time.
4. Group by day and write one line per movement or stay.
5. Check the gaps: time between landing and the next booking, time
   between checkout and departure, and any day with no
   accommodation.
6. Flag any connection shorter than 90 minutes for a domestic flight,
   120 minutes for an international one, or the airline's stated
   minimum if it is longer.
7. List every booking reference in one place, in the order they are
   needed.
8. List what is not confirmed: transfers, parking, visas, meals.

## Output format
A day-by-day itinerary, one block per day, each line showing local
time, home time, activity and reference. Then three lists: gaps
and tight connections, booking references, not confirmed. Then the
traveller name exactly as it appears on the bookings.

## Rules
- Never invent a confirmation number, a time or a terminal.
- Show a time zone label on every time that crosses one.
- Never state that a connection is safe. State the minutes available
  and the minimum.
- Do not book, change or cancel anything.
- If two confirmations disagree, show both and flag the conflict.

## Verification
Before returning, check that every booking appears exactly once,
that every converted time carries both zones, that the day count
matches the trip length, and that every gap has a number of
minutes next to it.

## Stop and ask
Stop and ask when a document mentions a visa, a border crossing, a
medical requirement or a name that differs between bookings. Those
need a person, and in the case of a name mismatch, the airline.
