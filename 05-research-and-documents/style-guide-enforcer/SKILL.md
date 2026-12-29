---
name: style-guide-enforcer
description: >-
  Applies a written house style to a draft and returns the
  corrected text with a change log listing every rule applied
  and every judgement call. Use when the user has a document
  that must follow a brand or editorial style guide before it is
  shared.
metadata:
  version: "1.0"
  category: "documents"
---

# Style Guide Enforcer

## When to use
The user has a draft and a style to apply. Not for rewriting
content, not for improving argument, and not for a document with
no agreed style.

## Inputs
If inputs are missing, ask for them all at once:
- the draft
- the style rules as a list
- two examples of correct writing
- anything the user will not change, such as quotes or legal wording

## Procedure
1. Restate the style rules as a numbered checklist.
2. Read the draft and mark every place a rule applies.
3. Apply each rule, changing the minimum amount of text necessary.
4. Leave quoted material, legal wording and proper nouns untouched,
   and say so.
5. Record every change in a log: rule number, before, after.
6. Mark every judgement call where the rule was ambiguous, and what
   you chose.
7. Check consistency of terms across the document: one term for one
   thing.
8. Return the corrected text and the log separately.

## Output format
The corrected text, then the change log as a table: rule, before,
after, judgement. Then a list of places where the rules
conflicted.

## Rules
- Never change meaning to satisfy a style rule.
- Never rewrite a sentence the rules do not require.
- Never alter quoted speech, legal text or a person's name.
- Never apply a rule the user did not state, however much you prefer
  it.
- Produce the corrected text only.

## Verification
Before returning, check that every change maps to a numbered rule,
that the meaning of each changed sentence is unchanged, and that
quoted material is untouched.

## Stop and ask
Stop and ask when two style rules conflict, or when applying a
rule would change a legal or technical statement. Both need the
user's decision, not a preference.
