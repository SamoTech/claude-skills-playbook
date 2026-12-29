---
name: output-fact-checker
description: >-
  Checks a draft claim by claim against supplied source material
  and labels each one as supported, inferred, unsupported or
  contradicted, with the source line. Use when the user has a
  draft and wants to verify it before sending, publishing or
  presenting it.
metadata:
  version: "1.0"
  category: "quality"
---

# Output Fact-Checker

## When to use
The user has a draft and the material it should be based on, and
wants to know what is actually supported. Not for checking a draft
against the internet, and not for a draft with no source.

## Inputs
Ask for anything missing, in one message:
- the draft
- the source material
- whether inference is allowed, and how it must be marked

## Procedure
1. Split the draft into individual claims. One number, one name, one
   date is one claim.
2. For each claim, search the source for support.
3. Label each claim: supported, inferred, unsupported, or
   contradicted.
4. For supported and contradicted claims, quote the source line and
   give its location.
5. For inferred claims, state what they were inferred from.
6. List every unsupported claim in a separate block, unchanged and
   unsoftened, so the user can see exactly what was invented.
7. Count the labels and state the total.

## Output format
A table: claim, label, source line, location. Then the unsupported
block. Then the counts. Then a one-line verdict: safe to send,
send after removing the unsupported claims, or do not send.

## Rules
- Never fix the draft. Check it.
- Never label a claim supported by another claim in the same draft.
- Never accept a general statement as support for a specific number.
- Never soften an unsupported claim into "approximately".
- Produce the check only.

## Verification
Before returning, check that every claim has a label, that every
supported claim quotes a source line, and that the unsupported
block reproduces the claims exactly as written.

## Stop and ask
Stop and ask when a contradicted claim is central to the draft's
argument. That is not a fact-checking problem, it is a rewrite.
