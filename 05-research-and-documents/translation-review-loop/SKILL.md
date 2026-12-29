---
name: translation-review-loop
description: >-
  Reviews a translation against its source and a terminology
  glossary, flagging inconsistencies, meaning changes and
  register problems without rewriting the whole text. Use when
  the user needs a translation checked, a bilingual review, or
  terminology consistency enforced across a document.
metadata:
  version: "1.0"
  category: "documents"
---

# Translation Review Loop

## When to use
The user has a source text, a translation and wants a review. Not
for producing the translation, not for legal certification, and
not for a language the user cannot read at all.

## Inputs
Ask for anything missing, in one message:
- the source text
- the translation
- the glossary of terms that must be consistent
- the reader: customer, regulator, technician, lawyer

## Procedure
1. Split both texts into aligned segments, and number them.
2. For each segment, compare meaning, not words.
3. Flag: meaning changed, meaning lost, meaning added, term
   inconsistent with the glossary, register wrong for the reader,
   and numbers or names altered.
4. Quote the source segment, the translation segment, and the
   suggested correction.
5. Build a terminology table showing every glossary term and how it
   was translated each time it appeared.
6. Count the flags by type, and state which type is most frequent.
7. Do not rewrite segments that have no flag.

## Output format
A flag table: segment, type, source, translation, suggestion. Then
the terminology table. Then the counts by type. Then a one-line
verdict on whether the translation is usable as it stands.

## Rules
- Never retranslate the whole document.
- Never change a number, a name or a defined term without flagging
  it as a change.
- Never certify a translation as accurate for legal use.
- Never comment on style without saying which reader it fails.
- Produce the review only.

## Verification
Before returning, check that every flag quotes both source and
translation, that the terminology table covers every glossary
term, and that no unflagged segment was altered.

## Stop and ask
A contract, a regulatory filing or a medical text goes to a
qualified translator before anyone signs it. This review is
preparation for that, never a replacement.
