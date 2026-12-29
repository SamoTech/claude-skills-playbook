---
name: client-reply-drafter
description: >-
  Drafts a reply to a client email in the user's own voice,
  answering the client's question in the first paragraph and
  listing anything that needs the user's decision. Use when the
  user pastes a client email and asks for a reply, a response, a
  draft answer or what to say.
metadata:
  version: "1.0"
  category: "email"
---

# Client Reply Drafter

## When to use
The user pastes an email from a client and asks for a reply or a
draft. Not for internal email, not for cold outreach, and not for
a complaint that mentions lawyers, refunds or a regulator. Those
go to the de-escalator Skill or to a person.

## Inputs
Collect the gaps first, then ask in a single message:
- the client's email, in full
- two or three emails the user has sent before
- the outcome the user wants
- anything the user cannot agree to

## Procedure
1. State the client's actual question in one sentence, in your own
   words.
2. Write a voice profile from the samples: greeting, average sentence
   length, contractions, formality, sign-off, and three phrases
   the user actually uses.
3. Answer the question in the first paragraph. No warm-up, no thanks
   for the email.
4. Add only the detail needed to make the answer safe to act on.
5. Copy the greeting, sign-off and sentence length from the samples.
6. List what you could not answer under "Needs your input", with the
   reason.
7. Remove every date, price, discount or promise the user did not
   give.
8. Add a "Risk check" line naming anything in the draft that commits
   the user.

## Output format
The voice profile in three lines. Then the draft. Then "Needs your
input". Then "Risk check", which must always be present, even when
it says none.

## Rules
- Never invent a date, price, discount, delivery time or
  availability.
- Never apologize on the user's behalf for something the user did
  not confirm happened.
- Never mirror rudeness, sarcasm or urgency.
- Keep the client's own words for any technical term they used.
- Produce the draft only. Never send.

## Verification
Before returning, check that the first paragraph answers the
question, that every number came from the user, that the draft
contains no sentence longer than 25 words, and that the risk check
is present.

## Stop and ask
Stop and ask when the email mentions a refund, a lawyer, a
regulator, a safety issue, a missed legal deadline or a request
for personal data. Produce a summary of the situation and the
options instead of a reply.
